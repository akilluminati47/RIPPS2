"""Build 165: CONTROLLERS in the in-game menu (the user, 11/11: "in game menu gains Controllers submenu to reload/map on the
fly/test or save mappings in game"). Phase A: the map, changed live.

- ee_core's menu shows CONTROLLERS (after CHEATS) only when the game runs with the pad emulator and PADEMU answers; with
  seven items the rows scroll six at a time between the separators, six or fewer look as before.
- The page: what PADEMU has on each port it emulates, the 16 buttons with what the game gets for each (Left/Right, NONE),
  RESET TO NORMAL, and GAME GETS for the buttons held now under the map.
- The map is off while the menu is open (it reads the buttons as they are) and goes on at RESUME.
- The channel: CDVDFSV's in-game RPC server (0x80000598) takes PADEMU_CTL_RPC_FNO and calls PADEMU's export 5,
  pademu_control, found by name at that moment (pademu_ctl.h).

Static checks, then on the PC the menu and the page drawn by the real renderer (IGR_MENU_HOST_TEST)."""
import os
import shutil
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


ctl, fsv, imp = rd('modules/iopcore/common/pademu_ctl.h'), rd('modules/iopcore/cdvdfsv/cdvdfsv.c'), rd('modules/iopcore/cdvdfsv/imports.lst')
pe, ex, usb, menu = rd('modules/pademu/pademu.c'), rd('modules/pademu/exports.tab'), rd('modules/pademu/ds34usb.c'), rd('ee_core/src/igrmenu.c')

if '#define PADEMU_CTL_EXPORT  5' not in ctl or 'unsigned char pad[8];' not in ctl:
    fail.append('pademu_ctl.h: export 5, a 48-byte block')
sd = body(fsv, 'static void *cbrpc_shutdown(int fno, void *buf, int size)\n{')
for want, why in (('if (fno == PADEMU_CTL_RPC_FNO) {', 'the function number'), ('memcpy(lib.name, "pademu", 6);', 'PADEMU found by name'),
                  ('exp = (void **)QueryLibraryEntryTable(&lib);', 'at the call'), ('b->ok = 0;', 'no PADEMU: ok 0'),
                  ('((int (*)(pademu_ctl_t *))exp[PADEMU_CTL_EXPORT])(b);', 'export 5 called')):
    if want not in sd:
        fail.append('cdvdfsv: %s' % why)
if 'static u8 shutdown_rpcbuf[64]' not in fsv:
    fail.append('cdvdfsv: the in-game server\'s buffer is too small for the 48-byte block')
if 'I_QueryLibraryEntryTable' not in imp:
    fail.append('cdvdfsv: QueryLibraryEntryTable is not imported')
lines = [l.strip() for l in ex.splitlines() if l.strip().startswith('DECLARE_EXPORT(')]
if len(lines) < 6 or lines[5] != 'DECLARE_EXPORT(pademu_control)':
    fail.append('pademu: pademu_control is not export 5')
pc = body(pe, 'int pademu_control(pademu_ctl_t *b)')
if not (pc.find('padGameMapOn = 0;') < pc.find('padGameMap[i] = b->map[i];') < pc.find('padGameMapOn = b->mapOn && !padMapIsSame(padGameMap);')):
    fail.append('pademu_control: the map is not switched off while it is copied')
# the lab (Aqua Teen, no .pad block): an unset map is all zeros, each "SELECT"; a map that is off answers every button as itself
if 'b->map[i] = padGameMapOn ? padGameMap[i] : PADEMU_CTL_ITSELF;' not in pc:
    fail.append('pademu_control: a map that is off is not answered as every button itself')
if 'ds34pad[pad].vid = device->idVendor;' not in usb or 'int ds34usb_get_info(int port, u8 *type, u16 *vid, u16 *pid)' not in usb:
    fail.append('ds34usb: the pad\'s IDs are not kept for the page')
run = body(menu, 'int IGR_MenuRun(u16 (*buttons)(void))')
if not (run.find('igrmPadsCall(&igrmPads, PADEMU_CTL_GET)') < run.find('off.mapOn = 0;') < run.find('info.pads = &igrmPads;')):
    fail.append('IGR_MenuRun: the map is not taken and switched off while the menu is open')
res = run[run.index('if (result == IGR_MENU_RESUME) {'):]
if 'igrmPads.mapOn = 1;\n            igrmPadsCall(&igrmPads, PADEMU_CTL_SET);' not in res:
    fail.append('IGR_MenuRun: the map is not put on at RESUME')
