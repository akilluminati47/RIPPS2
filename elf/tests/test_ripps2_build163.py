"""Build 163: the game's 3D save icon on its settings page (the user, 11/08 and 11/09).

- The PS2 game page and the PS1 page draw the selected game's save icon beside the centred list, no panel, on every theme
  (theme key game_menu_save_icon, 1 unless a theme says 0; Memory Files > ORBIT SETTINGS > Save Icon in Game Options wins once the
  user picks, kept in ripps2_userset). The rows are fitted short of the icon's area.
- The right stick turns and tilts it (the sphere fit keeps it in its box at any turn), R3 puts it back, the slow turn comes back
  3 s after the stick is let go.
- Right chooses the area: the list's bar behind it, "mc0 · 412 KB" ("VMC 0 · 412 KB" in a game's own card) and the date; after
  1 s "Open in Memory Files" breathes in and out, the icon swelling about 8% on the same phase. Confirm opens Memory Files on that
  save; back from that folder, the drive list or EXIT BROWSER lands on the game page with the area still chosen.

Static checks, then on the PC: the layout over 4:3 and 16:9, theme heights and 1 to 15 rows; the breath; the caption; Memory
Files' target; the card image reader's new answers (the save folder, its time, its files added up) on a card built here; and the
turned fit on the icons the repository ships."""
import math
import os
import shutil
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

root = Path(os.environ.get('RIPTOPL_DIR', '.'))
rd = lambda p: (root / p).read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n')
fail = []


def body(src, signature):
    start = src.index(signature)
    return src[start:src.index('\n}\n', start) + 3]


si, sih, thm, menu, files = rd('src/saveicon.c'), rd('include/saveicon.h'), rd('src/themes.c'), rd('src/menusys.c'), rd('src/ripps2files.c')
ui, opl, gi, gui = rd('src/ripps2ui.c'), rd('src/opl.c'), rd('src/ripps2gameicon.c'), rd('src/gui.c')

# the loader: turned by hand, where the save is, read again after Memory Files
for want, why in (('void saveIconDrawTurned(int cx, int cy, int w, int h, float xScale, float yaw, float pitch)', 'the hand-turned draw'),
                  ('scale = ((w < h ? w : h) * 0.5f) / siSphere;', 'a turn by hand is fitted by the sphere'),
                  ('siDraw(cx, cy, w, h, xScale, 0, 0.0f, 0.0f);', 'the theme element still turns by the clock'),
                  ('int saveIconInfo(saveicon_info_t *info)', "the save's place for the caption"),
                  ('void saveIconRefresh(void)', 'read again after Memory Files'),
                  ('info->where = SAVEICON_ON_CARD;', "a card save's folder"), ('info->bytes = siFolderBytes(info->path);', "a card save's size"),
                  ('info.where = SAVEICON_IN_PS1_CARD;', "a PS1 game's card"), ('siPendingInfo = info;', 'the place travels with the model')):
    if want not in si:
        fail.append('saveicon.c: ' + why)
if 'gEnableMX4SIO' not in body(si, 'static int siLoadFromCards('):
    fail.append('saveicon.c: slot 2 is still skipped while MX4SIO serves games')

# the shared target and the theme key
target = body(thm, 'int thmSaveIconTarget(')
for want in ('configGetVMCDisable', 'favGetItemPrefix', 'itemGetPs1SaveDir', 'APP_MODE', 'LIB_VIEW_ISO'):
    if want not in target:
        fail.append('themes.c thmSaveIconTarget: ' + want)
if 'thmSaveIconTarget(support' not in body(thm, 'static void drawSaveIcon('):
    fail.append('themes.c: the SaveIcon element reads its target from the shared helper')
if 'newT->gameSaveIconDef = 1;' not in thm or '"game_menu_save_icon"' not in thm:
    fail.append('themes.c: game_menu_save_icon, on for every theme that does not say')
if 'themeDefault(gRipps2GameSaveIcon, 1, gTheme != NULL ? gTheme->gameSaveIconDef : -1, RIPPS2_SET_SAVEICON)' not in ui:
    fail.append("ripps2ui.c: the user's pick wins over the theme's key")
if '"ripps2_game_save_icon", &value' not in opl or 'configSetInt(configOPL, "ripps2_game_save_icon", gRipps2GameSaveIcon)' not in opl:
    fail.append('opl.c: Save Icon in Game Options loaded and saved')

# Memory Files: the setting beside its others, and the way back to the game page
orbits = body(files, 'static void fbOrbitsPage(void)')
if 'N_("SAVE ICON IN GAME OPTIONS")' not in orbits or 'gRipps2UserSet |= RIPPS2_SET_SAVEICON;' not in orbits:
    fail.append('ripps2files.c: the Save Icon in Game Options row, the user\'s once picked')
if '(len == 0 || !strcmp(fbPath, fbReturnPath)) && fbReturnToGame()' not in body(files, 'static void fbUp(void)'):
    fail.append('ripps2files.c: back from the opened folder (or the drive list) returns to the game page')
if 'if (fbReturnToGame())' not in body(files, 'static void fbTile(int t)'):
    fail.append('ripps2files.c: EXIT BROWSER returns to the game page too')
for entry in ('void ripps2FilesEnter(void)', 'void ripps2FilesOpenAt(const char *dir)', 'void ripps2FilesRipped('):
    if 'fbReturnScreen = -1;' not in body(files, entry):
        fail.append('ripps2files.c: %s is not a visit from a game page' % entry)
