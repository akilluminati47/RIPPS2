"""Build 174 (Davor000, 12/20: a HORI Fighting Stick Alpha, PS4/PS5/PC edition): in PS4 and PS5 mode Set Up A USB Pad said
"is not a pad (USB class 01)", and in PC mode (0F0D:01FB) it was found but never sent a report, set up by hand or not. Then a
look across fight sticks, wheels, pedals, guitars, drums and dance pads (docs/plans/usb-controllers.md in ps2-pillars).

PS4 / PS5 mode: the stick has a headset jack, so its first interface is audio (class 01) and the pad (HID) comes after it.
Both drivers looked only at the first interface. They now read a pad through the first interface (alternate 0) that is HID,
Xbox 360, original Xbox or GIP with endpoints, and walk that interface's own endpoints; a device whose first is a boot keyboard
or mouse stays that, and one with no such interface is judged by its first as before.

PC mode: an Xbox 360 style (XInput) pad. Some third-party ones send nothing until they are asked what the PC's own XInput
driver asks first, a vendor read of 20 bytes (Linux's xpad sends it to every such pad since 2023). Both drivers ask it now,
and light the ring at the port's player as xpad does; only a 360 pad's reports of type 0 are input (its LED and rumble
reports read as the d-pad held).

From the look across: the Xbox 360 wireless receiver (FF/5D/81) and original Xbox pads (XID, class 58/42) are pads too, each
set up on the screen by itself; GIP pads get what xpad sends now (every pad its LED and "auth done", HORI's and PDP's that
need it an identity acknowledgement first, numbered in order); and Sony's devices that ds34usb and PADEMU do not decode
themselves (a DualSense in a build without DUALSENSE, PS3 drums, the DJ Hero turntable, the PlayStation Classic pad) are
generic pads like any other, set up on the screen, instead of "a Sony device this screen cannot set up".

Static checks on both drivers and the setup screen, then on the PC: padInterface (the same in both) over descriptor sets,
the start packets each pad is sent, the report filter, and the screen's layouts for the receiver and an original Xbox pad."""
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
    if signature not in src:
        return ''
    start = src.index(signature)
    return src[start:src.index('\n}\n', start) + 3]


def between(src, a, b):
    if a not in src or b not in src[src.index(a):]:
        return ''
    i = src.index(a)
    return src[i:src.index(b, i) + len(b)]


ph = rd('modules/pademu/padprofile.h')
menu, emu, gui = rd('modules/ds34usb/iop/ds34usb.c'), rd('modules/pademu/ds34usb.c'), rd('src/gui.c')

# ---- padprofile.h: the interface tests, the start packets, the report filter
for want in ('#define PAD_IS_X360(i)  ((i)->bInterfaceClass == 0xFF && (i)->bInterfaceSubClass == 0x5D && (i)->bInterfaceProtocol == 0x01)',
             '#define PAD_IS_X360W(i) ((i)->bInterfaceClass == 0xFF && (i)->bInterfaceSubClass == 0x5D && (i)->bInterfaceProtocol == 0x81)',
             '#define PAD_IS_XID(i)   ((i)->bInterfaceClass == 0x58 && (i)->bInterfaceSubClass == 0x42)',
             '#define PAD_X360_ASK    0x01', '#define PAD_X360_VALUE  0x0100', '#define PAD_X360_LEN    20',
             '#define PAD_X360_LED     {0x01, 0x03, 0x02}',
             '#define PAD_X360W_ASK    {0x08, 0x00, 0x0F, 0xC0, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}',
             '#define PAD_X360W_LED    {0x00, 0x00, 0x08, 0x42, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00}',
             '#define PAD_GIP_LED        {0x0A, 0x20, 0x01, 0x03, 0x00, 0x01, 0x14}',
             '#define PAD_GIP_AUTH       {0x06, 0x20, 0x02, 0x02, 0x01, 0x00}',
             '#define PAD_GIP_HORI_ACK   {0x01, 0x20, 0x00, 0x09, 0x00, 0x04, 0x20, 0x3A, 0x00, 0x00, 0x00, 0x80, 0x00}',
             '#define PAD_GIP_NEEDS_HORI_ACK(v, p) (((v) == 0x0F0D && (p) == 0x0067) || ((v) == 0x0E6F && (p) == 0x0165))',
             '#define PAD_IS_BOOT(i)  ((i)->bInterfaceClass == 0x03 && (i)->bInterfaceSubClass == 1 && ((i)->bInterfaceProtocol == 1 || (i)->bInterfaceProtocol == 2))',
             '#define PAD_IS_INPUT(i) ((i)->bNumEndpoints > 0 && ((i)->bInterfaceClass == 0x03 || PAD_XKIND(i) != PAD_X_NONE || PAD_IS_GIP(i)))'):
    if want not in ph:
        fail.append('padprofile.h: ' + want)