call = body(menu, 'static int igrmPadsCall(pademu_ctl_t *c, int op)')
if 'oplIGRCall(PADEMU_CTL_RPC_FNO, &igrmPadX, sizeof(igrmPadX))' not in call or 'UNCACHED_SEG(&igrmPadX)' not in call:
    fail.append('igrmPadsCall: not on the shared client, or the answer may be read from the cache')
rpc = rd('ee_core/src/cd_igr_rpc.c')
oc = body(rpc, 'int oplIGRCall(int fno, void *buf, int size)')
if 'igrBind(start)' not in oc or 'igrWait(start) < 0' not in oc or 'SIF_RPC_M_NOWAIT | SIF_RPC_M_NOWBDC' not in oc:
    fail.append('oplIGRCall: no deadline (a busy IOP must not hold the pause)')

# ee_core's room: at build 164 it was full (the stack had its 3 KB floor, ee_core/linkfile), so OPL's game patch list left it
# for the launcher (ee_core/include/patchlist.h, src/ripps2gamepatch.c), which hands ee_core the game's entries
pl, pch, cfg = rd('ee_core/include/patchlist.h'), rd('ee_core/src/patches.c'), rd('ee_core/include/coreconfig.h')
gp, sysc, mk = rd('src/ripps2gamepatch.c'), rd('src/system.c'), rd('Makefile')
if 'patch_list' in pch or 'patchlist_t' in pch or '#include "patchlist.h"' not in pch:
    fail.append('patches.c: the patch list is still in ee_core')
ap = body(pch, 'void apply_patches(const char *path)')
if 'for (i = 0; i < config->GamePatchCount && i < GAME_PATCHES_MAX; i++) {' not in ap or 'p = &config->GamePatch[i];' not in ap:
    fail.append('apply_patches: not the entries the launcher picked')
if '#ifdef PATCHLIST_TABLE' not in pl or pl.index('#ifdef PATCHLIST_TABLE') > pl.index('static const patchlist_t patch_list[] = {'):
    fail.append('patchlist.h: the list must come only with PATCHLIST_TABLE (ee_core takes the codes alone)')
tail = cfg[cfg.index('struct EECoreConfig_t\n{'):]
tail = tail[:tail.index('\n};\n')]
if not tail.rstrip().endswith('struct GamePatch_t GamePatch[GAME_PATCHES_MAX];\n    int GamePatchCount;'):
    fail.append('coreconfig.h: GamePatch is not APPENDED')
if '#define PATCHLIST_TABLE' not in gp or 'config->GamePatchCount = n;' not in gp:
    fail.append('ripps2gamepatch.c: the launcher does not pick the entries')
la = sysc[sysc.index('strncpy(config->GameID, filename, CORE_GAME_ID_MAX_LEN);'):]
if 'ripps2GamePatches(config)' not in la[:400] or sysc.index('strncpy(config->GameModeDesc, mode_str') > sysc.index('ripps2GamePatches(config)'):
    fail.append('system.c: the entries are picked before the game ID and mode are in the config')
if ' ripps2gamepatch.o ' not in mk:
    fail.append('Makefile: ripps2gamepatch.o is not built')

PICK = r"""
#include <stdio.h>
#include <string.h>
#include "ripps2gamepatch.c"
int main(int argc, char **argv)
{
    static struct EECoreConfig_t c;
    int i, a, n = 0;
    for (a = 2; a + 1 < argc; a += 2) {
        memset(&c, 0, sizeof(c));
        strcpy(c.GameID, argv[a]);
        strcpy(c.GameModeDesc, argv[a + 1]);
        n = ripps2GamePatches(&c);
        printf("%s %s", argv[a], argv[a + 1]);
        for (i = 0; i < n; i++) printf(" %x,%x,%x", c.GamePatch[i].addr, c.GamePatch[i].val, c.GamePatch[i].check);
        printf("\n");
    }
    return argc > 1 && n == c.GamePatchCount ? 0 : 1;
}
"""


def picks_expected():
    """ee_core's own pick before build 165: the game's ID, the entry's mode ALL_MODE, or HDD_MODE / ETH_MODE for those
    modes (main.c: GameModeDesc HDD_MODE / ETH_MODE), BDM_MODE for every other mode."""
    import re
    codes = {m[0]: int(m[1], 0) for m in re.findall(r'#define (PATCH_\w+)\s+(0x[0-9A-Fa-f]+)', pl)}
    rows = re.findall(r'\{"(\w+\.\d+)", (\w+), \{(\w+), (\w+), (\w+)\}\}', pl[pl.index('patch_list[] = {'):])
    val = lambda t: codes[t] if t in codes else int(t, 0)
    modes = ('BDM_USB_MODE', 'BDM_ILK_MODE', 'BDM_M4S_MODE', 'BDM_ATA_MODE', 'BDM_CF_MODE', 'HTTP_MODE', 'MMCE_MODE',
             'DISC_MODE', 'HDD_MODE', 'ETH_MODE')
    want = {}
    for gid in sorted({r[0] for r in rows}) + ['SLUS_999.99']:
        for md in modes:
            m = 'HDD_MODE' if md == 'HDD_MODE' else 'ETH_MODE' if md == 'ETH_MODE' else 'BDM_MODE'
            want[(gid, md)] = ['%x,%x,%x' % (val(r[2]), val(r[3]), val(r[4])) for r in rows if r[0] == gid and r[1] in ('ALL_MODE', m)]
    return rows, want


