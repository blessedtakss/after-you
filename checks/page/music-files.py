#!/usr/bin/env python3
"""The music files the page plays (sound.js, TRACKS; docs/motion-sound/SPEC.md 4.7), held to what the slot needs.

  python3 checks/page/music-files.py            from the game folder (run-all.sh runs it as its part 16)

sound.js is loaded in the bare jsc shell and asked for its registered music (AYSound.tracks()). Each entry must
be one the page takes (AYSound._test.trackOk: a refused entry is never played) for a place there is (places/<key>.js).
Each file must:
  be named as the slot's rule has it (music/<lower-case letters, digits, dashes>.mp3, .m4a or .mp4) and be there,
      a plain file and no link, in a music/ folder that is no link either;
  be AAC (in an .m4a or .mp4) or MP3 (in an .mp3) that the Mac's afinfo reads, 90 s to 150 s long (the page stops a piece at 150 s) and no
      larger than 6 MB;
  carry no tags, by its structure: an .m4a or .mp4 holds only the boxes a bare sound file needs (ftyp, moov,
      free, mdat; inside moov the track's own tables and, at most, one item in a tag list: the encoder's
      gapless-playback note, iTunSMPB, holding hex digits only; every free box empty of all but zero
      bytes), and an .mp3 has no ID3 or APE tag block; nothing shows as a tag in
      afinfo's reading; and outside the sound itself there is no web address, maker's name or
      content-credentials box (the original, with its credentials, stays in music/src/; the README says who
      made the music);
  play at its level: its loudness plus the entry's gainDb (the slot's default when it has none) within 1 dB
      of -32 LUFS, gainDb 0 or below, its true peak at -0.5 dBTP or below;
  hold one level: a loudness range of 6 LU or less, its loudest 3 s no more than 4 dB above the whole.
And the folder: music/ holds the registered files and src/ only; git ignores music/src/ and tracks nothing in it.
With nothing registered the check passes when music/ holds nothing but src/ (or is not there).
Prints a line for each file, then "MUSIC FILES: PASS (...)" or "MUSIC FILES: FAIL (...)"; exits 1 on a failure.
JSC overrides the path of jsc. Python's standard library, jsc, afinfo, afconvert and git; nothing is installed.
"""
import json, os, re, struct, subprocess, sys, tempfile

JSC = os.environ.get('JSC') or '/System/Library/Frameworks/JavaScriptCore.framework/Versions/Current/Helpers/jsc'
RULE = re.compile(r'^music/[a-z0-9-]+\.(mp3|m4a|mp4)$')
MP4_NAMES = ('.m4a', '.mp4')                              # both are MP4 files holding AAC
MIN_S, MAX_S, MAX_BYTES = 90.0, 150.0, 6 * 1024 * 1024
PLAYED, PLAYED_TOL, PEAK_MAX, RANGE_MAX, SHORT_MAX = -32.0, 1.0, -0.5, 6.0, 4.0
WORDS = (b'suno', b'http', b'www.', b'c2pa', b'jumb')     # a maker, an address, content credentials


def out_of(args):
    p = subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return p.returncode, p.stdout.decode('utf-8', 'replace')


def registered():
    code, out = out_of([JSC, '-e', "load('sound.js'); var t = AYSound.tracks(); Object.keys(t).forEach(function (k) { t[k].refused = !AYSound._test.trackOk(t[k]); }); print(JSON.stringify(t))"])
    if code != 0:
        sys.exit('music-files: sound.js did not load in jsc:\n' + out.strip())
    tracks = json.loads(out.strip().splitlines()[-1])
    src = open('sound.js', encoding='utf-8').read()
    m = re.search(r'var TRACK_DEFAULTS = \{[^}]*\bgainDb:\s*(-?[0-9.]+)', src)
    if not m:
        sys.exit('music-files: no gainDb in sound.js\'s TRACK_DEFAULTS')
    return tracks, float(m.group(1))


def outside_the_sound(path, data):
    """The bytes of a file that are not sound: an .m4a or .mp4 without its mdat boxes, an .mp3's tag blocks."""
    if path.endswith(MP4_NAMES):
        keep, at, n = [], 0, len(data)
        while at + 8 <= n:
            size, kind = struct.unpack('>I4s', data[at:at + 8])
            head = 8
            if size == 1 and at + 16 <= n:
                size, head = struct.unpack('>Q', data[at + 8:at + 16])[0], 16
            elif size == 0:
                size = n - at
            if size < head or at + size > n:
                return None                           # not a well-formed file
            if kind != b'mdat':
                keep.append(data[at:at + size])
            at += size
        return b''.join(keep) if at == n else None
    tags = b''
    if data[:3] == b'ID3':
        tags += data[:10 + ((data[6] & 127) << 21 | (data[7] & 127) << 14 | (data[8] & 127) << 7 | (data[9] & 127))]
    if data[-128:-125] == b'TAG':
        tags += data[-128:]
    return tags


