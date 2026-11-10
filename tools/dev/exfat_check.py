"""exfat_check.py image.raw: read-only exFAT consistency check of a lab drive image (MBR + one exFAT partition, or a bare
volume), for issue 7 (cards used with RIPPS2 whose CHKDSK found allocation bitmap errors and lost clusters).

Walks every directory from the root, collects each file's and folder's clusters (contiguous with NoFatChain, else the FAT
chain), and compares them with the allocation bitmap:
  lost        marked used in the bitmap, held by no file or folder (CHKDSK makes these FOUND.000/*.CHK)
  unmarked    held by a file but free in the bitmap (the dangerous kind: the next write can land on that file's data)
  cross       held by two files at once
Exit 0 when all three are empty."""
import struct
import sys


def main(path):
    f = open(path, 'rb')
    head = f.read(512)
    base = 0
    if head[3:11] != b'EXFAT   ':
        lba = struct.unpack_from('<I', head, 0x1be + 8)[0]
        base = lba * 512
        f.seek(base)
        head = f.read(512)
    assert head[3:11] == b'EXFAT   ', 'no exFAT volume'
    fat_ofs, fat_len, heap_ofs, clusters, root = struct.unpack_from('<IIIII', head, 80)
    bps, spc = 1 << head[108], 1 << head[109]
    csize = bps * spc

    def coff(c):
        return base + heap_ofs * bps + (c - 2) * csize

    f.seek(base + fat_ofs * bps)
    fat = f.read((clusters + 2) * 4)

    def chain(first, nofat, size):
        if first < 2:
            return []
        if nofat:
            n = max(1, (size + csize - 1) // csize)
            return list(range(first, first + n))
        out, c = [], first
        while 2 <= c < clusters + 2 and len(out) <= clusters:
            out.append(c)
            c = struct.unpack_from('<I', fat, c * 4)[0]
        return out

    owner = {}
    cross = []
    bitmap = None

    def claim(cs, who):
        for c in cs:
            if c in owner:
                cross.append((c, owner[c], who))
            else:
                owner[c] = who

    def read_dir(cs):
        data = b''
        for c in cs:
            f.seek(coff(c))
            data += f.read(csize)
        return data

    def walk(cs, where):
        nonlocal bitmap
        data = read_dir(cs)
        i = 0
        while i + 32 <= len(data):
            t = data[i]
            if t == 0:
                break
            if t == 0x81:  # the allocation bitmap
                first, size = struct.unpack_from('<IQ', data, i + 20)
                bc = chain(first, True, size)
                claim(bc, '$BITMAP')
                f.seek(coff(first))
                bitmap = f.read(size)
            elif t == 0x82:  # the up-case table
                first, size = struct.unpack_from('<IQ', data, i + 20)
                claim(chain(first, True, size), '$UPCASE')
            elif t == 0x85:  # a file or folder: its stream and name entries follow
                n2 = data[i + 1]
                attr = struct.unpack_from('<H', data, i + 4)[0]
                s = data[i + 32:i + 64]
                flags, nlen = s[1], s[3]
                first, size = struct.unpack_from('<IQ', s, 20)
                name = ''
                for k in range(2, n2 + 1):
                    e = data[i + 32 * k:i + 32 * k + 32]
                    name += e[2:32].decode('utf-16-le', 'replace')
                name = where + '/' + name[:nlen]
                cs2 = chain(first, bool(flags & 2), size)
                claim(cs2, name)
                if attr & 0x10:
                    walk(cs2, name)
                i += 32 * (n2 + 1)
                continue
            i += 32

    rc = chain(root, False, 0)
    claim(rc, '/')
    walk(rc, '')
    assert bitmap is not None, 'no allocation bitmap entry in the root'
    used = {c + 2 for c in range(clusters) if bitmap[c // 8] >> (c % 8) & 1}
    held = set(owner)
    lost = sorted(used - held)
    unmarked = sorted(held - used)
    print('%s: %d clusters of %d KB, %d used in the bitmap, %d held by %d files and folders' % (
        path, clusters, csize // 1024, len(used), len(held), len(set(owner.values()))))
    print('lost %d, unmarked %d, cross-linked %d' % (len(lost), len(unmarked), len(cross)))
    for c in unmarked[:10]:
        print('  unmarked', c, owner[c])
    for c, a, b in cross[:10]:
        print('  cross', c, a, b)
    if lost:
        print('  lost runs start at', lost[:10])
    return 0 if not (lost or unmarked or cross) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