if 'PAD_GIP_NEEDS_PDP' in ph or 'PAD_GIP_PDP_' in ph:
    fail.append('padprofile.h: LED and auth still for PDP alone')

# ---- both drivers
pick, start = {}, {}
for name, src, h in (('menu', menu, 'modules/ds34usb/iop/ds34usb.h'), ('pademu', emu, 'modules/pademu/ds34usb.h')):
    if not re.search(r'\bu8 xkind;', rd(h)) or re.search(r'\bu8 x360;', rd(h)):
        fail.append(name + ': the pad does not keep which Xbox kind it is')
    pick[name] = body(src, 'static UsbInterfaceDescriptor *padInterface(int devId, UsbConfigDescriptor *config)\n{')
    if not pick[name]:
        fail.append(name + ': padInterface not found')
    start[name] = (between(src, '// build 171: what some GIP pads want', 'static u8 x360w_led[MAX_PADS][12] __attribute((aligned(4)));\n'),
                   body(src, 'static void x360_start(int pad)'))
    if not all(start[name]):
        fail.append(name + ': the GIP and Xbox 360 start code not found')
    nat = body(src, 'static int padNative(unsigned vid, unsigned pid)\n{')
    wants = ['pid == DS3_PID', 'pid == DS4_PID', 'pid == DS4_PID_SLIM'] + \
            (['#ifdef DS5_ENABLE\n                               || pid == DS5_PID\n#endif'] if name == 'menu'
             else ['vid == SONY_VID && (pid == GUITAR_HERO_PS3_PID || pid == ROCK_BAND_PS3_PID)'])
    if not nat or any(w not in nat for w in wants) or (name == 'menu' and 'SONY_VID' in nat):
        fail.append(name + ': padNative is not the pads it decodes itself')
    if 'device->idVendor != DS34_VID && device->idVendor != SONY_VID' in src:
        fail.append(name + ": Sony's other devices are still kept from the generic path")
    con = body(src, 'int usb_connect(int devId)\n{')
    for want, why in (('if (!padNative(device->idVendor, device->idProduct))\n        interface = padInterface(devId, config);',
                       'a pad it does not decode itself is read through its own interface'),
                      ('ds34pad[pad].xkind = PAD_XKIND(interface);', 'connect notes the Xbox kind'),
                      ('if (endpoint == NULL) {\n        usb_release(pad);\n        return 1;\n    }', 'no endpoint after the interface is no pad')):
        if want not in con:
            fail.append('%s: %s' % (name, why))
    if not re.search(r'\} else if \(!padNative\(device->idVendor, device->idProduct\)', con):
        fail.append(name + ': a device it does not decode itself is not GENERIC')
    ds4 = 'ds34pad[pad].type == DS4 || ds34pad[pad].type == DS5 ? NULL : interface' if name == 'menu' else 'ds34pad[pad].type == DS4 ? NULL : interface'
    if not re.search(r'endpoint = \(UsbEndpointDescriptor \*\)UsbGetDeviceStaticDescriptor\(devId, ' + re.escape(ds4) + r',\s*USB_DT_ENDPOINT\);', con):
        fail.append(name + ': the endpoints are walked from the pad\'s interface (a DS4 from the first endpoint, as before)')
    if con.find('interface = padInterface(devId, config);') > con.find('ds34pad[pad].gip = PAD_IS_GIP(interface);'):
        fail.append(name + ': GIP is judged on the first interface, not the pad\'s')
    cs = body(src, 'static void usb_config_set(int result, int count, void *arg)\n{')
    gen = cs[cs.index('== GENERIC) {'):] if '== GENERIC) {' in cs else ''
    gen = gen[:gen.index('return;')] if 'return;' in gen else ''
    if not (0 <= gen.find('gip_start(') < gen.find('x360_start(pad);') < gen.find('ds34pad[pad].status |= DS34USB_STATE_RUNNING;')):
        fail.append(name + ': an Xbox 360 pad or receiver is not started before it runs')
    # what it reads: an Xbox 360 pad's input only
    if name == 'menu':
        rr = body(src, 'static void genericReport(int pad)')
        f, use = rr.find('if (!PAD_X_IS_INPUT(ds34pad[pad].xkind, gen_buf[pad]))'), rr.find('ds34pad[pad].raw_len')
    else:
        rr = body(src, 'static void readReport(u8 *data, int pad_idx)\n{')
        f, use = rr.find('if (!PAD_X_IS_INPUT(pad->xkind, data))'), rr.find('padProfileDecode(')
    if f < 0 or f > use:
        fail.append(name + ": an Xbox 360 pad's LED report is read as input")