HOLDERS = (b'moov', b'trak', b'edts', b'mdia', b'minf', b'dinf', b'stbl', b'udta', b'meta', b'ilst')
PLAIN = {'': ('ftyp', 'moov', 'free', 'mdat'),            # what each holder may hold in a bare sound file
         'moov': ('mvhd', 'trak', 'udta', 'free'), 'moov/trak': ('tkhd', 'edts', 'mdia'), 'moov/trak/edts': ('elst',),
         'moov/trak/mdia': ('mdhd', 'hdlr', 'minf'), 'moov/trak/mdia/minf': ('smhd', 'dinf', 'stbl'),
         'moov/trak/mdia/minf/dinf': ('dref',),
         'moov/trak/mdia/minf/stbl': ('stsd', 'stts', 'stsc', 'stsz', 'stco', 'co64', 'sgpd', 'sbgp'),
         'moov/udta': ('meta',), 'moov/udta/meta': ('hdlr', 'ilst', 'free'), 'moov/udta/meta/ilst': ('----',)}


def m4a_faults(data):
    """What an .m4a or .mp4 holds beyond a bare sound file: a box out of place, or a tag other than the encoder's note."""
    bad, items = [], []

    def walk(lo, hi, where):
        at = lo
        while at + 8 <= hi:
            size, kind = struct.unpack('>I4s', data[at:at + 8])
            head = 8
            if size == 1 and at + 16 <= hi:
                size, head = struct.unpack('>Q', data[at + 8:at + 16])[0], 16
            elif size == 0:
                size = hi - at
            if size < head or at + size > hi:
                bad.append('a box that does not fit in ' + (where or 'the file'))
                return
            name = kind.decode('latin-1')
            if name not in PLAIN.get(where, ()):
                bad.append('a box a bare sound file does not need: ' + (where + '/' if where else '') + ascii(name)[1:-1])
            elif kind == b'free':
                if data[at + head:at + size].strip(b'\x00'):
                    bad.append('a free box that is not empty, in ' + (where or 'the file'))
            elif where == 'moov/udta/meta/ilst':
                items.append(data[at + head:at + size])
            elif kind in HOLDERS:
                walk(at + head + (4 if kind == b'meta' else 0), at + size, (where + '/' if where else '') + name)
            at += size
        if at != hi:
            bad.append('loose bytes at the end of ' + (where or 'the file'))
    walk(0, len(data), '')
    if len(items) > 1:
        bad.append('%d items in its tag list (the encoder\'s gapless-playback note is the one allowed)' % len(items))
    for item in items:                                # mean, name and data boxes: com.apple.iTunes, iTunSMPB, hex digits
        parts, at = {}, 0
        while at + 8 <= len(item):
            size, kind = struct.unpack('>I4s', item[at:at + 8])
            if size < 8 or at + size > len(item):
                break
            parts[kind] = item[at + 8:at + size]
            at += size
        note = parts.get(b'data', b'')[8:]
        if at != len(item) or sorted(parts) != [b'data', b'mean', b'name'] or parts[b'mean'][4:] != b'com.apple.iTunes' \
           or parts[b'name'][4:] != b'iTunSMPB' or not note or note.strip(b' 0123456789ABCDEFabcdef'):
            bad.append('a tag that is not the encoder\'s gapless-playback note')
    return bad


def mp3_faults(data):
    bad = []
    if data[:3] == b'ID3' or data[-128:-125] == b'TAG' or b'APETAGEX' in data[:65536] or b'APETAGEX' in data[-65536:] or b'ID3' in data[-4096:] or b'3DI' in data[-4096:]:
        bad.append('a tag block (ID3 or APE)')
    return bad


def loudness(path, tmp):
    probe = os.path.join(tmp, 'probe.caf')
    code, out = out_of(['afconvert', '-f', 'caff', '-d', 'LEI24', '--soundcheck-generate', path, probe])
    if code != 0:
        return None
    code, out = out_of(['afinfo', probe])
    os.remove(probe)
    got = {}
    for key, name in (('lufs', 'aa itu loudness'), ('peak', 'aa itu true peak'), ('range', 'aa ebu loudness range'), ('short', 'aa ebu max short-term loudness')):
        m = re.search(re.escape(name) + r'\s*:\s*(-?[0-9.]+(?:[eE][-+]?[0-9]+)?)', out)
        if not m:
            return None
        got[key] = float(m.group(1))
    return got