PAGES = r"""
#include <stdio.h>
#include <string.h>
#include "igrmenu.c"
static u8 buf[320 * 252 * 3];
static char txt[IGRM_LINES][40];
static void texts(void)
{
    int i, k;
    for (i = 0; i < igrmLines; i++) {
        for (k = 0; k < igrmLine[i].len; k++) {
            int g = igrmLine[i].glyph[k];
            txt[i][k] = g < 64 ? g + 32 : g == G_CROSS ? 'X' : g == G_CIRCLE ? 'O' : g == G_TILDE ? '~' : '>';
        }
        txt[i][k] = 0;
    }
}
static int has(const char *s)
{
    int i;
    texts();
    for (i = 0; i < igrmLines; i++)
        if (strcmp(txt[i], s) == 0) return 1;
    printf("missing [%s]; the page:", s);
    for (i = 0; i < igrmLines; i++) printf(" [%s]", txt[i]);
    printf("\n");
    return 0;
}
static int fits(void)
{
    int i;
    for (i = 0; i < igrmLines; i++)
        if (igrmLine[i].x + igrmLine[i].len * 6 - 1 > PW - 4 || igrmLine[i].y + 7 > igrmH - 2) { texts(); printf("off the panel: [%s]\n", txt[i]); return 0; }
    return 1;
}
static int apart(void)
{
    int i, j;
    for (i = 0; i < igrmLines; i++)
        for (j = i + 1; j < igrmLines; j++) {
            const igrm_line_t *a = &igrmLine[i], *b = &igrmLine[j];
            if (a->y < b->y + 7 && b->y < a->y + 7 && a->x < b->x + b->len * 6 - 1 && b->x < a->x + a->len * 6 - 1) return 0;
        }
    return 1;
}
static void ppm(const char *dir, const char *name, int h)
{
    char p[512];
    FILE *f;
    if (!dir || !*dir) return;
    snprintf(p, sizeof(p), "%s/%s.ppm", dir, name);
    if ((f = fopen(p, "wb")) == NULL) return;
    fprintf(f, "P6\n%d %d\n255\n", PW * 2, h);
    fwrite(buf, 1, PW * 2 * 3 * h, f);
    fclose(f);
}
static struct { igr_cheats_t h; igr_cheat_t row[2]; } pk;
int main(int argc, char **argv)
{
    igrm_info_t a = {0, "SLUS_209.46", "", 1, 1, 40, 12, 1, 2, NULL, 0, 1,
                     RIPSHOT_READY, 3, 3, 3, -1, 640, 448, "SLUS_209.46", "USB", "Aqua Teen Hunger Force"};
    static pademu_ctl_t c;
    const char *out = argc > 1 ? argv[1] : "";
    int i, y, h;

    /* no pad emulator: the menu as before */
    igrmTestPage(&a, 0, 0, 0, 2, 2, "", buf);
    if (igrmItems != 5) return 1;

    c.magic = PADEMU_CTL_MAGIC;
    c.ports = 1;
    c.port[0].kind = PCTL_GENERIC;
    c.port[0].ready = 1;
    c.port[0].vid = 0x2563;
    c.port[0].pid = 0x0575;
    for (i = 0; i < 16; i++) c.map[i] = PADEMU_CTL_ITSELF;
    c.map[14] = 13; /* CROSS -> CIRCLE */
    c.map[13] = 14; /* CIRCLE -> CROSS */
    c.map[0] = PADEMU_CTL_NOTHING; /* SELECT -> nothing */
    a.pads = &c;

    /* CONTROLLERS second (no cheats), its info */
    if (igrmTestPage(&a, 0, 1, 0, 2, 2, "", buf) != 252 || igrmItems != 6 || igrmIds[1] != IT_PADS) return 2;
    if (!has("CONTROLLERS") || !has("3 CHANGED") || !has("CHANGES APPLY ON RESUME") || !fits() || !apart()) return 3;
    ppm(out, "menu", 252);

    /* with cheats too: seven items, six rows at a time, every one reachable between the separators */
    pk.h.magic = IGR_CHEATS_MAGIC;
    pk.h.count = 2;
    strcpy(pk.row[0].name, "ONE");
    strcpy(pk.row[1].name, "TWO");
    a.cheats = &pk.h;
    for (y = 0; y < 7; y++) {
        igrmTestPage(&a, 0, y, 0, 1, 1, "", buf);
        if (igrmItems != 7) return 4;
        if (igrmBarY <= ROW_SEP1 || igrmBarY + igrmBarH - 1 > ROW_SEP2) return 5;
        for (i = 0; i < igrmLines; i++)
            if (igrmLine[i].x == ITEM_X && (igrmLine[i].y <= ROW_SEP1 || igrmLine[i].y + 7 > ROW_SEP2)) return 6;
        if (!has(igrmName[igrmIds[y]]) || !fits() || !apart()) return 7;
    }
    a.cheats = NULL;

    /* the page: the port, the rows with what the game gets, NONE, GAME GETS under the map (CROSS held -> CIRCLE) */
    h = igrmTestPage(&a, 4, 0, 0x4000, 2, 2, "", buf);
    if (!has("CONTROLLERS") || !has("1 2563:0575") || !has("CROSS") || !has("CIRCLE") || !has("GAME GETS CIRCLE") ||
        !has("LEFT RIGHT CHANGE O BACK") || !fits() || !apart()) return 8;
    ppm(out, "page", h);
    igrmTestPage(&a, 4, 11, 0x0001 | 0x4000, 2, 2, "", buf); /* SELECT's row (NONE) in view; SELECT and CROSS held */
    if (!has("SELECT") || !has("NONE") || !has("GAME GETS CIRCLE") || !fits() || !apart()) return 9;
    igrmTestPage(&a, 4, 16, 0, 2, 2, "", buf);
    if (!has("RESET TO NORMAL") || !has("X RESET   O BACK") || !has("GAME GETS -") || !fits() || !apart()) return 10;
    ppm(out, "reset", h);
    printf("pages OK\n");
    return 0;
}
"""

