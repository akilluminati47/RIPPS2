<p align="center"><img src="https://raw.githubusercontent.com/akilluminati47/RIPPS2/6e932a41303f86a7aafcd4830ec616fbc697151a/media/ripps2-test-me.png" alt="RIPPS2: Rip it, build 163"></p>

## Rip it: RIPPS2 v1.6.3 beta (build 163)

**[Download RIPPS2.elf](https://github.com/akilluminati47/RIPPS2/releases/download/v1.6.3-beta/RIPPS2.elf)** and put it in place of your old one. Your settings stay where they were. This is the last time you have to: from now on **RIPPS2 updates itself** (STATUS > NETWORK > CHECK FOR UPDATES). **[RIPPS2-languages.zip](https://github.com/akilluminati47/RIPPS2/releases/download/v1.6.3-beta/RIPPS2-languages.zip)** has RIPPS2 in 33 languages, and the **[themes](https://github.com/akilluminati47/RIPPS2-themes/releases/latest)** now install one by one from inside RIPPS2.

Five builds since [1.5.8](https://github.com/akilluminati47/RIPPS2/releases/tag/v1.5.8-beta): STATUS shows your network, a Downloads and Updates page asks GitHub what is new, RIPPS2 replaces itself safely, themes install one at a time (RiptOPL's looks among them), a game's save icon turns on its settings page, BIBLE copies itself for every region, and a launch no longer writes anything that could hurt an exFAT card.

### Safer for your drives (163, [issue 7](https://github.com/akilluminati47/RIPPS2/issues/7))
- Up to 162 every launch from a drive rewrote `DIAG.TXT` beside RIPPS2 a moment before the console reset, and an MMCE launch wrote a 4 MB RIPSHOT roll after the card was asked to switch for Game ID. On exFAT that could leave clusters taken that no file holds (CHKDSK finds them) and, later, black screens.
- Now a launch never takes or frees space on a drive: `DIAG.TXT` is made once in the menu at a fixed size and only written over in place, nothing at all goes to an MMCE card after it was asked to switch, and RIPSHOT's rolls are made in the menu (on an SD2PSX too, in small pieces so the pads keep up). Background writes finish before any launch, Exit or Power Off.
- If CHKDSK found errors on a card you used with an older build, run `chkdsk /f` on it once.

### The game's save icon (163)
- A game's **settings page** (Triangle) shows its **3D save icon**, from the memory card or its VMC, on PS2 and PS1 games. The right stick turns it, R3 sets it straight.
- Move onto it: the card and size, the date, and after a second **Open in Memory Files**, which opens Memory Files right at that save; Circle comes back.
- On by default for every theme; **Memory Files > ORBIT SETTINGS > Save Icon in Game Options** turns it off.

<p align="center"><img src="https://raw.githubusercontent.com/akilluminati47/RIPPS2/ac092b57364b6ba87f28150ea11e22bac27ee992/media/b163/save-icon.jpg" width="32%" alt="Aqua Teen Hunger Force's settings page with its save icon"> <img src="https://raw.githubusercontent.com/akilluminati47/RIPPS2/ac092b57364b6ba87f28150ea11e22bac27ee992/media/b163/save-icon-chosen.jpg" width="32%" alt="The icon chosen: mc0, 55 KB, the date, Open in Memory Files"> <img src="https://raw.githubusercontent.com/akilluminati47/RIPPS2/ac092b57364b6ba87f28150ea11e22bac27ee992/media/b163/save-icon-memory-files.jpg" width="32%" alt="Memory Files opened at the save"></p>

### RiptOPL's looks, as themes (163)
- **Korium**, **Korium Coverflow** (three or five covers), **PSBBN Flow** and **PSBBN List** are on [RIPPS2-themes](https://github.com/akilluminati47/RIPPS2-themes): install them from **Downloads and Updates > THEMES**. Ported from RiptOPL with its maker; the chosen game's name sits centred on top.
- A theme on a drive that comes up after the boot (USB, HDD, MMCE) now plays its own sounds and music, as one on a memory card always did.
- A theme can now set both its apps drive picture (`apps.png`) and its APP badge (`APP.png`): on a PS2 drive `app.png` and `APP.png` were one file.

<p align="center"><img src="https://raw.githubusercontent.com/akilluminati47/RIPPS2/f614045afd61d4bc01694b51ce6d4869917771af/media/themes/theme-korium.gif" width="24%" alt="Korium"> <img src="https://raw.githubusercontent.com/akilluminati47/RIPPS2/f614045afd61d4bc01694b51ce6d4869917771af/media/themes/theme-korium-coverflow.gif" width="24%" alt="Korium Coverflow"> <img src="https://raw.githubusercontent.com/akilluminati47/RIPPS2/f614045afd61d4bc01694b51ce6d4869917771af/media/themes/theme-psbbn-flow.gif" width="24%" alt="PSBBN Flow"> <img src="https://raw.githubusercontent.com/akilluminati47/RIPPS2/f614045afd61d4bc01694b51ce6d4869917771af/media/themes/theme-psbbn-list.gif" width="24%" alt="PSBBN List"></p>

### BIBLE 7671a5d (163)
- **The AUTO list waits for a drive that is not up yet**: the first AUTO entry on each kind of drive waits for it (MMCE 2 s, USB and the HDD 5 s, MX4SIO 3 s), then BIBLE moves on down the list, so an SD2PSX slow to answer no longer stops the boot on Retry. **Settings > General > Boot Loader > Manage** offers the update.

### Fixed (163)
- **All Games no longer flashes at boot**: the list kept on the card stays on screen until the drives' list is ready, then the new one takes its place in one step, already in order, with the cursor on the same game.
- Every button hint fades in, **R3 Turn Icon** too, and the chosen row's bar ends just past its name, clear of a PS1 case beside the list.
- Saving Settings after CHECK FOR UPDATES no longer asks to restart for a network change you did not make, and the prompt names RIPPS2.

### STATUS > NETWORK and Downloads and Updates (160)
- **NETWORK** comes right after DRIVES: your network's line (its IP, by DHCP or typed, or which network game source has the adapter), **CHECK FOR UPDATES**, **NETWORK SETTINGS**, **COVER ART** and **ACHIEVEMENTS** in one place. Nothing goes online until you choose CHECK FOR UPDATES.
- **Downloads and Updates** starts with **START AND REFRESH EVERY DRIVE** (recommended first, so RIPPS2 sees all you have), then RIPPS2 (this copy and the latest release), the languages, the themes and the launchers it finds.
- The PS2 talks to GitHub over its own HTTPS with the certificates checked. A console whose DNS does not answer still gets through on GitHub's own addresses.

<p align="center"><img src="https://raw.githubusercontent.com/akilluminati47/RIPPS2/ea4f26901a02892f7e232d1d1fd18862788f1222/media/b162/status-network.jpg" width="49%" alt="STATUS: NETWORK, up by DHCP, with CHECK FOR UPDATES, NETWORK SETTINGS, COVER ART and ACHIEVEMENTS"> <img src="https://raw.githubusercontent.com/akilluminati47/RIPPS2/ea4f26901a02892f7e232d1d1fd18862788f1222/media/b162/downloads-themes-count.jpg" width="49%" alt="Downloads and Updates: START AND REFRESH EVERY DRIVE, RIPPS2 up to date, 2 themes installed, THEMES"></p>

### UPDATE RIPPS2 (161)
- When a newer release is out, **UPDATE RIPPS2** downloads it, checks it against **GitHub's own SHA-256 digest**, and puts it in place of the copy you started. Nothing on the card changes until the whole file is in and checked.
- **Safe against a power cut**: the old copy keeps its name until the new one is whole and checked; for the moment of the swap BIBLE gets two fallback paths; the next start finishes or undoes a swap a power cut stopped. Afterwards nothing is left beside RIPPS2 and BIBLE's settings are as they were. In the lab a power cut in the middle of the swap came back with the new copy in place and nothing left over.
- It refuses, with the reason, when it cannot do it cleanly: a KELF copy, a test build, a PC (host:), or too little room (it tells you how much it needs and offers Memory Files there). A copy with a sound pack built into it asks first.
- Then **Start it now?** starts the new one.

<p align="center"><img src="https://raw.githubusercontent.com/akilluminati47/RIPPS2/ea4f26901a02892f7e232d1d1fd18862788f1222/media/b162/update-downloading.jpg" width="49%" alt="UPDATING RIPPS2: downloading, 62 percent, nothing on the card changes until the whole file is in and checked"></p>

### THEMES, one by one (162)
- **Downloads and Updates > THEMES** lists every theme on [RIPPS2-themes](https://github.com/akilluminati47/RIPPS2-themes): **Current**, **Update** or **Not installed**, each with its size and a line about it, installed on its own and checked against GitHub's digest. The themes you put in a THM folder yourself get their own section, **ADDED BY HAND**.
- A new theme is in **Settings > Interface > Theme** straight away; the theme on screen takes its new look when you update it.
- The Downloads page's THEMES line is a count.

<p align="center"><img src="https://raw.githubusercontent.com/akilluminati47/RIPPS2/ea4f26901a02892f7e232d1d1fd18862788f1222/media/b162/themes-page.jpg" width="49%" alt="THEMES: ON GITHUB, Adapt and Adapt Rx with Update, 40 KB; ADDED BY HAND; CHECK AGAIN"> <img src="https://raw.githubusercontent.com/akilluminati47/RIPPS2/ea4f26901a02892f7e232d1d1fd18862788f1222/media/b162/themes-current.jpg" width="49%" alt="THEMES after the update: Adapt Rx Current"></p>

### BIBLE for every region, and where rips go (159)
- **Other Regions**: your console's region in green (found from its ROM), a row for each other region, what the copies take against the card's free space, and a bar in KB while they are written. Leaving with changes unwritten asks first.
- **Rips go where they fit**: Audio's BIOS sounds and music rips list every drive and memory card the set fits on, each with what it needs and what is free.

<p align="center"><img src="https://raw.githubusercontent.com/akilluminati47/RIPPS2/ea4f26901a02892f7e232d1d1fd18862788f1222/media/b162/other-regions.jpg" width="49%" alt="Other Regions: Europe found from the ROM, USA On, Japan and China Off, the space they take"> <img src="https://raw.githubusercontent.com/akilluminati47/RIPPS2/ea4f26901a02892f7e232d1d1fd18862788f1222/media/b162/rip-picker.jpg" width="49%" alt="The rip picker: every drive and card with about 700 KB needed and their free space"></p>

### RiptOPL legacy
- The menus say **RIPPS2 v1.6.3-beta (build 163) on RiptOPL legacy** instead of a stale RiptOPL number, and About names the upstream commit merged. RIPPS2 keeps merging RiptOPL legacy's upstream fixes while RiptOPL's development continues in C++; both editions are maintained upstream.

### Languages
- Every new string of builds 159 to 163 is in all 32 translations.

### Tested
In the PCSX2 lab: the network check, the self-update on a memory card (and a power cut in the middle of it), THEMES installing a theme, Other Regions, the rip picker, the save icon and its Memory Files jump, the RiptOPL themes, a late drive's theme sounds, the boot list frame by frame, and launches from an exFAT drive (`DIAG.TXT` written in place, the drive checked clean after: nothing taken, nothing freed). None of the new parts have been on a real PS2 yet, so your reports count: post them in [#RIPPS2 on Discord](https://discord.gg/ggkCDWqhE) or the [psx-place thread](https://www.psx-place.com/threads/ripps2-a-ps2-front-end-in-one-elf-launch-disc-storage-memory-files.51316/) with your console model and your `DIAG.TXT` (STATUS > SAVE DIAGNOSTICS).
