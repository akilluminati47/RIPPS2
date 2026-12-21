"""Build 166: Set Up A USB Pad finds a pad that is in already, takes Xbox-style (XInput) pads, says what else it was offered,
and is a DualShock 2 drawn in the theme's colours with a field for each button (the user, 11/11, after a tester's "inserted a
usb controller and a keyboard, nothing happens": "a vector line stencil of the ps2 dualshock controller with the fields ready
for mapping/pre filled", "use photo references ... in the theme color setting so it will match the gui").

Static checks on the driver and the screen, then on the PC: the drawing (ripps2padart.c) through a counting sink (inside its
box, its fill covering its outline), the page's fields (inside the page, apart), and padfile.c reading the XInput profile the
screen writes, with a report of that pad translated."""
import os
import re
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


usb, imp, pads, gui = rd('modules/ds34usb/iop/ds34usb.c'), rd('modules/ds34usb/iop/imports.lst'), rd('src/ripps2pads.c'), rd('src/gui.c')
pf, pfh, mk = rd('src/padfile.c'), rd('include/padfile.h'), rd('Makefile')

# 1. the driver: a second registration, made again at every switch, so a pad already in is offered again
if 'UsbDriver learn_driver = {NULL, NULL, "ds34learn", learn_probe, learn_connect, usb_disconnect};' not in usb:
    fail.append('ds34usb: no setup-screen registration')
rl = body(usb, 'static void relearn(void)\n{')
if not (rl.find('usb_release(pad);') < rl.find('UsbUnregisterDriver(&learn_driver);') < rl.find('UsbRegisterDriver(&learn_driver)')):
    fail.append('relearn: its pads are not let go before it registers again')
# the lab: usbd's unregister leaves the driver's links set and its register refuses such a driver, so nothing was offered again
if not (rl.find('learn_driver.next = NULL;') < rl.find('UsbRegisterDriver(&learn_driver)') and 'learn_driver.prev = NULL;' in rl):
    fail.append('relearn: the links usbd leaves set must be cleared before it registers again')
sp = body(usb, 'static void ds34usb_set_profiles(const u8 *data)\n{')
if 'relearn();' not in sp:
    fail.append('ds34usb_set_profiles: the switch does not offer the pads already in again')
if 'I_sceUsbdUnregisterLdd' not in imp:
    fail.append('ds34usb: sceUsbdUnregisterLdd is not imported')
pr = body(usb, 'static int padProbe(int devId, int learning)\n{')
# build 174: the interface tests moved to padprofile.h (PAD_IS_INPUT: HID, an Xbox kind (PAD_XKIND) or GIP), shared with PADEMU
ph = (root / 'modules/pademu/padprofile.h').read_text(encoding='utf-8', errors='replace')
if '#define PAD_IS_X360(i)  ((i)->bInterfaceClass == 0xFF && (i)->bInterfaceSubClass == 0x5D && (i)->bInterfaceProtocol == 0x01)' not in ph \
        or not re.search(r'#define PAD_IS_INPUT\(i\) .*PAD_XKIND\(i\) != PAD_X_NONE', ph) \
        or not re.search(r'#define PAD_XKIND\(i\) \(PAD_IS_X360\(i\) \? PAD_X_360', ph):
    fail.append('padprofile.h: XInput pads are not pads')
for want, why in (('else if (PAD_IS_INPUT(intf))', 'XInput pads'),
                  ('verdict = SEEN_FULL;', 'no pad taken without a free port'),
                  ("return verdict == SEEN_PAD && (profiled || (learning && pads_learn));", 'a pad with no profile only through the screen'),
                  ('seenNote(device, intf, verdict);', 'what it was offered noted')):
    if want not in pr:
        fail.append('padProbe: ' + why)
if 'viaLearn[pad] = 0;' not in body(usb, 'static void usb_release(int pad)\n{'):
    fail.append('usb_release: a port forgets it came through the screen')
gr = body(usb, 'static void ds34usb_get_raw(u8 *out, int port)\n{')
if 'if (port == MAX_PADS) {' not in gr or 'out[16] = seenSeq;' not in gr:
    fail.append('ds34usb_get_raw: no notes for the screen')
ml = body(pads, 'void ripps2PadsMenuLearn(int on)')
if not (ml.find('ds34usb_reinit_ports(3);') < ml.find('ds34usb_set_profiles(')):
    fail.append('ripps2PadsMenuLearn: both ports must be open before the pads already in are offered')

# 2. the screen: the drawing in the theme's colours, the notes, the XInput profile, a profile's entries kept on Skip
sd = body(gui, 'static void padSetupDraw(const char *body, int skipHint, pad_setup_view_t *v)')
if 'padArtDraw(&sink' not in sd or 'padArtLayout(' not in sd or 'rmSetLineAA(1);' not in sd:
    fail.append('padSetupDraw: not the DualShock drawing')
