"""Build 175 (Davor000, 12/20, on build 174: the HORI Fighting Stick Alpha in PS4 mode, 0F0D:01FA, and PS5 mode, 0F0D:01F9,
is found now, past its headset's audio, but Set Up A USB Pad stays at "Found 0F0D:01FA: press a button on it" and no press
comes; PC mode works).

Windows and Linux ask every HID pad two things before they read it, on the pad's own interface: SET_IDLE 0, then its report
descriptor (GET_DESCRIPTOR, type 0x22, as long as the HID descriptor after the interface says). RIPPS2 asked neither, and a
licensed pad may wait for them. Both drivers now ask a HID pad found past other interfaces (no build before 174 read one);
the pads read before (a HID pad first of all, Sony's, Xbox ones) are asked nothing, as before. The report descriptor is
asked only once SET_IDLE is answered: a pad may refuse SET_IDLE, and usbd drops what was queued behind a refusal.

Static checks on both drivers, then on the PC: what connect notes over descriptor sets (the stick's three modes, a DualSense,
pads that worked before, a keyboard), and what is sent, in order, refused or not."""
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


ph = rd('modules/pademu/padprofile.h')
menu, emu = rd('modules/ds34usb/iop/ds34usb.c'), rd('modules/pademu/ds34usb.c')

# ---- padprofile.h
for want in ('#define PAD_HID_DT        0x21', '#define PAD_HID_DT_REPORT 0x22', '#define PAD_HID_DESC_MAX  512', '#define PAD_HID_NONE      0xFF'):
    if want not in ph:
        fail.append('padprofile.h: ' + want)

# ---- both drivers
block, pick = {}, {}
for name, src, h in (('menu', menu, 'modules/ds34usb/iop/ds34usb.h'), ('pademu', emu, 'modules/pademu/ds34usb.h')):
    hdr = rd(h)
    if not re.search(r'\bu8 hid_intf;', hdr) or not re.search(r'\bu16 hid_len;', hdr):
        fail.append(name + ': the pad does not keep its HID interface and report descriptor length')
    a = src.find('/* RIPPS2 build 175 (Davor000')
    b = src.find('static void hid_start(int pad)')
    block[name] = src[a:src.index('\n}\n', b) + 3] if 0 <= a < b else ''
    if not block[name]:
        fail.append(name + ': the HID start code not found')
    pick[name] = body(src, 'static UsbInterfaceDescriptor *padInterface(int devId, UsbConfigDescriptor *config)\n{')
    if block[name] and src.find('static void x360_start(int pad)') > a:
        fail.append(name + ': the HID start code comes before ds34pad is known')
    hs = body(src, 'static void hid_start(int pad)')
    ask = body(src, 'static void hid_desc_ask(int result, int count, void *arg)\n{')
    if 'USB_REQ_SET_IDLE, 0, ds34pad[pad].hid_intf, 0, NULL,\n                           hid_desc_ask, (void *)pad);' not in hs or 'USB_REQ_GET_DESCRIPTOR' in hs:
        fail.append(name + ': hid_start does not send SET_IDLE alone, with the report descriptor asked when it is answered')
    if 'USB_REQ_GET_DESCRIPTOR, PAD_HID_DT_REPORT << 8' not in ask or 'ds34pad[pad].controlEndp < 0' not in ask:
        fail.append(name + ': hid_desc_ask does not ask the report descriptor, or asks a pad that has gone')
    con = body(src, 'int usb_connect(int devId)\n{')
    p, x, s = (con.find('interface = padInterface(devId, config);'), con.find('ds34pad[pad].xkind = PAD_XKIND(interface);'),
               con.find('hidStartOf(pad, config, interface);'))
    if not (0 <= p < x < s) or con.count('hidStartOf(') != 1:
        fail.append(name + ': connect does not note the HID interface the pad is read through')
    cs = body(src, 'static void usb_config_set(int result, int count, void *arg)\n{')
    gen = cs[cs.index('== GENERIC) {'):] if '== GENERIC) {' in cs else ''
    gen = gen[:gen.index('return;')] if 'return;' in gen else ''
    if cs.count('hid_start(pad);') != 1 or not (0 <= gen.find('DS3USB_init(pad);') < gen.find('hid_start(pad);') < gen.find('gip_start(') <
                                                gen.find('ds34pad[pad].status |= DS34USB_STATE_RUNNING;')):
        fail.append(name + ': a generic pad is not asked, after an init=ds3 packet and before it runs')
