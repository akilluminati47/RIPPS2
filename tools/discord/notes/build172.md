# Build 172: GAME ART fetches the whole OPL Manager set, and STOP works at any moment.

## GAME ART (171)
- COVER ART is **GAME ART**: STATUS > NETWORK, the Network and Artwork pages, and **Game ART** in a game's options (for that game).
- Toggles: **Front Cover** (HD, Standard, Off), **Back Cover**, **Spine**, **Disc Icon**, **Logo**, **Screenshots**, **Background**. What you turn off stays off for the next game.
- Everything but the HD front comes from **OPL Manager's art** (its 2024 backup on archive.org), at OPL's sizes. PS1 games too.
- **SELECT** on the page: the hold panel, the whole library. Nothing a game has is replaced.

## Also (171, 172)
- **STOP** works while it connects, downloads or makes a picture (ahavasi's report). A dead connection ends the run and says why.
- **Xbox One and PowerA pads that lit up but sent nothing** get the start messages they want (freergam3r's report).
- The RIPPS2.elf download in Downloads and Updates stops on STOP too.
- 172: GAME ART works whichever archive.org server answers (1.7.1 failed every piece on the main ones).

## Test list
- **UPDATE RIPPS2** from 170 (STATUS > NETWORK > CHECK FOR UPDATES): does it find v1.7.2-beta and swap?
- **GAME ART > This Game** in a game's options: what it fetches, and does the info page show it?
- **GAME ART > Every Game** on a big library: how long, how many new, any failed? A photo of the end helps.
- **SELECT** on the page, held until the ring fills: does the whole library run?
- **Turn one piece off** (Background), leave, come back: still off?
- **HD** vs **Standard** fronts: both save, and look right on your theme?
- **A PS1 game** (VCD): does it get its cover, logo and screenshots?
- **STOP** mid-run, a quick tap: "Stopping...", then the count?
- **Unplug the network cable** mid-run: does it end by itself and say why?
- **The art on an HDD, USB or MMCE**: each drive's ART folder fills?
- **Your ART Pack** (art.tar): GAME ART leaves its pictures alone?
- **An Xbox One / Series pad** (One S, Elite 2, PDP, PowerA): light, then input in Set Up A USB Pad?
- **The same pad in a game** with the Pad Emulator on: does it play?

## Report
Post here with your **console model and ROM**, your network (DHCP or typed IP), what GAME ART said at the end (a photo), your pads (model and the ID the setup screen shows), and `DIAG.TXT` (STATUS > SAVE DIAGNOSTICS) for anything odd. Issues also welcome on GitLab.
