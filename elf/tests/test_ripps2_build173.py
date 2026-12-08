"""Build 173: the internal HDD is parked before a game turns the console off (GabrielEleres's report, 12/06: the in-game
menu's power off made the drive's emergency-park sound).

oplShutdown(1) flushed the HDD's write cache and then cut DEV9's power, but the STANDBY IMMEDIATE meant to come between
(ATAD's DEV9 power-off callback, number 15) never went out: it was sent only for atad_devinfo.exists, which the in-game
ATAD never sets. It now keys on its own flag, set once atad_start() finds the drive ready. The exFAT (BDM ATA) path also
flushes the cache before its stop, as the APA path does.

Source checks only: the order is on the IOP, and only a console shows the drive parking."""
import os
import re
import sys
from pathlib import Path

root = Path(os.environ.get('RIPTOPL_DIR', '.'))
raw = lambda p: (root / p).read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n')
fail = []


def body(src, head):
    i = src.find(head)
    if i < 0:
        return ''
    return src[i:src.find('\n}\n', i) + 2]


atad = raw('modules/iopcore/cdvdman/atad.c')
cb = body(atad, 'static void ata_shutdown_cb(void)\n{')
start = body(atad, 'int atad_start(void)\n{')
if not cb or 'atad_devinfo.exists' in cb or not re.search(r'if \(ata_drive_ready\)\s*\n\s*ata_device_standby_immediate\(0\);', cb):
    fail.append('atad.c: ata_shutdown_cb sends STANDBY IMMEDIATE when the drive came up, not on atad_devinfo.exists')
if 'Dev9RegisterPowerOffHandler(15, &ata_shutdown_cb);' not in start:
    fail.append('atad.c: ata_shutdown_cb is still DEV9 power-off callback 15')
w = start.find('ata_wait_for_ready(5000)')
s = start.find('ata_drive_ready = 1;')
if w < 0 or s < w or s > start.find('out:'):
    fail.append('atad.c: atad_start sets ata_drive_ready only after the drive is ready, on the success path')
if len(re.findall(r'\bata_drive_ready\s*=\s*1', atad)) != 1:
    fail.append('atad.c: ata_drive_ready is set in one place')
if 'atad_devinfo.exists =' in atad or 'atad_devinfo.exists=' in atad:
    fail.append('atad.c: what games read through sceAtaInit() is left alone')

bdm = raw('modules/iopcore/cdvdman/device-bdm.c')
um = body(bdm, 'void DeviceUnmount(void)\n{')
if not re.search(r'#ifdef USE_BDM_ATA\n(?:\s*//.*\n)*\s*if \(g_bd != NULL && bdm_is_ata_driver_name\(g_bd->name\) && g_bd->flush != NULL\)\n\s*g_bd->flush\(g_bd\);\n#endif', um):
    fail.append('device-bdm.c: DeviceUnmount flushes the internal HDD (BDM ATA only)')

hdd = raw('modules/iopcore/cdvdman/device-hdd.c')
if 'sceAtaFlushCache(0);' not in body(hdd, 'void DeviceUnmount(void)\n{'):
    fail.append('device-hdd.c: DeviceUnmount still flushes the APA HDD')

cd = raw('modules/iopcore/cdvdman/cdvdman.c')
sd = body(cd, 'static void oplShutdown(int poff)\n{')
order = [sd.find(k) for k in ('DeviceLock();', 'DeviceUnmount();', 'DeviceStop();', 'Dev9CardStop();', 'sceCdPowerOff(&stat);')]
if min(order) < 0 or order != sorted(order):
    fail.append('cdvdman.c: oplShutdown locks, flushes, stops, parks (Dev9CardStop) and only then powers off')

dev9 = raw('modules/iopcore/cdvdman/dev9.c')
stop = body(dev9, 'void Dev9CardStop(void)\n{')
if not (0 <= stop.find('dev9_shutdown_cbs[idx]();') < stop.find('DEV9_REG(DEV9_R_POWER)')):
    fail.append('dev9.c: Dev9CardStop runs the power-off callbacks before it cuts DEV9 power')

if fail:
    print('\n'.join('FAIL: ' + f for f in fail))
    sys.exit(1)
print('build173: the in-game power off flushes and parks the internal HDD before DEV9 loses power OK')