cc = shutil.which('gcc') or shutil.which('cc')
if cc and not fail:
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        (td / 'tamtypes.h').write_text('typedef unsigned char u8; typedef unsigned short u16; typedef unsigned int u32; typedef unsigned long long u64; typedef short s16; typedef int s32;\n')
        (td / 'p.c').write_text(PAGES)
        exe = td / 'p.exe'
        r = subprocess.run([cc, '-DIGR_MENU_HOST_TEST', '-I', str(td), '-I', str(root / 'ee_core/include'),
                            '-I', str(root / 'ee_core/src'), str(td / 'p.c'), '-o', str(exe)], capture_output=True, text=True)
        if r.returncode:
            fail.append('the CONTROLLERS pages must build on the PC: ' + r.stderr[-1200:])
        else:
            r = subprocess.run([str(exe), os.environ.get('RIPPS2_IGR_PPM', '')], capture_output=True, text=True)
            if r.returncode:
                fail.append('the CONTROLLERS pages failed check %d %s' % (r.returncode, r.stdout[-600:]))
        # the launcher's pick, for every game of the list in every mode (and one not in it), is ee_core's old one
        (td / 'osd_config.h').write_text('typedef struct { int spdifMode, screenType, videoOutput, japLanguage, ps1drvConfig, version, language, timezoneOffset; } ConfigParam;\n')
        (td / 'k.c').write_text(PICK)
        exe = td / 'k.exe'
        r = subprocess.run([cc, '-Wall', '-Wextra', '-Werror', '-I', str(td), '-I', str(root), '-I', str(root / 'src'),
                            str(td / 'k.c'), '-o', str(exe)], capture_output=True, text=True)
        if r.returncode:
            fail.append('ripps2gamepatch.c must build on the PC: ' + r.stderr[-1200:])
        else:
            rows, want = picks_expected()
            args = [x for k in want for x in k]
            r = subprocess.run([str(exe), 'x'] + args, capture_output=True, text=True)
            got = {tuple(l.split()[:2]): l.split()[2:] for l in r.stdout.splitlines()}
            bad = [k for k in want if got.get(k) != want[k]]
            if r.returncode or len(rows) < 100 or len(got) != len(want) or bad:
                fail.append('the launcher picks other patches than ee_core did: %d rows, %s' % (len(rows), bad[:4]))
            if max(len(v) for v in want.values()) > 4:
                fail.append('a game has more patches than GAME_PATCHES_MAX')
elif not cc:
    print('build165: no host C compiler, the compiled checks are skipped')

if fail:
    print('\n'.join('FAIL: ' + f for f in fail))
    sys.exit(1)
print('build165: CONTROLLERS in the in-game menu: the channel to PADEMU, the item, the page, the map live OK')