if block.get('menu') and block.get('pademu') and block['menu'] != block['pademu']:
    fail.append('the HID start code differs between the menu and PADEMU')

# ---- on the PC
HARNESS = r"""
#include <stdio.h>
#include <string.h>
typedef unsigned char u8;
typedef unsigned short u16;
#define USB_DT_INTERFACE 4
#define USB_DT_ENDPOINT  5
#define USB_DIR_OUT 0
#define USB_DIR_IN 0x80
#define USB_TYPE_STANDARD 0x00
#define USB_TYPE_CLASS 0x20
#define USB_RECIP_INTERFACE 0x01
#define USB_REQ_GET_DESCRIPTOR 0x06
#define USB_REQ_SET_IDLE 0x0A
typedef struct { u8 bLength, bDescriptorType; u16 wTotalLength; u8 bNumInterfaces, bConfigurationValue, iConfiguration, bmAttributes, maxPower; } UsbConfigDescriptor;
typedef struct { u8 bLength, bDescriptorType, bInterfaceNumber, bAlternateSetting, bNumEndpoints, bInterfaceClass, bInterfaceSubClass, bInterfaceProtocol, iInterface; } UsbInterfaceDescriptor;
static const u8 *dev;
static int devLen;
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
typedef void (*done_cb)(int result, int count, void *arg);
static struct { int ep, type, req, value, index, len; void *buf; done_cb cb; void *arg; } sent[4];
static int nsent;
static int UsbControlTransfer(int ep, int type, int req, int value, int index, int len, void *buf, void *cb, void *arg)
{
    if (nsent < 4) { sent[nsent].ep = ep; sent[nsent].type = type; sent[nsent].req = req; sent[nsent].value = value; sent[nsent].index = index;
                     sent[nsent].len = len; sent[nsent].buf = buf; sent[nsent].cb = (done_cb)cb; sent[nsent].arg = arg; }
    nsent++;
    return 0;
}
static struct { int controlEndp; u8 hid_intf; u16 hid_len; } ds34pad[2];
%(macros)s
%(pick)s
%(block)s
%(cases)s
int main(void)
{
    int k, bad = 0;
    for (k = 0; k < (int)(sizeof(cases) / sizeof(cases[0])); k++) {
        UsbConfigDescriptor *config;
        int pad = k & 1, refuse;
        dev = cases[k].bytes;
        devLen = cases[k].len;
        config = (UsbConfigDescriptor *)(dev + 18);
        ds34pad[pad].hid_intf = 0x55;
        ds34pad[pad].hid_len = 0x5555;
        hidStartOf(pad, config, padInterface(1, config));
        if (ds34pad[pad].hid_intf != cases[k].intf || ds34pad[pad].hid_len != cases[k].desc) {
            printf("%%s: noted interface %%d, length %%d\n", cases[k].name, ds34pad[pad].hid_intf, ds34pad[pad].hid_len);
            bad = 1;
            continue;
        }
        for (refuse = 0; refuse < 2; refuse++) { /* SET_IDLE taken, then refused (4: usbd's stall): the descriptor is asked either way */
            ds34pad[pad].controlEndp = 3 + pad;
            nsent = 0;
            hid_start(pad);
            if (cases[k].intf == PAD_HID_NONE) {
                if (nsent) { printf("%%s: asked\n", cases[k].name); bad = 1; }
                continue;
            }
            if (nsent != 1 || sent[0].ep != 3 + pad || sent[0].type != 0x21 || sent[0].req != 0x0A || sent[0].value != 0 || sent[0].index != cases[k].intf ||
                sent[0].len != 0 || sent[0].cb == NULL || sent[0].arg != (void *)(long)pad) {
                printf("%%s: SET_IDLE\n", cases[k].name);
                bad = 1;
                continue;
            }
            sent[0].cb(refuse ? 4 : 0, 0, sent[0].arg);
            if (cases[k].ask == 0 ? nsent != 1 :
                (nsent != 2 || sent[1].ep != 3 + pad || sent[1].type != 0x81 || sent[1].req != 0x06 || sent[1].value != 0x2200 ||
                 sent[1].index != cases[k].intf || sent[1].len != cases[k].ask || sent[1].buf == NULL || sent[1].cb != NULL)) {
                printf("%%s: the report descriptor (%%d sent, length %%d)\n", cases[k].name, nsent, nsent > 1 ? sent[1].len : -1);
                bad = 1;
            }
        }
        /* the pad gone before SET_IDLE is answered: nothing more */
        if (cases[k].intf != PAD_HID_NONE) {
            nsent = 0;
            hid_start(pad);
            ds34pad[pad].controlEndp = -1;
            if (nsent == 1)
                sent[0].cb(0, 0, sent[0].arg);
            if (nsent != 1) { printf("%%s: a pad that went was asked\n", cases[k].name); bad = 1; }
        }
    }
    return bad;
}
"""


