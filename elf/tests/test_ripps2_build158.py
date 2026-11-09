"""Build 158 (the user, 11/08): the About page says what RIPPS2 supports and credits who built it with us; Manage's Power-on Wait
gains 500 ms and takes a typed wait.

- About: the opening says RIPPS2 supports Neutrino, POPSTARTER and Ember from your drives (it carries none of them), the testers
  gain Berion and Warksmith, and a thanks line under them names Warksmith's UDPFS and in-game return. No BUILT WITH section
  (the user: "keep things to testers and thanks").
- Manage: Power-on Wait steps 0, 500 (PS2BBL Extended's floor), 1000, 2000, 3000, 6000 and 10000 ms with Left and Right; the
  confirm button types any wait. Up to seven digits are kept as typed, a longer number becomes 9999999 ms, and a typed wait
  shows with its unit.
- Colour boxes (the user: "so the menus words are lined up", then "Yes, build both"): BIBLE's Sky Color value stands where
  every other row's does, its sky in a tip under the row once rested on (the Memory Files look); the classic Settings colour
  rows (Colors and Text, Sweep Colors) draw their box where the words start, as tall as the letters, in rows as tall as the
  others, with a tip beside the box: the colour large, its hex and a sample line.

Static checks on the patched tree."""
import os
import sys
from pathlib import Path

root = Path(os.environ.get('RIPTOPL_DIR', '.'))
rd = lambda p: (root / p).read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n')
about, boot = rd('src/ripps2about.c'), rd('src/ripps2boot.c')
edit, dia, dialogs = rd('src/ripps2edit.c'), rd('src/dia.c'), rd('src/dialogs.c')
fail = []

# ---- About
for want, why in (('N_("supporting Neutrino, POPSTARTER and Ember from your drives,")', 'the opening says what RIPPS2 supports'),
                  ('"danielnuld (NULD) - darkladark (LUNA) - Warksmith - ripto"', 'Warksmith thanked by name under the testers (build 159: no one\'s work listed)'),
                  ('{\'T\', "Berion - Warksmith"}', 'Berion and Warksmith among the testers')):
    if want not in about:
        fail.append('ripps2about.c: ' + why)
if 'BUILT WITH' in about:
    fail.append('ripps2about.c: credits stay with the testers and thanks, no BUILT WITH section')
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

# ---- the Sky Color row: its value lined up, its sky in a tip
if 'vRight = sx - 8;' in edit:
    fail.append("ripps2edit.c: a row's sky no longer pushes its value out of line")
for want, why in (('static void pgSkyTip(const ripps2_page_row_t *r, int rowY, int rowH, int bandY)', 'a sky row has a tip'),
                  ('pgSkyTip(cur, PG_Y + (pgView.cursor - pgTop) * rowH, rowH, tipY);', 'drawn under the chosen row'),
                  ('pgTipSince = ripps2Seconds();', 'after a rest on the row'),
                  ('pgNoTip = 1;', 'and not behind a glass list')):
    if want not in edit:
        fail.append('ripps2edit.c: ' + why)
if "Left and Right step through the Color Themes; the picker makes your own. Follow Color Theme uses RIPPS2's own sky." not in boot:
    fail.append("ripps2boot.c: Sky Color's tip in two lines")

# ---- the classic colour rows: lined up, as tall as the rest, with a tip
c0 = dia.find('case UI_COLOUR: {')
colour = dia[c0:dia.find('break;', c0)] if c0 >= 0 else ''
if 'x -= *w;' in colour or '*h = spacingH;' not in colour or 'rmDrawFramedRect(x, cy - 6, *w, 12, 2, txtcol, dcol);' not in colour:
    fail.append('dia.c: a colour box starts where the words do, as tall as the letters, in a row as tall as the rest')
h0 = dia.find('static int diaItemHeight(')
if 'h = 17;' in dia[h0:dia.find('return h;', h0)]:
    fail.append("dia.c: diaItemHeight keeps step with the colour row's height")
if 'static void diaColourTip(' not in dia or 'diaColourTip(ui, cur, curX, curTop);' not in dia:
    fail.append('dia.c: a colour row has a tip')
if ', -10, 17, {.colourvalue' in dialogs:
    fail.append('dialogs.c: no colour row forces 17 high')

print('\n'.join(fail) or 'build158: About credits and support line, Power-on Wait 500 ms and typed waits, colour rows lined up with their tips OK')
sys.exit(1 if fail else 0)
