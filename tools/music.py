#!/usr/bin/env python3
"""Turns a downloaded piece of music into the file the page plays (docs/music/PROMPTS.md, "After the music").

  python3 -I tools/music.py look FILE
      what a sound file holds: its format and length, its loudness, the chunks of a WAV (the tags it
      carries), where its sound starts and stops, and its level in ten-second steps
      (the loudness and the true peak are not right for a file whose sound goes above full scale, as a
      floating-point WAV's or an AAC file's can)

  python3 -I tools/music.py make DOWNLOAD.wav PLACE [--start S] [--end S] [--lufs -16] [--peak -1]
                                                    [--fade-in 0.5] [--fade-out 5]
      music/src/PLACE-edit.wav and music/PLACE.mp4 from the download:
        the start cut to just before the first sound (or at --start, in seconds of the download),
        the end cut just after the last sound (or at --end), and never more than 148 s kept,
        a fade in and a fade out to true silence,
        one fixed gain, so that the piece measures --lufs with its true peak at --peak or below
        (when the peak would pass the limit the gain stops there, and a line near the end says so),
        then AAC at a constant 160 kbps in an MP4 file (the encoding can move the peak a little: the
        .mp4's own loudness and true peak are printed too). The file is named .mp4, not .m4a, because
        the claude.ai host that also serves the game takes .mp4 files and not .m4a.
      Nothing else is done to the sound: no equalising, no compression, no noise reduction. The download is
      only read. The result carries none of its tags. The two files already in place are replaced only
      when both new ones have been made.

PLACE is a place key (valley, banks, watch, bridges, saltmarket). Python's standard library and the Mac's own
afconvert and afinfo do the work; nothing is installed. -I keeps Python from loading anything that lies beside
this tool, or that a PYTHON setting names. Run it from anywhere: the paths it writes are worked out from where
this file is.
"""
import array, math, os, re, shutil, struct, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLACES = ('valley', 'banks', 'watch', 'bridges', 'saltmarket')
MAX_S = 148.0            # the page stops a piece at 150 s; 2:28 leaves it room
LEAD_S = 0.05            # kept before the first sound
TAIL_S = 0.25            # kept after the last sound
SOUND_DB = -60.0         # a sample at or above this (dB below full scale) counts as sound
BITRATE = 160000


def die(msg):
    sys.exit('music: ' + msg)


def run(args):
    try:
        p = subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    except FileNotFoundError:
        die(args[0] + ' was not found; afconvert and afinfo come with macOS')
    out = p.stdout.decode('utf-8', 'replace')
    if p.returncode != 0:
        die(' '.join(os.path.basename(a) if os.sep in a else a for a in args[:1]) + ' failed:\n' + out.strip())
    return out


def info(path):
    """afinfo's reading of a file: its data format line and its length in seconds."""
    out = run(['afinfo', path])
    fmt = re.search(r'^Data format:\s*(.+)$', out, re.M)
    dur = re.search(r'estimated duration:\s*([0-9.]+)\s*sec', out)
    if not fmt or not dur:
        die('afinfo could not read ' + os.path.basename(path))
    return {'format': fmt.group(1).strip(), 'seconds': float(dur.group(1)), 'text': out}


def loudness(path, tmp):
    """The file measured by afconvert as it writes a copy: LUFS, true peak (dBTP), range (LU), loudest 3 s."""
    probe = os.path.join(tmp, 'probe-%d.caf' % len(os.listdir(tmp)))
    run(['afconvert', '-f', 'caff', '-d', 'LEI24', '--soundcheck-generate', path, probe])
    out = run(['afinfo', probe])
    os.remove(probe)

    def num(name, needed=True):
        m = re.search(re.escape(name) + r'\s*:\s*(-?[0-9.]+(?:[eE][-+]?[0-9]+)?)', out)
        if not m:
            if needed:
                die('the loudness of the sound could not be measured (no "' + name + '" in afinfo\'s reading)')
            return None
        return float(m.group(1))
    # afinfo leaves the range and the loudest 3 s out for silence and for a few seconds of sound
    return {'lufs': num('aa itu loudness'), 'peak': num('aa itu true peak'),
            'range': num('aa ebu loudness range', False), 'short': num('aa ebu max short-term loudness', False)}


def chunks(path):
    """The chunks of a RIFF/WAVE file: (id, size, offset of its data)."""
    out = []
    with open(path, 'rb') as f:
        head = f.read(12)
        if len(head) < 12 or head[:4] != b'RIFF' or head[8:12] != b'WAVE':
            return None
        size = os.path.getsize(path)
        at = 12
        while at + 8 <= size:
            f.seek(at)
            cid, n = struct.unpack('<4sI', f.read(8))
            out.append((cid, n, at + 8))
            at += 8 + n + (n & 1)
    return out


