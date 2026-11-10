"""Build 155: BIBLE a060790 carried (signed by akilluminati47 on 11/07), the one-folder install on in every build, and f5705eb
(builds 143 to 154) known as an older BIBLE so Manage offers the update.

Static checks on the patched tree and on elf/bible."""
import hashlib
import os
import sys
from pathlib import Path

root = Path(os.environ.get('RIPTOPL_DIR', '.'))
here = Path(__file__).resolve().parents[1]
boot = (root / 'src/ripps2boot.c').read_text(encoding='utf-8').replace('\r\n', '\n')
mk = (root / 'Makefile').read_text(encoding='utf-8').replace('\r\n', '\n')
readme = (here / 'bible' / 'README.md').read_text(encoding='utf-8')
fail = []

# ---- the four signed files: the carried BIBLE's plain ELF plus the 148-byte KELF wrapper (build 163: 7671a5d's, in a060790's place)
signed = {'SYSTEM.XLF': ('24d9338cf9b9841c6c7cc4bd6cd068b39cd71a697c990b29bebc36e038e64066', 116660),
          'MMCE/SYSTEM.XLF': ('5e4810b94574c092e53c737a8e6a10afc26ea208eec126d3e0c26f0c91628444', 169492),
          'MX4SIO/SYSTEM.XLF': ('a0e09ff65138d5ddeeb712f16cc583b5dc9bd987527ecff9e7e59669903c73c6', 166836),
          'HSYSTEM.XLF': ('64be4b7e3a801dc801979c3fd3bd6c637374db50cf24ece19585678d4fc65371', 160180)}
for name, (want, plain) in signed.items():
    d = (here / 'bible' / name).read_bytes()
    if hashlib.sha256(d).hexdigest() != want:
        fail.append('elf/bible/%s is the BIBLE carried (build 163: 7671a5d, signed 11/09)' % name)
    if len(d) != plain + 148:
        fail.append('elf/bible/%s is its plain ELF (%d) plus 148 bytes' % (name, plain))
    if want not in readme:
        fail.append('elf/bible/README.md lists %s\'s SHA-256' % name)
if 'a060790' not in readme or 'B?EXEC-SYSTEM' not in readme:
    fail.append('elf/bible/README.md names the commit and the one folder')

# ---- the one-folder install, on unless the build turns it off
if 'ifneq ($(RIPPS2_BIBLE_ONE_FOLDER),0)\n  EE_CFLAGS += -DRIPPS2_BIBLE_ONE_FOLDER=1' not in mk:
    fail.append('Makefile: RIPPS2_BIBLE_ONE_FOLDER is on by default (=0 turns it off)')

# ---- f5705eb is an older build now, told by size and CRC; a060790's plain ELFs are known too
older = boot[boot.index('} blBibleOlder[] = {'):boot.index('};', boot.index('} blBibleOlder[] = {'))]
for want in ('{169576, 0xA690AAE8u, "MMCE"}', '{166840, 0x7CF44EA7u, "MX4SIO"}', '{116584, 0x5AAC1709u, "memory card"}'):
    if want not in older:
        fail.append('blBibleOlder has %s (f5705eb)' % want)
plain = boot[boot.index('} blBiblePlain[] = {'):boot.index('};', boot.index('} blBiblePlain[] = {'))]
for want in ('{169572, 0xFB4EA6A7u, "MMCE"}', '{166804, 0x0366135Fu, "MX4SIO"}', '{116596, 0x9A125C91u, "memory card"}',
             '{160180, 0xB0D7C11Au, "HDD"}'):
    if want not in plain:
        fail.append('blBiblePlain has %s (a060790)' % want)

print('\n'.join(fail) or 'build155: BIBLE a060790 carried, one folder on, f5705eb older OK')
sys.exit(1 if fail else 0)