if 'ripps2GameIconReturned();' not in body(files, 'static int fbReturnToGame(void)\n{'):
    fail.append('ripps2files.c: the game page gets its area back chosen')

# the two pages
for page, screen in (('void menuRenderGameMenu()', None), ('void menuRenderAppMenu()', None),
                     ('void menuHandleInputGameMenu()', 'GUI_SCREEN_GAME_MENU'), ('void menuHandleInputAppMenu()', 'GUI_SCREEN_APP_MENU')):
    b = body(menu, page)
    if screen is None:
        for want in ('ripps2GameIconRender(&target', 'fntRenderStringFit(RIPPS2_MENU_FONT, 320, y, ALIGN_CENTER, rowRoom,',
                     'guiDrawSubMenuHintsWith(R3_ICON', 'ripps2GameSaveIconOn()'):
            if want not in b:
                fail.append('menusys.c %s: %s' % (page, want))
    elif 'ripps2GameSaveIconOn() && ripps2GameIconInput(%s)' % screen not in b:
        fail.append('menusys.c %s: the icon takes its keys first' % page)
for init in ('void menuInitGameMenu(', 'void menuInitAppMenu(void)', 'void menuInitVcdMenu(int isEmber)'):
    if 'ripps2GameIconReset();' not in body(menu, init):
        fail.append('menusys.c: %s starts with the list chosen' % init)
for words in ('_t("Open in Memory Files")', '_t("Turn Icon")', '_t("%u KB")'):
    if words not in gi:
        fail.append('ripps2gameicon.c: %s' % words)
if 'ripps2gameicon.o' not in rd('Makefile'):
    fail.append('Makefile: ripps2gameicon.o')
if 'void guiDrawSubMenuHintsWith(int iconId, const char *text)' not in gui:
    fail.append('gui.c: the hints with the stick in front')

# carried with it: BIBLE 7671a5d (the AUTO list waits for a drive not up yet); a060790 is an older build now, told by size and CRC
boot = rd('src/ripps2boot.c')
older = boot[boot.index('} blBibleOlder[] = {'):boot.index('};', boot.index('} blBibleOlder[] = {'))]
for want in ('{169720, 0x8324DDC2u, "MMCE"}', '{166952, 0xE489CD5Fu, "MX4SIO"}', '{116744, 0x44CFA933u, "memory card"}'):
    if want not in older:
        fail.append('blBibleOlder has %s (a060790)' % want)
plain = boot[boot.index('} blBiblePlain[] = {'):boot.index('};', boot.index('} blBiblePlain[] = {'))]
for want in ('{169492, 0xFB1265BFu, "MMCE"}', '{166836, 0x55F32EE7u, "MX4SIO"}', '{116660, 0x0A4016A1u, "memory card"}', '{160180, 0x18F59971u, "HDD"}'):
    if want not in plain:
        fail.append('blBiblePlain has %s (7671a5d)' % want)
bible = Path(__file__).resolve().parent.parent / 'bible'
if '7671a5d' not in (bible / 'README.md').read_text(encoding='utf-8'):
    fail.append('elf/bible/README.md names BIBLE 7671a5d')
for f, t in (('src/ripps2gameicon.c', gi), ('include/saveicon.h', sih)):
    if '\u2014' in t or '\u2013' in t:
        fail.append(f + ': a dash')

# ---- on the PC ----