def read_plain(path):
    """A two-channel 32-bit WAV as afconvert writes it: (rate, 'i' or 'f', array of interleaved samples)."""
    cs = chunks(path)
    if cs is None:
        die(os.path.basename(path) + ' is not a WAV file')
    fmt = [c for c in cs if c[0] == b'fmt ']
    data = [c for c in cs if c[0] == b'data']
    if len(fmt) != 1 or len(data) != 1:
        die('a WAV with one fmt chunk and one data chunk was expected')
    with open(path, 'rb') as f:
        f.seek(fmt[0][2])
        b = f.read(fmt[0][1])
        tag, ch, rate, _, _, bits = struct.unpack('<HHIIHH', b[:16])
        if tag == 0xFFFE and len(b) >= 26:
            tag = struct.unpack('<H', b[24:26])[0]
        if ch != 2 or bits != 32 or tag not in (1, 3):
            die('two channels of 32-bit samples were expected, not %d of %d bits (format %d)' % (ch, bits, tag))
        code = 'i' if tag == 1 else 'f'
        a = array.array(code)
        if a.itemsize != 4:
            die('this Python has no 4-byte "%s" array' % code)
        f.seek(data[0][2])
        n = min(data[0][1], os.path.getsize(path) - data[0][2]) // 8 * 8
        a.frombytes(f.read(n))
    if sys.byteorder != 'little':
        a.byteswap()
    return rate, code, a


def write_plain(path, rate, a):
    """Interleaved two-channel samples (an 'i' array, 32-bit) as a WAV with a fmt and a data chunk only."""
    if sys.byteorder != 'little':
        a = array.array('i', a)
        a.byteswap()
    n = len(a) * 4
    with open(path, 'wb') as f:
        f.write(b'RIFF' + struct.pack('<I', 36 + n) + b'WAVE')
        f.write(b'fmt ' + struct.pack('<IHHIIHH', 16, 1, 2, rate, rate * 8, 8, 32))
        f.write(b'data' + struct.pack('<I', n))
        a.tofile(f)


def full_scale(code):
    return 2147483648.0 if code == 'i' else 1.0


