<p align="center"><img src="https://gitlab.com/akilluminati247/RIPPS2/-/raw/69012ba75c5b275d3427e536246cdf681853161e/media/b172/game-art-banner.png" alt="RIPPS2: Game ART, build 172"></p>

## Game ART: RIPPS2 v1.7.2 beta (build 172)

**[Download RIPPS2.elf](https://gitlab.com/akilluminati247/RIPPS2/-/releases/v1.7.2-beta/downloads/RIPPS2.elf)**, or on build 170 just use **UPDATE RIPPS2** (STATUS > NETWORK > CHECK FOR UPDATES): it downloads this one, checks it and puts it in place. Builds 159 to 169 still ask GitHub: put this RIPPS2.elf in place of yours by hand once. Your settings stay where they were. **[RIPPS2-languages.zip](https://gitlab.com/akilluminati247/RIPPS2/-/releases/v1.7.2-beta/downloads/RIPPS2-languages.zip)** has RIPPS2 in 33 languages, and the **[themes](https://gitlab.com/akilluminati247/RIPPS2-themes/-/releases/rolling)** install one by one from inside RIPPS2.

### GAME ART: the whole OPL Manager set (171)
COVER ART fetched front covers only. **GAME ART** fetches what each game is missing of its art, the way OPL Manager keeps it:
- **Front Cover** (HD, Standard or Off), **Back Cover**, **Spine**, **Disc Icon**, **Logo**, **Screenshots** and **Background**: a page of toggles in the Settings look, all on at first. **What you turn off stays off** for the next game and the next run.
- **From a game's options** (Game ART) for that game, or from **STATUS > NETWORK > GAME ART** (and the Network and Artwork settings pages) for every game in your started lists.
- **SELECT on the page fetches for the whole library**, at any point: the hold panel over the pillars, SELECT held until the ring fills.
- The pieces come from **OPL Manager's art database** (danielb7390's September 2024 backup on archive.org: about 10,350 PS2 and 5,960 PS1 games), already at Open PS2 Loader's sizes and saved as they come. RIPPS2 finds each one through a small index on ripps2.pages.dev and asks archive.org for just that picture. **HD** fronts (280 x 400) still come from xlenore's ps2-covers; a front xlenore lacks comes from OPL Manager. **PS1 games** get art too.
- **Nothing a game has is replaced**, art in your ART Pack included.

<p align="center"><img src="https://gitlab.com/akilluminati247/RIPPS2/-/raw/940d84268ec7442e6ab33c43a6ae96ec21d50e2c/media/b171/game-art-page.jpg" width="49%" alt="GAME ART: Every Game, Front Cover Standard, Back Cover, Spine, Disc Icon, Logo, Screenshots on, Background off"> <img src="https://gitlab.com/akilluminati247/RIPPS2/-/raw/940d84268ec7442e6ab33c43a6ae96ec21d50e2c/media/b171/game-art-hold.jpg" width="49%" alt="SELECT on the page: the hold panel, every game in your started lists, SELECT held"></p>
<p align="center"><img src="https://gitlab.com/akilluminati247/RIPPS2/-/raw/940d84268ec7442e6ab33c43a6ae96ec21d50e2c/media/b171/game-art-oplm.jpg" width="49%" alt="Downloading OPL Manager's art from archive.org: 117 of 168, none failed"> <img src="https://gitlab.com/akilluminati247/RIPPS2/-/raw/940d84268ec7442e6ab33c43a6ae96ec21d50e2c/media/b171/game-art-info.jpg" width="49%" alt="Crash Bandicoot's info page with its new logo, disc icon, cover and screenshot"></p>

### STOP works at any moment (171)
- ahavasi on 1.7: the cover download failed and could not be stopped, the console had to be reset. **STOP is now read while the network waits and while a picture is being made**, and kept once seen: "Stopping...", then the run ends with what it fetched.
- A run with no connection ends at once and says why; three failures in a row end it (for archive.org, after asking it for another server). GitHub's own refusal is said as it is ("GitHub said 429. Try again later.").
- The **RIPPS2.elf download** in Downloads and Updates has the same STOP, from the moment it connects.
- A picture is written whole or not at all, so a reset mid-run never leaves a cut one.

<p align="center"><img src="https://gitlab.com/akilluminati247/RIPPS2/-/raw/940d84268ec7442e6ab33c43a6ae96ec21d50e2c/media/b171/game-art-stopping.jpg" width="49%" alt="GAME ART: Stopping..., 17 of 25"> <img src="https://gitlab.com/akilluminati247/RIPPS2/-/raw/940d84268ec7442e6ab33c43a6ae96ec21d50e2c/media/b171/game-art-info-2.jpg" width="49%" alt="The info page again: the back cover beside the second screenshot"></p>

### Fixed (172)
- **OPL Manager's art from archive.org's main servers**: v1.7.1 read their long answer wrong, so every piece said "would not decode". Fixed.

### USB pads (171)
- **Xbox One and PowerA pads that lit up but sent nothing** (freergam3r's report): the One S and Elite 2 get a second power message, PDP's wired pads their LED and auth messages, some PowerA pads a short rumble, as they need before they report. In the menu and in games.

### Languages
- Every new and changed line is in all 32 translations.

### Tested
In the PCSX2 lab, against the real ripps2.pages.dev and archive.org: 44 of 44 pieces, none failed. Before it: the GAME ART page and its kept choices, HD fronts from xlenore, 168 of OPL Manager's pieces with none failed, the whole library with SELECT held, STOP mid-run, a poisoned DNS answer (one backup address still tried) and the art on a game's info page. Not on a real PS2 yet, so your reports count: post them in [#RIPPS2 on Discord](https://discord.gg/ggkCDWqhE), the [psx-place thread](https://www.psx-place.com/threads/ripps2-a-ps2-front-end-in-one-elf-launch-disc-storage-memory-files.51316/) or as a [GitLab issue](https://gitlab.com/akilluminati247/RIPPS2/-/issues), with your console model and your `DIAG.TXT` (STATUS > SAVE DIAGNOSTICS).