if pick.get('menu') and pick.get('pademu') and pick['menu'] != pick['pademu']:
    fail.append('padInterface differs between the menu and PADEMU')
if start.get('menu') and start.get('pademu') and start['menu'] != start['pademu']:
    fail.append('the GIP and Xbox 360 start code differs between the menu and PADEMU')
pr = body(menu, 'static int padProbe(int devId, int learning)\n{')
for want, why in (('intf = padInterface(devId, config);', "the probe judges the pad's own interface"),
                  ('if (padNative(device->idVendor, device->idProduct))\n        return 1;', 'the pads it decodes itself'),
                  ('if (PAD_IS_BOOT(intf))', 'a boot keyboard or mouse is still named'), ('else if (PAD_IS_INPUT(intf))', 'HID, Xbox, GIP')):
    if want not in pr:
        fail.append('padProbe: ' + why)
if 'config->bLength);\n        if (intf->' in pr or 'SEEN_SONY)' in pr:
    fail.append('padProbe: still judges the first interface, or still turns Sony devices away')

# ---- the setup screen
seen = body(gui, 'static int padSetupSeen(')
if "b[14] == 0x5D && b[15] == 0x81 ? 3" not in seen or "b[9] == 0x58 && b[14] == 0x42 ? 4" not in seen or \
        "b[14] == 0x5D && b[15] == 0x01 ? 1" not in seen or "b[14] == 0x47 && b[15] == 0xD0 ? 2" not in seen:
    fail.append('gui.c: the screen does not know the receiver or an original Xbox pad')
xtext = body(gui, 'static int padSetupXInputText(char *text, int size, unsigned vid, unsigned pid, int kind)\n{')
if 'if (kind == 4)' not in xtext or 'if (kind == 3)' not in xtext:
    fail.append('gui.c: no layout for the receiver or an original Xbox pad')

# ---- on the PC
HARNESS = r"""
#include <stdio.h>
#include <string.h>
typedef unsigned char u8;
typedef unsigned short u16;
#define USB_DT_INTERFACE 4
#define USB_DT_ENDPOINT  5
typedef struct { u8 bLength, bDescriptorType; u16 wTotalLength; u8 bNumInterfaces, bConfigurationValue, iConfiguration, bmAttributes, maxPower; } UsbConfigDescriptor;
typedef struct { u8 bLength, bDescriptorType, bInterfaceNumber, bAlternateSetting, bNumEndpoints, bInterfaceClass, bInterfaceSubClass, bInterfaceProtocol, iInterface; } UsbInterfaceDescriptor;
static const u8 *dev;
static int devLen;
/* as usbd: the next descriptor of the type after data (from the device's first when data is NULL), NULL past the end */
static void *UsbGetDeviceStaticDescriptor(int devId, void *data, u8 type)
{
    const u8 *p = data ? (const u8 *)data + ((const u8 *)data)[0] : dev;
    (void)devId;
    while (p + 2 <= dev + devLen && p[0] >= 2) {
        if (p[1] == type)
            return (void *)p;
        p += p[0];
    }
    return NULL;
}
%(macros)s
%(pick)s
%(cases)s
int main(void)
{
    int k, bad = 0;
    for (k = 0; k < (int)(sizeof(cases) / sizeof(cases[0])); k++) {
        UsbInterfaceDescriptor *i;
        const u8 *ep;
        dev = cases[k].bytes;
        devLen = cases[k].len;
        i = padInterface(1, (UsbConfigDescriptor *)(dev + 18));
        ep = UsbGetDeviceStaticDescriptor(1, i, USB_DT_ENDPOINT);
        if (i->bDescriptorType != USB_DT_INTERFACE || i->bInterfaceNumber != cases[k].intf || PAD_IS_INPUT(i) != cases[k].input ||
            PAD_IS_BOOT(i) != cases[k].boot || (int)PAD_XKIND(i) != cases[k].xkind || (cases[k].ep && (ep == NULL || ep[2] != cases[k].ep))) {
            printf("%%s: interface %%d (class %%02X), endpoint %%02X\n", cases[k].name, i->bInterfaceNumber, i->bInterfaceClass, ep ? ep[2] : 0);
            bad = 1;
        }
    }
    return bad;
}
"""