def desc(kind, *rest):
    return bytes([2 + len(rest), kind, *rest])


def intf(num, alt, eps, cls, sub, proto):
    return desc(4, num, alt, eps, cls, sub, proto, 0)


def ep(addr, attr, size=64):
    return desc(5, addr, attr, size & 0xFF, size >> 8, 1 if attr == 3 else 4)


def hid(length):
    return desc(0x21, 0x11, 0x01, 0, 1, 0x22, length & 0xFF, length >> 8)


def device(vid, pid, *parts):
    cfg = b''.join(parts)
    total = 9 + len(cfg)
    n = len({p[2] for p in parts if len(p) > 2 and p[1] == 4})
    head = desc(1, 0x00, 0x02, 0, 0, 0, 64, vid & 0xFF, vid >> 8, pid & 0xFF, pid >> 8, 0, 1, 1, 2, 3, 1)
    return head + desc(2, total & 0xFF, total >> 8, n, 1, 0, 0x80, 250) + cfg


X360 = desc(0x21, 0x10, 0x01, 0x01, 0x24, 0x81, 0x14, 0x03, 0x00, 0x03, 0x13, 0x02, 0x00, 0x03, 0x00)
audio = (intf(0, 0, 0, 0x01, 0x01, 0x00) + desc(0x24, 0x01, 0x00, 0x01, 0x47, 0x00, 0x02, 0x01, 0x02) +
         intf(1, 0, 0, 0x01, 0x02, 0x00) + intf(1, 1, 1, 0x01, 0x02, 0x00) + desc(0x24, 0x01, 0x01, 0x01, 0x01, 0x00) +
         desc(5, 0x01, 0x09, 0x84, 0x00, 1, 0, 0) + desc(0x25, 0x01, 0x00, 0x00, 0x00, 0x00) +
         intf(2, 0, 0, 0x01, 0x02, 0x00) + intf(2, 1, 1, 0x01, 0x02, 0x00) + desc(5, 0x82, 0x05, 0x44, 0x00, 1, 0, 0))
