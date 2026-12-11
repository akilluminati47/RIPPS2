"""RIPPS2's index of OPL Manager's art backup on archive.org, for GAME ART on the PS2 (build 171).

danielb7390's September 2024 backup of OPL Manager's art database is one uncompressed zip on archive.org (5.5 GB, 102,803
pictures: COV COV2 ICO LAB LGO SCR_nn BG_nn of about 10,350 PS2 and 5,960 PS1 games), so any picture is a byte range. Its
directory is 8.6 MB, too much for the PS2 to read each time. This writes it out as small text files the PS2 asks for by the
first seven characters of a game's ID:

  art/oplm/SLUS_20.txt     #OPLM_ART_2024_09
                           SLUS_203.98 COV=<local header offset>,<size> COV2=... SCR_00=... SCR_01=... BG_00=...

Only the pieces GAME ART fetches are listed (COV COV2 ICO LAB LGO SCR_00 SCR_01 BG_00). The offset is the piece's local
header in the zip: the PS2 asks for a little more than the picture and reads the header itself (its extra field differs).

Usage:  python tools/feed/make_oplm_index.py <site dir> [OPLM_ART_2024_09.dir]
The .dir is RIPART's cache of the zip's directory (RIPPCSX2); without one it is read from archive.org (8.6 MB, once, cached
in %TEMP%). Writes <site dir>/art/oplm, replacing the old one. sites.py's ripps2 entry runs it after make_feed.py.
"""
import collections, os, re, shutil, struct, sys, tempfile, urllib.request

ITEM = 'OPLM_ART_2024_09'
URL = 'https://archive.org/download/%s/%s.zip' % (ITEM, ITEM)
UA = 'RIPPS2-feed/1.0 (links.akilluminati47.pages.dev)'
RIPART_CACHE = r'B:\Emulation\PlayStation\PCSX2\rippcsx2-opltest\ripart\%s.dir' % ITEM
KINDS = ('COV', 'COV2', 'ICO', 'LAB', 'LGO', 'SCR_00', 'SCR_01', 'BG_00')
ID = re.compile(r'^[A-Z]{4}_\d{3}\.\d{2}$')


def rng(a, b):
    req = urllib.request.Request(URL, headers={'User-Agent': UA, 'Range': 'bytes=%d-%d' % (a, b)})
    with urllib.request.urlopen(req, timeout=120) as r:
        if r.status != 206:
            raise IOError('archive.org answered %d to a range' % r.status)
        return r.read()


def fetch_dir():
    """The zip's directory, from its zip64 end records: the last 64 KB, then the directory itself."""
    cache = os.path.join(tempfile.gettempdir(), ITEM + '.dir')
    if os.path.exists(cache):
        return open(cache, 'rb').read()
    req = urllib.request.Request(URL, method='HEAD', headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        size = int(r.headers['Content-Length'])
    tail = rng(size - 65536, size - 1)
    loc = tail.rfind(b'PK\x06\x07')
    if loc < 0:
        raise IOError('no zip64 end locator')
    eocd64 = struct.unpack_from('<Q', tail, loc + 8)[0]
    rec = rng(eocd64, eocd64 + 55)
    cd_size, cd_off = struct.unpack_from('<QQ', rec, 40)
    d = rng(cd_off, cd_off + cd_size - 1)
    open(cache, 'wb').write(d)
    return d


def pieces(d):
    """(platform, id, kind, local header offset, size) for every picture in the directory."""
    i = 0
    while i + 46 <= len(d) and d[i:i + 4] == b'PK\x01\x02':
        method, = struct.unpack_from('<H', d, i + 10)
        csize, usize = struct.unpack_from('<II', d, i + 20)
        nl, el, cl = struct.unpack_from('<HHH', d, i + 28)
        off, = struct.unpack_from('<I', d, i + 42)
        name = d[i + 46:i + 46 + nl].decode('utf-8', 'replace')
        ex, j = d[i + 46 + nl:i + 46 + nl + el], 0
        while j + 4 <= len(ex):  # zip64: the sizes and the offset past 4 GB
            hid, hl = struct.unpack_from('<HH', ex, j)
            if hid == 1:
                v, k = ex[j + 4:j + 4 + hl], 0
                if usize == 0xFFFFFFFF:
                    usize, = struct.unpack_from('<Q', v, k)
                    k += 8
                if csize == 0xFFFFFFFF:
                    csize, = struct.unpack_from('<Q', v, k)
                    k += 8
                if off == 0xFFFFFFFF:
                    off, = struct.unpack_from('<Q', v, k)
            j += 4 + hl
        i += 46 + nl + el + cl
        m = re.match(r'^(PS1|PS2)/([^/]+)/\2_(.+)\.png$', name)
        if m and method == 0 and csize == usize and m.group(3) in KINDS and ID.match(m.group(2)):
            yield m.group(1), m.group(2), m.group(3), off, csize


def main():
    site = sys.argv[1]
    src = sys.argv[2] if len(sys.argv) > 2 else RIPART_CACHE
    d = open(src, 'rb').read() if os.path.exists(src) else fetch_dir()
    games = collections.defaultdict(dict)
    for plat, gid, kind, off, size in pieces(d):
        games[gid][kind] = (off, size)
    out = os.path.join(site, 'art', 'oplm')
    shutil.rmtree(out, ignore_errors=True)
    os.makedirs(out)
    shards = collections.defaultdict(list)
    for gid in sorted(games):
        shards[gid[:7]].append('%s %s' % (gid, ' '.join('%s=%d,%d' % (k, *games[gid][k]) for k in KINDS if k in games[gid])))
    for key, lines in shards.items():
        with open(os.path.join(out, key + '.txt'), 'w', encoding='ascii', newline='\n') as f:
            f.write('#%s\n%s\n' % (ITEM, '\n'.join(lines)))
    print('art/oplm: %d games, %d files, the largest %d KB' % (len(games), len(shards),
          max(os.path.getsize(os.path.join(out, k + '.txt')) for k in shards) // 1024))


if __name__ == '__main__':
    main()