def sound_span(a, rate, code):
    """The first and the last frame holding a sample at or above SOUND_DB, or None for a silent file."""
    thr = full_scale(code) * 10 ** (SOUND_DB / 20.0)
    step = rate * 2                                  # a second of interleaved samples
    n = len(a)
    first = last = None
    for i in range(0, n, step):
        c = a[i:i + step]
        if max(c) >= thr or -min(c) >= thr:
            for j, x in enumerate(c):
                if x >= thr or -x >= thr:
                    first = (i + j) // 2
                    break
            break
    if first is None:
        return None
    for i in range((n - 1) // step * step, -1, -step):
        c = a[i:i + step]
        if max(c) >= thr or -min(c) >= thr:
            for j in range(len(c) - 1, -1, -1):
                if c[j] >= thr or -c[j] >= thr:
                    last = (i + j) // 2
                    break
            break
    return first, last


def levels(a, rate, code, step_s=10):
    """The level of left plus right, halved, in steps: [(seconds from, dB below full scale)]."""
    fs = full_scale(code)
    step = rate * 2 * step_s
    out = []
    for i in range(0, len(a), step):
        c = a[i:i + step]
        s = 0.0
        left, right = c[0::2], c[1::2]
        for x, y in zip(left, right):
            m = (x + y) * 0.5
            s += m * m
        k = len(left)
        out.append((i // (rate * 2), 10 * math.log10(s / k / (fs * fs)) if s > 0 and k else -120.0))
    return out


def plain_copy(path, tmp, name):
    """The file as plain 32-bit samples: whole numbers when the file's own are, floating point otherwise
    (a floating-point file, or AAC or MP3, may go above full scale, which whole numbers would clip)."""
    d = info(path)
    out = os.path.join(tmp, name)
    whole = re.search(r'\bInt\d|integer', d['format']) and 'float' not in d['format'].lower()
    run(['afconvert', '-f', 'WAVE', '-d', 'LEI32' if whole else 'LEF32', path, out])
    return out


def clock(s):
    t = int(round(s * 10))
    return '%d:%04.1f' % (t // 600, (t % 600) / 10.0)


def figure(v, form):
    return 'n/a' if v is None else form % v


def look(path):
    if not os.path.isfile(path):
        die('no such file: ' + path)
    d = info(path)
    print('%s: %s, %s (%.2f s), %d bytes' % (os.path.basename(path), d['format'], clock(d['seconds']), d['seconds'], os.path.getsize(path)))
    cs = chunks(path)
    if cs is not None:
        with open(path, 'rb') as f:
            for cid, n, at in cs:
                text = ''
                if cid == b'LIST':
                    f.seek(at)
                    text = '  ' + ' '.join(t.decode('latin-1') for t in re.findall(rb'[\x20-\x7e]{4,}', f.read(min(n, 4096))))
                print('  chunk %-4s %10d bytes%s' % (cid.decode('latin-1'), n, text))
    with tempfile.TemporaryDirectory() as tmp:
        m = loudness(path, tmp)
        print('  loudness %.2f LUFS, true peak %.2f dBTP, range %s LU, loudest 3 s %s LUFS (%s dB above the whole)'
              % (m['lufs'], m['peak'], figure(m['range'], '%.1f'), figure(m['short'], '%.2f'),
                 figure(None if m['short'] is None else m['short'] - m['lufs'], '%.1f')))
        rate, code, a = read_plain(plain_copy(path, tmp, 'look.wav'))
    span = sound_span(a, rate, code)
    if span is None:
        print('  silent throughout')
        return
    print('  sound from %s to %s of %s' % (clock(span[0] / rate), clock((span[1] + 1) / rate), clock(len(a) / 2 / rate)))
    lv = levels(a, rate, code)
    body = [v for _, v in lv[1:-1]] or [v for _, v in lv]
    print('  level in 10 s steps (dB): ' + ' '.join('%.0f' % v for _, v in lv))
    print('  between the first and the last step: lowest %.1f, highest %.1f (a spread of %.1f dB)' % (min(body), max(body), max(body) - min(body)))


def make(src, place, start, end, lufs, peak, fade_in, fade_out):
    if place not in PLACES:
        die('"%s" is not a place key (%s)' % (place, ', '.join(PLACES)))
    if not os.path.isfile(src):
        die('no such file: ' + src)
    edit = os.path.join(ROOT, 'music', 'src', place + '-edit.wav')
    out = os.path.join(ROOT, 'music', place + '.mp4')
    os.makedirs(os.path.dirname(edit), exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        rate, code, a = read_plain(plain_copy(src, tmp, 'plain.wav'))
        frames = len(a) // 2
        span = sound_span(a, rate, code)
        if span is None:
            die('the download is silent')
        f0 = max(0, span[0] - int(LEAD_S * rate)) if start is None else int(round(start * rate))
        f1 = min(frames, span[1] + 1 + int(TAIL_S * rate)) if end is None else int(round(end * rate))
        if not 0 <= f0 < f1 <= frames:
            die('the cut from %.3f s to %.3f s does not lie inside the download (%.3f s)' % (f0 / rate, f1 / rate, frames / rate))
        if f1 - f0 > int(MAX_S * rate):
            f1 = f0 + int(MAX_S * rate)
            print('cut at %.0f s: the page stops a piece at 150 s' % MAX_S)
        n = f1 - f0
        nin, nout = int(round(fade_in * rate)), int(round(fade_out * rate))
        if nin + nout > n:
            die('the fades (%g s and %g s) are longer than the piece (%.3f s)' % (fade_in, fade_out, n / rate))
        cut = a[f0 * 2:f1 * 2]
        del a
        # to floating point at full scale 1, with the fades: a raised cosine, the last sample true silence
        fs = full_scale(code)
        x = array.array('d', cut)
        del cut
        if fs != 1.0:
            for i in range(0, len(x), 1 << 16):
                x[i:i + (1 << 16)] = array.array('d', [v / fs for v in x[i:i + (1 << 16)]])
        for k in range(nin):
            g = 0.5 - 0.5 * math.cos(math.pi * k / nin)
            x[2 * k] *= g
            x[2 * k + 1] *= g
        for k in range(nout):
            g = 0.5 + 0.5 * math.cos(math.pi * (k + 1) / nout)
            j = n - nout + k
            x[2 * j] *= g
            x[2 * j + 1] *= g

        def to_int(gain):
            top = 2147483647.0
            o = array.array('i')
            clipped = 0
            for i in range(0, len(x), 1 << 16):
                part = []
                for v in x[i:i + (1 << 16)]:
                    v = round(v * gain * 2147483648.0)
                    if v > top:
                        v, clipped = top, clipped + 1
                    elif v < -2147483648.0:
                        v, clipped = -2147483648.0, clipped + 1
                    part.append(int(v))
                o.extend(part)
            return o, clipped

        # measured once as cut and faded, then written with the one gain that brings it to the level asked
        first = os.path.join(tmp, 'first.wav')
        pre = 1.0
        hi = max(max(x), -min(x))
        if hi > 0.98:                                # a peak at or above full scale: lowered before anything is rounded,
            pre = 0.98 / hi                          # so that the first measurement reads no clipped sample
        o, _ = to_int(pre)
        write_plain(first, rate, o)
        del o
        m0 = loudness(first, tmp)
        gain_db = lufs - m0['lufs']
        held = m0['peak'] + gain_db > peak
        if held:
            gain_db = peak - m0['peak']
        o, clipped = to_int(pre * 10 ** (gain_db / 20.0))
        if clipped:
            die('%d samples would clip at this gain; ask for a lower --peak' % clipped)
        made = os.path.join(tmp, place + '-edit.wav')    # both files are made aside and put in place together,
        enc = os.path.join(tmp, place + '.mp4')          # so a step that fails leaves the old pair as it was
        write_plain(made, rate, o)
        del o
        m1 = loudness(made, tmp)
        run(['afconvert', '-f', 'mp4f', '-d', 'aac', '-b', str(BITRATE), '-s', '0', made, enc])
        m2 = loudness(enc, tmp)
        d = info(enc)
        shutil.copyfile(made, edit)
        shutil.copyfile(enc, out)

    def rel(p):
        return os.path.relpath(p, ROOT)
    pre_db = 20 * math.log10(pre)                    # 0 unless the peak was lowered before the first measurement
    total_db = gain_db + pre_db
    print('%s: the download from %s to %s, %s long; fade in %g s, fade out %g s; gain %+.2f dB'
          % (place, clock(f0 / rate), clock(f1 / rate), clock(n / rate), fade_in, fade_out, total_db))
    print('  as cut and faded, before the gain: %.2f LUFS, true peak %.2f dBTP' % (m0['lufs'] - pre_db, m0['peak'] - pre_db))
    print('  %s: %.2f LUFS, true peak %.2f dBTP, range %s LU, loudest 3 s %s LUFS'
          % (rel(edit), m1['lufs'], m1['peak'], figure(m1['range'], '%.1f'), figure(m1['short'], '%.2f')))
    print('  %s: %s, %.2f s, %d bytes; %.2f LUFS, true peak %.2f dBTP' % (rel(out), d['format'], d['seconds'], os.path.getsize(out), m2['lufs'], m2['peak']))
    if held:
        print('  the true peak limit of %g dBTP held the gain: the piece is %.2f dB under %g LUFS' % (peak, lufs - m1['lufs'], lufs))
    g = -32.0 - m2['lufs']
    print('  to register in sound.js: %s: { src: \'music/%s.mp4\'%s }   (played at %.1f LUFS before the master)'
          % (place, place, '' if abs(g + 16.0) <= 0.5 else ', gainDb: %.1f' % min(0.0, round(g * 2) / 2.0),
             m2['lufs'] + (-16.0 if abs(g + 16.0) <= 0.5 else min(0.0, round(g * 2) / 2.0))))


def main(argv):
    if len(argv) >= 2 and argv[0] == 'look' and len(argv) == 2:
        look(argv[1])
        return
    if len(argv) >= 3 and argv[0] == 'make':
        opts = {'--start': None, '--end': None, '--lufs': -16.0, '--peak': -1.0, '--fade-in': 0.5, '--fade-out': 5.0}
        rest = argv[3:]
        if len(rest) % 2:
            die('an option without its value; see the top of tools/music.py')
        for k, v in zip(rest[0::2], rest[1::2]):
            if k not in opts:
                die('unknown option ' + k)
            try:
                opts[k] = float(v)
            except ValueError:
                die(k + ' needs a number, not ' + v)
            if not math.isfinite(opts[k]):
                die(k + ' needs a number, not ' + v)
        if opts['--fade-in'] < 0 or opts['--fade-out'] < 0 or opts['--lufs'] > 0 or opts['--peak'] > 0:
            die('fades of 0 s or more, and --lufs and --peak of 0 or below, are needed')
        make(argv[1], argv[2], opts['--start'], opts['--end'], opts['--lufs'], opts['--peak'], opts['--fade-in'], opts['--fade-out'])
        return
    sys.exit(__doc__.strip())


if __name__ == '__main__':
    main(sys.argv[1:])
