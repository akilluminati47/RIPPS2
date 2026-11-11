# v1.6.3 beta: builds 159 to 163. RIPPS2 updates itself, themes install one by one (RiptOPL's looks too), a game's save icon turns on its settings page, and launches are safe for exFAT cards.

## Safer for your drives (163, issue 7)
- A launch no longer writes anything that takes or frees space on a drive (up to 162 it rewrote DIAG.TXT and, on MMCE, a 4 MB RIPSHOT roll right before the reset). Nothing goes to an MMCE card after it was asked to switch for Game ID.
- If CHKDSK found errors on a card you used with an older build, run `chkdsk /f` on it once.

## The game's save icon (163)
- Triangle on a game: its 3D save icon beside the settings, turned with the right stick (R3 sets it straight). Move onto it for the card, size and date; after a second, Open in Memory Files.
- Memory Files > ORBIT SETTINGS > Save Icon in Game Options turns it off.

## Themes (162, 163)
- Downloads and Updates > THEMES: every theme on RIPPS2-themes, Current, Update or Not installed, each on its own. New: Korium, Korium Coverflow, PSBBN Flow and PSBBN List, RiptOPL's looks.
- A theme on USB, the HDD or MMCE plays its own sounds and music now.

## RIPPS2 updates itself (160, 161)
- STATUS > NETWORK > CHECK FOR UPDATES, then UPDATE RIPPS2: downloaded over HTTPS, checked against GitHub's SHA-256 digest, swapped in safely (a power cut mid-swap is finished or undone at the next start).

## BIBLE (159, 163)
- Other Regions: copies for every region. BIBLE 7671a5d: the AUTO list waits for a slow drive, then moves on (an SD2PSX slow to answer no longer stops on Retry).

## Fixed (163)
- All Games no longer flashes at boot: the saved list stays until the drives' list is ready, then swaps in one step, cursor kept.
- R3 Turn Icon fades in like every other hint; the chosen row's bar ends past its name, clear of a PS1 case.

## Test list
- **Your exFAT card** (MMCE or USB, a spare one that passes `chkdsk`): launch a game, IGR back, launch another, power cycle, launch again. Read-only `chkdsk` afterwards: any errors?
- **Save icon**: Triangle on a game with a save. Does the icon show and turn? Move onto it: card, size, date, then Open in Memory Files. Does Circle bring you back?
- **A game with no save**: no icon area?
- **ORBIT SETTINGS**: turn Save Icon in Game Options off. Gone from the settings page?
- **PS1 game with a save** and a **game with a VMC**: does the icon show?
- **THEMES**: install Korium or PSBBN List. Does it show in Settings > Interface > Theme at once?
- **A theme on USB/HDD/MMCE** with its own sounds: do they play after a power cycle?
- **Boot with your drives on Auto**: does All Games ever go blank, jump to another order, or move the cursor while the drives come up?
- **CHECK FOR UPDATES**, then Save Settings: no restart question?
- **BIBLE update** (Settings > General > Boot Loader > Manage): with AUTO E1 gone and E2 on a slow SD2PSX, does it start RIPPS2 without Retry?

## Report
Post here with your **console model and ROM**, your drives (USB, HDD, MMCE, MX4SIO, network), and `DIAG.TXT` (STATUS > SAVE DIAGNOSTICS) for anything odd.
