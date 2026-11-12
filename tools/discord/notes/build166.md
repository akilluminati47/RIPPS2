# Builds 158 to 166: USB pads set up on screen, CONTROLLERS in the in-game menu, themes from a .tar, safe launches for exFAT cards, and RIPPS2 updates itself.

## USB pads (166)
- **Set Up A USB Pad** (Settings > Controllers) finds a pad already plugged in: no unplugging, even with RIPPS2 booted from USB.
- **Xbox 360 style (XInput) pads** come set up. Anything else is named on the screen (a keyboard says it is a keyboard).
- The screen is a **DualShock 2 in your theme's colours**: the button it wants lights up, what it finds fills its field, and held buttons light while you try it.

## CONTROLLERS in the in-game menu (165)
- Pad Emulator on: L1+L2+R1+R2+SELECT+START, then CONTROLLERS. Each button and what the game gets for it: Left or Right changes it, NONE turns it off, RESET TO NORMAL puts all back. Applies on RESUME (not saved yet).

## Themes (162 to 164)
- Downloads and Updates > THEMES installs any theme on RIPPS2-themes, one by one.
- A theme can sit in THM as `thm_<Name>.tar`, no unpacking. A theme on USB, HDD or MMCE plays its own sounds and music.

## Safer, and it updates itself (159 to 163)
- A launch writes nothing that takes or frees space on a drive (issue 7). If CHKDSK found errors on a card used with an older build, run `chkdsk /f` once.
- STATUS > NETWORK > CHECK FOR UPDATES, then UPDATE RIPPS2 (HTTPS, SHA-256 checked, safe if the power is cut).
- Triangle on a game: its 3D save icon beside its settings.

## BIBLE and fixes (158 to 163)
- Power-on Wait takes any value you type. Other Regions: copies for every region. The AUTO list waits for a slow drive.
- All Games no longer flashes at boot; colour boxes line up.

## Test list
- **Your USB pad plugged in before** opening Set Up A USB Pad: is it found? What ID does it show?
- **A keyboard or another USB device** on that screen: is it named?
- **An Xbox 360 pad**: set up already? In Try it, do the sticks move the right way?
- **A generic USB pad** set up and saved: does it steer the menu, and play in a game with the Pad Emulator on?
- **CONTROLLERS** in a game: swap Cross and Circle, RESUME. Does the game follow? RESET TO NORMAL, RESUME: back?
- **A theme as thm_Korium.tar** in THM: fonts, art and sounds load?
- **THEMES**: install one. Does it show in Settings > Interface > Theme at once?
- **Your exFAT card**: launch a game, IGR back, launch another. Read-only `chkdsk` afterwards: any errors?
- **CHECK FOR UPDATES**: does it say up to date?
- **Save icon**: Triangle on a game with a save. Does the icon show and turn?
- **Power-on Wait** (BIBLE's Settings): type a value. Is it kept?
- **Boot with your drives on Auto**: does All Games ever go blank or jump?

## Report
Post here with your **console model and ROM**, your pads (model, USB or Bluetooth, and the ID the setup screen shows), your drives, and `DIAG.TXT` (STATUS > SAVE DIAGNOSTICS) for anything odd.