col = body(gui, 'static u64 padSetupColour(int tone, float shade)')
if 'gTheme->selTextColor' not in col or 'gTheme->textColor' not in body(gui, 'static void padSetupDraw(const char *body, int skipHint, pad_setup_view_t *v)'):
    fail.append('the drawing is not in the theme\'s colours')
flow = body(gui, 'static void guiSetUpUsbPad(void)\n{')
for want, why in (('padSetupSeen(v.note, sizeof(v.note), &seenVid, &seenPid, &seenX);', 'what was offered is said'),
                  ('len = padSetupXInputText(text, sizeof(text), vid, pid, xinput);', 'an XInput pad comes set up'),
                  ('padSetupFromDef(&def, kind, at, bitOf, lowOf, done, &hat);', 'a profile fills the fields'),
                  ('if (!prefilled)', 'the steps start empty without a profile')):
    if want not in flow:
        fail.append('guiSetUpUsbPad: ' + why)
if 'If it is in already, take it out and plug it in again' in gui:
    fail.append('the screen still asks for the pad to be plugged in again')
if '#define PAD_F_AXES_SIGNED 0x40' not in pfh or 'v ^= 0x80;' not in body(pf, 'void padTranslate('):
    fail.append('padfile: no signed sticks')
if ' ripps2padart.o ' not in mk:
    fail.append('Makefile: ripps2padart.o is not built')

ART = r"""
#include <stdio.h>
#include <math.h>
#include "src/ripps2padart.c"
static float bx0 = 1e9, by0 = 1e9, bx1 = -1e9, by1 = -1e9, area;
static int lines, tris, tones[8];
static void grow(float x, float y) { if (x < bx0) bx0 = x; if (x > bx1) bx1 = x; if (y < by0) by0 = y; if (y > by1) by1 = y; }
static void ln(void *c, float a, float b, float d, float e, int t) { (void)c; grow(a, b); grow(d, e); lines++; tones[t]++; }
static void tr(void *c, float a, float b, float d, float e, float f, float g, int t)
{
    (void)c; grow(a, b); grow(d, e); grow(f, g); tris++; tones[t]++;
    if (t == PA_GLASS) area += fabsf((d - a) * (g - b) - (e - b) * (f - a)) * 0.5f;
}
int main(void)
{
    padart_sink_t k = {ln, tr, NULL};
    padart_layout_t L;
    float outline = 0, h = padArtHeight(600);
    int i, j;
    padArtDraw(&k, 320, 240, 600, 0, NULL);
    /* the drawing stays in its box: width across, its height down (the shoulders and the glow a little over) */
    if (bx1 - bx0 > 606 || bx1 - bx0 < 590 || by1 - by0 > h + 6 || fabsf((by0 + by1) * 0.5f - 240) > 4) { printf("box %g %g %g %g\n", bx0, by0, bx1, by1); return 1; }
    for (i = 0; i < PA_PTS; i++) /* the outline's own area (shoelace), in units */
        outline += paCurve[i][0] * paCurve[(i + 1) % PA_PTS][1] - paCurve[(i + 1) % PA_PTS][0] * paCurve[i][1];
    outline = fabsf(outline) * 0.5f * (600.0f / PA_W) * (600.0f / PA_W);
    /* the glass: the body's triangles cover its outline, no more (the d-pad's and face keys' faces are separate) */
    if (paTriCount != PA_PTS - 2) { printf("tris %d of %d\n", paTriCount, PA_PTS - 2); return 2; }
    if (fabsf(area - outline) > outline * 0.005f) { printf("glass %g outline %g\n", area, outline); return 8; } /* only the body is PA_GLASS */
    if (!tones[PA_EDGE] || !tones[PA_DETAIL] || !tones[PA_KEY] || !tones[PA_RECESS] || !tones[PA_GLOW] || tones[PA_LIT]) return 3;
    /* every field lit: each lights its part, and nothing else is drawn lit when none is */
    for (i = 0; i < PA_F_COUNT; i++) {
        tones[PA_LIT] = 0;
        padArtDraw(&k, 320, 240, 300, 1u << i, NULL);
        if (!tones[PA_LIT]) { printf("field %d lights nothing\n", i); return 4; }
    }
    /* the page: fields inside the page panel (14, 10, 612 x 460) and apart; leaders end on the pad */
    padArtLayout(30, 62, 610, 328, 128, 22, &L);
    for (i = 0; i < PA_F_COUNT; i++) {
        float x = L.f[i].x, y = L.f[i].y, w = L.f[i].w, hh = L.f[i].h;
        if (x < 14 || y < 10 || x + w > 626 || y + hh > 470) { printf("field %s off the page\n", L.f[i].name); return 5; }
        for (j = i + 1; j < PA_F_COUNT; j++) {
            const float *a = &L.f[i].x, *b = &L.f[j].x;
            if (a[0] < b[0] + b[2] && b[0] < a[0] + a[2] && a[1] < b[1] + b[3] && b[1] < a[1] + a[3]) { printf("%s on %s\n", L.f[i].name, L.f[j].name); return 6; }
        }
        if (L.f[i].lx[2] < L.cx - L.width * 0.5f || L.f[i].lx[2] > L.cx + L.width * 0.5f) { printf("leader %s off the pad\n", L.f[i].name); return 7; }
    }
    printf("art OK %d lines %d tris\n", lines, tris);
    return 0;
}
"""