NONE = 0xFF
cases = [  # name, bytes, the interface noted, the report descriptor's length noted, the length asked
    ('HORI Alpha, PS4 mode (audio, then the pad)', device(0x0F0D, 0x01FA, audio, intf(3, 0, 2, 0x03, 0x00, 0x00), hid(0x1FB), ep(0x84, 3), ep(0x03, 3)),
     3, 0x1FB, 0x1FB),
    ('HORI Alpha, PS5 mode (an association, audio, then the pad)',
     device(0x0F0D, 0x01F9, desc(0x0B, 0, 3, 0x01, 0x00, 0x20, 0), audio, intf(3, 0, 2, 0x03, 0x00, 0x00), hid(0x111), ep(0x84, 3), ep(0x03, 3)),
     3, 0x111, 0x111),
    ('HORI Alpha, PC mode (XInput first)',
     device(0x0F0D, 0x01FB, intf(0, 0, 2, 0xFF, 0x5D, 0x01), X360, ep(0x81, 3, 32), ep(0x02, 3, 32), intf(1, 0, 0, 0xFF, 0xFD, 0x13),
            desc(0x41, 0x00, 0x01, 0x01, 0x03)), NONE, 0, 0),
    ('a DualSense (audio, then the pad)', device(0x054C, 0x0CE6, audio, intf(3, 0, 2, 0x03, 0x00, 0x00), hid(0x111), ep(0x84, 3), ep(0x03, 3)),
     3, 0x111, 0x111),
    ('a report descriptor past 512 bytes is asked for its first 512',
     device(0x0F0D, 0x01FA, audio, intf(3, 0, 2, 0x03, 0x00, 0x00), hid(0x300), ep(0x84, 3), ep(0x03, 3)), 3, 0x300, 512),
    ('a pad past audio with no HID descriptor: SET_IDLE alone',
     device(0x1234, 0x5678, audio, intf(3, 0, 1, 0x03, 0x00, 0x00), ep(0x84, 3)), 3, 0, 0),
    ('a HID pad first of all (worked before: asked nothing)', device(0x2563, 0x0575, intf(0, 0, 2, 0x03, 0x00, 0x00), hid(0x60), ep(0x81, 3), ep(0x02, 3)),
     NONE, 0, 0),
    ('a keyboard with a media-key interface', device(0x046D, 0xC31C, intf(0, 0, 1, 0x03, 0x01, 0x01), hid(0x41), ep(0x81, 3, 8),
                                                     intf(1, 0, 1, 0x03, 0x00, 0x00), hid(0x60), ep(0x82, 3, 8)), NONE, 0, 0),
    ('an Xbox One pad (GIP)', device(0x045E, 0x02EA, intf(0, 0, 2, 0xFF, 0x47, 0xD0), ep(0x02, 3), ep(0x82, 3), intf(1, 0, 0, 0xFF, 0x47, 0xD0)),
     NONE, 0, 0),
    ('an original Xbox pad past a hub-like vendor interface',
     device(0x045E, 0x0289, intf(0, 0, 0, 0xFF, 0x00, 0x00), intf(1, 0, 2, 0x58, 0x42, 0x00), ep(0x81, 3, 32), ep(0x02, 3, 32)), NONE, 0, 0),
]


def macros_of(text):
    out = []
    for l in text.split('\n'):
        if re.match(r'#define PAD_(IS_|XKIND|HID_)', l) or l.startswith('enum { PAD_X_NONE'):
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
    rows = []
    for name, b, n, dl, ask in cases:
        rows.append('{"%s", %d, {%s}, %d, %d, %d}' % (name, len(b), ', '.join('0x%02X' % c for c in b), n, dl, ask))
    case_c = ('static const struct { const char *name; int len; u8 bytes[400]; int intf, desc, ask; } cases[] = {\n    ' +
              ',\n    '.join(rows) + '\n};')
    # the drivers pass the port through usbd's void * argument as the IOP's 32-bit int
    run_c('HID start', HARNESS % {'macros': macros_of(ph), 'pick': pick['menu'], 'block': block['menu'], 'cases': case_c},
          ('-Wno-pointer-to-int-cast', '-Wno-int-to-pointer-cast'))
elif not cc:
    print('build175: no host C compiler, the compiled check is skipped')

if fail:
    print('\n'.join('FAIL: ' + f for f in fail))
    sys.exit(1)
print('build175: a HID pad found past other interfaces is asked SET_IDLE, then its report descriptor, as a PC asks it OK')
