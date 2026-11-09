"""Build 162: THEMES on the Downloads page, one by one (the user, 11/09).

- RIPPS2-themes' rolling release carries each theme as an uncompressed tar of its thm_ folder, and themes.txt (asset, folder, name,
  blurb, tab apart). The THEMES page lists each: Current, Update or Not installed (RIPPS2THEME.TXT in an installed theme holds the
  tar's SHA-256), installed one at a time; and a section for the themes added by hand.
- An install is GitHub's digest checked, the tar checked whole (paths only under the theme's folder, files and folders only), then
  unpacked into <drive>THM/RIPPS2NEW_<folder>/, which takes the folder's name; the old copy is moved aside and removed.
- The Downloads page's THEMES line is a count.

Static checks, then on the PC: the tar reader on tars Python's tarfile makes and on hostile ones, themes.txt, the release's assets."""
import io
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

root = Path(os.environ.get('RIPTOPL_DIR', '.'))
rd = lambda p: (root / p).read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n')
fail = []

upd, status, thm = rd('src/ripps2update.c'), rd('src/ripps2status.c'), rd('src/themes.c')
for want, why in (('RIPPS2_THEMES_API', "asks the themes release"), ('strcmp(got, a->sha256)', "GitHub's digest checked"),
                  ('ripps2TarWalk(buf, n, t->folder, NULL, NULL) <= 0', 'the tar checked whole before anything is written'),
                  ('"RIPPS2NEW_%s"', 'unpacked beside the theme, under a name that is not a theme'),
                  ('thmAddInstalled(dir, t->folder)', 'a new theme listed at once'), ('_t("ADDED BY HAND")', 'the themes added by hand')):
    if want not in upd:
        fail.append('ripps2update.c: ' + why)
if 'case ACT_DL_THEMES:' not in status or '_t("%d themes installed")' not in status:
    fail.append('ripps2status.c: the THEMES row and the count')
if 'int thmAddInstalled(const char *thmDir, const char *folder)' not in thm:
    fail.append('themes.c: one theme added without listing a folder twice')


def tar_of(entries, fmt=tarfile.USTAR_FORMAT):
    b = io.BytesIO()
    with tarfile.open(fileobj=b, mode='w', format=fmt) as t:
        for name, kind, data in entries:
            ti = tarfile.TarInfo(name)
            ti.mtime = 0
            if kind == 'dir':
                ti.type = tarfile.DIRTYPE
                t.addfile(ti)
            elif kind == 'sym':
                ti.type = tarfile.SYMTYPE
                ti.linkname = data
                t.addfile(ti)
            else:
                ti.size = len(data)
                t.addfile(ti, io.BytesIO(data))
    return b.getvalue()


good = tar_of([('thm_Adapt Rx', 'dir', None), ('thm_Adapt Rx/conf_theme.cfg', 'file', b'cfg=1\n'),
               ('thm_Adapt Rx/sub', 'dir', None), ('thm_Adapt Rx/sub/SCR43.png', 'file', b'\x89PNG' + b'x' * 700)])
bad = {
    'climbs': tar_of([('thm_Adapt Rx/../../x.elf', 'file', b'x')]),
    'absolute': tar_of([('/thm_Adapt Rx/x', 'file', b'x')]),
    'another folder': tar_of([('thm_Adapt Rx/a', 'file', b'a'), ('thm_Other/b', 'file', b'b')]),
    'a link': tar_of([('thm_Adapt Rx/l', 'sym', '/etc/passwd')]),
    'a colon': tar_of([('thm_Adapt Rx/mc0:x', 'file', b'x')]),
}
broken = bytearray(good)
broken[600] ^= 0xFF  # inside the first file's header? the sum is per header: corrupt the second header's name instead
hdr2 = 512 if good[512:517] != b'\0' * 5 else 1024
broken = bytearray(good)
broken[hdr2] = (broken[hdr2] + 1) % 256
bad['a header that does not sum'] = bytes(broken)
bad['cut short'] = good[:512 + 512 + 100]

