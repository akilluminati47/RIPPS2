"""Build 169 (the user, 11/12: art from the tar shows slowly for games on the MMCE): tar.c held one archive index per kind,
and All Games sets HDD rows (their drive's own archive) beside every other row (the sweep's), so each row from the other
side read an archive's index again. Now an index is put aside at a switch (up to two besides the one in use) and taken back.

Static checks, then tar.c on the PC: load archive A, then B, then remove A's file and its index cache: A must come back
from aside with its members; after tarInvalidate it must not."""
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

root = Path(os.environ.get('RIPTOPL_DIR', '.'))
raw = lambda p: (root / p).read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n')
fail = []


def body(src, head):
    start = src.index(head)
    return src[start:src.index('\n}\n', start) + 3]


tar = raw('src/tar.c')
for want, why in (('#define TAR_PARKED_MAX 2', 'room for indexes put aside'),
                  ('static void tarPark(TarKind kind)', 'an index put aside'),
                  ('static int tarUnpark(TarKind kind, const char *path)', 'an index taken back')):
    if want not in tar:
        fail.append('tar.c: ' + why)
lf = body(tar, 'int tarLoadFile(TarKind kind, const char *path)')
if not (0 <= lf.find('if (tarUnpark(kind, path))') < lf.find('tarPark(kind);') < lf.find('tarParseFile(kind, path)')):
    fail.append('tarLoadFile: the exact archive is not taken back before it is read again')
for head in ('TarEntryBase *tarFind(TarKind kind, const char *filename)', 'TarEntryBase *tarFindPrefix(TarKind kind, const char *prefix)'):
    if 'if (s_isExact[kind] && !tarUnpark(kind, NULL))' not in body(tar, head):
        fail.append(head.split('(')[0] + ': the exact index is freed at a switch')
if 'if (tarUnpark(kind, NULL))' not in body(tar, 'int tarLoadFromAnyDevice(TarKind kind)'):
    fail.append('tarLoadFromAnyDevice: the sweep\'s index is read again at a switch')
for head in ('int tarClose(TarKind kind)', 'void tarInvalidate(TarKind kind)'):
    if 'tarParkedFreeAll(kind);' not in body(tar, head):
        fail.append(head + ': the indexes put aside outlive it')

SHIM = r'''
#include <stdint.h>
#include <stdlib.h>
#include <fcntl.h>
#include <sys/stat.h>
#include <unistd.h>
typedef uint8_t u8;
typedef uint32_t u32;
typedef uint64_t u64;
#define memalign(a, s) malloc(s)
#define lseek64 lseek
'''

READER = r'''
#include <stdio.h>
#include <string.h>
#include "include/tar.h"
static int has(const char *prefix) { return tarFindPrefixExact(TAR_KIND_ART, prefix) != NULL; }
int main(int argc, char **argv)
{
    const char *a = argv[1], *b = argv[2];
    char cache[300];
    if (tarLoadFile(TAR_KIND_ART, a) || !has("SLUS_212.69_COV")) return 1;
    if (tarLoadFile(TAR_KIND_ART, b) || !has("SLUS_206.42_COV") || has("SLUS_212.69_COV")) return 2;
    snprintf(cache, sizeof(cache), "%s", a);
    strcpy(strrchr(cache, '/') + 1, "art_cache.bin");
    if (remove(a) || remove(cache)) return 3;
    if (tarLoadFile(TAR_KIND_ART, a) || !has("SLUS_212.69_COV") || has("SLUS_206.42_COV")) return 4; /* from aside */
    if (tarLoadFile(TAR_KIND_ART, b) || !has("SLUS_206.42_COV")) return 5;
    tarInvalidate(TAR_KIND_ART);
    if (tarLoadFile(TAR_KIND_ART, a) == 0) return 6; /* nothing kept past an invalidate */
    printf("slots OK\n");
    return 0;
}
'''

cc = shutil.which('gcc') or shutil.which('cc')
if cc is None:
    print('build169: no host C compiler, the program is skipped')
elif not fail:
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp)
        (t / 'include').mkdir()
        (t / 'shim.h').write_text(SHIM)
        (t / 'ps2sdkapi.h').write_text('')
        (t / 'tamtypes.h').write_text('')
        (t / 'include' / 'tar.h').write_text(raw('include/tar.h'))
        (t / 'include' / 'ioman.h').write_text('#define LOG(...) ((void)0)\n')
        (t / 'tar.c').write_text(tar)
        (t / 'reader.c').write_text(READER)
        flags = ['-std=gnu99', '-Wall', '-Wno-unused-function', '-include', str(t / 'shim.h'), '-I', str(t)]
        r = subprocess.run([cc] + flags + [str(t / 'tar.c'), str(t / 'reader.c'), '-o', str(t / 'reader.exe')], capture_output=True, text=True)
        if r.returncode:
            fail.append('tar.c does not build on the PC:\n' + r.stderr[-2000:])
        else:
            packs = []
            for name, games in (('HDD', ('SLUS_212.69',)), ('MMCE', ('SLUS_206.42',))):
                d = t / name / 'ART'
                d.mkdir(parents=True)
                src = t / 'one'
                src.write_bytes(b'x' * 700)
                with tarfile.open(d / 'art.tar', 'w', format=tarfile.USTAR_FORMAT) as tf:
                    for g in games:
                        for k in ('COV', 'ICO'):
                            tf.add(src, arcname='%s_%s.png' % (g, k))
                packs.append((d / 'art.tar').as_posix())
            r = subprocess.run([str(t / 'reader.exe')] + packs, capture_output=True, text=True)
            if r.returncode:
                fail.append('tar.c slots failed check %d %s' % (r.returncode, r.stdout[-300:]))

if fail:
    print('\n'.join('FAIL: ' + f for f in fail))
    sys.exit(1)
print('build169: archive indexes put aside and taken back, not read again at each switch OK')
