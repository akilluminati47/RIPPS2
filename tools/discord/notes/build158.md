# v1.5.8 beta: build 158. About says what RIPPS2 supports and thanks its newest testers, Power-on Wait takes any wait, and colour rows line up with their colours in a tip.

## About (158)
- **RIPPS2 supports Neutrino, POPSTARTER and Ember from your drives**: About no longer says Neutrino comes inside. Only BIBLE rides in the ELF.
- **Testers and thanks**: Berion and Warksmith join the testers, with a thanks line for Warksmith's UDPFS and in-game return.

## Power-on Wait (158)
- Manage's Power-on Wait steps 0, 500, 1000, 2000, 3000, 6000 and 10000 ms with Left and Right (500 ms is PS2BBL Extended's floor; BIBLE allows 0).
- **The confirm button types any wait**: up to seven digits kept as typed, a longer number becomes 9999999 ms.

## Colours that line up (158)
- **BIBLE's Sky Color** shows its value in line with the rest; rest on the row and a tip shows the sky with its top, horizon and floor colours, live while you step the themes.
- **Colors and Text and Sweep Colors**: each box where the words start, rows as tall as the rest, and a tip beside it with the colour large, its hex and a sample line.

## Languages
- The 44 strings builds 144 to 157 left in English are in all 32 translations now.

## Test list
- **Power-on Wait 500 ms**: set it in Manage, power off and on. Does BIBLE wait about half a second?
- **Power-on Wait 0 ms**: hold a button from power on. Does it still pick its entry?
- **A typed wait**: type 15000 with the confirm button. Does BIBLE count fifteen seconds at power on?
- **Eight digits**: type 12345678. Does the row show 9999999 ms?
- **Sky Color's tip**: rest on the row and step the Color Themes. Is the tip readable on your TV, and does the sky in it match BIBLE's splash?
- **Colors and Text**: rest on Text Color and Background Color. Does the sample line look like your game list?
- **Sweep Colors**: the same on the five sweep colours.
- **About**: scroll to the testers and thanks. Anything cut off on your TV or video mode?
- **Your language**: do the newly translated pages (colour picker, Button Map, Other Regions) read right?
- **BIBLE a060790**: Manage on a card with an older BIBLE. Does the update bind, and does BIBLE start RIPPS2 at the next power on?
- **A ripped CD track (`.wav`) from an SD2PSX or MemCard PRO 2**: does it play without skips?
- **MX4SIO**: save in a game, then load it. Any lost or broken save?

## Report
Post here with your **console model and ROM**, which drives you use (USB, HDD, MMCE, MX4SIO, network), and your `DIAG.TXT` (STATUS > SAVE DIAGNOSTICS) for anything odd.
