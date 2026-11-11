"""Build 164: a theme read straight from thm_<Name>.tar in THM, no unpacking (the user, 11/09: "themes read straight from a
thm_<Name>.tar in THM, loose thm_ folders still work").

- THM lists thm_<Name>.tar as theme <Name>, named by the tar's top folder ("thm_Korium Coverflow/" in
  thm_Korium_Coverflow.tar); a folder of the same name wins, whichever the listing meets first.
- Its path is "<THM>/thm_<Name>.tar/", so every name the loader builds holds ".tar/" and the member after it: the theme's
  config, pictures (texLoad, texLoadPicture), fonts (readFile), sound effects (sfxRead) and music (bgm.ogg streamed from its
  range in the tar) come out of the tar (src/ripps2thmtar.c).

Static checks, then on the PC: ripps2thmtar.c compiled against tars Python makes (a top folder, none, a GNU long name), the
members read back byte for byte, their ranges where Python's tarfile puts them, any-case names, either separator."""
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


def body(src, signature):
    start = src.index(signature)
    return src[start:src.index('\n}\n', start) + 3]


thm, tex, util, art, snd, mk = rd('src/themes.c'), rd('src/textures.c'), rd('src/util.c'), rd('src/artindex.c'), rd('src/sound.c'), rd('Makefile')

if ' ripps2thmtar.o ' not in mk.split('FRONTEND_OBJS', 1)[1].split('\n', 1)[0] + ' ':
    fail.append('Makefile: ripps2thmtar.o is not built')
entry = body(thm, 'static int thmReadEntry(int index, const char *path, const char *separator, const char *name, unsigned char d_type)')
for want, why in (('thmTarThemeName(tarPath, themeName, sizeof(themeName))', 'a tar is named by its top folder'),
                  ('!strcasecmp(name + strlen(name) - 4, ".tar")', 'thm_<Name>.tar files are listed'),
                  ('if (themes[j].isTar && !strcasecmp(themes[j].name, name + 4)) {', 'a folder takes the place of a tar of its name'),
                  ('return index; // a folder of that name', 'a tar never takes a folder\'s place'),
                  ('currTheme->isTar = 1;', 'the tar theme is marked'), ('currTheme->isTar = 0;', 'a folder theme is marked')):
    if want not in entry:
        fail.append('thmReadEntry: %s' % why)
load = body(thm, 'static int thmLoad(const char *themePath)')
if load.find('thmTarForget();') < 0 or not (load.find('thmTarForget();') < load.find('thmTarRead(path, 0, &size);') < load.find('configReadBuffer(themeConfig, buf, size);')):
    fail.append('thmLoad: a tar theme\'s conf_theme.cfg is not read afresh out of the tar')
if 'thmTarRead(filePath, 0, &size)' not in body(tex, 'static int texLoad(GSTEXTURE *texture, const char *filePath)'):
    fail.append('texLoad: a theme picture is not read out of the tar')
if 'thmTarRead(filePath, 0, &size)' not in body(tex, 'static int texLoadPicture(GSTEXTURE *texture, const char *filePath, int maxW, int maxH)'):
    fail.append('texLoadPicture: a theme picture is not read out of the tar')
fnt = rd('src/fntsys.c')
if 'buffer = thmTarIsMemberPath(path) ? thmTarRead(path, -1, bufferSize) : readFile(path, -1, bufferSize);' not in body(fnt, 'static void *fntReadData(char *path, int *bufferSize, int *owned)'):
    fail.append('fntReadData: a theme font is not read out of the tar')
if 'thmTar' in util:
    fail.append('util.c readFile reads tars: keep it plain (its own host tests compile it alone)')
if 'if (strncasecmp(t, ".tar/", 5) == 0)\n            return 1;' not in body(art, 'int artIndexMayExist(const char *fullPath)') or 'ripps2thmtar.h' in art:
    fail.append('artIndexMayExist: a tar member may be taken as absent (or artindex.c leans on the tar module)')
if '#include <tamtypes.h>' in rd('include/ripps2thmtar.h'):
    fail.append('ripps2thmtar.h needs a PS2 header: host tests that compile its includers break')
sr = body(snd, 'static int sfxRead(const char *full_path, struct sfxEffect *sfx)')
if sr.find('thmTarRead(full_path, 0, &size)') < 0 or sr.find('thmTarRead') > sr.find('adpcm = open(full_path, O_RDONLY);'):
    fail.append('sfxRead: a theme sound is not read out of the tar')
if 'themeSfx = thmTarHasDir(sound_path);' not in body(snd, 'int sfxInit(int bootSnd)'):
    fail.append('sfxInit: a tar theme\'s sound folder is not seen')
for sig, want in (('static int bgmSourceReopen(bgm_source_t *src)', 'fseek(f, src->base + src->pos, SEEK_SET)'),
                  ('static int bgmCacheFill(bgm_source_t *src, long at)', 'fseek(src->f, src->base + start, SEEK_SET)'),
                  ('static size_t bgmCacheRead(bgm_source_t *src, long off, unsigned char *buf, size_t n)', 'fseek(src->f, src->base + at, SEEK_SET)')):
    if want not in body(snd, sig):
        fail.append('%s: the music is not read at its place in the tar' % sig.split('(')[0])