START = r"""
#include <stdio.h>
#include <string.h>
typedef unsigned char u8;
typedef unsigned short u16;
#define MAX_PADS 2
#define USB_DIR_IN 0x80
#define USB_TYPE_VENDOR 0x40
#define USB_RECIP_INTERFACE 0x01
static u8 sent[16][16];
static int sentLen[16], sentEp[16], nsent, ctl[4][6], nctl;
static int UsbInterruptTransfer(int ep, void *buf, int len, void *cb, void *arg)
{
    (void)cb; (void)arg;
    if (nsent < 16 && len <= 16) { memcpy(sent[nsent], buf, len); sentLen[nsent] = len; sentEp[nsent] = ep; }
    nsent++;
    return 0;
}
static int UsbControlTransfer(int ep, int type, int req, int value, int index, int len, void *buf, void *cb, void *arg)
{
    (void)buf; (void)cb; (void)arg;
    if (nctl < 4) { ctl[nctl][0] = ep; ctl[nctl][1] = type; ctl[nctl][2] = req; ctl[nctl][3] = value; ctl[nctl][4] = index; ctl[nctl][5] = len; }
    nctl++;
    return 0;
}
static void DelayThread(int us) { (void)us; }
static struct { int controlEndp, outEndp; u8 xkind; } ds34pad[MAX_PADS];
%(macros)s
static u8 gip_power_on[] __attribute((aligned(4))) = PAD_GIP_POWER_ON;
%(block)s
%(x360)s
static const u8 POWER[] = PAD_GIP_POWER_ON, S[] = PAD_GIP_S_INIT, LED[] = PAD_GIP_LED, AUTH[] = PAD_GIP_AUTH, ACK[] = PAD_GIP_HORI_ACK,
                ON[] = PAD_GIP_RUMBLE_ON, OFF[] = PAD_GIP_RUMBLE_OFF;
static int expect(const char *name, const u8 *const *want, const int *len, int n)
{
    int k, j;
    if (nsent != n) { printf("%%s: %%d packets, wanted %%d\n", name, nsent, n); return 1; }
    for (k = 0; k < n; k++) {
        if (sentLen[k] != len[k] || sentEp[k] != 7 || sent[k][2] != k) { printf("%%s: packet %%d (length %%d, sequence %%d)\n", name, k, sentLen[k], sent[k][2]); return 1; }
        for (j = 0; j < len[k]; j++)
            if (j != 2 && sent[k][j] != want[k][j]) { printf("%%s: packet %%d byte %%d\n", name, k, j); return 1; }
    }
    return 0;
}
int main(void)
{
    int bad = 0, k;
    /* GIP, as xpad sends it: the identity acknowledgement first for those that need it, power-on, the One S second power
       packet, every pad's LED and auth done, PowerA's rumble; each with the next sequence number from 0 */
    { const u8 *w[] = {ACK, POWER, LED, AUTH}; const int l[] = {sizeof(ACK), sizeof(POWER), sizeof(LED), sizeof(AUTH)};
      nsent = 0; gip_start(7, 0x0F0D, 0x0067); bad |= expect("HORIPAD ONE", w, l, 4);
      nsent = 0; gip_start(7, 0x0E6F, 0x0165); bad |= expect("PDP Titanfall 2", w, l, 4);
      nsent = 0; gip_start(7, 0x0F0D, 0x0067); bad |= expect("again, from 0", w, l, 4); }
    { const u8 *w[] = {POWER, S, LED, AUTH}; const int l[] = {sizeof(POWER), sizeof(S), sizeof(LED), sizeof(AUTH)};
      nsent = 0; gip_start(7, 0x045E, 0x02EA); bad |= expect("One S", w, l, 4); }
    { const u8 *w[] = {POWER, LED, AUTH, ON, OFF}; const int l[] = {sizeof(POWER), sizeof(LED), sizeof(AUTH), sizeof(ON), sizeof(OFF)};
      nsent = 0; gip_start(7, 0x24C6, 0x541A); bad |= expect("PowerA", w, l, 5); }
    { const u8 *w[] = {POWER, LED, AUTH}; const int l[] = {sizeof(POWER), sizeof(LED), sizeof(AUTH)};
      nsent = 0; gip_start(7, 0x2DC8, 0x201E); bad |= expect("8BitDo", w, l, 3);
      nsent = 0; gip_start(7, 0x0E6F, 0x02A4); bad |= expect("PDP wired", w, l, 3); }
    /* a wired 360 pad: asked the XInput question on its control pipe, then its ring lit at the port's player */
    for (k = 0; k < 2; k++) {
        ds34pad[k].controlEndp = 3; ds34pad[k].outEndp = 9; ds34pad[k].xkind = PAD_X_360;
        nsent = nctl = 0;
        x360_start(k);
        if (nctl != 1 || ctl[0][0] != 3 || ctl[0][1] != 0xC1 || ctl[0][2] != 1 || ctl[0][3] != 0x100 || ctl[0][4] != 0 || ctl[0][5] != 20 ||
            nsent != 1 || sentEp[0] != 9 || sentLen[0] != 3 || sent[0][0] != 1 || sent[0][1] != 3 || sent[0][2] != 2 + k) { printf("360 pad %%d\n", k); bad = 1; }
    }
    ds34pad[0].outEndp = -1; nsent = nctl = 0; x360_start(0);
    if (nctl != 1 || nsent != 0) { printf("360 pad with no out endpoint\n"); bad = 1; }
    /* the receiver: each pad asked to say it is there, then its LED */
    for (k = 0; k < 2; k++) {
        ds34pad[k].outEndp = 9; ds34pad[k].xkind = PAD_X_360W;
        nsent = nctl = 0;
        x360_start(k);
        if (nctl != 0 || nsent != 2 || sentLen[0] != 12 || sent[0][0] != 0x08 || sent[0][3] != 0xC0 || sentLen[1] != 12 ||
            sent[1][2] != 0x08 || sent[1][3] != 0x42 + k) { printf("receiver %%d\n", k); bad = 1; }
    }
    /* an original Xbox pad and anything else: nothing */
    ds34pad[0].xkind = PAD_X_OG; nsent = nctl = 0; x360_start(0);
    ds34pad[0].xkind = PAD_X_NONE; x360_start(0);
    if (nsent || nctl) { printf("an OG pad was sent something\n"); bad = 1; }
    /* the report filter */
    {
        static const u8 in360[20] = {0x00, 0x14, 0x01}, led360[3] = {0x01, 0x03, 0x0E}, rum360[3] = {0x03, 0x03, 0x00};
        static const u8 inW[29] = {0x00, 0x01, 0x00, 0xF0, 0x00, 0x13, 0x10}, there[29] = {0x08, 0x80}, gone[29] = {0x08, 0x00},
                        newsW[29] = {0x00, 0x0F, 0x00, 0xF0, 0xF0, 0xCC};
        static const u8 og[20] = {0x00, 0x14, 0x01}, hid[8] = {0x01, 0x80, 0x80};
        if (!PAD_X_IS_INPUT(PAD_X_360, in360) || PAD_X_IS_INPUT(PAD_X_360, led360) || PAD_X_IS_INPUT(PAD_X_360, rum360) ||
            !PAD_X_IS_INPUT(PAD_X_360W, inW) || PAD_X_IS_INPUT(PAD_X_360W, there) || PAD_X_IS_INPUT(PAD_X_360W, gone) ||
            PAD_X_IS_INPUT(PAD_X_360W, newsW) || !PAD_X_IS_INPUT(PAD_X_OG, og) || !PAD_X_IS_INPUT(PAD_X_NONE, hid)) { printf("filter\n"); bad = 1; }
    }
    return bad;
}
"""