HARNESS = r'''
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include "include/ripps2gameicon.h"

static unsigned char *image;
static int imageSize;
static int rd(void *ctx, unsigned int off, void *buf, int size)
{
    (void)ctx;
    if (off > (unsigned)imageSize || (unsigned)size > (unsigned)imageSize - off) return -1;
    memcpy(buf, image + off, size);
    return size;
}
static unsigned char *load(const char *p, int *n)
{
    FILE *f = fopen(p, "rb");
    unsigned char *b;
    if (f == NULL) return NULL;
    fseek(f, 0, SEEK_END); *n = (int)ftell(f); fseek(f, 0, SEEK_SET);
    b = malloc(*n > 0 ? *n : 1);
    if (fread(b, 1, *n, f) != (size_t)*n) { fclose(f); free(b); return NULL; }
    fclose(f);
    return b;
}
static void info(int where, int slot, int ember, int partition, unsigned int bytes, const char *path, const char *save, const unsigned char *stamp,
                 saveicon_info_t *i)
{
    memset(i, 0, sizeof(*i));
    i->where = where; i->slot = slot; i->ember = ember; i->partition = partition; i->bytes = bytes;
    snprintf(i->path, sizeof(i->path), "%s", path);
    snprintf(i->save, sizeof(i->save), "%s", save);
    if (stamp) memcpy(i->stamp, stamp, 8);
}
int main(int argc, char **argv)
{
    int k;
    if (argc > 1 && !strcmp(argv[1], "layout")) {
        static const float xs[2] = {1.0f, 0.75f};
        for (k = 0; k < 2; k++) {
            int h;
            for (h = 448; h <= 576; h += 16) {
                ripps2_gi_layout_t l;
                ripps2GameIconLayout(xs[k], h, &l);
                printf("%.2f %d %d %d %d %d %d %d %d %d %d %d %d %d %d\n", xs[k], h, l.areaL, l.areaR, l.areaT, l.areaB, l.iconCx, l.iconCy,
                       l.iconBox, l.textCx, l.textRoom, l.line1Y, l.line2Y, l.hintY, l.rowRoom);
            }
        }
        return 0;
    }
    if (argc > 1 && !strcmp(argv[1], "breath")) {
        for (k = 0; k <= 600; k++)
            printf("%.4f\n", ripps2GameIconBreath(k / 60.0f));
        return 0;
    }
    if (argc > 1 && !strcmp(argv[1], "caption")) {
        static const unsigned char stamp[8] = {0, 5, 14, 21, 9, 11, 0xEA, 0x07}, bad[8] = {0, 5, 14, 21, 0, 13, 0xEA, 0x07};
        saveicon_info_t i;
        char a[64], b[40];
        info(SAVEICON_ON_CARD, 0, 0, 0, 412 * 1024, "mc0:/BISCPS-15013", "", stamp, &i);
        ripps2GameIconCaption(&i, "%u KB", a, sizeof(a), b, sizeof(b)); printf("%s|%s\n", a, b);
        info(SAVEICON_ON_CARD, 1, 0, 0, 412 * 1024 + 1, "mc1:/BISCPS-15013", "", bad, &i);
        ripps2GameIconCaption(&i, "%u KB", a, sizeof(a), b, sizeof(b)); printf("%s|%s\n", a, b);
        info(SAVEICON_IN_VMC, 0, 0, 0, 412 * 1024, "mass0:/VMC/x.bin", "BISCPS-15013", stamp, &i);
        ripps2GameIconCaption(&i, "%u KB", a, sizeof(a), b, sizeof(b)); printf("%s|%s\n", a, b);
        info(SAVEICON_IN_PS1_CARD, 1, 0, 0, 8192, "mass0:/POPS/G/SLOT1.VMC", "", NULL, &i);
        ripps2GameIconCaption(&i, "%u KB", a, sizeof(a), b, sizeof(b)); printf("%s|%s\n", a, b);
        info(SAVEICON_IN_PS1_CARD, 0, 1, 0, 16384, "mass0:/EMBER/games/G/MC1.vmc", "", NULL, &i);
        ripps2GameIconCaption(&i, "%u Ko", a, sizeof(a), b, sizeof(b)); printf("%s|%s\n", a, b);
        info(SAVEICON_ON_CARD, 1, 0, 0, 0, "mc1:/BISCPS-15013", "", NULL, &i);
        ripps2GameIconCaption(&i, "%u KB", a, sizeof(a), b, sizeof(b)); printf("%s|%s\n", a, b);
        return 0;
    }
    if (argc > 1 && !strcmp(argv[1], "target")) {
        static const struct { int where, slot, ember, partition; const char *path, *save; } c[] = {
            {SAVEICON_ON_CARD, 0, 0, 0, "mc0:/BISCPS-15013", ""},
            {SAVEICON_IN_VMC, 0, 0, 0, "mass0:/VMC/Aqua Teen.bin", "BISCPS-15013"},
            {SAVEICON_IN_VMC, 1, 0, 0, "pfs0:VMC/x.bin", "BASLUS-20062"},
            {SAVEICON_IN_VMC, 0, 0, 0, "smb0:\\share\\VMC\\x.bin", "BASLUS-20062"},
            {SAVEICON_IN_VMC, 0, 0, 0, "udpfs:/VMC/x.bin", "BASLUS-20062"},
            {SAVEICON_IN_VMC, 0, 0, 0, "mass0:/VMC/x.bin", ".."},
            {SAVEICON_IN_PS1_CARD, 0, 0, 0, "mass0:/POPS/Game/SLOT0.VMC", ""},
            {SAVEICON_IN_PS1_CARD, 0, 1, 0, "mmce1:/EMBER/games/Game/MC1.vmc", ""},
            {SAVEICON_IN_PS1_CARD, 0, 1, 1, "pfs1:/EMBER/games/Game/MC1.vmc", ""},
            {SAVEICON_IN_PS1_CARD, 0, 0, 0, "pfs0:/POPS/Game/SLOT0.VMC", ""},
            {0, 0, 0, 0, "mc0:/X", ""},
        };
        for (k = 0; k < (int)(sizeof(c) / sizeof(c[0])); k++) {
            saveicon_info_t i;
            char dir[420], keep[64], vmc[400];
            int ok;
            info(c[k].where, c[k].slot, c[k].ember, c[k].partition, 1, c[k].path, c[k].save, NULL, &i);
            ok = ripps2GameIconFilesTarget(&i, dir, sizeof(dir), keep, sizeof(keep), vmc, sizeof(vmc));
            printf("%d|%s|%s|%s\n", ok, dir, keep, vmc);
        }
        {
            saveicon_info_t i;
            char dir[8], keep[64], vmc[400];
            info(SAVEICON_ON_CARD, 0, 0, 0, 1, "mc0:/BISCPS-15013", "", NULL, &i);
            printf("%d|%s\n", ripps2GameIconFilesTarget(&i, dir, sizeof(dir), keep, sizeof(keep), vmc, sizeof(vmc)), dir);
        }
        return 0;
    }
    if (argc > 2 && !strcmp(argv[1], "vmc")) {
        saveicon_model_t m;
        saveicon_light_t l;
        saveicon_info_t i;
        memset(&i, 0, sizeof(i));
        image = load(argv[2], &imageSize);
        if (image == NULL || !saveIconFromCardImageEx(rd, NULL, imageSize, argv[3], &m, &l, &i)) { puts("NONE"); return 0; }
        printf("%d|%s|%u|%d %d %d %d %d %d\n", m.verts, i.save, i.bytes, i.stamp[1], i.stamp[2], i.stamp[3], i.stamp[4], i.stamp[5],
               i.stamp[6] | (i.stamp[7] << 8));
        saveIconFreeModel(&m);
        if (!saveIconFromCardImage(rd, NULL, imageSize, argv[3], &m, &l)) { puts("OLD API LOST IT"); return 1; }
        saveIconFreeModel(&m);
        return 0;
    }
    if (argc > 2 && !strcmp(argv[1], "ps1")) {
        saveicon_model_t m;
        unsigned int bytes = 0;
        image = load(argv[2], &imageSize);
        if (image == NULL || !saveIconFromPs1CardImageEx(rd, NULL, imageSize, NULL, &m, &bytes)) { puts("NONE"); return 0; }
        printf("%d|%u\n", m.ps1Frames, bytes);
        saveIconFreeModel(&m);
        return 0;
    }
    if (argc > 2 && !strcmp(argv[1], "fit")) {
        // Every turn (yaw) and tilt (pitch) the page allows, every shape and blend of the animation: inside the box
        int n, a, p, f, v, s, c;
        unsigned char *buf = load(argv[2], &n);
        saveicon_model_t m;
        float pivot[3], r2, hh, s2, scale, side = 160.0f / RIPPS2_GI_SWELL, worst = -1e9f, reach = 0.0f;
        if (buf == NULL || saveIconParseModel(buf, n, &m) != 0) { puts("UNREADABLE"); return 1; }
        saveIconMeasure(&m, pivot, &r2, &hh, &s2);
        scale = side * 0.5f / sqrtf(s2);
        for (f = 0; f < 3; f++) {
            float weights[SAVEICON_MAX_SHAPES], t = m.frameLength > 1 ? f * m.frameLength / 3.0f : 0.0f;
            float sum = saveIconShapeWeights(&m, t, weights);
            for (a = 0; a < 48; a++) {
                float yaw = a * 6.2831853f / 48.0f;
                for (p = -14; p <= 14; p++) {
                    float pitch = p / 10.0f, cy = cosf(yaw), sy = sinf(yaw), cp = cosf(pitch), sp = sinf(pitch);
                    for (v = 0; v < m.verts; v++) {
                        float q[3] = {0, 0, 0}, out[3];
                        for (s = 0; s < m.shapes; s++)
                            for (c = 0; c < 3; c++)
                                q[c] += weights[s] * m.pos[(s * m.verts + v) * 3 + c];
                        for (c = 0; c < 3; c++)
                            q[c] = q[c] / sum - pivot[c];
                        saveIconTurn(q, cy, sy, cp, sp, out);
                        for (c = 0; c < 2; c++) {
                            float e = fabsf(out[c] * scale);
                            if (e - side * 0.5f > worst) worst = e - side * 0.5f;
                            if (e > reach) reach = e;
                        }
                    }
                }
            }
        }
        printf("%d %.4f %.2f\n", m.verts, worst, reach / (side * 0.5f));
        saveIconFreeModel(&m);
        free(buf);
        return 0;
    }
    return 2;
}
'''