if 'ask = (size_t)(src->size - at);' not in body(snd, 'static size_t bgmCacheRead(bgm_source_t *src, long off, unsigned char *buf, size_t n)'):
    fail.append('bgmCacheRead: a straight read may run past the music into the tar\'s next member')
bt = body(snd, 'static int bgmTryLoadPath(const char *bgmPath, const char *source)')
for want, why in (('thmTarRange(bgmPath, tarPath, sizeof(tarPath), &memberOff, &memberSize)', 'the music\'s range in the tar'),
                  ('src->base = inTar ? (long)memberOff : 0;', 'the stream starts at the member'),
                  ('src->size = (long)memberSize;', 'the stream ends with the member'),
                  ('snprintf(src->path, sizeof(src->path), "%s", inTar ? tarPath : bgmPath);', 'a reopen opens the tar')):
    if want not in bt:
        fail.append('bgmTryLoadPath: %s' % why)

# --- on the PC: the reader against real tars ---
HARNESS = r'''
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <tamtypes.h>
#include "include/ripps2thmtar.h"
static int bad = 0;
#define CHECK(c, m) do { if (!(c)) { printf("FAIL: %s\n", m); bad = 1; } } while (0)
static char *slurp(const char *p, long *n) { FILE *f = fopen(p, "rb"); char *b; fseek(f, 0, SEEK_END); *n = ftell(f);
    fseek(f, 0, SEEK_SET); b = malloc(*n + 1); if (fread(b, 1, *n, f) != (size_t)*n) *n = -1; fclose(f); return b; }
int main(int argc, char **argv) {
    const char *dir = argv[1]; char p[512], tar[300], name[64]; int size; void *buf; u32 off, len; long n; char *raw;
    if (argc < 4) return 2;
    CHECK(thmTarIsMemberPath("mass0:/THM/thm_A.tar/conf_theme.cfg"), "a member path");
    CHECK(thmTarIsMemberPath("smb:\\THM\\thm_A.TAR\\sound\\bgm.ogg"), "a member path, any case, backslashes");
    CHECK(!thmTarIsMemberPath("mass0:/THM/thm_A.tar/"), "the tar alone is no member");
    CHECK(!thmTarIsMemberPath("mass0:/THM/thm_A/conf_theme.cfg"), "a folder theme's file");
    CHECK(!thmTarIsMemberPath("mass0:/THM/thm_A.tarball/x"), "a name that only starts like .tar");
    snprintf(p, sizeof(p), "%s/thm_Test_Theme.tar", dir);
    CHECK(thmTarThemeName(p, name, sizeof(name)) && !strcmp(name, "Test Theme"), "the theme name is the top folder's");
    snprintf(p, sizeof(p), "%s/thm_Flat.tar", dir);
    CHECK(thmTarThemeName(p, name, sizeof(name)) && !strcmp(name, "Flat"), "no top folder: the file's name");
    snprintf(p, sizeof(p), "%s/thm_Junk.tar", dir);
    CHECK(!thmTarThemeName(p, name, sizeof(name)), "a file that is not a tar is no theme");
    snprintf(p, sizeof(p), "%s/thm_Test_Theme.tar/conf_theme.cfg", dir);
    size = 0; buf = thmTarRead(p, 0, &size);
    CHECK(buf && size == 22 && !memcmp(buf, "main_bg_color=#102030\n", 22), "conf_theme.cfg read back");
    free(buf);
    snprintf(p, sizeof(p), "%s/thm_Test_Theme.tar\\VMODE\\NTSC_vmode.PNG", dir);
    size = 0; buf = thmTarRead(p, 1, &size);
    CHECK(buf && size == 300 && ((unsigned char *)buf)[299] == 299 % 251, "a picture in a folder, any case, either separator");
    free(buf);
    snprintf(p, sizeof(p), "%s/thm_Test_Theme.tar/conf_theme.cfg", dir);
    size = 99; CHECK(thmTarRead(p, 0, &size) == NULL && size == 0, "a size expected and not met");
    snprintf(p, sizeof(p), "%s/thm_Test_Theme.tar/nothing.png", dir);
    size = 0; CHECK(thmTarRead(p, 0, &size) == NULL, "a member that is not there");
    snprintf(p, sizeof(p), "%s/thm_Test_Theme.tar/sound/bgm.ogg", dir);
    CHECK(thmTarRange(p, tar, sizeof(tar), &off, &len) && len == 5000 && off == (u32)atol(argv[2]), "the music's range");
    raw = slurp(tar, &n);
    CHECK(n > 0 && (long)(off + len) <= n && raw[off] == 'O' && raw[off + len - 1] == (char)(4999 % 200), "the range holds the music");
    free(raw);
    snprintf(p, sizeof(p), "%s/thm_Test_Theme.tar/sound", dir);
    CHECK(thmTarHasDir(p), "the sound folder");
    snprintf(p, sizeof(p), "%s/thm_Test_Theme.tar/soun", dir);
    CHECK(!thmTarHasDir(p), "a name that only starts like a folder");
    snprintf(p, sizeof(p), "%s/thm_Test_Theme.tar/sound/cursor.adp", dir);
    CHECK(thmTarStat(p, &len) && len == 64, "a sound's stat");
    snprintf(p, sizeof(p), "%s/thm_Flat.tar/conf_theme.cfg", dir);
    size = 0; buf = thmTarRead(p, 0, &size);
    CHECK(buf && size == 6 && !memcmp(buf, "flat=1", 6), "a tar without a top folder (and a switch of tar)");
    free(buf);
    snprintf(p, sizeof(p), "%s/thm_Long.tar/%s", dir, argv[3]);
    size = 0; buf = thmTarRead(p, 0, &size);
    CHECK(buf && size == 4 && !memcmp(buf, "long", 4), "a GNU long name");
    free(buf);
    thmTarForget();
    snprintf(p, sizeof(p), "%s/thm_Test_Theme.tar/conf_theme.cfg", dir);
    size = 0; buf = thmTarRead(p, 0, &size);
    CHECK(buf && size == 22, "read again after the index was let go");
    free(buf);
    return bad;
}
'''
STUB_KERNEL = '''#pragma once
typedef struct { int count, max_count, init_count, wait_threads; unsigned int attr, option; } ee_sema_t;
static inline int CreateSema(ee_sema_t *s) { (void)s; return 1; }
static inline int WaitSema(int id) { (void)id; return 0; }
static inline int SignalSema(int id) { (void)id; return 0; }
'''
STUB_TAMTYPES = '#pragma once\ntypedef unsigned char u8; typedef unsigned short u16; typedef unsigned int u32; typedef unsigned long long u64;\n'