LAYOUT = r"""
#include <stdio.h>
#include <string.h>
#include "src/padfile.c"
%s
static unsigned short held(pad_def_t *d, const unsigned char *r, int n, unsigned char *ax)
{
    unsigned short b;
    padTranslate(d, r, n, &b, ax);
    return (unsigned short)~b;
}
int main(void)
{
    char text[2048], err[96];
    pad_def_t d;
    unsigned char ax[4], r[32];
    int n;
    /* the receiver: a pad's state is 00 01 00 F0, then its 360 report from byte 4 (00 13, the d-pad, START, BACK, the stick
       presses; LB RB guide - A B X Y; LT; RT; the sticks 16 bits each) */
    n = padSetupXInputText(text, sizeof(text), 0x045E, 0x0719, 3);
    if (padDefParse(text, n, 0x045E, 0x0719, &d, err, sizeof(err)) != 0) { printf("parse 3: %%s\n", err); return 1; }
    if (d.offset != 4 || !(d.flags & PAD_F_AXES_SIGNED)) return 2;
    memset(r, 0, sizeof(r)); r[1] = 0x01; r[3] = 0xF0; r[5] = 0x13;
    if (held(&d, r, 29, ax) || ax[0] != 128 || ax[1] != 128 || ax[2] != 128 || ax[3] != 128) { printf("receiver rest\n"); return 3; }
    r[6] = 0x01 | 0x10;           /* up, START */
    r[7] = 0x10 | 0x02;           /* A, RB */
    r[8] = 0xFF;                  /* LT */
    r[10] = 0xFF; r[11] = 0x7F;   /* left stick right */
    r[16] = 0xFF; r[17] = 0x7F;   /* right stick up */
    if (held(&d, r, 29, ax) != (1u << PAD_B_UP | 1u << PAD_B_START | 1u << PAD_B_CROSS | 1u << PAD_B_R1 | 1u << PAD_B_L2) ||
        ax[PAD_AX_LX] < 253 || ax[PAD_AX_RY] > 2 || ax[PAD_AX_LY] != 128) { printf("receiver held %%d %%d\n", ax[PAD_AX_LX], ax[PAD_AX_RY]); return 4; }
    /* an original Xbox pad: 00 14, the d-pad START BACK and the stick presses, 00, A B X Y black white LT RT a byte each, the
       sticks 16 bits each, up positive */
    n = padSetupXInputText(text, sizeof(text), 0x045E, 0x0289, 4);
    if (padDefParse(text, n, 0x045E, 0x0289, &d, err, sizeof(err)) != 0) { printf("parse 4: %%s\n", err); return 5; }
    if (d.offset || !(d.flags & PAD_F_AXES_SIGNED)) return 6;
    memset(r, 0, sizeof(r)); r[1] = 0x14;
    if (held(&d, r, 20, ax) || ax[0] != 128 || ax[1] != 128 || ax[2] != 128 || ax[3] != 128) { printf("OG rest\n"); return 7; }
    r[2] = 0x08 | 0x20 | 0x40;    /* right, BACK, L3 */
    r[4] = 0xFF;                  /* A, all the way */
    r[7] = 0x90;                  /* Y, past half */
    r[9] = 0xC0;                  /* white */
    r[11] = 0xFF;                 /* RT */
    r[14] = 0xFF; r[15] = 0x7F;   /* left stick up */
    r[16] = 0x00; r[17] = 0x80;   /* right stick left */
    if (held(&d, r, 20, ax) != (1u << PAD_B_RIGHT | 1u << PAD_B_SELECT | 1u << PAD_B_L3 | 1u << PAD_B_CROSS | 1u << PAD_B_TRIANGLE |
                                1u << PAD_B_L1 | 1u << PAD_B_R2) || ax[PAD_AX_LY] > 2 || ax[PAD_AX_RX] > 2 || ax[PAD_AX_LX] != 128) {
        printf("OG held %%d %%d\n", ax[PAD_AX_LY], ax[PAD_AX_RX]); return 8; }
    r[7] = 0x40;                  /* Y, under half */
    r[8] = 0xFF; r[9] = 0;        /* black, not white */
    if ((held(&d, r, 20, ax) & (1u << PAD_B_TRIANGLE | 1u << PAD_B_L1)) || !(held(&d, r, 20, ax) & (1u << PAD_B_R1))) return 9;
    /* the others are as they were */
    n = padSetupXInputText(text, sizeof(text), 0x045E, 0x028E, 1);
    if (!strstr(text, "cross=b3.4") || strstr(text, "offset")) return 10;
    n = padSetupXInputText(text, sizeof(text), 0x2DC8, 0x201E, 2);
    if (!strstr(text, "cross=b4.4")) return 11;
    printf("layouts OK\n");
    return 0;
}
"""