# A card image, bare pages of 512 bytes, two to a cluster: the root, one save folder of the lab's game and its files
PAGE, PPC = 512, 2
CS = PAGE * PPC
ALLOC, CLUSTERS, IFC, FAT = 8, 48, 2, 3
DIR_MODE, FILE_MODE = 0x8000 | 0x20 | 0x7, 0x8000 | 0x10 | 0x7
STAMP = bytes([0, 5, 14, 21, 9, 11]) + struct.pack('<H', 2026)


def card_image(save_name, files):
    img = bytearray(CLUSTERS * CS)
    fat = [0] * (CS // 4)
    used = [0]

    def alloc(n):
        start = used[0]
        used[0] += n
        for i in range(n):
            fat[start + i] = (0x80000000 | (start + i + 1)) if i < n - 1 else 0xFFFFFFFF
        return start

    def put(rel, data):
        off = (ALLOC + rel) * CS
        img[off:off + len(data)] = data

    def entry(mode, length, cluster, name, stamp=STAMP):
        e = bytearray(512)
        struct.pack_into('<HxxI', e, 0, mode, length)
        struct.pack_into('<I', e, 0x10, cluster)
        e[0x18:0x20] = stamp
        e[0x40:0x40 + len(name)] = name
        return bytes(e)

    root = alloc(2)  # three entries, two to a cluster
    count = 2 + len(files)
    save = alloc((count + 1) // 2)
    file_entries = []
    for name, data in files:
        c = alloc((len(data) + CS - 1) // CS)
        put(c, data)
        file_entries.append(entry(FILE_MODE, len(data), c, name))
    put(root, entry(DIR_MODE, 3, root, b'.') + entry(DIR_MODE, 0, 0, b'..') + entry(DIR_MODE, count, save, save_name))
    put(save, entry(DIR_MODE, count, save, b'.') + entry(DIR_MODE, 0, root, b'..') + b''.join(file_entries))
    sb = bytearray(0x150)
    sb[0:28] = b'Sony PS2 Memory Card Format '
    sb[28:35] = b'1.2.0.0'
    struct.pack_into('<HHH', sb, 0x28, PAGE, PPC, 16)
    struct.pack_into('<IIII', sb, 0x30, CLUSTERS, ALLOC, CLUSTERS, root)
    struct.pack_into('<I', sb, 0x50, IFC)
    img[0:len(sb)] = sb
    struct.pack_into('<I', img, IFC * CS, FAT)
    struct.pack_into('<%dI' % len(fat), img, FAT * CS, *fat)
    return bytes(img)


def tiny_icon():
    out = bytearray(struct.pack('<IIIfI', 0x00010000, 1, 0x03, 1.0, 3))
    for v in range(3):
        out += struct.pack('<hhhh', v * 100, -v * 50, v * 10, 0) + struct.pack('<hhhh', 0, 0, -4096, 0)
        out += struct.pack('<hh', 0, 0) + bytes([0x80, 0x80, 0x80, 0x80])
    out += struct.pack('<IIfII', 1, 60, 1.0, 0, 0)
    return bytes(out)


def ps1_card():
    card = bytearray(131072)

    def checksum(frame):
        v = 0
        for b in card[frame * 128:frame * 128 + 127]:
            v ^= b
        card[frame * 128 + 127] = v
    card[:2] = b'MC'
    checksum(0)
    struct.pack_into('<IIH', card, 128, 0x51, 8192, 0xffff)
    card[138:151] = b'BISCPS-15013A'
    checksum(1)
    card[8192:8196] = bytes([ord('S'), ord('C'), 0x11, 1])
    return bytes(card)


cc = shutil.which('gcc') or shutil.which('cc')
if cc and not fail:
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        (td / 'h.c').write_text(HARNESS, encoding='utf-8')
        exe = td / 'h.exe'
        r = subprocess.run([cc, '-std=gnu99', '-Wall', '-Wextra', '-Werror', '-DRIPPS2_GAMEICON_HOST_TEST', '-DSAVEICON_HOST_TEST', '-I', str(root),
                            str(td / 'h.c'), str(root / 'src/ripps2gameicon.c'), str(root / 'src/saveicon.c'), '-o', str(exe), '-lm'],
                           capture_output=True, text=True)
        if r.returncode:
            fail.append('the game page code must build on the PC: ' + r.stderr[-1500:])
        else:
            run = lambda *a: subprocess.run([str(exe)] + [str(x) for x in a], capture_output=True, encoding='utf-8')

            # 1. the layout: the area inside the page's glass, under the title, above the hints; its box, caption and the rows apart
            out = run('layout')
            for line in out.stdout.split('\n'):
                if not line.strip():
                    continue
                v = line.split()
                xs, h = float(v[0]), int(v[1])
                L, R, T, B, icx, icy, box, tcx, troom, l1, l2, hint, room = map(int, v[2:])
                where = '%s %d' % ('4:3' if xs == 1.0 else '16:9', h)
                if not (L > 320 + 100 and R <= 626 and T >= 96 and B <= h - 48):
                    fail.append('%s: the area %d..%d x %d..%d leaves the page' % (where, L, R, T, B))
                half = box * xs / 2
                if icx - half < L + 3 or icx + half > R or icy - box // 2 < T or icy + box // 2 > l1 - 9:
                    fail.append('%s: the icon box leaves its area or meets its caption' % where)
                if hint + 9 > B or tcx - troom / 2 < L + 3 or tcx + troom / 2 > R:
                    fail.append('%s: the caption leaves its area' % where)
                # "Open in Memory Files" is 141 units in the 16 px Roboto at 700 (narrower at Text Weight's 400): it fits in English
                if troom < math.ceil(142 * xs):
                    fail.append('%s: the caption has %d units, "Open in Memory Files" needs %d' % (where, troom, math.ceil(142 * xs)))
                # the longest English row (Global PS Emulation Settings, 214 units in the 18 px Roboto at 700) fits untrimmed
                if room < math.ceil(216 * xs):
                    fail.append('%s: the rows have %d units, the longest English one needs %d' % (where, room, math.ceil(216 * xs)))
                for count in range(1, 16):
                    spacing, top, bottom = 25, 100, h - 60
                    if count * spacing > bottom - top:
                        spacing = (bottom - top) // count
                    y = max(top, h // 2 - spacing * count // 2)
                    for cp in range(count):
                        left, right = 320 - room // 2, 320 + room // 2
                        if right > L - 10 or (right > L and y + 11 > T and y - 11 < B):
                            fail.append('%s, %d rows: row %d (%d..%d at y %d) meets the icon area' % (where, count, cp, left, right, y))
                            break
                        y += spacing

            # 2. the breath: nothing for a second, then in and out, never past full; the swell on the same phase, at most 8%
            k = [float(x) for x in run('breath').stdout.split()]
            if len(k) != 601 or max(k[:61]) != 0.0 or not (0.99 < max(k) <= 1.0) or min(k) < 0.0:
                fail.append('the breath: %s' % k[:5])
            elif max(abs(a - b) for a, b in zip(k, k[1:])) > 0.06:
                fail.append('the breath jumps between frames')
            elif not any(x < 0.01 for x in k[200:]):
                fail.append('the hint never fades back out')

            # 3. the caption
            want = ['mc0 · 412 KB|2026-11-09  21:14', 'mc1 · 413 KB|', 'VMC 0 · 412 KB|2026-11-09  21:14',
                    'VMC 1 · 8 KB|', 'VMC 1 · 16 Ko|', 'mc1|']
            got = run('caption').stdout.split('\n')[:len(want)]
            if got != want:
                fail.append('the caption: %r, expected %r' % (got, want))

            # 4. where Memory Files opens
            want = ['1|mc0:/BISCPS-15013/||', '1|mass0:/VMC/Aqua Teen.bin/BISCPS-15013/||mass0:/VMC/Aqua Teen.bin',
                    '1|pfs0:/VMC/x.bin/BASLUS-20062/||pfs0:/VMC/x.bin', '0|||', '0|||', '0|||', '1|mass0:/POPS/Game/|SLOT0.VMC|',
                    '1|mmce1:/EMBER/games/Game/|MC1.vmc|', '0|||', '1|pfs0:/POPS/Game/|SLOT0.VMC|', '0|||', '0|']
            got = run('target').stdout.split('\n')[:len(want)]
            if got != want:
                fail.append("Memory Files' target: %r, expected %r" % (got, want))

            # 5. the card image reader's new answers, and the old call unchanged
            sysb = bytearray(964)
            sysb[0:4] = b'PS2D'
            sysb[0x104:0x104 + 8] = b'list.icn'
            icn = tiny_icon()
            data = bytes(range(256)) * 19 + b'x' * 136  # 5000 bytes, five clusters
            (td / 'card.bin').write_bytes(card_image(b'BISCPS-15013GAME', [(b'icon.sys', bytes(sysb)), (b'list.icn', icn), (b'DATA', data)]))
            got = run('vmc', td / 'card.bin', 'SCPS-15013').stdout.strip()
            want = '3|BISCPS-15013GAME|%d|5 14 21 9 11 2026' % (964 + len(icn) + len(data))
            if got != want:
                fail.append('the card image: %r, expected %r' % (got, want))
            if run('vmc', td / 'card.bin', 'SLUS-20062').stdout.strip() != 'NONE':
                fail.append("the card image: another game's save found")
            (td / 'ps1.vmc').write_bytes(ps1_card())
            got = run('ps1', td / 'ps1.vmc').stdout.strip()
            if got != '1|8192':
                fail.append('the PS1 card: %r, expected one frame and 8192 bytes' % got)

            # 6. the turned fit on the icons the repository ships: inside the box at every turn and tilt, and not lost in it
            for icon in ('misc/ripps2.icn', 'misc/list.icn', 'POPS/list.icn'):
                if not (root / icon).exists():
                    continue
                got = run('fit', root / icon).stdout.split()
                if len(got) != 3 or float(got[1]) > 0.01 or float(got[2]) < 0.6:
                    fail.append('%s turned by hand: %r (overshoot, reach)' % (icon, got))
elif not cc:
    print('build163: no host C compiler, the compiled checks are skipped')

# 7. CHECK FOR UPDATES leaves an idle network stack: with the Protocol OFF, saving settings asks for no restart, and the
#    prompt names RIPPS2 (the lab, 11/09)
needs = body(gui, 'int guiNetProtocolNeedsRestart(void)')
if 'if (gNetworkProtocol == NET_PROTO_OFF)\n        return 0;' not in needs:
    fail.append('guiNetProtocolNeedsRestart: an idle stack with the Protocol OFF still asks for a restart')
if needs.index('gNetworkProtocol == NET_PROTO_OFF') > needs.index('return gNetworkProtocol != resident;'):
    fail.append('guiNetProtocolNeedsRestart: the OFF check comes after the comparison')
base = rd('lng_tmpl/_base.yml')
for label in ('NETBOOT_RESTART', 'NETBOOT_RESTART_NOW'):
    line = base[base.index('- label: %s\n' % label):].split('\n')[1]
    if 'RIPPS2' not in line or 'OPL' in line.replace('RIPPS2', ''):
        fail.append('%s still names OPL: %s' % (label, line.strip()))

# 8. A theme's apps picture is apps.png, tried before app.png: on a PS2 drive app.png and the APP badge's APP.png are
#    one file (the RiptOPL themes in RIPPS2-themes, 11/10)
disc = body(rd('src/textures.c'), 'int texDiscoverLoad(GSTEXTURE *texture, const char *path, int texId)')
if 'if (texId == APP_ICON)' not in disc or '"%sapps.png"' not in disc:
    fail.append('texDiscoverLoad: a theme\'s apps picture is not looked for as apps.png')
elif disc.index('"%sapps.png"') > disc.index('result = texLoad(texture, filePath);'):
    fail.append('texDiscoverLoad: apps.png is tried after app.png')

# 9. Coverflow's vignette on a side cover sits on the cover's window in its case (Korium's cases fill 181 of 256 across:
#    the whole picture took it, a dark box round each side cover; the lab, 11/10)
flow = body(thm, 'static void drawCoverFlow(')
if 'drawCoverVignette(vx, vy, rmWideScale(vw), vh, 1.0f);' not in flow or 'vw = (r - l) * drawW / csw;' not in flow:
    fail.append("Coverflow's vignette still covers the whole case picture")

# 10. A saved theme on a drive that comes up after the boot brings its sounds and music, as a card's does (ripto,
#     RIPPS2-themes PR 1)
add = body(thm, 'int thmAddElements(char *path, const char *separator, int forceRefresh)')
late = add[add.index('if (savedMissing && thmFindGuiID(temp) != 0)'):]
if 'thmLateApplied = 1;' not in late or late.index('thmLateApplied = 1;') < late.index('thmSetGuiValue(thmFindGuiID(temp), 0)'):
    fail.append('thmAddElements: a late saved theme does not ask for its sounds and music')
snd = rd('src/sound.c')
tick = body(snd, 'static void audioThemeLateTick(void)')
if 'thmTakeLateApplied()' not in tick or 'sfxReload(-1);' not in tick or 'sound/bgm.ogg' not in tick:
    fail.append('audioThemeLateTick: does not reload the late theme\'s sounds and its own music')
if 'audioThemeLateTick();' not in body(snd, 'void bgmBootTick(void)'):
    fail.append('bgmBootTick: the late theme\'s sounds are never looked at')

# 11. Issue 7 (exFAT cards that lost clusters holding DIAG.TXT, then black screens): a launch never takes or frees a cluster.
#     DIAG.TXT is written over in place at its fixed size (made in the menu); RIPSHOT uses rolls already whole; an MMCE card gets
#     nothing after it was asked to switch for Game ID; a launch waits out (or stops) the menu's roll and DIAG jobs.
st = rd('src/ripps2status.c')
shot = rd('src/ripps2shot.c')
mmce = rd('src/mmcesupport.c')
inplace = body(st, 'static void diagWriteInPlace(const char *base)')
if 'O_TRUNC' in inplace or 'O_CREAT' in inplace or 'open(path, O_WRONLY)' not in inplace or 'size != DIAG_FILE_BYTES' not in inplace:
    fail.append('diagWriteInPlace: a launch can still make, cut or grow DIAG.TXT')
if 'mmceSwitchAskedRecently()' not in inplace:
    fail.append('diagWriteInPlace: DIAG.TXT can still go to an MMCE card that was asked to switch')
if 'diagWriteInPlace(base)' not in body(st, 'void ripps2DiagBeforeLaunch(void)'):
    fail.append('ripps2DiagBeforeLaunch: not the in-place write')
if 'ripps2DiagSave(' in body(st, 'void ripps2DiagBeforeLaunch(void)'):
    fail.append('ripps2DiagBeforeLaunch: still makes DIAG.TXT at a launch')
if 'ripps2DiagTick();' not in gui:
    fail.append('gui.c: DIAG.TXT is never made in the menu')
for sig in ('void ripps2ShotPrepareBdm(', 'void ripps2ShotPrepareMmce('):
    b = body(shot, sig)
    if 'rsMake(' in b or 'remove(' in b:
        fail.append('%s: a launch can still make or delete a roll' % sig)
    if 'rsQuiesce();' not in b:
        fail.append('%s: the menu\'s roll job is not waited out' % sig)
pm = body(shot, 'void ripps2ShotPrepareMmce(')
if 'rename(' in pm or 'rsStamp(' in pm:
    fail.append('ripps2ShotPrepareMmce: still writes to the card after the Game ID switch')
job = body(shot, 'static void rsJob(void)')
if 'rsLaunching()' not in job:
    fail.append('rsJob: the menu\'s roll job does not stand aside for a launch')
if '!ioWriteBegin()' not in job or job.count('ioWriteEnd();') != 1:
    fail.append('rsJob: not a guarded background write (a teardown would not wait for it)')
if 'ioWriteBegin()' not in body(st, 'static void diagPrepareJob(void)'):
    fail.append('diagPrepareJob: not a guarded background write')
mk = body(shot, 'static int rsMake(const char *root, const char *path)')
if 'closed = close(fd);' not in mk or 'close %d' not in mk:
    fail.append('rsMake: the close is not checked and logged')
ready, send = mmce.find('ripps2ShotReadyMmce(mmcePrefix, game->startup, game->name);'), mmce.find('int sent = mmceSendGameID(game->startup, NULL, vmcMask);')
if ready < 0 or send < 0 or ready > send:
    fail.append('mmceLaunchGame: the roll is not named before the native Game ID send')
if 'ripps2DiagBeforeLaunchAfterSwitch();' not in mmce:
    fail.append('mmceLaunchGame: DIAG.TXT can still go to the card after its switch')
if 'mmceSwitchAskedAt = clock()' not in body(mmce, 'int mmceSendGameID(const char *startup, const char *protectMcPath, int vmcSlotMask)'):
    fail.append('mmceSendGameID: the switch is not remembered')

# 12. The boot flash (the user, 11/10, on the reel): All Games never stands empty between its cached list and the drives'.
#     The new rows are built before anything is freed and swapped in whole; the old ones live until the next swap; the menu
#     asks for them before it clears the page.
mixs = rd('src/mixsupport.c')
upd = body(mixs, 'static int mixUpdateItemList(item_list_t *itemList)')
pub = body(mixs, 'static void mixPublish(mix_set_t *set, mix_rec_t *arr, int shown)')
if upd.find('mixBuildRows(') < 0 or upd.find('mixPublish(') < upd.find('mixBuildRows(') or 'mixFreeArray(' in upd:
    fail.append('mixUpdateItemList: the old rows are freed before the new ones are built (the page stands empty)')
if 'set->retired = set->arr;' not in pub or pub.find('set->arr = arr;') < pub.find('set->retired = set->arr;'):
    fail.append('mixPublish: the old rows are not kept for the page that still aliases them')
fra = body(mixs, 'static void mixFreeArray(mix_set_t *set)')
if 'mixFreeRecords(old, oldCount);' not in fra or 'mixFreeRecords(staged, stagedCount);' not in fra:
    fail.append('mixFreeArray: the retired or staged rows leak')
umg = body(opl, 'static void updateMenuFromGameList(opl_io_module_t *mdl)')
early, clear = umg.find('mdl->support->mode == MIX_MODE && !libViewPending(MIX_MODE)'), umg.find('clearMenuGameList(mdl);')
if early < 0 or early > clear or umg.find('char keepStartup') > early:
    fail.append('updateMenuFromGameList: All Games is not built before the page is cleared (after the cursor is kept)')

# 13. The user's reel notes, 11/11: the game page's "R3 Turn Icon" fades in with every other hint; the chosen row's bar ends a
#     padding past the title (or a right star) on a left-aligned list, so it does not run under a cover beside the list.
sub = body(gui, 'void guiDrawSubMenuHintsWith(int iconId, const char *text)')
if 'ripps2HintGlyphFade(iconId, -163)' not in sub or 'guiAlphaTimes(gTheme->textColor, k)' not in sub:
    fail.append('guiDrawSubMenuHintsWith: the extra hint (R3 Turn Icon) does not fade in with the others')
dil = body(thm, 'static void drawItemsList(struct menu_list *menu, struct submenu_list *item, config_set_t *config, struct theme_element *elem)')
if 'elem->width + 12, rowStep - 2' in dil or 'barEnd - (posX - 12), rowStep - 2' not in dil or 'end = textX + tw + 12;' not in dil:
    fail.append('drawItemsList: the chosen row\'s bar still spans the whole list width')
if dil.find('barEnd - (posX - 12), rowStep - 2') > dil.find('textEndX = fntRenderString'):
    fail.append('drawItemsList: the bar is drawn over the title')

# 14. The boot flash, part 2 (the lab's burst grabs, 11/11): no frame draws the old page against the new rows (PS1 rows kept
#     their game ID for a frame) or the new rows before their sort (three frames in file-name order, the cursor on the
#     first). All Games' rows are built off the GUI lock; publishing them, the clear, the rows and their sort are one step
#     under it, drained there; nothing in that step takes the GUI lock again (cfgTitleForget does: it goes before).
stg = body(mixs, 'int mixStageUpdate(item_list_t *itemList)')
if 'mixBuildRows(itemList, &arr, 1)' not in stg or 'mixPublish(' in stg or 'set->hasStaged = 1;' not in stg:
    fail.append('mixStageUpdate: the rows are not built aside (or are published at once)')
ps = body(mixs, 'void mixPublishStaged(item_list_t *itemList)')
if 'mixPublish(set, set->staged, set->stagedCount);' not in ps or ps.find('set->hasStaged = 0;') > ps.find('mixPublish('):
    fail.append('mixPublishStaged: the staged rows are not published (or mixFreeArray could free them twice)')
umg = body(opl, 'static void updateMenuFromGameList(opl_io_module_t *mdl)')
i_stage, i_forget = umg.find('preCount = mixStageUpdate(mdl->support);'), umg.find('cfgTitleForget(mdl->support); // it takes')
# build 167 reads the cursor's game again between the lock and the clear (test 167), so the step is checked as: the lock, then
# the clear and the publish, with no unlock between them
i_lock = umg.find('guiLock();', max(i_forget, 0))
i_clear, i_pub = umg.find('clearMenuGameListLocked(mdl);', max(i_lock, 0)), umg.find('mixPublishStaged(mdl->support);', max(i_lock, 0))
if min(i_stage, i_forget, i_lock, i_clear, i_pub) < 0 or not (i_stage < i_forget < i_lock < i_clear < i_pub) \
        or 'guiUnlock();' in umg[i_lock:i_pub]:
    fail.append('updateMenuFromGameList: All Games is not built, then cleared and published in one locked step')
i_sort, i_drain, i_unlock, i_titles = umg.find('if (gAutosort && (gup = guiOpCreate(GUI_OP_SORT)) != NULL) {'), umg.find('guiExecDeferredOps();\n        guiUnlock();'), umg.find('guiUnlock();\n    }\n\n    // Optional CFG Titles'), umg.find('cfgTitleRefresh(mdl->support, count);')
if min(i_sort, i_drain, i_unlock, i_titles) < 0 or not (i_lock < i_sort < i_drain < i_titles) or i_unlock > i_titles:
    fail.append('updateMenuFromGameList: All Games\' rows and sort are not drained under the lock before the CFG Title pass')
locked = umg[i_lock:i_drain]
for bad in ('ripps2ShroudReload(mdl->support->mode);\n', 'clearMenuGameList(mdl);', 'libViewCommitPending('):
    if bad in locked.replace('if (!mixAtomic)                             // (read above, before the lock, for All Games)\n        ripps2ShroudReload(mdl->support->mode);', '').replace('if (!mixAtomic)\n        libViewCommitPending(', '').replace('} else\n        clearMenuGameList(mdl);', ''):
        fail.append('updateMenuFromGameList: the locked step reads the card or takes the GUI lock again (%s)' % bad.strip())
if 'if (!mixAtomic) // (All Games: dropped above, before the lock)\n        cfgTitleForget(mdl->support);' not in umg:
    fail.append('updateMenuFromGameList: cfgTitleForget runs inside the locked step (it takes the GUI lock: a deadlock)')
if 'guiLock' in body(rd('src/cfgtitle.c'), 'const char *cfgTitleDisplayName(item_list_t *support, int id, const char *text)'):
    fail.append('cfgTitleDisplayName takes the GUI lock: the locked sort would deadlock')

if fail:
    print('\n'.join('FAIL: ' + f for f in fail))
    sys.exit(1)
print('build163: the save icon on the game page: layout, breath, caption, Memory Files\' target, the card reader and the turned fit OK')