def add(t, name, data):
    ti = tarfile.TarInfo(name)
    ti.size = len(data)
    import io
    t.addfile(ti, io.BytesIO(data))


cc = shutil.which('gcc') or shutil.which('cc')
if cc is None:
    print('build164: no host C compiler, the compiled checks are skipped')
else:
    with tempfile.TemporaryDirectory() as td:
        d = Path(td)
        (d / 'stub').mkdir()
        (d / 'stub' / 'kernel.h').write_text(STUB_KERNEL)
        (d / 'stub' / 'tamtypes.h').write_text(STUB_TAMTYPES)
        with tarfile.open(d / 'thm_Test_Theme.tar', 'w', format=tarfile.USTAR_FORMAT) as t:
            dti = tarfile.TarInfo('thm_Test Theme')
            dti.type = tarfile.DIRTYPE
            t.addfile(dti)
            add(t, 'thm_Test Theme/conf_theme.cfg', b'main_bg_color=#102030\n')
            add(t, 'thm_Test Theme/vmode/ntsc_Vmode.png', bytes(i % 251 for i in range(300)))
            add(t, 'thm_Test Theme/sound/cursor.adp', bytes(64))
            add(t, 'thm_Test Theme/sound/bgm.ogg', b'O' + bytes(i % 200 for i in range(1, 5000)))
        with tarfile.open(d / 'thm_Test_Theme.tar') as t:
            bgm_off = t.getmember('thm_Test Theme/sound/bgm.ogg').offset_data
        with tarfile.open(d / 'thm_Flat.tar', 'w', format=tarfile.USTAR_FORMAT) as t:
            add(t, 'conf_theme.cfg', b'flat=1')
        long_name = 'deep/' + 'x' * 120 + '.png'
        with tarfile.open(d / 'thm_Long.tar', 'w', format=tarfile.GNU_FORMAT) as t:
            add(t, 'thm_Long/' + long_name, b'long')
        (d / 'thm_Junk.tar').write_bytes(b'not a tar at all' * 64)
        (d / 'main.c').write_text(HARNESS)
        exe = d / 'thmtar'
        r = subprocess.run([cc, '-std=gnu99', '-Wall', '-Wextra', '-Werror', '-I', str(d / 'stub'), '-I', str(root),
                            str(root / 'src/ripps2thmtar.c'), str(d / 'main.c'), '-o', str(exe)], capture_output=True, text=True)
        if r.returncode != 0:
            fail.append('ripps2thmtar.c does not build on the PC:\n' + r.stderr[-2000:])
        else:
            r = subprocess.run([str(exe), str(d), str(bgm_off), long_name], capture_output=True, text=True)
            if r.returncode != 0:
                fail.append('the reader against real tars:\n' + r.stdout[-2000:])

if fail:
    print('\n'.join('FAIL: ' + f for f in fail))
    sys.exit(1)
print('build164: themes read straight from thm_<Name>.tar: listing, folder first, config, pictures, fonts, sounds, music OK')
