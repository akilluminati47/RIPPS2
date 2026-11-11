# Builds 164 and 165: themes straight from their .tar, and CONTROLLERS in the in-game menu.

## CONTROLLERS (165)
- In a game with the pad emulator on (Game Settings > Pad Emulator), L1+L2+R1+R2+SELECT+START opens the menu: CONTROLLERS sits under RESUME (under CHEATS when the game has cheats).
- The page lists each button and what the game gets for it. Left or Right changes it; NONE turns a button off. RESET TO NORMAL puts every one back.
- Hold buttons on the page: GAME GETS shows what the game will read for them.
- The top line shows each emulated port: the pad type, or its USB ID for a pad with a profile.
- Changes apply on RESUME. They are not saved yet: a game that restarts its IOP drops them.

## Themes from a .tar (164)
- A theme can sit in THM as `thm_<Name>.tar`, as RIPPS2-themes ships it: no unpacking. A loose thm_ folder of the same name wins.

## Under the hood (165)
- OPL's per-game compatibility patches are now picked at launch, so the in-game menu had room for CONTROLLERS. Games that need those patches should run as before.

## Test list
- **A DS3 or DS4 over USB** on the pad emulator: open the menu in a game. Is CONTROLLERS there, and does the top line name your pad?
- **Swap Cross and Circle**, RESUME: does the game take Cross as Circle and Circle as Cross?
- **NONE on a button**, RESUME: does the game ignore it?
- **GAME GETS**: hold two buttons on the page. Does it show what you mapped them to?
- **RESET TO NORMAL**, RESUME: is everything back?
- **Two pads** on the pad emulator: does the map apply to both?
- **Pad emulator off**: no CONTROLLERS in the menu?
- **A game with cheats on and the pad emulator**: seven items. Can you reach POWER OFF at the bottom?
- **A pad with a .pad profile** (PADS folder): does its map still work, and does CONTROLLERS show it?
- **Bluetooth** (pad emulator in Bluetooth mode): is CONTROLLERS there?
- **A game from the compatibility list** (Disgaea, Harvest Moon AWL, Ratchet and Clank 3, .hack, Shadow Man 2nd Coming): does it still boot and play past where it used to stall?
- **A theme as .tar**: put `thm_Korium.tar` in THM. Does it show in Settings > Interface > Theme and load fonts, art and sounds?

## Report
Post here with your **console model and ROM**, your pads (model, USB or Bluetooth), your drives, and `DIAG.TXT` (STATUS > SAVE DIAGNOSTICS) for anything odd.