cc = shutil.which('gcc') or shutil.which('cc')
if cc and not fail:
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        (td / 'good.tar').write_bytes(good)
        for i, (k, v) in enumerate(bad.items()):
            (td / ('bad%d.tar' % i)).write_bytes(v)
        (td / 't.c').write_text(r'''
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include "include/ripps2update.h"
static int files, dirs, bytes;
static int cb(void *ctx, const char *path, int isDir, const unsigned char *data, int size)
{
    (void)ctx; (void)data;
    if (isDir) dirs++; else files++, bytes += size;
    if (strncmp(path, "thm_Adapt Rx", 12)) return 1;
    return 0;
}
static unsigned char *load(const char *p, int *n)
{
    FILE *f = fopen(p, "rb"); unsigned char *b = malloc(1 << 16);
    *n = (int)fread(b, 1, 1 << 16, f); fclose(f); return b;
}
int main(int argc, char **argv)
{
    int bad = 0, n, i, r;
    unsigned char *b = load(argv[1], &n);
    r = ripps2TarWalk(b, n, "thm_Adapt Rx", cb, NULL);
    if (r != 2 || files != 2 || dirs != 2 || bytes != 6 + 704) { printf("good tar: %d files %d dirs %d bytes %d\n", r, files, dirs, bytes); bad = 1; }
    if (ripps2TarWalk(b, n, "thm_Adapt", NULL, NULL) != -1) { printf("another folder's name taken\n"); bad = 1; }
    free(b);
    for (i = 2; i < argc; i++) {
        files = dirs = 0;
        b = load(argv[i], &n);
        if ((r = ripps2TarWalk(b, n, "thm_Adapt Rx", cb, NULL)) != -1 || files) { printf("%s taken (%d, %d files walked)\n", argv[i], r, files); bad = 1; }
        free(b);
    }
    {
        const char *list = "# RIPPS2-themes\nthm_Adapt.tar\tthm_Adapt\tAdapt\tBig covers.\r\n\nthm_Adapt_Rx.tar\tthm_Adapt Rx\tAdapt Rx\tThe same, darker\n"
                           "bad.tar\t../thm_x\tX\tclimbs\nnotheme.tar\tAdapt\tY\tnot thm_\nshort\tline\n";
        ripps2_theme_t t[8];
        n = ripps2ThemeListParse(list, (int)strlen(list), t, 8);
        if (n != 2 || strcmp(t[0].folder, "thm_Adapt") || strcmp(t[0].blurb, "Big covers.") || strcmp(t[1].folder, "thm_Adapt Rx") || strcmp(t[1].asset, "thm_Adapt_Rx.tar")) {
            printf("themes.txt: %d themes\n", n); bad = 1;
        }
    }
    {
        const char *json = "{\"tag_name\":\"rolling\",\"body\":\"themes.txt\",\"assets\":[{\"name\":\"RIPPS2-themes.zip\",\"size\":28818},"
                           "{\"name\":\"thm_Adapt.tar\",\"size\":10240,\"digest\":\"sha256:4D4F04CC7FA89B61AAAABBBBCCCCDDDDEEEEFFFF00001111222233334444ABCD\","
                           "\"browser_download_url\":\"https://github.com/x/y/releases/download/rolling/thm_Adapt.tar\"},{\"name\":\"themes.txt\",\"size\":99}]}";
        ripps2_asset_t a[4];
        n = ripps2ReleaseAssets(json, (int)strlen(json), a, 4);
        if (n != 3 || strcmp(a[1].name, "thm_Adapt.tar") || a[1].size != 10240 || strcmp(a[1].sha256, "4d4f04cc7fa89b61aaaabbbbccccddddeeeeffff00001111222233334444abcd") ||
            strcmp(a[2].name, "themes.txt") || a[2].sha256[0]) { printf("assets: %d\n", n); bad = 1; }
        if (ripps2ReleaseAssets(json, 60, a, 4) != -1) { printf("a cut answer read\n"); bad = 1; }
    }
    printf("%s\n", bad ? "FAILED" : "ok");
    return bad;
}
''')
        exe = td / 't.exe'
        r = subprocess.run([cc, '-std=gnu99', '-Wall', '-Werror', '-DRIPPS2_UPDATE_HOST_TEST', '-I', str(root), str(td / 't.c'),
                            str(root / 'src/ripps2update.c'), '-o', str(exe)], capture_output=True, text=True)
        if r.returncode:
            fail.append('the themes code must build on the PC: ' + r.stderr[-800:])
        else:
            r = subprocess.run([str(exe), str(td / 'good.tar')] + [str(td / ('bad%d.tar' % i)) for i in range(len(bad))],
                               capture_output=True, text=True)
            if r.returncode:
                fail.append('the tar reader, themes.txt or the assets:\n' + r.stdout[-2000:])
elif not cc:
    print('build162: no host C compiler, the compiled checks are skipped')

if fail:
    print('\n'.join('FAIL: ' + f for f in fail))
    sys.exit(1)
print('build162: THEMES one by one, the tar reader (hostile tars refused whole), themes.txt and the release assets OK')
