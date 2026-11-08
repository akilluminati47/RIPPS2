"""Build 158 (the user, 11/08): the About page says what RIPPS2 supports and credits who built it with us; Manage's Power-on Wait
gains 500 ms and takes a typed wait.

- About: the opening says RIPPS2 supports Neutrino, POPSTARTER and Ember from your drives (it carries none of them), the testers
  gain Berion and Warksmith, and a BUILT WITH section names Warksmith's UDPFS libraries and in-game return.
- Manage: Power-on Wait steps 0, 500 (PS2BBL Extended's floor), 1000, 2000, 3000, 6000 and 10000 ms with Left and Right; the
  confirm button types any wait. Up to seven digits are kept as typed, a longer number becomes 9999999 ms, and a typed wait
  shows with its unit.

Static checks on the patched tree."""
import os
import sys
from pathlib import Path

root = Path(os.environ.get('RIPTOPL_DIR', '.'))
rd = lambda p: (root / p).read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n')
about, boot = rd('src/ripps2about.c'), rd('src/ripps2boot.c')
fail = []

# ---- About
for want, why in (('N_("supporting Neutrino, POPSTARTER and Ember from your drives,")', 'the opening says what RIPPS2 supports'),
                  ('{\'H\', N_("BUILT WITH")}', 'a BUILT WITH section'),
                  ('{\'T\', "Warksmith"}', 'Warksmith built with us'),
                  ('N_("UDPFS game libraries and the in-game return")', 'what Warksmith built'),
                  ('{\'T\', "Berion - Warksmith"}', 'Berion and Warksmith among the testers')):
    if want not in about:
        fail.append('ripps2about.c: ' + why)
if "as its second game core" in about:
    fail.append('ripps2about.c: no line says RIPPS2 carries Neutrino as a core of its own')

# ---- Manage's Power-on Wait
if '{"KEY_READ_WAIT_TIME", N_("Power-on Wait"), 7, {"0", "500", "1000", "2000", "3000", "6000", "10000"}' not in boot:
    fail.append('ripps2boot.c: Power-on Wait steps through 0, 500 and the usual waits')
a = boot.find('action == RIPPS2_PAGE_CHOOSE) { // build 158: any wait, typed')
typed = boot[a:boot.find('continue;', a)] if a >= 0 else ''
for want, why in (('diaShowKeyb(text, sizeof(text), 0, _t("Power-on Wait (ms)"))', 'the keyboard asks for the wait'),
                  ('if (digits > 7)', 'more than seven digits is caught'),
                  ('"9999999"', 'and becomes 9999999 ms')):
    if want not in typed:
        fail.append('ripps2boot.c: ' + why)
if '_t("TYPE A WAIT")' not in boot or 'rows[n].steps = 2;' not in boot[boot.find('_t("TYPE A WAIT")') - 400:boot.find('_t("TYPE A WAIT")') + 200]:
    fail.append('ripps2boot.c: Power-on Wait steps with Left and Right and types with the confirm button')
if '"%d ms", atoi(val)' not in boot:
    fail.append('ripps2boot.c: a typed wait shows with its unit')

print('\n'.join(fail) or 'build158: About credits and support line, Power-on Wait 500 ms and typed waits OK')
sys.exit(1 if fail else 0)