def desc(kind, *rest):
    return bytes([2 + len(rest), kind, *rest])


def intf(num, alt, eps, cls, sub, proto):
    return desc(4, num, alt, eps, cls, sub, proto, 0)


def ep(addr, attr, size=64):
    return desc(5, addr, attr, size & 0xFF, size >> 8, 1 if attr == 3 else 4)


def device(vid, pid, *parts):
    cfg = b''.join(parts)
    total = 9 + len(cfg)
    n = len({p[2] for p in parts if len(p) > 2 and p[1] == 4})
    head = desc(1, 0x00, 0x02, 0, 0, 0, 64, vid & 0xFF, vid >> 8, pid & 0xFF, pid >> 8, 0, 1, 1, 2, 3, 1)
    return head + desc(2, total & 0xFF, total >> 8, n, 1, 0, 0x80, 250) + cfg


HID = desc(0x21, 0x11, 0x01, 0, 1, 0x22, 0x60, 0x00)
X360 = desc(0x21, 0x10, 0x01, 0x01, 0x24, 0x81, 0x14, 0x03, 0x00, 0x03, 0x13, 0x02, 0x00, 0x03, 0x00)
audio = (intf(0, 0, 0, 0x01, 0x01, 0x00) + desc(0x24, 0x01, 0x00, 0x01, 0x47, 0x00, 0x02, 0x01, 0x02) +
         intf(1, 0, 0, 0x01, 0x02, 0x00) + intf(1, 1, 1, 0x01, 0x02, 0x00) + desc(0x24, 0x01, 0x01, 0x01, 0x01, 0x00) +
         desc(5, 0x01, 0x09, 0x84, 0x00, 1, 0, 0) + desc(0x25, 0x01, 0x00, 0x00, 0x00, 0x00) +
         intf(2, 0, 0, 0x01, 0x02, 0x00) + intf(2, 1, 1, 0x01, 0x02, 0x00) + desc(5, 0x82, 0x05, 0x44, 0x00, 1, 0, 0))
