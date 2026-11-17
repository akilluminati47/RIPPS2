<p align="center"><img src="https://gitlab.com/akilluminati247/RIPPS2/-/raw/49657c95f0a1e25776e7cc4118f022a699f5fd0d/media/b170/moved-banner.png" alt="RIPPS2: Moved, build 170"></p>

## Moved: RIPPS2 v1.7.0 beta (build 170)

**[Download RIPPS2.elf](https://gitlab.com/akilluminati247/RIPPS2/-/releases/v1.7.0-beta/downloads/RIPPS2.elf)** and put it in place of your old one by hand: this one time, the update check of builds 159 to 169 cannot find it (it asks GitHub). From here on **RIPPS2 updates itself** again (STATUS > NETWORK > CHECK FOR UPDATES). Your settings stay where they were. **[RIPPS2-languages.zip](https://gitlab.com/akilluminati247/RIPPS2/-/releases/v1.7.0-beta/downloads/RIPPS2-languages.zip)** has RIPPS2 in 33 languages, and the **[themes](https://gitlab.com/akilluminati247/RIPPS2-themes/-/releases/rolling)** install one by one from inside RIPPS2.

### RIPPS2 moved to GitLab (170)
GitHub hid the akilluminati47 account in November 2026: the repo, its releases and the website there answer 404 to anyone not signed in, so CHECK FOR UPDATES on every console stopped finding anything. Everything moved:
- **Source, releases and issues:** [gitlab.com/akilluminati247/RIPPS2](https://gitlab.com/akilluminati247/RIPPS2): every build, every tag, and the issues with their numbers.
- **Themes:** [gitlab.com/akilluminati247/RIPPS2-themes](https://gitlab.com/akilluminati247/RIPPS2-themes). **BIBLE:** [gitlab.com/akilluminati247/BIBLE](https://gitlab.com/akilluminati247/BIBLE). **Website:** [ripps2.pages.dev](https://ripps2.pages.dev/).
- **CHECK FOR UPDATES, UPDATE RIPPS2 and THEMES ask GitLab.** The PS2 reads each GitLab release through RIPPS2's site, with the SHA-256 GitLab gives every file: one address, no redirects, and no hourly limit (gitlab.com limits how often one address may ask without signing in, and a PC on the same router counts). Every file is still checked against its digest before anything is written.
- **About** names the new homes, and bug reports go to GitLab. A theme's download says **Downloading** and its name.

<p align="center"><img src="https://gitlab.com/akilluminati247/RIPPS2/-/raw/49657c95f0a1e25776e7cc4118f022a699f5fd0d/media/b170/check-gitlab.jpg" width="49%" alt="Downloads and Updates after CHECK FOR UPDATES: up to date, asks GitLab once more, THEMES from GitLab"> <img src="https://gitlab.com/akilluminati247/RIPPS2/-/raw/49657c95f0a1e25776e7cc4118f022a699f5fd0d/media/b170/themes-gitlab.jpg" width="49%" alt="THEMES: ON GITLAB, every theme with its size"></p>
<p align="center"><img src="https://gitlab.com/akilluminati247/RIPPS2/-/raw/49657c95f0a1e25776e7cc4118f022a699f5fd0d/media/themes/pages-themes.gif" width="49%" alt="THEMES: a theme downloaded from GitLab and installed"> <img src="https://gitlab.com/akilluminati247/RIPPS2/-/raw/49657c95f0a1e25776e7cc4118f022a699f5fd0d/media/b170/about-gitlab.jpg" width="49%" alt="About: SUPPORT, gitlab.com/akilluminati247/RIPPS2 and ripps2.pages.dev"></p>

### USB pads (166, 168)
- **Set Up A USB Pad** (Settings > Controllers) finds a pad plugged in before it opened, even with RIPPS2 booted from USB: no unplugging.
- **Xbox 360 style (XInput) and wired Xbox One / Series pads come set up**: the Xbox One kind is switched on first (it stays dark until it is), in the menu and in games. A keyboard, mouse or other device is named on the screen instead of nothing happening.
- The screen is a **DualShock 2 in your theme's colours**: the button it asks for lights up, what it finds fills its field, and held buttons light while you try it.

### CONTROLLERS in the in-game menu (165)
- With the **Pad Emulator** on, the in-game menu (L1+L2+R1+R2+SELECT+START) has **CONTROLLERS**: each button and what the game gets for it. Left or Right changes it, NONE turns it off, RESET TO NORMAL puts all back. It applies on RESUME (not saved yet).

### Themes straight from a .tar (164)
- A theme can sit in THM as **`thm_<Name>.tar`**, no unpacking: its settings, pictures, fonts, sounds and music are read from the tar. THEMES installs it that way.

### The list keeps your place, and tar art is quick (167, 169)
- **All Games keeps the game under the cursor** when the drives' list replaces the saved one: presses made while it loads count.
- **Art from an `art.tar`** shows at once in a list that mixes HDD games with MMCE or USB games: the archives' indexes wait aside instead of being read again at every switch.

### Safer for your drives (163, [issue 7](https://gitlab.com/akilluminati247/RIPPS2/-/issues/7))
- A launch never takes or frees space on a drive: `DIAG.TXT` is made once in the menu at a fixed size and only written over in place, nothing goes to an MMCE card after it was asked to switch for Game ID, and RIPSHOT's rolls are made in the menu. Background writes finish before any launch, Exit or Power Off.
- If CHKDSK found errors on a card you used with an older build, run `chkdsk /f` on it once.

### The game's save icon (163)
- A game's **settings page** (Triangle) shows its **3D save icon**, from the memory card or its VMC, on PS2 and PS1 games. The right stick turns it, R3 sets it straight. Move onto it for the card, size and date, and **Open in Memory Files**.

<p align="center"><img src="https://gitlab.com/akilluminati247/RIPPS2/-/raw/ac092b57364b6ba87f28150ea11e22bac27ee992/media/b163/save-icon.jpg" width="32%" alt="Aqua Teen Hunger Force's settings page with its save icon"> <img src="https://gitlab.com/akilluminati247/RIPPS2/-/raw/ac092b57364b6ba87f28150ea11e22bac27ee992/media/b163/save-icon-chosen.jpg" width="32%" alt="The icon chosen: mc0, 55 KB, the date, Open in Memory Files"> <img src="https://gitlab.com/akilluminati247/RIPPS2/-/raw/ac092b57364b6ba87f28150ea11e22bac27ee992/media/b163/save-icon-memory-files.jpg" width="32%" alt="Memory Files opened at the save"></p>

### RiptOPL's looks, as themes (163)
- **Korium**, **Korium Coverflow**, **PSBBN Flow** and **PSBBN List** are on [RIPPS2-themes](https://gitlab.com/akilluminati247/RIPPS2-themes): install them from **Downloads and Updates > THEMES**. A theme on a drive that comes up after the boot plays its own sounds and music.

<p align="center"><img src="https://gitlab.com/akilluminati247/RIPPS2/-/raw/f614045afd61d4bc01694b51ce6d4869917771af/media/themes/theme-korium.gif" width="24%" alt="Korium"> <img src="https://gitlab.com/akilluminati247/RIPPS2/-/raw/f614045afd61d4bc01694b51ce6d4869917771af/media/themes/theme-korium-coverflow.gif" width="24%" alt="Korium Coverflow"> <img src="https://gitlab.com/akilluminati247/RIPPS2/-/raw/f614045afd61d4bc01694b51ce6d4869917771af/media/themes/theme-psbbn-flow.gif" width="24%" alt="PSBBN Flow"> <img src="https://gitlab.com/akilluminati247/RIPPS2/-/raw/f614045afd61d4bc01694b51ce6d4869917771af/media/themes/theme-psbbn-list.gif" width="24%" alt="PSBBN List"></p>

### UPDATE RIPPS2, STATUS > NETWORK, THEMES one by one (160 to 162)
- **NETWORK** comes right after DRIVES in STATUS: your network's line, **CHECK FOR UPDATES**, **NETWORK SETTINGS**, **COVER ART** and **ACHIEVEMENTS**. Nothing goes online until you choose CHECK FOR UPDATES.
- **Downloads and Updates** starts with **START AND REFRESH EVERY DRIVE**, then RIPPS2, the languages, the themes and the launchers it finds.
- When a newer release is out, **UPDATE RIPPS2** downloads it, checks its SHA-256, and puts it in place of the copy you started, **safe against a power cut** (the old copy keeps its name until the new one is whole; BIBLE gets two fallback paths for the moment of the swap; the next start finishes or undoes a swap a power cut stopped). Then **Start it now?**
- **THEMES** lists every theme on RIPPS2-themes, **Current**, **Update** or **Not installed**, each installed on its own; the ones you put in THM yourself are listed as **ADDED BY HAND**.

<p align="center"><img src="https://gitlab.com/akilluminati247/RIPPS2/-/raw/49657c95f0a1e25776e7cc4118f022a699f5fd0d/media/b170/update-gitlab.gif" width="49%" alt="UPDATE RIPPS2: it downloads the file from GitLab, checks it against GitLab's digest, and puts it in place"> <img src="https://gitlab.com/akilluminati247/RIPPS2/-/raw/ea4f26901a02892f7e232d1d1fd18862788f1222/media/b162/status-network.jpg" width="49%" alt="STATUS: NETWORK, up by DHCP, with CHECK FOR UPDATES"></p>

### BIBLE (159, 163)
- **Other Regions**: your console's region in green, found from its ROM, a row for each other region, and what the copies take against the card's free space.
- BIBLE 7671a5d: the AUTO list waits for a drive that is not up yet, then moves on down the list.
- **Rips go where they fit**: the BIOS sounds and music rips list every drive and card the set fits on.

### Fixed
- All Games no longer flashes at boot; every button hint fades in, **R3 Turn Icon** too; the chosen row's bar ends just past its name.
- Saving Settings after CHECK FOR UPDATES no longer asks to restart for a network change you did not make.

### Languages
- Every new and changed line of builds 159 to 170 is in all 32 translations, Set Up A USB Pad's too.

### Tested
In the PCSX2 lab: CHECK FOR UPDATES, a theme installed (40 KB and 1 MB) and RIPPS2 updating itself on a memory card, all through the same HTTPS and certificate checks, against a stand-in for the site; and this ELF reaching the real ripps2.pages.dev. Before it: the self-update across a power cut, THEMES, Other Regions, the save icon, the RiptOPL themes and launches from an exFAT drive. None of 164 to 170 has been on a real PS2 yet, so your reports count: post them in [#RIPPS2 on Discord](https://discord.gg/ggkCDWqhE), the [psx-place thread](https://www.psx-place.com/threads/ripps2-a-ps2-front-end-in-one-elf-launch-disc-storage-memory-files.51316/) or as a [GitLab issue](https://gitlab.com/akilluminati247/RIPPS2/-/issues), with your console model and your `DIAG.TXT` (STATUS > SAVE DIAGNOSTICS).
