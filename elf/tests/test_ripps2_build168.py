"""Build 168: Xbox One / Series pads (GIP), such as a tester's 8BitDo Pro 2 wired (2DC8:201E, "USB class FF", its light
off: 166 took only XInput). Such a pad (interface FF/47/D0) stays dark and silent until it is sent the power-on packet, then
reports input as packets of kind 0x20 among keep-alives and the guide button's.

Static checks on both drivers (the menu's and PADEMU's) and the setup screen, then on the PC: padfile.c reading the profile
the screen writes for such a pad, with its input packets translated."""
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


ph = rd('modules/pademu/padprofile.h')
menu, emu, gui = rd('modules/ds34usb/iop/ds34usb.c'), rd('modules/pademu/ds34usb.c'), rd('src/gui.c')
if ('#define PAD_IS_GIP(i)     ((i)->bInterfaceClass == 0xFF && (i)->bInterfaceSubClass == 0x47 && (i)->bInterfaceProtocol == 0xD0)' not in ph
        or '#define PAD_GIP_POWER_ON  {0x05, 0x20, 0x00, 0x01, 0x00}' not in ph or '#define PAD_GIP_INPUT     0x20' not in ph):
    fail.append('padprofile.h: the GIP interface, power-on packet or input kind')
for name, src, h in (('menu', menu, 'modules/ds34usb/iop/ds34usb.h'), ('pademu', emu, 'modules/pademu/ds34usb.h')):
    if 'u8 gip;' not in rd(h):
        fail.append(name + ': the pad does not keep whether it is GIP')
    if 'static u8 gip_power_on[] __attribute((aligned(4))) = PAD_GIP_POWER_ON;' not in src:
        fail.append(name + ': no power-on packet of its own')
    if 'ds34pad[pad].gip = PAD_IS_GIP(interface);' not in body(src, 'int usb_connect(int devId)\n{'):
        fail.append(name + ': connect does not note a GIP pad')
    cs = body(src, 'static void usb_config_set(int result, int count, void *arg)\n{')
    gen = cs[cs.index('== GENERIC) {'):]
    # build 171: gip_start sends the power-on packet first, then what some pads want more (PAD_GIP_NEEDS_*). Build 174: with
    # a sequence number (gip_send), and before it only the identity acknowledgement the pads that need it are sent (test 174)
    start = body(src, 'static void gip_start(')
    power = start.find('gip_send(ep, gip_power_on, sizeof(gip_power_on), &seq);')
    if 'if (ds34pad[pad].gip && ds34pad[pad].outEndp >= 0)' not in gen or \
            'gip_start(ds34pad[pad].outEndp, ds34pad[pad].vid, ds34pad[pad].pid);' not in gen[:gen.index('return;')] or \
            power < 0 or re.sub(r'gip_send\(ep, gip_hori_ack, sizeof\(gip_hori_ack\), &seq\);', '', start[:power]).count('gip_send(') or \
            'UsbInterruptTransfer(' in start[:power]:
        fail.append(name + ': a GIP pad is not sent the power-on packet')
# build 174: the probe asks PAD_IS_INPUT (HID, XInput or GIP) of the pad's own interface
if 'PAD_IS_INPUT(intf)' not in body(menu, 'static int padProbe(int devId, int learning)\n{') or \
        not re.search(r'#define PAD_IS_INPUT\(i\) .*PAD_IS_GIP\(i\)', ph):
    fail.append('menu: the setup screen is not offered GIP pads')
gr = body(menu, 'static void genericReport(int pad)')
if gr.find('if (ds34pad[pad].gip && gen_buf[pad][0] != PAD_GIP_INPUT)') < 0 or \
        gr.find('if (ds34pad[pad].gip && gen_buf[pad][0] != PAD_GIP_INPUT)') > gr.find('ds34pad[pad].raw_len'):
    fail.append('menu: a keep-alive is read as input')
rr = body(emu, 'static void readReport(u8 *data, int pad_idx)\n{')
g = rr[rr.index('if (pad->type == GENERIC) {'):]
if g.find('if (pad->gip && data[0] != PAD_GIP_INPUT)') < 0 or g.find('if (pad->gip && data[0] != PAD_GIP_INPUT)') > g.find('padProfileDecode('):
    fail.append('pademu: a keep-alive is read as input')
if "b[14] == 0x47 && b[15] == 0xD0 ? 2" not in body(gui, 'static int padSetupSeen('):
    fail.append('gui.c: the screen does not know a GIP pad')
if 'len = padSetupXInputText(text, sizeof(text), vid, pid, xinput);' not in gui:
    fail.append('gui.c: a GIP pad does not come set up')