receiver = b''.join(intf(2 * k, 0, 2, 0xFF, 0x5D, 0x81) + X360 + ep(0x81 + 2 * k, 3, 32) + ep(0x01 + 2 * k, 3, 32) +
                    intf(2 * k + 1, 0, 1, 0xFF, 0x5D, 0x82) + X360 + ep(0x82 + 2 * k, 3, 32) for k in range(4))
NONE, X_360, X_360W, X_OG = 0, 1, 2, 3
cases = [  # name, bytes, the interface taken, input, boot, Xbox kind, its first endpoint
    ('HORI Alpha, PS4 mode (audio, then the pad)', device(0x0F0D, 0x011C, audio, intf(3, 0, 2, 0x03, 0x00, 0x00), HID, ep(0x84, 3), ep(0x03, 3)),
     3, 1, 0, NONE, 0x84),
    ('HORI Alpha, PC mode (XInput, then its security interface)',
     device(0x0F0D, 0x01FB, intf(0, 0, 2, 0xFF, 0x5D, 0x01), X360, ep(0x81, 3, 32), ep(0x02, 3, 32), intf(1, 0, 0, 0xFF, 0xFD, 0x13),
            desc(0x41, 0x00, 0x01, 0x01, 0x03)), 0, 1, 0, X_360, 0x81),
    ('a keyboard with a media-key interface', device(0x046D, 0xC31C, intf(0, 0, 1, 0x03, 0x01, 0x01), HID, ep(0x81, 3, 8),
                                                     intf(1, 0, 1, 0x03, 0x00, 0x00), HID, ep(0x82, 3, 8)), 0, 1, 1, NONE, 0x81),
    ('a mouse', device(0x046D, 0xC077, intf(0, 0, 1, 0x03, 0x01, 0x02), HID, ep(0x81, 3, 4)), 0, 1, 1, NONE, 0x81),
    ('a headset with no buttons', device(0x1B3F, 0x2008, audio), 0, 0, 0, NONE, 0),
    ('a HID pad (the ShanWan clone, 8BitDo in D-input)', device(0x2563, 0x0575, intf(0, 0, 2, 0x03, 0x00, 0x00), HID, ep(0x81, 3), ep(0x02, 3)),
     0, 1, 0, NONE, 0x81),
    ('an Xbox One pad (GIP)', device(0x045E, 0x02EA, intf(0, 0, 2, 0xFF, 0x47, 0xD0), ep(0x02, 3), ep(0x82, 3), intf(1, 0, 0, 0xFF, 0x47, 0xD0)),
     0, 1, 0, NONE, 0x02),
    ('audio named by an association first, then the pad', device(0x0F0D, 0x0184, desc(0x0B, 0, 3, 0x01, 0x00, 0x20, 0), audio,
                                                                 intf(3, 0, 2, 0x03, 0x00, 0x00), HID, ep(0x84, 3), ep(0x03, 3)), 3, 1, 0, NONE, 0x84),
    ('a DualSense (audio, then the pad)', device(0x054C, 0x0CE6, audio, intf(3, 0, 2, 0x03, 0x00, 0x00), HID, ep(0x84, 3), ep(0x03, 3)),
     3, 1, 0, NONE, 0x84),
    ('an original Xbox pad (XID)', device(0x045E, 0x0289, intf(0, 0, 2, 0x58, 0x42, 0x00), ep(0x81, 3, 32), ep(0x02, 3, 32)), 0, 1, 0, X_OG, 0x81),
    ('the Xbox 360 wireless receiver (a pad and a headset interface each, four times)', device(0x045E, 0x0719, receiver), 0, 1, 0, X_360W, 0x81),
    ('a 360 headset interface alone is not a pad', device(0x045E, 0x0719, intf(1, 0, 1, 0xFF, 0x5D, 0x82), X360, ep(0x82, 3, 32)), 1, 0, 0, NONE, 0),
]