def check_file(place, entry, default_gain, tmp):
    bad, src = [], entry.get('src')
    if not isinstance(src, str) or not RULE.match(src):
        return ['its src is not a file the slot takes: %r' % (src,)], ''
    if os.path.islink('music') or os.path.islink(src) or not os.path.isfile(src):
        return [src + ' is not there as a plain file (no link, in a folder that is no link)'], ''
    if entry.get('refused'):
        bad.append('the page refuses this entry (sound.js, trackOk): it would never be played')
    if not os.path.isfile(os.path.join('places', place + '.js')):
        bad.append('there is no place "%s" (no places/%s.js): it would never be played' % (place, place))
    size = os.path.getsize(src)
    code, text = out_of(['afinfo', '-i', src])
    fmt = re.search(r'^Data format:\s*(.+)$', text, re.M)
    dur = re.search(r'estimated duration:\s*([0-9.]+)\s*sec', text)
    if code != 0 or not fmt or not dur:
        return [src + ' is not a sound file afinfo reads'], ''
    fmt, dur = fmt.group(1), float(dur.group(1))
    kind = 'AAC' if re.search(r'\baac\b', fmt) else 'MP3' if re.search(r'\.mp3\b|MPEG Layer 3', fmt) else None
    if kind is None or (kind == 'AAC') != src.endswith(MP4_NAMES):
        bad.append('its sound is not the AAC of an .m4a or .mp4, or the MP3 of an .mp3 (' + ' '.join(fmt.split()) + ')')
    if not MIN_S <= dur <= MAX_S:
        bad.append('it lasts %.1f s, not %.0f s to %.0f s' % (dur, MIN_S, MAX_S))
    if size > MAX_BYTES:
        bad.append('it is %d bytes, over %d' % (size, MAX_BYTES))
    tags = [t.strip() for t in re.findall(r'^\s{4}(\S[^:\n]*?)\s*:\s*"', text.split('info dictionary:', 1)[1] if 'info dictionary:' in text else '', re.M)]
    tags = [t for t in tags if t != 'approximate duration in seconds']
    if tags:
        bad.append('it carries tags: ' + ', '.join(tags))
    data = open(src, 'rb').read()
    for fault in (m4a_faults(data) if src.endswith(MP4_NAMES) else mp3_faults(data)):
        bad.append('it holds ' + fault)
    rest = outside_the_sound(src, data)
    if rest is not None:
        found = [w.decode() for w in WORDS if w in rest.lower()]
        if found:
            bad.append('outside its sound it holds: ' + ', '.join(found))
    gain = entry.get('gainDb', default_gain)
    if isinstance(gain, bool) or not isinstance(gain, (int, float)):
        bad.append('its gainDb is not a number: %r' % (gain,))
        gain = default_gain
    m = loudness(src, tmp)
    line = '%s %.1f s, %d bytes' % (kind or '?', dur, size)
    if m is None:
        bad.append('its loudness could not be measured')
    else:
        played = m['lufs'] + gain
        line += '; %.2f LUFS, true peak %.2f dBTP, range %.1f LU, loudest 3 s %+.1f dB; gainDb %g, played at %.1f LUFS' % (
            m['lufs'], m['peak'], m['range'], m['short'] - m['lufs'], gain, played)
        if gain > 0:
            bad.append('its gainDb is above 0')
        if abs(played - PLAYED) > PLAYED_TOL:
            bad.append('it would play at %.1f LUFS, not within %.0f dB of %.0f (gainDb should be about %.1f)' % (played, PLAYED_TOL, PLAYED, PLAYED - m['lufs']))
        if m['peak'] > PEAK_MAX:
            bad.append('its true peak is %.2f dBTP, above %.1f' % (m['peak'], PEAK_MAX))
        if m['range'] > RANGE_MAX:
            bad.append('its loudness range is %.1f LU, over %.0f: it does not hold one level' % (m['range'], RANGE_MAX))
        if m['short'] - m['lufs'] > SHORT_MAX:
            bad.append('its loudest 3 s are %.1f dB above the whole, over %.0f: a swell' % (m['short'] - m['lufs'], SHORT_MAX))
    return bad, line


def main():
    if not os.path.isfile('sound.js'):
        sys.exit('music-files: run it from the game folder (no sound.js here)')
    tracks, default_gain = registered()
    fails, srcs = 0, set()
    with tempfile.TemporaryDirectory() as tmp:
        for place in sorted(tracks):
            bad, line = check_file(place, tracks[place], default_gain, tmp)
            srcs.add(tracks[place].get('src'))
            print('%s  %-10s %s%s' % ('FAIL' if bad else 'ok  ', place, tracks[place].get('src'), ': ' + line if line else ''))
            for b in bad:
                print('      ' + b)
            fails += 1 if bad else 0
    stray = []
    if os.path.isdir('music'):
        stray = sorted('music/' + f for f in os.listdir('music') if f not in ('src', '.DS_Store') and 'music/' + f not in srcs)
    if stray:
        fails += 1
        print('FAIL  music/ holds what sound.js does not register: ' + ', '.join(stray))
    code, _ = out_of(['git', 'check-ignore', '-q', 'music/src/an-original.wav'])
    if code != 0:
        fails += 1
        print('FAIL  git does not ignore music/src/, where the originals are kept')
    code, held = out_of(['git', 'ls-files', '--', 'music/src'])
    if code != 0 or held.strip():
        fails += 1
        print('FAIL  git tracks files under music/src/ (or could not be asked): ' + ' '.join(held.split()[:4]))
    n = len(tracks)
    what = '%d registered%s; music/ holds nothing else, music/src/ ignored by git and nothing in it tracked' % (n, ' (' + ', '.join(sorted(tracks)) + ')' if n else '')
    if fails:
        print('MUSIC FILES: FAIL (%d failed line%s; %d registered)' % (fails, '' if fails == 1 else 's', n))
        sys.exit(1)
    print('MUSIC FILES: PASS (' + what + ')')


if __name__ == '__main__':
    main()