XIN = r"""
#include <stdio.h>
#include <string.h>
#include "src/padfile.c"
%s
int main(void)
{
    char text[2048], err[96];
    pad_def_t d;
    unsigned short buttons;
    unsigned char ax[4];
    /* an XInput report: type 0, length 20, buttons (byte 2: d-pad, start, back, L3, R3; byte 3: LB, RB, guide, -, A, B, X, Y),
       triggers, then the sticks as signed 16-bit values */
    unsigned char r[20] = {0x00, 0x14};
    int n = padSetupXInputText(text, sizeof(text), 0x045E, 0x028E, 1);
    if (padDefParse(text, n, 0x045E, 0x028E, &d, err, sizeof(err)) != 0) { printf("parse: %%s\n", err); return 1; }
    if (!(d.flags & PAD_F_AXES_SIGNED)) return 2;
    padTranslate(&d, r, 20, &buttons, ax); /* at rest: nothing held, sticks centred */
    if (buttons != 0xFFFF || ax[0] != 128 || ax[1] != 128 || ax[2] != 128 || ax[3] != 128) { printf("rest %%04X %%d %%d\n", buttons, ax[0], ax[1]); return 3; }
    r[3] = 0x10 | 0x80;   /* A and Y */
    r[2] = 0x01 | 0x20;   /* up, back */
    r[4] = 0xFF;          /* left trigger */
    r[8] = 0xFF; r[9] = 0x7F; /* left stick full up (+32767) */
    r[10] = 0x00; r[11] = 0x80; /* right stick full left (-32768) */
    padTranslate(&d, r, 20, &buttons, ax);
    buttons = (unsigned short)~buttons;
    if (buttons != (1u << PAD_B_CROSS | 1u << PAD_B_TRIANGLE | 1u << PAD_B_UP | 1u << PAD_B_SELECT | 1u << PAD_B_L2)) { printf("held %%04X\n", buttons); return 4; }
    if (ax[PAD_AX_LY] > 2 || ax[PAD_AX_RX] > 2 || ax[PAD_AX_LX] != 128) { printf("sticks %%d %%d %%d\n", ax[PAD_AX_LY], ax[PAD_AX_RX], ax[PAD_AX_LX]); return 5; }
    printf("xinput OK\n");
    return 0;
}
"""

cc = shutil.which('gcc') or shutil.which('cc')
if cc and not fail:
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        (td / 'a.c').write_text(ART)
        r = subprocess.run([cc, '-Wall', '-Wextra', '-Werror', '-I', str(root), str(td / 'a.c'), '-o', str(td / 'a.exe'), '-lm'], capture_output=True, text=True)
        if r.returncode:
            fail.append('ripps2padart.c must build on the PC: ' + r.stderr[-1200:])
        else:
            r = subprocess.run([str(td / 'a.exe')], capture_output=True, text=True)
            if r.returncode:
                fail.append('the drawing failed check %d %s' % (r.returncode, r.stdout[-300:]))
        fn = re.search(r'static int padSetupXInputText\(char \*text, int size, unsigned vid, unsigned pid, int kind\)\n\{.*?\n\}\n', gui, re.S)
        if not fn:
            fail.append('gui.c: padSetupXInputText not found')
        else:
            (td / 'x.c').write_text(XIN % fn.group(0))
            r = subprocess.run([cc, '-Wall', '-Wextra', '-Werror', '-I', str(root), str(td / 'x.c'), '-o', str(td / 'x.exe')], capture_output=True, text=True)
            if r.returncode:
                fail.append('the XInput check must build on the PC: ' + r.stderr[-1200:])
            else:
                r = subprocess.run([str(td / 'x.exe')], capture_output=True, text=True)
                if r.returncode:
                    fail.append('the XInput profile failed check %d %s' % (r.returncode, r.stdout[-300:]))
elif not cc:
    print('build166: no host C compiler, the compiled checks are skipped')

if fail:
    print('\n'.join('FAIL: ' + f for f in fail))
    sys.exit(1)
print('build166: Set Up A USB Pad: pads already in, XInput, notes, the DualShock drawing in the theme\'s colours OK')