GIP = r"""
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
    /* a GIP input packet: kind 0x20, options, sequence, length 14; byte 4: menu (2), view (3), A B X Y (4-7); byte 5: d-pad
       up down left right (0-3), LB RB (4, 5), the sticks' clicks (6, 7); triggers 10 bits at 6 and 8; sticks signed 16 bits
       from 10, up positive */
    unsigned char r[18] = {0x20, 0x00, 0x01, 0x0E};
    int n = padSetupXInputText(text, sizeof(text), 0x2DC8, 0x201E, 2);
    if (padDefParse(text, n, 0x2DC8, 0x201E, &d, err, sizeof(err)) != 0) { printf("parse: %%s\n", err); return 1; }
    if (!(d.flags & PAD_F_AXES_SIGNED) || d.offset || (d.flags & PAD_F_REPORT_ID)) return 2;
    padTranslate(&d, r, 18, &buttons, ax); /* at rest */
    if (buttons != 0xFFFF || ax[0] != 128 || ax[1] != 128 || ax[2] != 128 || ax[3] != 128) { printf("rest %%04X %%d %%d\n", buttons, ax[0], ax[1]); return 3; }
    r[4] = 0x10 | 0x80 | 0x08;  /* A, Y, view */
    r[5] = 0x01 | 0x10;         /* up, LB */
    r[6] = 0xFF; r[7] = 0x03;   /* left trigger full (1023) */
    r[8] = 0x2C; r[9] = 0x01;   /* right trigger 300: under half */
    r[12] = 0xFF; r[13] = 0x7F; /* left stick full up */
    r[14] = 0x00; r[15] = 0x80; /* right stick full left */
    padTranslate(&d, r, 18, &buttons, ax);
    buttons = (unsigned short)~buttons;
    if (buttons != (1u << PAD_B_CROSS | 1u << PAD_B_TRIANGLE | 1u << PAD_B_SELECT | 1u << PAD_B_UP | 1u << PAD_B_L1 | 1u << PAD_B_L2)) { printf("held %%04X\n", buttons); return 4; }
    if (ax[PAD_AX_LY] > 2 || ax[PAD_AX_RX] > 2 || ax[PAD_AX_LX] != 128 || ax[PAD_AX_RY] != 128) { printf("sticks %%d %%d %%d\n", ax[PAD_AX_LY], ax[PAD_AX_RX], ax[PAD_AX_LX]); return 5; }
    memset(r + 4, 0, 14);
    r[4] = 0x04 | 0x20 | 0x40;  /* menu, B, X */
    r[5] = 0x02 | 0x04 | 0x08 | 0x20 | 0x40 | 0x80; /* down, left, right, RB, L3, R3 */
    r[9] = 0x02;                /* right trigger past half */
    padTranslate(&d, r, 18, &buttons, ax);
    buttons = (unsigned short)~buttons;
    if (buttons != (1u << PAD_B_START | 1u << PAD_B_CIRCLE | 1u << PAD_B_SQUARE | 1u << PAD_B_DOWN | 1u << PAD_B_LEFT | 1u << PAD_B_RIGHT |
                    1u << PAD_B_R1 | 1u << PAD_B_L3 | 1u << PAD_B_R3 | 1u << PAD_B_R2)) { printf("held2 %%04X\n", buttons); return 6; }
    /* the XInput profile is still the XInput one */
    n = padSetupXInputText(text, sizeof(text), 0x045E, 0x028E, 1);
    if (!strstr(text, "cross=b3.4") || strstr(text, "Xbox One")) return 7;
    printf("gip OK\n");
    return 0;
}
"""

cc = shutil.which('gcc') or shutil.which('cc')
if cc and not fail:
    fn = re.search(r'static int padSetupXInputText\(char \*text, int size, unsigned vid, unsigned pid, int kind\)\n\{.*?\n\}\n', gui, re.S)
    if not fn:
        fail.append('gui.c: padSetupXInputText not found')
    else:
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            (td / 'g.c').write_text(GIP % fn.group(0))
            r = subprocess.run([cc, '-Wall', '-Wextra', '-Werror', '-I', str(root), str(td / 'g.c'), '-o', str(td / 'g.exe')], capture_output=True, text=True)
            if r.returncode:
                fail.append('the GIP check must build on the PC: ' + r.stderr[-1200:])
            else:
                r = subprocess.run([str(td / 'g.exe')], capture_output=True, text=True)
                if r.returncode:
                    fail.append('the GIP profile failed check %d %s' % (r.returncode, r.stdout[-300:]))
elif not cc:
    print('build168: no host C compiler, the compiled check is skipped')

if fail:
    print('\n'.join('FAIL: ' + f for f in fail))
    sys.exit(1)
print('build168: Xbox One / Series pads: powered on, input packets only, set up on the screen OK')