def macros_of(text):
    out = []
    for l in text.split('\n'):
        if re.match(r'#define PAD_(IS_|XKIND|X_IS_INPUT|X360|GIP_)', l) or l.startswith('enum { PAD_X_NONE'):
            out.append(l)
    return '\n'.join(out)


def run_c(name, code, flags=()):
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        (td / 'c.c').write_text(code)
        r = subprocess.run([cc, '-Wall', '-Wextra', '-Werror', *flags, str(td / 'c.c'), '-o', str(td / 'c.exe')], capture_output=True, text=True)
        if r.returncode:
            fail.append('the %s check must build on the PC: %s' % (name, r.stderr[-1500:]))
            return
        r = subprocess.run([str(td / 'c.exe')], capture_output=True, text=True)
        if r.returncode:
            fail.append('the %s check failed (%d): %s' % (name, r.returncode, r.stdout[-1500:]))


cc = shutil.which('gcc') or shutil.which('cc')
if cc and not fail:
    macros = macros_of(ph)
    rows = []
    for name, b, n, inp, boot, x, e in cases:
        rows.append('{"%s", %d, {%s}, %d, %d, %d, %d, 0x%02X}' % (name, len(b), ', '.join('0x%02X' % c for c in b), n, inp, boot, x, e))
    case_c = ('static const struct { const char *name; int len; u8 bytes[400]; int intf, input, boot, xkind, ep; } cases[] = {\n    ' +
              ',\n    '.join(rows) + '\n};')
    run_c('interface', HARNESS % {'macros': macros, 'pick': pick['menu'], 'cases': case_c})
    run_c('start packet', START % {'macros': macros, 'block': start['menu'][0], 'x360': start['menu'][1]})
    run_c('setup layout', LAYOUT % xtext, ('-I', str(root)))
elif not cc:
    print('build174: no host C compiler, the compiled check is skipped')

if fail:
    print('\n'.join('FAIL: ' + f for f in fail))
    sys.exit(1)
print('build174: pads behind a headset jack, Xbox 360 pads asked and lit, the receiver and original Xbox pads, GIP as xpad starts it, '
      "Sony's other devices set up like any pad OK")
