# RIPPS2 changelog

## Build 175 (test build): a pad behind a headset jack is asked what a PC asks it

- **A PS4 or PS5 fight stick found behind its headset audio is asked what a PC asks it before reading it** (Davor000's
  report on build 174: the HORI Fighting Stick Alpha in PS4 mode, 0F0D:01FA, and PS5 mode, 0F0D:01F9, was found, but Set
  Up A USB Pad stayed at "press a button on it" and no press came; PC mode works in the menu and in games). Windows and
  Linux send every HID pad SET_IDLE and read its report descriptor before using it, and RIPPS2 sent neither. Such a pad
  now gets both, in Set Up A USB Pad and in games, the report descriptor only once SET_IDLE is answered (a pad may refuse
  SET_IDLE). Pads that worked before are sent nothing new.
- Checked on the PC: test_ripps2_build175.py runs the check over the stick's three modes, a DualSense, a pad with no HID
  descriptor, a long report descriptor, and pads that worked before, with SET_IDLE taken, refused, and the pad unplugged
  before the answer. Not on a real PS2 with the stick yet.

## Build 174 (beta, v1.7.4-beta): fight sticks, Xbox pads of every generation, and Sony's other devices

- **A pad with a headset jack is found** (Davor000's report: a HORI Fighting Stick Alpha in PS4 or PS5 mode was "not a
  pad (USB class 01)"). Such a pad puts its audio first and the pad after it, and RIPPS2 looked only at the first part.
  It now reads a pad through its first HID or Xbox part, in Set Up A USB Pad and in games. Keyboards, mice and the pads
  that worked before are judged as they were. The DualSense and most PS4 and PS5 fight sticks and wheels are built the
  same way.
- **Some XInput pads report only once they are asked** (the same stick in PC mode, 0F0D:01FB, was found but never sent
  a button). An Xbox 360 style pad is now asked what a PC asks first, as Linux has done for every such pad since 2023,
  and its ring lights at its port's player. Its LED and rumble reports no longer read as the d-pad held.
- **The Xbox 360 wireless receiver and original Xbox pads** (through an adapter: pads, arcade sticks, dance pads, a
  GP2040-CE board in that mode) are pads now, each set up on the screen by itself like an XInput pad. The receiver's
  first pad plays.
- **Xbox One and Series pads are started as Linux starts them now**: every one is sent its LED and "auth done" packets
  (build 171 sent them to PDP's alone), HORI's HORIPAD ONE and PDP's Titanfall 2 pad an acknowledgement first, each
  packet numbered in order.
- **Sony's other devices can be set up like any pad**: a DualSense (in a build without DualSense support), the DualSense
  Edge, PS3 drums, the DJ Hero turntable, the PlayStation Classic pad. Set Up A USB Pad said "a Sony device this screen
  cannot set up", and in games a profile for one was read as a DualShock 4.
- Behind it: a look across fight sticks, wheels, pedals, flight sticks, guitars, drums and dance pads, and how each
  shows itself over USB (docs/plans/usb-controllers.md), with what is left for later.
- Checked on the PC: built as CI builds it (no new warnings), and the host tests pass (269). test_ripps2_build174.py runs
  the pad finder over the stick's three modes, a DualSense, an original Xbox pad, the receiver, a keyboard, a mouse, a
  headset and the pads that worked before; the packets each Xbox pad is sent, in order; the report filter; and the two
  new layouts. Not on a real PS2 with these pads yet.

## Build 173 (beta, v1.7.3-beta): the internal HDD is parked at power off

- **The internal HDD is parked before a game turns the console off** (GabrielEleres's report: the in-game menu's power
  off made the drive's emergency-park sound). With a game on an APA HDD, the in-game menu's POWER and the power button
  wrote the drive's cache out and then cut its power with the heads still loaded: the STANDBY IMMEDIATE meant to come
  between was only sent for a drive marked as found, and nothing marked it. It is sent now, once the drive has come up,
  as the RIPPS2 menu's own power off always did. Saves were not at risk (the cache was written out first).
- **exFAT internal HDDs** were already parked; their write cache is now written out first too, as on APA.
- Checked on the PC: built as CI builds it (no new warnings), and the host tests pass (268; test_ripps2_build173.py
  holds the order: flush, park, then power off). Not on a real PS2 yet: SMART attribute 192 (Power-off Retract Count)
  counts a drive cut off with its heads loaded, so it is the number to watch.

## Build 172 (beta, v1.7.2-beta): GAME ART on every archive.org server

- **OPL Manager's art from archive.org's main servers.** archive.org sends a console to one of the servers holding the
  backup. Its main ones (ia600701, ia800701) answer with a 2 KB head (a long Content-Security-Policy line), and build 171
  read at most 2 KB of a head, so the head's end was read as the picture: every piece "would not decode". A head of any
  length is now read a line at a time and only the lines RIPPS2 uses are kept.
- Tested in the PCSX2 lab against the real ripps2.pages.dev and archive.org: 44 of 44 pieces, none failed; and on the PC,
  the head reader fed those servers' real heads (test_ripps2_build172.py).

## Build 171 (beta, v1.7.1-beta): GAME ART

- **COVER ART is GAME ART**: in STATUS, in a game's options (**Game ART**, for that game), and on the Network and Artwork
  settings pages. A page of toggles in the Settings look: **Front Cover** (HD, Standard, Off), **Back Cover**, **Spine**,
  **Disc Icon**, **Logo**, **Screenshots** and **Background**, all on at first. What you turn off stays off for the next game
  and the next run.
- **The whole OPL Manager set.** Everything but the HD front comes from OPL Manager's art database (danielb7390's September
  2024 backup on archive.org: about 10,350 PS2 and 5,960 PS1 games), already at OPL's sizes and mostly 8-bit, saved as it
  comes. RIPPS2 finds each piece through a small index on ripps2.pages.dev and asks archive.org for just those bytes.
- **HD fronts** still come from xlenore's ps2-covers (280 x 400); a front xlenore lacks comes from OPL Manager (140 x 200).
  **PS1 games** get art too.
- **SELECT on the page fetches for the whole library**, at any point: the hold panel over the pillars, SELECT held until the
  ring fills (as RIPDISC's). Nothing a game has is replaced, art in the ART Pack included.
- **STOP works at any moment** (ahavasi's report on 1.7: the download could not be stopped, the console had to be reset). It
  is read while the network waits and while a picture is being made, and kept once seen; a run with no connection ends at
  once, and three failures in a row end it (or, for archive.org, ask it for another server first). The RIPPS2.elf download
  in Downloads and Updates has the same STOP.
- A piece is written as `.part` and renamed once whole, so a reset mid-run never leaves a cut picture.
- **Xbox One and PowerA pads that lit up but sent nothing** (freergam3r's report): the One S and Elite 2 get a second power
  message, PDP's wired pads their LED and auth messages, some PowerA pads a short rumble, as they need before they report.
- The PS2 trusts archive.org's certificate authority (Go Daddy G2).
- Every new and changed line is in all 32 translations.
- Tested in the PCSX2 lab: the page and its kept choices, HD fronts, 168 of OPL Manager's pieces with none failed, the whole
  library with SELECT held, STOP mid-run, a poisoned DNS answer (one backup address still tried), and the art on a game's
  info page. Not yet on a real PS2.

## Build 170 (beta, released in v1.7.0-beta): RIPPS2 moves to GitLab

GitHub hid the akilluminati47 account in November 2026: its repos and release pages answer 404 to everyone who is not
signed in, so every console's CHECK FOR UPDATES failed. RIPPS2, its themes and BIBLE now live at
[gitlab.com/akilluminati247](https://gitlab.com/akilluminati247), and the website at [ripps2.pages.dev](https://ripps2.pages.dev/).

- **CHECK FOR UPDATES, UPDATE RIPPS2 and THEMES ask GitLab.** The PS2 reads the releases through RIPPS2's site
  (`ripps2.pages.dev/feed`), which carries each GitLab release with the SHA-256 GitLab gives each file: one address, no
  redirects, and no hourly limit (gitlab.com limits how often one address may ask without signing in, and a PC on the same
  router counts). Every file is still checked against its digest before anything is written.
- **Builds 159 to 169 asked GitHub and get no answer now.** Put this release's RIPPS2.elf in place of yours by hand once;
  from then on it updates itself.
- **About** names gitlab.com/akilluminati247/RIPPS2 and ripps2.pages.dev, and bug reports go to GitLab. BIBLE's source is
  gitlab.com/akilluminati247/BIBLE (also in the settings file RIPPS2 writes for it).
- A theme's download says **Downloading** and the theme's name (it said it was asking for the latest release).
- The PS2 trusts the certificate authorities Cloudflare issues from (Let's Encrypt, Google Trust Services, SSL.com).
- Every changed line is in all 32 translations, and so are Set Up A USB Pad's nine lines from builds 166 and 168.
- Tested in the PCSX2 lab against a stand-in for the site: the check, a theme installed (40 KB and 1 MB), and RIPPS2 updated
  on a memory card with every step of the swap. Not yet on a real PS2.

## Build 169 (beta, released in v1.7.0-beta): tar art without re-reading

- **Art from an `art.tar` shows at once in a mixed list.** All Games mixes HDD games (art from their drive's own archive) with
  MMCE and USB games (art from the first archive found). RIPPS2 kept one archive index at a time, so every switch between
  the two kinds freed one index and read the other again, slowly over the memory card port. Now up to two more indexes
  wait aside and come straight back.

## Build 168 (beta, released in v1.7.0-beta): Xbox One and Series pads

- **Wired Xbox One / Series pads** are switched on and read, in the menu and in games (Pad Emulator). A tester's 8BitDo Pro 2
  (2DC8:201E) stayed dark and showed "USB class FF": such a pad waits for a power-on message before it sends anything.
- **Set Up A USB Pad** names it an Xbox-style pad and fills in its buttons, sticks and triggers, as it does for Xbox 360 pads.
  Not covered yet: pads that want extra start messages (some Microsoft, PDP and PowerA models).

## Build 167 (beta, released in v1.7.0-beta): the list keeps your place

- **All Games keeps the game under the cursor** when the drives' list replaces the saved one: the game is read again at the
  moment the new rows go in, so presses made while they were built count (it came back "a game or so behind").

## Build 166 (beta, released in v1.7.0-beta): Set Up A USB Pad

- **Set Up A USB Pad** (Settings > Controllers) finds a pad plugged in before it opened, even with RIPPS2 booted from USB:
  no unplugging.
- **Xbox 360 style (XInput) pads come set up.** A keyboard, mouse or other device is named on the screen instead of nothing
  happening; so is a pad that sends nothing until a button moves.
- The screen is a **DualShock 2 in your theme's colours**: the button it asks for lights up, what it finds fills its field,
  and held buttons light while you try it.

## Build 165 (beta, released in v1.7.0-beta): CONTROLLERS in the in-game menu

- With the **Pad Emulator** on, the in-game menu (L1+L2+R1+R2+SELECT+START) has **CONTROLLERS**: each button and what the
  game gets for it. Left or Right changes it, NONE turns it off, RESET TO NORMAL puts all back. It applies on RESUME (not
  saved yet).
- To make room for it, Open PS2 Loader's game patch list moved from the in-game core to the launcher; every game still gets
  the same patches.

## Build 164 (beta, released in v1.7.0-beta): themes straight from a .tar

- **A theme can sit in THM as `thm_<Name>.tar`**, no unpacking: its settings, pictures, fonts, sounds and music are read from
  the tar (the music streams from it). A folder of the same name wins. THEMES installs the .tar as it is.

## Build 163 (beta, released in v1.7.0-beta): safer for exFAT, the save icon, RiptOPL's looks

- **A launch never takes or frees space on a drive** ([issue 7](https://gitlab.com/akilluminati247/RIPPS2/-/issues/7)):
  `DIAG.TXT` is made once in the menu at a fixed size and written over in place, nothing goes to an MMCE card after it was
  asked to switch for Game ID, and RIPSHOT's rolls are made in the menu. Background writes finish before any launch, Exit or
  Power Off. If CHKDSK found errors on a card used with an older build, run `chkdsk /f` on it once.
- **A game's settings page** (Triangle) shows its **3D save icon**, from the memory card or its VMC, on PS2 and PS1 games. The
  right stick turns it, R3 sets it straight; move onto it for the card, size, date and **Open in Memory Files**. Memory
  Files > ORBIT SETTINGS > Save Icon in Game Options turns it off.
- **Korium, Korium Coverflow, PSBBN Flow and PSBBN List**, RiptOPL's looks, are on RIPPS2-themes. A theme on a drive that
  comes up after the boot plays its own sounds and music; a theme can set both `apps.png` and `APP.png`.
- BIBLE 7671a5d: the AUTO list waits for a drive that is not up yet, then moves on.
- All Games no longer flashes at boot; every button hint fades in, R3 Turn Icon too; the chosen row's bar ends past its name.

## Build 162 (beta, released in v1.7.0-beta): THEMES, one by one

- **Downloads and Updates > THEMES** lists every theme on RIPPS2-themes: Current, Update or Not installed, each with its
  size and a line about it, installed on its own and checked against its digest. Themes you put in THM yourself get their
  own section, ADDED BY HAND. A new theme is in Settings > Interface > Theme at once.

## Build 161 (beta, released in v1.7.0-beta): UPDATE RIPPS2

- When a newer release is out, **UPDATE RIPPS2** downloads it, checks its SHA-256 and puts it in place of the copy you
  started, safe against a power cut (the old copy keeps its name until the new one is whole; BIBLE gets two fallback paths
  for the moment of the swap; the next start finishes or undoes a swap a power cut stopped). It refuses, with the reason,
  a KELF copy, a PC (host:) copy or too little room. Then **Start it now?**

## Build 160 (beta, released in v1.7.0-beta): STATUS > NETWORK, Downloads and Updates

- **NETWORK** comes after DRIVES in STATUS: your network's line, CHECK FOR UPDATES, NETWORK SETTINGS, COVER ART and
  ACHIEVEMENTS. Nothing goes online until you choose CHECK FOR UPDATES.
- **Downloads and Updates** starts with START AND REFRESH EVERY DRIVE, then RIPPS2 (this copy and the latest release), the
  languages, the themes and the launchers it finds. The PS2 uses its own HTTPS with the certificates checked.

## Build 159 (beta, released in v1.7.0-beta): BIBLE for every region, rips where they fit

- **Other Regions** (BIBLE's Settings): your console's region in green, found from its ROM, a row for each other region, and
  what the copies take against the card's free space.
- **Rips go where they fit**: the BIOS sounds and music rips list every drive and card the set fits on, with what each needs.
- The menus say **RIPPS2 on RiptOPL legacy**, and About names the upstream commit merged.

## Build 158 (beta, v1.5.8-beta): credits, any Power-on Wait, colours that line up

From the user's notes on 11/08. Released 11/08.

- **About says what RIPPS2 supports.** Its opening said "with rickgaiser's Neutrino as its second game core", as if Neutrino came
  inside. It now says RIPPS2 supports Neutrino, POPSTARTER and Ember from your drives; only BIBLE rides in the ELF.
- **Testers and thanks.** The testers gain Berion (the APA check) and Warksmith, and a thanks line under them names Warksmith's
  UDPFS and in-game return (builds 145 to 154). Credits stay with the testers and thanks, with no section of their own.
- **Power-on Wait in Manage** steps through 0, 500, 1000, 2000, 3000, 6000 and 10000 ms with Left and Right. 500 ms is PS2BBL
  Extended's floor; BIBLE allows 0. The confirm button types any other wait: up to seven digits are kept as typed, and a longer
  number becomes 9999999 ms. A typed wait shows with its unit. BIBLE's site offers the same.
- The six new words are in all 32 translations. Power-on Wait's tip adds one short sentence (the confirm button types any wait),
  so it stays within the tip's three lines in every language.
- **Colour boxes line up with the words** (the user: "so the menus words are lined up"). BIBLE's Sky Color shows its value
  where every other row does; rest on the row and a tip in the Memory Files look opens under it with the sky as BIBLE
  draws it (top, horizon, floor) and the three colours' hex. It stays up while Left and Right step the themes, so the sky
  changes in it. Its tip text is two lines now.
- **Colors and Text and Sweep Colors** draw each colour box where the words of the other rows start, as tall as the
  letters, in rows as tall as the rest (they stood apart). Rest on one and a tip opens beside it: the colour large, its
  hex, and a sample line (letters in that colour on the page's background colour; for Background and Plasma Blend, the
  text colour on it). It shows a change before it is saved.
- **The languages caught up** (4ead197): the 44 strings builds 144 to 157 left in English are in all 32 translations
  (the colour picker, Button Map, Other Regions, Back's Accept and Discard and the rest). Names and tokens stay as they are.

## Build 157 (beta, v1.5.7-beta): RiptOPL's backend fixes since our last merge

Picked from RiptOPL (rebuild/main) on 11/08, backend only, as RIPPS2 takes them: drivers, the game cores, compatibility. Nothing of
RiptOPL's menus or look.

- **MX4SIO no longer leaves sectors unwritten.** When a transfer stopped part way, the MX4SIO driver began the rest again from the
  first sector, so a game's save could lose its last sectors while reporting success. RIPPS2 now builds the driver in, with the fix
  from ps2sdk (#936). Build 126 worked round it by writing one sector at a time; full-speed writes are back.
- **Two IOP hangs in the CD stream emulation are gone** (RiptOPL #185, #924), and a game read that ends during streaming now gets the
  game's own callback.
- **Network games get IOP memory back**: the network stack's pools are sized down while a game runs (RiptOPL's USB-driver half
  of the same change stays out: it does not fit ee_core's room for its stack in RIPPS2).
- **.hack//Infection:** its oversized IOP allocations get room to land on the OPL core.
- **Art and covers:** each PNG keeps its own palette while the menu and the art worker load at the same time, so 8-bit art no longer
  borrows another image's colours. libpng refuses an image too big before it allocates for it.
- An app's menu no longer crashes when the app list is read again under it; the HD Pro's driver takes its lock correctly.

## Build 156 (beta, released in v1.5.7-beta)

From the user's console run on 11/08: a ripped CD track on the SD2PSX, and the page it left behind.

- **A ripped CD track plays from an MMCE card.** A `.wav` from RIPDISC is CD audio, 176 KB every second, nine times what an Ogg
  track needs. The music's file reached the card as one run of requests after another, and each request holds the bus the pads
  share for the card's own SD time. The sound chip's driver keeps only about a tenth of a second queued, so the sound skipped
  every time a run went long. RIPPS2 now asks for the music in 32 KB pieces, and on an MMCE card in 16 KB pieces with a short
  gap after each. That is the pacing the covers have had on MMCE since build 115. Not yet tried on the console.
- **The music's reads are in DIAG.TXT** (STATUS > SAVE DIAGNOSTICS). Each track's first read is logged with its speed in KB/s,
  then any read slower than CD audio plays, every reopen, and every time the sound ran dry. One run on the SD2PSX says whether
  a `.wav` keeps up there.
- **Back from a rip's folder lands on the right page.** RIPDISC opens Memory Files' browser on its MEDIA folder, but the bar
  stayed on LAUNCH DISC. Backing out of the browser showed Memory Files' page (START BROWSER, the ORBIT formation names) under
  LAUNCH DISC, with that page's keys. The bar now moves to MEMORY FILES with the browser.
- **BIBLE's icon, remade in Blender.** The same plate, raised PS2 logo and open book, but the book is the one on BIBLE's new mark
  (curved blocks of lined pages), the PS2 logo has the gradient of BIBLE's splash (cyan at its foot to a muted blue at its
  top), and the light is baked into its texture: soft shadows round the logo and the book. One shape and
  the header as before, tiled for Memory Files' viewer as before (its PC check scores it a little better than the old icon), 50 KB
  where the old one was 37 KB. Not yet seen in a console's browser.
- **Button glyphs, not words:** Download Covers said "Circle: stop" in words, and a sound's preview said "Cross play again
  Circle close". Both draw the buttons now, as every other page does.

## Build 155 (beta, released in v1.5.7-beta)

- **BIBLE `a060790` inside**, signed by akilluminati47 on 11/07 (MMCE, MX4SIO, memory card and HDD). It is `f5705eb` plus one
  change: BIBLE finds its settings in its system folder, `mc?:/B?EXEC-SYSTEM/PS2BBL.INI`, from any region's folder.
- **The one-folder install is on in every build.** Manage puts BIBLE's settings and boot sound in that one folder, and every
  region's copy holds only its boot file and BIBLE's icon (build 144's "ready but off" item).
- Manage knows `f5705eb` (builds 143 to 154) as an older BIBLE and offers the update. The plain ELF of `a060790` is recognised too.
- BIBLE still only tells RIPPS2 the boot sound's folder; the RAM hand-off went in `f5705eb`. RIPPS2 still takes an older BIBLE's
  RAM copy.

## Builds 145 to 154 (beta, released in v1.5.7-beta): Wark's network and in-game return work

Merged from Warksmith's branch on 11/08 after the series built and the host tests passed. Wark tested these on a console.

- **UDPFS:** mixed OPL and plain libraries on one share; disc IDs checked once and kept across scans; the catalogue listing
  reused for art, so it is read once; an explicit refresh probes the disc IDs again.
- **Launch hand-off:** a vsync semaphore of its own, so the hand-off no longer waits on the menu's.
- **In-game return (IGR) to RIPPS2:** a packed Neutrino is detected, the pad hook recovers, shutdown has a deadline, and MMCE cards
  are put back on the way out. The direct return to the memory card is kept; the optional boot-loader bridge was taken out.

## Build 144 (beta, released in v1.5.7-beta)

From the user's first console run of 143 (11/05). 143's bind and AUTO fix passed on the real SCPH-39001 and SD2PSX.

- **All Games after an IOP restart** (Manage's bind): with Trust Cache on, MMCE said its emptied list still stood, so its games were gone until a refresh. It reads its list again now, and every source's saved games wait as they do at boot.
- **All Games' saved list keeps every drive.** A drive that was off or silent had its rows written out of allgames.bin (the user's went from 176 games to 33). Only a drive's own answer changes its rows now. The list also follows Save Settings To to a new home.
- **RIPSHOT on MMCE:** an SD2PSX most likely does not seek past a file's end, so the roll was never made and the in-game menu said DRIVE FULL with 11 GB free. MMCE writes the roll out now, and the menu says NO ROLL: SEE DIAG.TXT instead of claiming a full drive.
- **Back on a changed page** now asks: Accept keeps the changes, Discard drops them, START keeps editing. A change on General & System is applied before Manage opens.
- **BOOT LOCK is a row in Manage**, after Widescreen and before Launch Keys, and leaves General & System where BIBLE is in use. Read Console History is gone.
- **A colour picker**, in Roboto, for BIBLE's Sky Color (top, horizon, floor) and every colour row, the theme's custom colour included: saturation and brightness on a field, hue on a bar, the value in hex and numbers, the Color Themes one press away.
- **A game's Controller Settings** is one page: Controller Emulation, Controller Macros, a new Button Map (PADS/GAMES/<ID>.pad), My Pads and Set Up A USB Pad.
- **Pickers** use Roboto and wrap, so Manage's card line and the art pack's fit whatever the drive. The card line was also cut at 63 characters before any box saw it.
- **Card Manager:** a tip per item, as Memory Files has. KEPT BY ERASE is off the rows, so sizes no longer clip.
- **Memory Files:** a long path rolls. In a card image the details come from its list and stay in the box, and a save's icon opens.
- **The internal HDD after an IOP restart:** its drivers never loaded again, so an APA or exFAT HDD was gone until the console was turned off. They load again now, which also ends the "401: Hard drive not detected" an exFAT drive showed there.
- **A neater card, regions kept, ready but off:** one settings file and one boot sound on a card, in a system folder. Every region's copy stays current, holding only its boot file and BIBLE's icon, its title naming the region. SYS-CONF and PS2BBL go when they hold nothing else. Manage's Other Regions row adds or removes the copies. Taking the copies away first moves the settings and boot sound to this console's folder. It turns on with a BIBLE that finds its settings from any region's folder: branch one-folder, waiting on a signature. The browser shows every folder: it ignores the hidden attribute, tried in the lab.

## Build 143 (beta, released in v1.5.7-beta), changes since build 142

BIBLE's next signed build goes in, with what follows from it. Built and run in the PCSX2 lab; nothing here has been on a real PS2.

**BIBLE f5705eb inside** (signed by akilluminati47 on 11/04)
- **The AUTO hang is fixed.** A missing file on an AUTO path, on a drive BIBLE has to load a driver for, stopped the boot on the
  splash for good. BIBLE now moves on to the next path. The lab shows it with an MMCE path and no device.
- **BIBLE no longer reads the boot sound into memory.** It only tells RIPPS2 the folder. The read never reached RIPPS2 on an SD2PSX,
  and on a memory card launch it only moved the wait into BIBLE. Lab, start to towers with Manage's config, three runs each: 4.73 to
  5.16 s before, 3.95 to 4.31 s after, and the sound still comes 0.14 s after the towers (0.13 s before). RIPPS2 still takes the copy
  from a card on an older BIBLE.
- The stage 2 loader is out of BIBLE's MMCE, MX4SIO and HDD builds, about 9.6 KB each. RIPPS2.elf is 2,750 KB, 25 KB smaller.
- **A card on BIBLE 3282396 is offered the update**: Manage says "Update BIBLE: Slot N has an older one". Until a card takes it, that
  card keeps the hang.

**Manage**
- BIBLE's folders wear BIBLE's own icon, with the colours and light it was checked under. A folder RIPPS2 makes for something else
  keeps the plain icon.
- **ROM 2.30 and up:** Manage warns that a bound BIBLE may not start at power on, since many of those consoles no longer run system
  updates, and then still asks. It does not refuse: not all of them lost it. The Set Up row's tip says the same.
- **A plain BIBLE is recognised.** BIBLE as a plain ELF at `mc?:/BOOT/BOOT.ELF`, started by OpenTuna or FunTuna, is told by its size
  and CRC-32, so its settings rows work and the card list says "plain ELF". A card with a system update is that loader's, whatever
  else it holds. A system folder beside a plain BIBLE still moves aside whole. RIPPS2 does not carry or install the plain ELF.
- Power-on Wait's tip no longer says BIBLE reads a boot sound.

| Lab, on the final build | Result |
|---|---|
| Manage, a plain BIBLE at `mc0:/BOOT/BOOT.ELF`, RIPPS2 not started by it | BIBLE's page; "BIBLE (MMCE build, plain ELF)" |
| The same file with one byte changed | Not taken for BIBLE |
| BIBLE 3282396 in a system folder | "Update BIBLE: Slot 0 has an older one" |
| BIBLE f5705eb in a system folder | Named, with no update offered |
| A test build told it has ROM 2.30 | The tip, then the warning, then the usual screen. A normal build on the lab's ROM goes straight to the usual screen |
| BIBLE to RIPPS2 with a real set: art pack, music, sounds, a game | Boot sound 0.14 s after the towers, music started once, the game started |
| **The install's icon step, and a bind of this BIBLE** | **Not run: the lab's cards refuse a bind, and nothing on the card changes** |
| **Any of this on a real PS2** | **Not run yet** |

## Build 142 (beta, released in v1.5.7-beta), changes since build 141

nuno6573, 11/04: settings do not stay on MMCE or USB "despite changing configuration destination". Two causes reproduced in the lab,
both old, not from 1.4.1. Built and run in the PCSX2 lab; nothing here has been on a real PS2.

**Save Settings To stays**
- **A settings file beside RIPPS2.ELF no longer beats your choice.** The pointer to your drive was only read when the folder RIPPS2
  started from held no settings. With RIPPS2 in `mc?:/RIPPS2`, BIBLE's first AUTO path, that folder is the card's own settings home,
  so the save went to the drive and the next boot read the card and showed Memory Card. Your drive now goes first, in the menu and in
  autolaunch. If it has nothing to read, the old file is read as before.
- **The row starts the drive you choose.** It refused any drive whose source had not started, and USB and MMCE begin on Manual: "THAT
  DRIVE IS NOT CONNECTED" with the drive plugged in. It now starts just that drive, the way a boot does, and says so only if the drive
  really is not there.
- **MMCE:** the row opened the bare `mmce0:`, with no driver load and no wait. It goes the way the boot and the save go now: `mmce0:/`,
  the driver loaded, and a wait while the card is busy.
- **Fast Boot** names a drive by its type (`home=usb0:/RIPPS2`), as the pointer does. A gate from before named a slot, which is not up
  that early; it is passed over, so the pointer decides.

**If you hit this before:** your old choice is still on the card, and RIPPS2 follows it now, so it reads that drive's older settings and
the row shows that drive. To stay on the card, choose Memory Card and Save Changes.

| Lab, on the final build (the internal HDD goes the same way as USB) | 1.4.1 | Build 142 |
|---|---|---|
| RIPPS2 in `mc0:/RIPPS2`, save to the drive, power cycle | Back on Memory Card | Stays on the drive |
| The same, then back to Memory Card, power cycle | | Both pointers gone, stays on the card |
| RIPPS2 in `mc0:/APPS`, save to the drive, power cycle | Stays | Stays |
| Manual mode, the drive never started, no RIPPS2 folder on it | "NO INTERNAL HDD FOUND" | Starts it, saves, stays |
| The drive gone at the next boot | | Waits for it (10 s for an HDD, 3 s for USB by the code), reads the old file, no hang. Drive back: its settings return |
| Fast Boot on, the drive as home | | The gate says `ata0:/RIPPS2`, and the next boot reads the drive |
| USB and MMCE rows with no such device | "NOT CONNECTED" | "NOT CONNECTED" after the wait, no hang |
| HDD autolaunch with the pointer and a file beside the ELF | Reads the card | Reads the drive |
| **A real USB drive or MMCE; USB autolaunch (its iLink driver breaks PCSX2); an APA HDD not yet mounted (still says not found)** | | **Not run** |

## Build 141 (beta, v1.4.1-beta), changes since build 140

The user, 11/04: "the bible manage menu should be like the update we did for the rename matching the rest of the settings layouts,
this enhances it and allows tooltips to display". Built and run in the PCSX2 lab; nothing here has been on a real PS2.

**BIBLE's Settings page**
- Manage's BIBLE menu is a full page (`ripps2Page`): the Set Metadata (Rename) look, Roboto, a title with its line, label left, value
  right, and the chosen row's tip above the hints. Every row has a tip.
- The cursor stays on its row. Left and Right step a value; confirm is the next value.
- A change stays in memory and the file is written once when the page closes, so stepping never waits on the card.
- The file goes through `PS2BBL.TMP`, read back whole, and then takes the old one's name. If the power goes between those two
  steps, the next visit names the temporary copy back. Comments and every other line stay.
- **Sky Color** (`BIBLE_COLOR`): Follow Color Theme, or any Color Theme's sky, with a swatch beside it.
- **Boot Sound** on the page, the same setting as Audio and closed the same way.

**Launch Keys**
- A page of 17 buttons, then a page per button: its name and ten paths. A path comes from the Memory Files browser
  (`ripps2FilesPick`: the drives, START DRIVES and folders as ever, an ELF is the choice), typed on the keyboard, or from BIBLE's
  commands, with arguments per path. New lines go after the button's own lines. Square clears.
- BIBLE's facts on the page: BOOT LOCK's lines only show; the last path in the file stays, since a file with none sends BIBLE to its
  rescue mode; a path that card's BIBLE build cannot read says so on its row.

**Found while testing**
- `OSDHISTORY_READ` is parsed by BIBLE 3282396 and nothing reads it, so its row's tip says it changes nothing yet.
- `EJECT_TRAY` opens the tray when a disc launch finds none.
- The recovery first used `stat`, which says a missing file on a memory card is there, and it deleted the only copy. It opens the
  files now, and the lab passed that case.

Next: BIBLE's hand-off of the boot sound in memory on an SD2PSX (needs a BIBLE re-sign).

## Build 140 (beta, v1.4.0-beta), changes since build 139

The user, 11/04: the boot sound still late after BIBLE's work, stray sounds ("played another sound effect after its
playback"), the sounds holding behind the drives ("close the loading to zilch"), Set Metadata not uniform, and a crash
spamming R1 in a film ("a scrub guard like launch guard").

**The sounds**
- Every ripped sound ended on a block flagged "end, no repeat", which sends a voice to its loop address, and the one block that
  sets that address came after it. `sfxSealEnd` clears the flag as a sound loads and ends it on a silent block that loops on
  itself. Files are untouched. The user's console: no stray sound on confirm or cursor after it.
- The boot sound waited behind the drive job the IO worker had started: lab 2.6 s, console 4.46 s. The worker now waits for
  audio (3 s limit) and sends it first: 0.13 s after the towers in the lab, 0.26 s on the console.
- The sound set is queued ahead of the drive jobs; the music still waits for them. 5.12 s on the console with every drive on
  Auto, was 42.85 s. A late AUDIO find keeps the boot sound playing, and waits for the boot's own load.
- Connect and disconnect sounds stay quiet until 5 s after the boot's drive jobs (`bdmNeedsUpdate` asked with nothing pressed).
- A music start over a start or a stream goes no further; DIAG.TXT says who asked for each start and stop. The double start the
  user heard is not proven to be this: that run's log was lost in the crash.

**Set Metadata (Rename)**
- One name on every row. The page is remade in the Settings look: Roboto, title and line, every field on one screen, the file
  name first and apart, a tip above the hints saying what a rename does on this row (`menuRenameTip`).
- A PS1 game's or Ember title's CFG and art go by name, so a rename takes them along (`sbRenameSidecars`). A PS2 game's go by game
  ID. The keyboard starts from the file's own name, not a CFG title.

**The video player**
- L1 and R1 move a marker on a timeline where the hints are. A tap is 10 s, a hold runs up to 10 minutes a second, and the player
  seeks once, 0.6 s after the last input and only when its last seek has a frame up. Confirm goes now; cancel stays.
- A press just after a skip went back to the film's start (`havePTS` was still 0).
- DIAG.TXT is saved before a video plays, so a crash no longer loses it.

**Manage's BIBLE menu**
- Stop Disc at Launch (DISC_STOP), Eject Tray at Launch, Read Console History, Game ID for Apps and Game ID for Discs. A fresh install
  writes `DISC_STOP = 0`. A taller list stays on screen.

**DIAG.TXT** ends with the last 512 sound events: time, asked, played, voice, voices sounding, what became of it, who asked.
`tools/dev/diagring.py` names them with the build's opl.elf, or reads them live from the lab over PINE.

Next: launch keys picked from files and a sky colour in the BIBLE menu; the cursor staying on its row after a pick.

## Build 139 (beta, v1.3.9-beta), changes since build 138

The user, 11/03: "cant i set the blank background from ripps2 and even install the system update? why use kelfbinder
again". RIPPS2 now carries BIBLE's next update and sets BIBLE up from its own menu.

**BIBLE `3282396` inside** (all four builds signed by the user on 11/03)
- `BIBLE_BACKGROUND`: AUTO (RIPPS2's sky when RIPPS2's settings are found, else black like a plain loader), SKY or
  BLANK. RIPPS2's settings are also read from `mc?:/RIPPS2` when BIBLE's AUTO entry starts RIPPS2 from an SD2PSX, USB
  or the HDD, and RIPPS2 is first in BIBLE's AUTO entries.
- The boot sound, primed: `boot.adp` beside BIBLE's settings file, read during BIBLE's splash and handed to RIPPS2 in
  RAM (the MMCE, MX4SIO and HDD builds), so it plays with RIPPS2's first frame even from an SD2PSX.

**Manage's BIBLE menu**
- With BIBLE on a card (or BIBLE having started RIPPS2), **Settings > General > Boot Loader > Manage** opens a BIBLE
  menu: **SET UP, UPDATE OR RESTORE BIBLE** first (it says **UPDATE BIBLE: SLOT n HAS AN OLDER ONE** when a card has an
  earlier BIBLE; the update binds the new one over it, in place), then **Background**, **Splash**, **Button Glyphs**,
  **Info Line**, **Power-on Wait**, **Video Mode** and **Widescreen**, each written in place in
  `mc?:/SYS-CONF/PS2BBL.INI` (only that key's line changes; comments and other keys stay), and **EDIT BIBLE'S
  SETTINGS FILE** for the rest (launch keys and names).
- The BIBLE builds RIPPS2 carried before (`f31c8d5` in 1.3.4 to 1.3.6, `a1ffb0b` in 1.3.8) are recognized by their
  size and the CRC-32 of everything outside the key bytes, shown as "BIBLE (MMCE build, older)", whatever the folder's
  icon says.

**The boot sound from BIBLE**
- Started by BIBLE, RIPPS2 reads `-bible-home=` and `-bible-bootsnd=mem:<address>:<size>:<crc32>` first thing in
  `main`, checks the sound (CRC-32, its APCM header, the range) and plays it as if it had read the card's copy.
  Boot Sound On (fast) keeps its copy beside BIBLE's settings (`mc?:/SYS-CONF/boot.adp`); Off or On removes it, so
  BIBLE stops reading and waiting. STATUS says "handed over by BIBLE"; DIAG.TXT says which path ran.

**About**: KELFBinder's IOPRP image (El Isra, GPL-3) binds BIBLE; every BIBLE build signed by akilluminati47; BIBLE's
source. 21 new strings in all 32 languages.

## Build 138 (beta, v1.3.8-beta), changes since build 137

BIBLE on a real PS2 (11/03, SCPH-39001 USA, SD2PSX BOOT card in slot 0): the user signed BIBLE, KELFBinder bound it,
then build 138's own Manage bound it too, and each time BIBLE started RIPPS2 at power on; Manage showed the card as
"BIBLE (MMCE build)".

**BIBLE**
- **The MMCE and MX4SIO builds start again.** The ones builds 134 to 137 carried (BIBLE `f31c8d5`) stopped on a black
  screen at power on: their memory card driver did not link on the console, so they waited for it forever. RIPPS2 now
  carries BIBLE `a1ffb0b`, which loads RIPPS2's own memory card and pad drivers, signed again by the user on 11/03. The
  plain memory card and HDD builds were never affected and are unchanged.
- **Manage binds the way KELFBinder does.** The I/O processor restarts from **KELFBinder's own IOPRP image**, byte for
  byte (its `secrman_special`, carried as data with its GPL-3 licence: `elf/kelfbinder`), with only the memory card and
  pad drivers back (no MMCE, no drives, no sound); the card logs in, BIBLE is bound and written, then the I/O processor
  restarts as usual and everything returns. On the user's SD2PSX the card would not log in through the image RIPPS2
  built before (ps2sdk's rewrite of that module), with or without MMCE, while KELFBinder bound the same card. DIAG.TXT
  says how the card logged in and each try, and is written once the drive is back.
- **BIBLE is recognized by its own bytes**, whatever its folder's icon says: a console's bind changes only 32 bytes of
  it, so the rest matches one of the builds RIPPS2 carries, and Manage, BOOT LOCK and STATUS say "BIBLE (MMCE build)"
  and so on. A BIBLE the user put on with KELFBinder showed as PS2BBL. Manage names BIBLE as akilluminati47's boot
  loader built on PS2BBL by El Isra (all 32 languages), and so does the config it writes.

## Build 137 (beta, v1.3.7-beta), changes since build 136

The user, 11/03: "i want to bind it to my boot card myself to overwrite as real use case".

**BIBLE on an SD2PSX or MMCE BOOT card**
- **Manage binds BIBLE to an SD2PSX or MMCE card on START**, after one warning (build 136 refused it). Its PS2BBL is
  moved aside, whole, first, as on any card; with RIPPS2 on the SD card, BIBLE's MMCE build goes on, so it starts
  RIPPS2 from there. SD2PSX's firmware answers the bind's key step, so the bind can take there.
- **A refused bind tries once more** after the card logs in again, and DIAG.TXT now says what happened: each try, the
  card's login and the bind's header step. The message points at DIAG.TXT.
- The confirm screen names an SD2PSX or MMCE BOOT card again, with slots 0 and 1.

**Languages**
- The new and changed lines are in all 32 languages.

## Build 136 (beta, v1.3.6-beta), changes since build 135

The user's first BIBLE try on an SD2PSX (11/03), and STATUS's sound rows.

**BIBLE**
- **BIBLE's MMCE build is carried too**, signed by the user on 11/03 with the other three: it reads `mmce0:/` and
  `mmce1:/`, so with RIPPS2 on an SD2PSX or MemCard PRO 2, Manage installs it on a genuine memory card in the other
  slot and it starts RIPPS2 from the SD card at power on.
- **An SD2PSX or MMCE card is never bound**: the console refuses it, and an SD2PSX then stops answering until a power
  cycle. Manage now says so before the I/O processor restarts and offers BOOT LOCK instead (its BOOT card's own PS2BBL
  starts RIPPS2). A refused bind on any other card now says to turn the console off and on if the card has gone.
- **Slots are counted 0 and 1**, as mc0: and mc1: and Memory Files name them, in every Manage and BOOT LOCK message,
  STATUS's card space lines and the game VMC slots.

**STATUS**
- **RIP THIS CONSOLE'S AUDIO** opens Audio settings on BIOS Sounds and BIOS Music, to choose sounds or music.
- The boot sound line names its file, and says when it is on a memory card (read as the pillars rise), including an
  AUDIO folder kept on a card.

**RIPGRID and Adapt: the source name**
- **With the categories across the top, the source name is Pop In only**: the big name as the source changes, and no
  line in the category row, where RIPGRID drew it over STORAGE (the user, 11/03). **With the sidebar, it shows over
  the grid too** (Pop In and Name), in Planet N on RIPGRID; Adapt and Adapt Rx (theme pack) follow the same rule in
  their own face. New theme keys: `source_name_sidebar` and a MenuText's `sidebar_font`.
- A source name a theme sets in the category row now drops below the row and its PS2 mark while the categories run
  across the top, for a Source Name set to Shown in Settings.

**Languages**
- The new and changed lines are in all 32 languages.

## Build 135 (beta, v1.3.5-beta), changes since build 134

One RIPPS2.elf, with BIBLE inside and Neutrino found, never carried (the user, 11/02).

**Neutrino**
- **RIPPS2 no longer carries Neutrino.** It uses yours, from where it always looked: the path in Game Launching >
  Neutrino, a neutrino folder on the game's drive or a memory card, or wherever STATUS > LOOK FOR THEM or an earlier
  launch found one. A Neutrino game with none anywhere says where to get it (github.com/rickgaiser/neutrino) and where
  to put it, instead of offering to install a copy.
- STATUS's INSTALL RIPPS2'S NEUTRINO row is gone; LAUNCHERS still shows where Neutrino was found, and NEUTRINO SETTINGS
  says where to get it. rickgaiser's Neutrino and ORBIT's fork stay in About's credits.

**One ELF**
- **RIPPS2-lite.elf is gone**: with Neutrino no longer inside, the one RIPPS2.elf carries only BIBLE (for Settings >
  General > Boot Loader > Manage).

**Languages**
- The changed lines are in all 32 languages; the lines for the carried Neutrino and the lite ELF are gone from them.

## Build 134 (beta, v1.3.4-beta), changes since build 133

The user's notes on settings and Memory Files (11/02), and BIBLE signed for RIPPS2.

**BIBLE**
- **RIPPS2 now carries BIBLE itself**: akilluminati47's boot loader built on El Isra's PS2BBL (with its splash, keys
  pages and HD modes), its memory card, MX4SIO and HDD builds signed for RIPPS2 on 11/02 (they were El Isra's PS2BBL
  1.2.0 builds). Settings > General > Boot Loader > Manage installs it on the memory card or the HDD you pick, and
  BOOT LOCK makes it start RIPPS2 at power on. No console has bound these files yet: if a console refuses the bind,
  RIPPS2 puts the card back as it was. Please tell us how yours went.
- **The install writes the config BIBLE reads**, mc?:/SYS-CONF/PS2BBL.INI (PS2BBL 1.2.0 read PS2BBL/CONFIG.INI, which
  BIBLE never reads), with an icon on SYS-CONF so the browser does not call it corrupted data. The HDD install's card
  config goes there too.
- The screens say BIBLE where they said BBL 1.20, in every language.

**Settings**
- **Set Metadata has the title and the file name filled in**: TITLE shows the list's name when neither you nor the
  database named the game, and a FILE NAME row shows the game's file; Cross on it renames the game.
- **With Write Operations off, Set Metadata asks to turn them on** (and keeps your answer) instead of opening a page
  that cannot save.
- **General & System opens without a hitch**: it read both memory cards and every boot loader config to show BOOT
  LOCK each time it opened. Now it reads them once, and again after RIPPS2 changes the lock or runs Manage.

**Memory Files**
- **A paste says how many and where in a box** you dismiss with OK (a move and an unpack too), with what was skipped or
  failed and the SD2PSX's wait, instead of a toast that went by.

**Languages**
- The new lines in all 32, and the lite ELF's Neutrino line, which was still English.

## Build 133 (beta, in v1.3.4-beta), changes since build 132

The user's notes on the themes (11/02).

- **RIPGRID with the sidebar: L1 / R1 turn the grid's pages**, the same as L2 / R2 (they did nothing there).
- **A star on the right stands at the row's right edge**, the stars in a column and the titles stopping short of them
  (it followed the end of the title). **Adapt, Adapt Rx and themes made for OPL put it on the right** unless they say
  otherwise; RIPPS2, RIPFLOW and RIPGRID keep it on the left. Starred Games Star still decides over the theme.
- **Adapt and RIPGRID use Storage's sky** where they filled a flat colour (a game with no background art, the moment
  before a page draws), in your Color Theme, so going to Storage, Launch Disc or Memory Files no longer jumps.
- **A sky vignette on their list page**: the sky's top colour fades down from the top edge and its floor colour up
  from the bottom, over the game's background art and its frosted glass, under the covers, text and hints.

## Build 132 (beta, in v1.3.4-beta), changes since build 131

The user's notes on RIPFLOW and the info pages (11/02).

**RIPFLOW**
- **The hints beside the source name turn to Square INFO and Triangle OPTIONS** when you rest on a game for 4.2 s,
  over the screenshots' one-second fade, and stay until you move; then RUN and SOURCE fade back. While they are there
  INFO and OPTIONS leave the hint row. A START row keeps RUN (it opens nothing else). Every theme with flank hints.
- **LAUNCH DISC / STORAGE / MEMORY FILES stay on RIPFLOW's info page**, fading in as it opens and following
  Category Bar (Shown, Fade When Idle, Hidden) instead of always going away. A theme asks for it with info_catbar=1.
- **RIPFLOW's info page reads like the others**: the bare values without "Title:", "Size:" and "Description:", the
  title larger and bold, then the genre with the size on the right and the developer with the release date on the
  right, then the description. The developer never showed before: a second block with its number (the save icon)
  replaced it. Theme text with aligned=2 now really ends at its x.

**RIPPS2's info page**
- **The background art and the screenshots in full colour.** The viewport's glass tinted all of them. Now the art
  is clear down to the title and the glass shades only the band the title, badges and details are written on
  (a theme's Ripps2PanelGlass takes clear=, the percent of its height left clear).

## Build 131 (beta, in v1.3.4-beta), changes since build 130

The user's notes on the video player (11/02), from watching a film on the console.

**Video**
- **A paused video is silent on its held frame.** The sound played on for about a second after Cross, then the
  player stopped sending it and the PS2's sound service, run dry, repeated what it held until the pause ended (the
  stutter the in-game menu used to have). Now the sound fades out in a tenth of a second and silence follows for as
  long as the pause lasts; on resume it fades back in, in step with the picture.
- **A video ends cleanly.** At the end, the last bit of sound repeated for seconds while each of the last frames
  waited for a clock that had stopped, then they jumped in. Now the sound plays to its true end, silence follows,
  and the last frames keep the film's pace. Back or Select mid-video goes quiet the same way, and so does an L1 / R1
  skip.

## Build 130 (beta, v1.3.0-beta), changes since build 129

Tester ahavasi's report on 128 and the user's notes (11/01). The video fixes passed in the PCSX2 lab; this release asks testers to play them on real consoles.

**Video**
- **Long videos open.** A two-hour film stopped at "Opening the video". The player kept 12 bytes for every chunk of
  its index, grown an entry at a time (a 2 h 41 min film is 636,000 chunks, 7.6 MB in hundreds of copies), and wrote
  through a grow that failed. The index now keeps a bit per frame, the key frames and each sound chunk's place, sized
  once from the file's own counts: 1.6 MB for that film. Skipping (L1 / R1) works through all of it.
- **Every video opens faster, a short one too.** Each small read that missed the player's buffer went to the drive as
  a seek and a 4-byte read, twice for every number in the index: a short clip's index cost tens of thousands of trips
  to the drive, minutes over MMCE. Small reads now come out of the buffer.
- **VIDEO.TXT.** Each step of opening a video (the file, its index, the codec, the screen, the sound, the first frame)
  goes to VIDEO.TXT beside RIPPS2 until the picture shows, and to DIAG.TXT, so a video that never starts says where it
  stopped. A video RIPPS2 cannot play (a camera's MJPEG, say) says so and goes back to the list.
- An index that would go past the end of memory is not kept: the video plays, without skipping.

**PS1 names**
- **A game named by a code shows its name.** POPStarterGameInstaller names a game's files with a code and writes its
  name into conf_apps.cfg on the drive it put the game on. That file is now read from the drive the POPS folder is on
  (its root, or its OPL folder), as well as from RIPPS2's own settings: on the list and on the info page. Nothing is
  renamed: art, cheats, VMCs and the launch keep the code.

**All Games**
- **START rows.** A drive on Manual with nothing saved for it left All Games (and its own page) blank. Each such drive
  now has a row, START HDD / START HDD (EXFAT) / START USB / START MX4SIO / START MMCE / START NETWORK, after every game.
  Cross starts the drive and its games take the row's place. A START row is never saved, starred, opened or set up,
  and the random game never lands on one.

**Memory Files**
- **A file copied onto a memory card stays.** It was copied, then failed its read-back check and was removed ("READ
  OR WRITE ERROR: CHECK conf_apps.cfg"): a memory card cannot answer the 64-bit seek the check used.
- **A memory card folder lists in one read**, names, folders and sizes together, as uLaunchELF reads it, instead of
  a look-up for every entry: a 64 MB card full of saves was painfully slow.

**Languages**
- Every new line in all 32 translations.

## Build 129 (beta, v1.2.9-beta), changes since build 128

.pad, phase 2: the USB pad profiles RIPPS2 leads (docs/plans/pad-spec.md) now reach the games and the menu, and RIPPS2
writes them for you. The theme pack stays at edition 128.

**USB pads**
- **A profiled USB pad plays in games.** With the Pad Emulator on, every `PADS/VVVV_PPPP.pad` beside RIPPS2 (up to four)
  is checked and packed as the game starts, and PADEMU reads the pad as its profile says: no text and no file is read
  in the game. A pad PADEMU knows (DualShock 3 and 4, the ShanWan copy) keeps its own driver.
- **The game's button map.** `PADS/GAMES/<game ID>.pad` (`cross=circle`, `select=none`...) moves buttons for that
  game, on every USB pad.
- **A profiled pad steers the menu too**, from boot and as soon as its profile is saved.
- **Set Up A USB Pad** (Settings > Controllers): plug the pad in, let go, press each button and push each stick as
  RIPPS2 asks (SELECT on your PS2 pad skips one), try it live, save. RIPPS2 finds buttons, a hat d-pad, analog
  triggers and sticks (inverted ones too), writes `PADS/VVVV_PPPP.pad` and checks it with the reference reader before
  saving. An older file for the same pad is kept beside it as `.bak`.
- **My Pads** now says what a profile does: it steers the menu and plays in games.

**Languages**
- Every new line in all 32 translations.

## Builds 126 to 128 (beta, v1.2.8-beta), changes since build 125

The user's Halloween notes (10/31) and tester ahavasi's report on 125, with Ripto's CHEATS (build 126) and RiptOPL's
backend fixes (build 127). The theme pack moves to edition 128 with it.

**Sound**
- **The BIOS menu sounds at the console's own pitch.** The browser plays its menu sounds against 44.1 kHz, not 48 kHz:
  measured against the BIOS's own playback, the rips were 8.8% high. The ripper (and Media Studio) now play them as
  the browser does. The menu music was already right. **Rip your sounds again** (Audio settings > BIOS Sounds) to hear it.
- **Boot Sound: Off, On or On (fast).** On (fast) keeps the boot sound beside RIPPS2 on the memory card it starts from,
  read before any drive is up, so it plays as the pillars rise; picking it offers the copy. STATUS shows where the boot
  sound comes from, with a row that sets up On (fast). The boot sound plays with Sound Effects off too.
- **A rip refreshes Fast Boot's copy.** With Fast Boot on, a rip into another drive's AUDIO left the copy beside RIPPS2
  as it was (a deleted sound stayed missing after the next boot).
- **Deleting the AUDIO folder no longer loops the load** and blocks the pad: each place is asked once, and again only
  when a new drive comes up.

**Lists, art and pages**
- **PS1 art as fast as PS2 art from an ART Pack.** A PS1 game's art goes by other names too (the disc ID, the
  POPStarter launcher's XX.<name>.ELF): those are looked up in the pack's index, in memory, before the game's own drive
  is asked. A pack built now lists PS1 games as well, so a picture it does not hold costs no drive access. **Build the
  pack again** (Settings > Game Sources > Cache > ART Pack) to get this.
- **The list page's art fades in as one** on every theme (the icon, the cover and the background came in apart), at
  most 0.6 s after the first; it never delays a load.
- **RIPPS2's info page turns the cover to its back cover** and home again, on the screenshots' time.
- **Rating stars on the info pages at RIPFLOW's size** (143 x 18) on RIPPS2, RIPGRID, Adapt and Adapt Rx.
- **List Title and Description** (Settings > Interface): the CFG title and description beside the game list, as the
  theme has them, On or Off. RIPPS2's own theme leaves them off; the info page keeps them.
- **Sizes on MMCE** (read from the file's end where its driver gives no size); a "0 MiB" is no longer shown.
- **PS1 Duplicates** (Settings > Interface): a game that is both a POPSTARTER VCD and an Ember image shows once, as the
  one you pick (Both by default).
- **POPStarterGameInstaller's numbered PS1 games show their names** from conf_apps.cfg (display only).
- **The boot keeps the pillars rising** while a theme kept on a drive comes up, instead of holding the sky.

**Navigation**
- **The sidebar's new flow.** Circle on a page opens the sidebar on the drawer of the page you are on; Left or Circle
  there collapses it to the icons; from the icons Circle closes it (Left too when the bar was out of sight).
- **Select and Back hints** while the sidebar has the pad, on the info page and on Launch Disc and Memory Files.
- **RIPFLOW without the sidebar:** L2 / R2 step through the covers as L1 / R1 do, and Up / Down tip the case.
- **Tooltips stay 6.9 s** (were 4.2 s).
- **Set Metadata's top line** names the library and the file.
- **Starting a drive for a launch** shows an estimate (from that drive's last start) with a bar, and waits 75 s (a Manual
  HDD could take longer than the old 30 s, so the first Cross gave up).

**Controllers: .pad (RIPPS2 leads it)**
- **The .pad format, version 1** (docs/plans/pad-spec.md): one text file a USB pad, named by its ID (2563_0575.pad),
  and the 180-byte block a launcher hands PADEMU. The reference reader, packer and decoder are src/padfile.c in the
  patch series, for any launcher to use. **Settings > Controllers > My Pads** lists the profiles in the PADS folder
  beside RIPPS2 and says what is wrong with any it refuses. PADEMU reading them comes in a later build.

**PS1 and POPSTARTER**
- **POPSTARTER's in-game reset pictures in RIPPS2's look** (extras/POPS: IGR_BG.TM2, IGR_YES.TM2, IGR_NO.TM2): copy them
  into POPS beside POPSTARTER.ELF. Drawn with RIPPS2's own in-game menu renderer.

**Builds**
- **RIPPS2-lite.elf**, a second, smaller ELF (about 2.2 MB against 2.7 MB) without the programs RIPPS2 carries as data:
  PS2BBL (BIBLE) and Neutrino. Their installs say so and write nothing; everything else is the same.
- **A Neutrino install on a memory card gets an icon** (the browser called the folder corrupted data).

**From RiptOPL (build 127, backend only)**
- The ShanWan PS3 copy pad (2563:0575), Neutrino's SMB backend, faster BDM VMC saves, Jak and Daxter defaults, the
  .hack IOP overrun pads, background music that stops on a stream with no audio, MX4SIO writes a sector at a time,
  the CDVDMAN streaming callback, and the root certificates trimmed.

**CHEATS in the in-game menu (build 126)**

Contributed by NathanNeurotic (Ripto); not tested on a console yet.

- **CHEATS in the in-game menu** (Settings > General > In-Game Menu > Cheats, Off by default). With it on, a game
  with a cheat file and Cheats on gets a CHEATS item, second in the menu: a page with each of the file's cheats and
  ON or OFF beside it. Cross turns a cheat on or off; the change is written on RESUME. A cheat turned off stops
  writing; what it already wrote stays. The menu's items share the room of the five rows when CHEATS is there, so
  the panel and RIPSHOT's buffer keep their size. Not for a disc game or with Mode 6, and only at the default
  module address (as the menu's stack).
- **The cheat engine's code list lives after the IOP modules** (2 KB), not in ee_core, so the stack keeps its room
  (3328 bytes, the floor is 3072). Every game with cheats gets it there; without the room the game's cheats are off
  and the log says so.
- The page lists every cheat of the file, ticked ones first if the 250 codes cannot hold them all. Hook codes are
  always planted, so a cheat turned on mid-game finds its hook. The idea and the cheat rules are RiptOPL's In-Game
  Menu's (NathanNeurotic/RiptOPL #184, Open-PS2-Loader #1155), built here on RIPPS2's own menu.

## Build 125 (beta, v1.2.5-beta), changes since build 124

The user's notes of 10/29.

- **The video player's buttons.** Cross pauses and plays, Circle (or SELECT) stops, START loops the video (the volume is
  kept through a loop), L1 / R1 jump 10 s back and on (to the key frame on that side; the file stays open, so it is
  quick), L2 / R2 turn it down and up in steps of 5, eased on the sound itself so no step clicks. The volume starts at
  100 for each video. Its hints, in the theme's own glyphs, are hidden as it starts, so the first frame is the video;
  any button brings them up, they fade soon after while it plays and stay while it is paused. The volume pops in as a
  number with a bar, in RIPPS2 Sleek, and fades quickly once the buttons are let go.
- **Memory Files: the open folder is the first row.** It shows how many entries are there, how many are marked, the
  files' size and the drive's free space; Cross or Square on it marks them all (or, any marked, none). ACTIONS adds
  INVERT MARKS and SIZE AND FREE SPACE (the marked entries, folders all the way down).
- **A .tar is a blue folder.** Open it to see what it holds; PASTE puts files in (a member of the same name is
  replaced): PNG and JPG go in as they are, a picture bigger than 512 on a side is shrunk to a full-colour PNG, a BMP
  becomes a PNG, and a kind of picture RIPPS2 cannot read is left out. COPY then PASTE elsewhere writes members out;
  DELETE takes them out. Each change is written beside the archive and swapped in only once whole. MERGE A .TAR INTO
  THIS stays in its ACTIONS.
- **Cover Art Download in HD.** It asks first: HD (280 x 400, sharper on an HD screen, about 70 KB) or Standard
  (140 x 200, as Open PS2 Loader's). Both stay 8-bit with dithering; a game that has a cover keeps it.
- **Recent games' settings are kept in memory** (at most 64 KB, as packed text): a game looked at again shows its
  info as soon as the cursor stops, with no read. Saving a game's settings, a drive change or a change in Memory
  Files forgets them, and a picture that cannot get its memory takes theirs first.
- **RIPFLOW's info page** keeps the source's name, with RUN and BACK either side of it.
- **A theme made for Open PS2 Loader** keeps the sidebar out of sight until Circle.
- **RIPFLOW shows five covers on a 16:9 picture** (720p, 1080i, or Widescreen on) and three on 4:3, as RIPGRID widens
  for the same pictures, until a count is picked in its settings. The choice is kept under a new key
  (`ripps2_flow_count`), so the 3 every older settings file saved reads as by the picture.
- **No flash of RIPPS2's own look at boot** with a theme kept on a drive: while that drive comes up (at most 6 s) the boot
  holds its sky, and the page fades up in the theme.
- **Fixed: the hold wheel was an oval in widescreen** (RIPDISC, the launch guard, Hold SELECT's themes): its notches now
  take the widescreen squeeze, as the button glyphs do, and the SELECT glyph sits in the middle of the ring.
- **Fixed: the default theme's launch disc spins** as build 122 meant (the key never reached the ELF: the build
  copies `elf/theme/conf_theme.cfg` over the patched file).

## Build 124 (beta, v1.2.4-beta), changes since build 123

The user's notes of 10/28.

- **The picture's position for each video mode.** Settings > Interface > Screen keeps H-POS, V-POS and Overscan for
  each Video Mode, so 1080i and 480i each keep their own centring: picking another mode brings back the position it
  had, and moving the picture saves it for the mode on screen. A mode never set starts from the shared position, so
  nothing moves on update, and the shared values are still written (an older build and BIBLE's early read see the mode
  in use's). The three hints end with the same note, in all 32 languages (`tools/lang124`).
- A test build's watchdog (`RIPPS2_HANG_WATCH`, never in a release) logs every thread's state every 2 s, to trace the
  freeze seen in the lab on a 38-game library with the menu music on.

## Build 123 (beta, released in v1.2.4-beta), changes since build 122

The user's notes of 10/28: pack the HDD's art and the MMCE's art apart (moving thousands of small files over USB has
failed before), then merge one `.tar` into the other; later pack only the new games' art and merge that small `.tar`
into the master instead of packing every ART folder again.

- **Merge one ART `.tar` into another.** In Memory Files, Triangle on a `.tar` offers MERGE A .TAR INTO THIS: that
  `.tar` is the one kept and updated, and RIPPS2 lists the other `.tar` files to merge in (the ones in that folder, in
  each started drive's ART folder and at its top). Cache > ART Pack offers MERGE a .tar into the pack in use, and right
  after a pack is built it offers to merge the new pack into another `.tar`. The panel every long job has comes first
  (what goes in, its size, how many pictures are in both, about how long), SELECT held to go on, then a box that names
  the kept `.tar` and the merged-in one with their picture counts. The merge draws RIPPS2's progress bar (which picture
  of how many, the time left; the back key asks before it stops).
- **The merged-in pictures win.** A picture in both (the same name, a PNG and a JPG of it alike, as the themes ask for
  them) comes from the merged-in `.tar`, the newer one. The two lists of games the ART Pack keeps (`RIPPS2ART.LST`) become
  one, so the games of both are still answered from the pack without their ART folders being asked. Members go across
  as they are, so a PC still opens the result as any tar.
- **The kept `.tar` is never at risk.** The merge is written as a new file beside it (`art.tar.tmp`) and only takes its
  name once it is whole and the drive holds every byte: a stop, a full drive or a pulled card leaves the kept `.tar` as it
  was and removes the unfinished copy. The room is checked first on drives that can say (MMCE and the APA HDD cannot: a
  full one stops the write cleanly). A merged `art.tar` gets its index beside it (`art_cache.bin`), so the next boot reads
  no headers, and when it is an `art.tar` at the top of a drive's ART folder it becomes the pack in use.
- **Then the merged-in `.tar` can go.** A last box asks, naming both: DELETE (the merged-in one) and KEEP (the
  destination, now with every picture of both). START deletes it, Back keeps it. The kept `.tar` is never offered for
  deletion.
- 24 new strings in all 32 languages (`tools/lang123`). Memory Files' Triangle menu is as wide as its longest action.

## Build 122 (beta, released in v1.2.4-beta), changes since build 121

The user's notes of 10/28.

- **Zoom, a new Launch Disc.** The disc arrives as Pop In's does, holds a moment, then grows smoothly to a size that
  reads clearly and stays there until the game takes the screen. It is RIPFLOW's now (it spun), and Adapt's and Adapt
  Rx's from theme edition 122 (`launch_disc=zoom`). Flow and Grid > Launch Disc lists it after Spin.
- **A launch disc on every theme.** The default theme and RIPGRID show no disc on their main page, so the game's disc
  spins in as it launches there (RIPGRID's popped in). A theme that does not say (any theme made before
  `launch_disc`) pops the disc in, so everyone sees it and can turn it off: Flow and Grid > Launch Disc always wins,
  and a theme can say `launch_disc=off`.
- Zoom and the Launch Disc hint in all 32 languages (`tools/lang122`).
- Tried and left out: bringing audio up right after the settings, before the fonts and languages. In the lab the
  boot sound came at the same moment either way (3.90 s after the sky, the copy on the card), so the wait is not in
  that part of start-up and audio still comes up at its end.

## Build 121 (beta, v1.2.1-beta), changes since build 120

The user's note of 10/28: the boot sound should play with the pillars, not seconds later, when the sounds live on a drive.

- **The boot sound on the memory card.** RIPPS2 started from a memory card (through BIBLE, FMCB or OSDMenu) reads its
  card from the first moment, but an AUDIO folder on the HDD or a USB drive only once that drive is up, so the boot
  sound came about four seconds after the pillars. After BIOS Sounds > Rip writes the sounds to a drive, RIPPS2 says so
  in one line with the sizes and START copies `boot.adp` (about 360 KB) beside RIPPS2 on the card. The boot reads that
  copy before any drive's. Ripping again offers it again, so the copy follows the set; with no room on the card there
  is no offer and nothing changes. RIPPS2.elf is not any bigger.
- Two new messages in all 32 languages (`tools/lang121`).

## Build 120 (beta, released in v1.2.1-beta), changes since build 119

The user's note of 10/28: no display pops from BIBLE into RIPPS2, and BIBLE in RIPPS2's video mode and Widescreen.

- **RIPPS2 starts on the sky.** Before its settings load, RIPPS2 reads three keys straight from its settings file
  (Video Mode, Widescreen and the sky saved for BIBLE), so the screen starts in the user's mode, not Auto first and
  the saved mode a moment later. Its first fill and the frame while the settings load are that sky, not black, and
  the boot shows the sky alone until the towers fade up over it. BIBLE's own build (its main branch; RIPPS2 still carries PS2BBL 1.2.0 until BIBLE is signed) starts in the
  same mode, fades its logo away at a launch and leaves the same sky on screen, so the TV keeps one signal and one
  picture from BIBLE into RIPPS2.

## Build 119 (beta, released in v1.2.1-beta), changes since build 118

The user's notes of 10/27 on v1.1.8.

- **The sidebar out of sight on the info page.** With the categories as the sidebar it was drawn over the info page,
  over the game on RIPPS2's own info page and on the themes made for OPL. Now, on every theme, the info page is the
  game's: the sidebar stays out of sight until Left brings it out, Circle or Right put it away and the page stays, Up /
  Down step the games, and Circle with the sidebar away goes back to the list. A theme that wants it drawn there all the
  time says `info_sidebar=1` (none of the built-in ones does).
- **The ART Pack's flow as the other long jobs have it.** Each picture is sized as the ART folders are looked at (the
  count and the size shown as it goes), the drives are offered fastest first with their free space, and only where the
  pack fits (a FAT drive under 4 GB; MMCE and the APA HDD cannot say, and a full one stops cleanly). The panel every long
  job has (COMPRESS TO ZSO's) shows the pictures, their size, the ART folders and about how long it will take, SELECT
  held to go on. The build draws RIPPS2's progress bar: how much of how much, the percentage, which picture of how many
  and the time left; the back key asks before it stops.
- **Roboto on the long jobs' panel and bar.** The panel (SELECT held) and the progress bar of the ART Pack, COMPRESS TO
  ZSO and COPYING were drawn in the theme's display face (Adapt's Planet N); they use RIPPS2's Roboto now, as its
  messages do, on every theme.
- **RIPPS2's memory card save no longer shows as corrupted data.** A tester's console showed RIPPS2's save as corrupted
  data. The lab found why on a v1.60 browser (SCPH-30004R, 2001): it calls any icon with more than one shape corrupted,
  so the hat ringing its bell (three shapes) never showed there, while later browsers animated it. The hat is one shape
  now (the browser still turns it), and the save's title is in the full-width Shift-JIS the browser reads (v1.60 showed
  the plain text title as nothing). RIPPS2 puts the folder right whenever the settings load from the card or are saved
  there: a missing or older `ripps2.icn` and an older `icon.sys` are written again (an icon file is removed first, so a
  rewrite is never cut short), and on a card without room for the icon no bare RIPPS2 folder is left behind. BIBLE's
  folders get Shift-JIS titles too. A folder inside the save (AUDIO, with Fast Boot) was checked: the browser shows the
  save fine with it.
- **EXIT never black.** The in-game menu's EXIT goes to the browser unless the IGR Path names an ELF the reset can load
  that is not RIPPS2 itself. The browser is the console's own boot: FreeMcBoot, PS2BBL, OSDMenu or BIBLE when one is
  installed (and RIPPS2 again with BOOT LOCK on), the PS2 browser when none is. An empty IGR Path no longer loads
  RIPPS2's ELF straight after the game (the black screen of issue #3, which builds 116 and 117 fixed only with BOOT
  LOCK on), and a path the reset cannot reach (MMCE, the HDD, a network share: only the memory cards and USB from
  SYS-CONF are there after it), a memory card file that is not there, or RIPPS2's own ELF goes to the browser too.
  STATUS says when an IGR Path is passed over, and the IGR Path hint says all this.
- **No text past its box.** The chooser (the ART Pack's drives, BIBLE's cards, the editor's menus) ran a long item past
  its edge; the items are kept inside now, the chosen one scrolling. The progress bar's lines and the long jobs' panel
  head are fitted too, for the languages that run longer than English.
- **No stretched art in 16:9.** In 1080i or 720p with widescreen on, a box made for 4:3 is shown 4/3 as wide, so a game's
  picture filling it (its background art, its screenshots: the Storage viewport, the info page) was stretched. Now it shows
  its middle 3/4 instead, cropped rather than squashed, on every theme without a key; a cover, logo or icon drawn in such
  a box keeps its shape at 3/4 of the width, in the middle. A theme's `<name>_widecrop=1` still asks for the crop on any
  art, and `<name>_widecrop=0` now turns it off.
- **The About page's testers.** ahavasi (Discord) and DarkNerdShawny (GitHub issues) join the testers, and a line thanks
  everyone testing on Discord and opening issues on GitHub, so every tester after them is in it too. The music's
  decoders (Ogg Vorbis by Xiph.Org, minimp3 by lieff) are credited, and Roboto is named as the messages' face as well
  as RIPFLOW's. All in 33 languages.
- **No boot stuck on the towers (v1.1.8).** With a language file on the memory card and a sound set in the AUDIO folder
  beside RIPPS2, v1.1.8 could stop on the towers at boot. The language made the boot's first part take longer, and the
  early boot sound (build 118) was then sent to the sound chip from the main thread while the I/O worker loaded a drive's
  drivers; both take IOP memory through the same unguarded channel. The I/O worker sends it now, every time, right
  after the job it is on, so it is still in for the towers' first frame.
- **Your media plays with Music off.** The media player's tracks and the file CD player played nothing when Music
  (Settings > Audio) was off. Music off now keeps only the menu music away: your own tracks always play, as a disc in
  the CD player already did.
- **BIBLE's splash in your colours.** RIPPS2 saves the sky its Storage page draws, in the Color Theme you picked (a
  Color Sweep's first colour), with its settings (`ripps2_bible_sky`). BIBLE reads it from the RIPPS2 folder its AUTO
  entry starts, so its splash matches your theme without RIPPS2 touching BIBLE's own config (a `BIBLE_COLOR` you set
  there still wins).
- **Source Name: Pop In and Name.** A new choice (Settings > Interface > Layout > Source Name) has both: the
  source's name pops in big as the source changes, and stays under the games as Shown has it (on RIPFLOW with RUN and
  SOURCE either side). RIPFLOW's own default is now written down as Shown; pick Pop In or Pop In and Name to bring the big
  name back there. Themes can ask for it with `source_name=pop_name`. All 32 languages.

## Build 118 (beta, v1.1.8-beta), changes since build 117

The user's notes of 10/27: the boot sound with the first frame, and covers from one file.

- **The boot sound with the towers' first frame.** It was the first sound of the whole set, which the I/O worker reached
  only after every drive's start and list, so it came in with the list. Now it is the I/O worker's first job at boot,
  queued as soon as the settings are read (with Fast Boot the AUDIO folder is known then; else the one beside RIPPS2, or
  the disk theme's own sound), and it is ready when the towers start. The rest of the sounds load after it without
  starting audio over underneath it.
- **ART Pack** (Settings > Game Sources > Cache). Packs the ART folder of every started drive into one `art.tar` in the
  ART folder of the drive you pick. Each drive is measured as it reads a few of its own pictures and the fastest is
  listed first. The pictures go in as they are (a plain tar a PC opens), the ART folders are left alone, and the same
  button removes it.
- **Covers read through the pack's index.** Turning the pack on uses RiptOPL's art.tar engine with its index written by
  the build (no first-boot scan), looked up in sorted order, with the pack's drive tried first. The pack lists the games
  it was built for: a picture of one of them that the pack does not hold is not looked for in the ART folder at all (no
  listing, no failed open on an SD2PSX). Pictures in the pack can be PNG or JPG, under RIPPS2's names or OPL Manager's
  (`_BG_00`, `_SCR_00`, `_SCR_01`). Art RIPPS2 fetches or develops later is noted beside the pack (`art_new.txt`) and its
  game asks its folder again; PS1 games, whose art goes by other keys, always do.
- **AUDIO and MEDIA's README.txt** say where each belongs: AUDIO beside RIPPS2.ELF (read first at boot, the boot sound
  with Fast Boot), MEDIA on your biggest drive (nothing in it is read at boot). AUDIO's lists .mp3 too.

## Build 117 (beta, v1.1.7-beta), changes since build 115

Builds 116 and 117 together: BOOT LOCK through the boot loader the console really starts (issue #3), drive pages that
show their games on Manual and launch from them, the sidebar's keys alike on every theme, RIPFLOW's case tilt, the
music and the menu sounds made safe on an SD2PSX, and RIPSHOT on MMCE.

### BOOT LOCK
- **FMCB and OSDMenu, not only PS2BBL.** BOOT LOCK finds the boot loader on your memory cards and writes its own
  config: FMCB's `LK_Auto_E1` (SYS-CONF/FREEMCB.CNF, FMCB_CFG.CNF for FMCB 1.8), PS2BBL's `LK_AUTO_E1`, and for
  OSDMenu, RIPPS2 as the first item of its menu (OSDMenu starts nothing by itself). Turning the lock off puts back
  what the loader started before, line for line.
- **A game's EXIT goes through your boot loader.** With the lock on and the IGR Path empty, EXIT goes to the browser,
  which starts the loader, which starts RIPPS2 (a straight load of RIPPS2's ELF after a game was a black screen). The
  lock no longer fills the IGR Path with RIPPS2's own ELF, and clears one it set before.
- **Messages that say what happened:** which configs were set, a loader with no config to change, a card that is
  write protected, a loader BOOT LOCK cannot set, and RIPPS2 sitting where the loader cannot start it.

### Drives on Manual
- **A drive's page shows its games before it starts.** BDM Games, HDD Games, MMCE Games and the others on Manual show
  that drive's part of All Games' master list (with Fast Boot, from the first frame). SELECT, refresh, or Auto brings
  the art and the drive's own list.
- **A game starts from a waiting drive.** Pressing X on a game whose drive is on Manual starts that drive, waits for
  it to list the game and launches it ("the HDD is not connected" and the endless wait are gone). The HDD is given
  three seconds to answer before it counts as missing.

### The sidebar, on every theme
- **One set of keys.** With the categories as the sidebar (Layout > Category Layout > Sidebar), every theme works the
  same, themes made for OPL included: Circle opens the sidebar on every page, and Left does on a list; Right never
  steps a source. L1 / R1 are the theme's own again: a list turns whole pages the way OPL does (unless Page Buttons
  gives the pages to L2 / R2), RIPFLOW walks its covers.
- **RIPFLOW and RIPGRID** walk their covers on Left / Right and go round their ends (the last cover after the first);
  Left never opens the sidebar there: Circle does.
- **RIPFLOW's case tilt.** Up / Down, or the left stick, tip the centre case back and forth instead of changing the
  source. The sources are in the sidebar's drawer. Theme key: `flowtilt=1` (RIPPS2-themes edition 117).
- **Launch Disc** leaves L1 / R1 alone; **Memory Files** steps its orb formations with them.
- **The RIPDISC and theme boxes** start flush with the sidebar's bar, and **the sidebar is drawn over everything** on
  the page. Built-in sidebars as before: Adapt's XL bar, RIPFLOW's hidden one.

### Music and sounds
- **Music that keeps playing on an SD2PSX.** A failed file lookup anywhere on the card (a missing cover, a settings
  probe) broke the reads of every other open file, and the `.wav` and `.mp3` music read through a bare file stopped
  after a message box or a few menu changes. They now read through the same source as the Ogg music, which caches
  and opens the track again when the card loses it, round the loop included.
- **Menu sounds load whole.** A short read is read again and the sound's length checked, so a sound is never played
  half loaded (the sounds that "bugged out and played strangely").
- **BIOS Music rip** writes with the background I/O held, so the rip and the music never race for the card.

### RIPSHOT
- **RIPSHOT on MMCE.** A game started from an SD2PSX or another MMCE device gets its roll on the SD
  (MEDIA/RIPSHOT/<ID>.ROLL) like a USB drive's, so in-game screenshots work there instead of "not for this game".
  Games on the APA HDD still say so: the HDD's roll needs a partition of its own, which comes in a later build.

## Build 115 (beta, v1.1.5-beta), changes since build 114

The first real-hardware rounds on an SD2PSX (LinkRetro's SD2PSXTD on sd2psXtd 1.4.0), the testers' reports since
v1.1.4, and the user's notes of 10/25 and 10/26: MMCE and the pad sharing one bus, RIPPS2 living on the SD, Fast Boot,
the sidebar and themes of two files, the BIOS music made clean, MP3, a CD player for your own tracks, and BIBLE that
never copies RIPPS2.

### Fast Boot
- **Game Sources > Cache > Fast Boot.** A boot reads RIPPS2's own drive only: `RIPPS2.FB`, a few lines beside
  RIPPS2.ELF, names where the settings (and All Games' master list beside them) and the sounds are, so there is no
  memory card scan, no redirect and no AUDIO search over every drive. Every list shows from its cache.
- **The other drives wait.** Turning Fast Boot on sets RIPPS2's own drive to Auto and the others on Auto to Manual
  (unless Automatic Refresh is on, which starts them at boot as before). **SELECT on a page starts its drives** and
  brings their art; on All Games it starts every drive waiting on Manual. A game from a waiting drive starts it.
- **The sounds beside RIPPS2.** Turning it on copies your sound set, and the music when the drive has room, into the
  AUDIO folder beside RIPPS2, the first place the boot looks.
- **DIAG.TXT** has the boot's steps with their times (settings, sounds and how long the menu sounds waited for them,
  the menu up), so a hardware run shows where a slow boot spends its time.

### MMCE and the pad
- **Game ID on by default.** RIPPS2 sends the game's ID itself and waits on screen while the SD2PSX makes the game's
  card (the busy bit clear and its file system answering), seconds counting, START skips. The device's own history
  tracking acts too late for a streaming game: that was Burnout 3's long black screen and hang.
- **Pad reads that miss keep the last buttons** for up to 250 ms, then let go with no repeats on old data (a missed
  read counted as nothing pressed, so one press became several). **Pad First** (MMCE settings, on): covers come in
  small pieces with the pad read between them.
- **Always analog.** A pad left in digital mode is asked for DualShock mode again every 2 s while idle; a receiver
  that lists no DualShock mode (8BitDo) is asked three times anyway. Each ask is in DIAG.TXT.
- **Lists load once**: each shows from its cache; a quiet check of the drive pulses SELECT's hint when the list
  changed (Trust Cache, Game Sources > Cache). All Games takes a source's answer quietly when it has the same titles.
- **STATUS > SAVE DIAGNOSTICS** writes the hardware log (pad gaps, MMCE request times, the busy bit, each launch's
  steps) to DIAG.TXT beside RIPPS2; an MMCE launch writes it by itself.
- **Memory Files copies are checked** (size and CRC read back), and a copy to a card in an SD2PSX says how long to wait
  before power off. Settings save to `mmce0:/RIPPS2` (the root mmceman opens).

### BIBLE
- **RIPPS2 is never copied.** PS2BBL 1.2.0 starts RIPPS2 where it is (a memory card, USB or MX4SIO). RIPPS2 running
  from MMCE or the HDD, which 1.2.0 cannot read, on a card with PS2BBL Extended (an SD2PSX BOOT card): BOOT LOCK sets
  that config to start it from MMCE. Otherwise the message says where RIPPS2 has to be.
- **"RIPPS2: Setting up BBL 1.20"** names every step; the panel says it is for standard 8 MB PS2 memory cards (a
  MagicGate card, or an SD2PSX or MMCE BOOT card), names slots 1 and 2, and that PS2BBL reads slot 2's config first.
- **Drives come back after the IOP restart.** BIBLE (and the NBD server) restart the I/O processor, and every drive's
  "module loaded" mark survived it, so USB, the HDD and MMCE never loaded again ("everything gone and empty" until a
  power cycle). They load again now. A refused card write says the card was put back, and that an SD2PSX may protect
  itself until the console is turned off and on.
- **RESTORE** puts back what BIBLE moved aside on a card (BBL 1.20 kept beside it, nothing deleted).

### Music and sounds
- **MP3** (minimp3, CC0): Memory Files plays .mp3, an .mp3 in AUDIO is music; an ID3 tag is skipped.
- **A CD player for your tracks.** Memory Files: marked .wav, .ogg or .mp3 tracks opened together play as one disc
  in Launch Disc's CD player panel, over the towers lit by the music; Left / Right the track before or after, each
  plays to its end and the next follows. One track opened alone plays there too.
- **WAV music read in 32 KB pieces** (it was 4 KB: 43 reads a second for CD audio on MMCE, where it stuttered in the
  menus and played clean in the media player).
- **BIOS Music** plays clean past 2:33 (a retriggered note never ended: noise), levels re-measured. **The ripped
  track becomes the music** (Menu when both were ripped), saved at once, on every theme. **Choose where rips go**:
  BIOS Sounds and BIOS Music list RIPPS2's own drive first ("read first at boot"), then each started drive with its
  free space.
- The music plays everywhere but the CD player, the media player and the pickers' previews, which stop and restart it.

### Navigation and the sidebar
- **Sidebar styles Classic and XL**, the bar sliding with RIPFLOW's easing and drawn through the morph; Left reaches
  it from lists and info pages, Up / Down run along it (Storage to Launch Disc, its last source to Memory Files),
  Circle with it hidden brings out its icons. RIPFLOW keeps Left for its covers; Memory Files' L1 / R1 are the
  formations. **Category Layout** (Across the Top, Sidebar, Menu) as one theme key.
- **RIPGRID stops at the list's ends**: Up on the first row and Down on the last no longer change the source; Circle
  (the Storage drawer) or the sidebar does.
- **R3** stars a game; held 4.2 s it hides or shows the stars. **Hold SELECT** opens the theme window (no freeze: the
  window took a lock its own frame already held). **Recent Games**: its own page, 1 to 99.
- **Game options**: "Set Metadata (Rename)" just above Delete on every game, PS1 games and apps included (it opens the
  details editor; its ACTIONS rename, on All Games rows on the game's own drive). The rows start under the game's name
  (the first one sat on it).

### Themes
- **A theme of two files**: an image a theme names but does not ship is RIPPS2's own. Planet N Condensed built in,
  RIPPS2's badge set, `loading_mark`, `category_layout`, `hints_flank` (Cross RUN and Circle SOURCE either side of the
  source name, OSDSYS style). Adapt and Adapt Rx edition 115 are conf_theme.cfg and one picture each.
- Option names in Roboto on every theme; one notification face; Text Weight Normal or Bold; one title place on every
  page of a kind; message boxes that only inform have one OK.

### Games, art and launchers
- **Art under every name** (any case, .png / .jpg / .jpeg, decoded by content, big pictures shrunk; OPL Manager's
  `_BG_00`, `_SCR_00`, `_SCR_01`; PS1 disc IDs) and **All Games shows Ember PS1 and PS2 games together** (issue #4).
- **POPSTARTER's two file sets**: POPS_IOX.PAK with POPS.PAK, or with POPS.ELF and IOPRP252.IMG (as AnimMouse's
  POPS-binaries and POPSLoader lay them out). RIPPOPS copies every one it finds; a drive launched anyway is not asked
  about again.
- **The in-game menu's EXIT** goes back to the RIPPS2 that launched it (memory card or USB), a stale path passed over.
- A drive on Manual: its first answer is read again, so its list comes whole.

### Underneath
- The new words in all 33 languages (tools/lang115 and tools/lang115b).
- Host tests follow the new behaviour (the grid's ends, POPS copies, the music rip's result).

## Build 114 (beta, v1.1.4-beta when released), changes since build 113

The user's plans of 10/22: All Games before the drives answer, hide and delete games, the launchers found and
remembered, a smaller ELF for memory cards, and the field reports from FifthFox (iLink, size) and Berion (APA). And of
10/23: launches that never run into RIPPS2's own reading and writing, every settings page on one screen, one HDD, new
Color Themes and the Color Sweep, and one newer Roboto with weights. Then: a theme list on the SELECT hold, games
compressed to ZSO and back, a launch guard that only shows when a wait is long, and RiptOPL's guarded exFAT driver.

### RiptOPL brought up to date
- **RiptOPL rebuild/main 57c45b4 merged** (192 commits since 3cd7f89): i.LINK logs back in after an IOP reset and
  RiptOPL's i.LINK driver rides with Neutrino and POPSTARTER (#1018, FifthFox's iLink report), the in-game menu
  from the VBLANK handler (#984), **compatibility Mode 8, Slow Reads** (#924: Accurate Reads at the CD rate for DVD
  games, OPL core only, ripto's fix for games that fail on fast reads), the USB / MX4SIO / iLink discovery waits skipped, VMC and ZSO fixes, Ember's
  starting disc from discs.txt, and the translation format checks. RIPPS2's own sound voices, in-game menu and
  keyed language files kept their build 104 to 113 behaviour on top.

### All Games, whole from the first frame
- **The master list.** Every game All Games lists is kept in `allgames.bin` beside the settings (mc0:/RIPPS2, or
  where Save Settings To points). At boot All Games shows all of them at once: a game whose drive has not answered
  yet is listed and waits for it, and is swapped for the real row the moment its drive's list comes in.
- **Drives on Manual stay instant.** Their games are listed too; Cross on one starts its drive, waits for its list
  and launches the game. A drive that is turned off, or started and silent for 40 seconds, drops its saved games.
- Written in place only when the list changed and no started drive is still to answer, never with Write
  Operations or Fast Cache off; a short or damaged file is ignored, never half read.

### The launchers you keep, found once
- **RIPPS2 searches the started drives** for POPSTARTER, the POPS files, Ember, Ember's BIOS and Neutrino and
  remembers where each one is, by drive kind (`launchers.txt` beside the settings). Every launch reads them from
  there after the places RIPPS2 always looked, and every launch that finds one notes it.
- **Settings > Game Sources > Cache** shows each of the five as found (and where) or not found yet, with **Look
  now**. A launch that finds none offers the search, and the place found is kept for every launch after.
- **Ember** needs its files beside the games: when RIPPS2 knows a copy elsewhere, START copies Ember (or its BIOS)
  there and starts the game. **RIPPOPS** copies the POPS files from where RIPPS2 found them. Both copy with the
  RIPPS2 progress bar (compression's panel), where they showed one still line for seconds.
- **Neutrino** is looked for at Settings' path, on the game's drive, on the memory cards and on every started
  drive before anything is offered; RIPPS2's own 1.8.0 is offered once, only when none is found anywhere.

### STATUS: drives first
- **DRIVES** opens the page: every started drive by kind, the internal HDD (APA)'s free space, each memory card's
  free KB, the MMCE card, and what is off. **START EVERY DRIVE** starts the rest.
- **LAUNCHERS**: one line each for Neutrino, POPSTARTER, the POPS files, Ember and Ember's BIOS, and **LOOK FOR
  THEM** (it can start every drive first). Then the homebrew and BIBLE as before. The page is now titled Drives,
  launchers and homebrew.

### Hide a game
- **Hide Game** in a game's Triangle options (on All Games and Starred Games rows too): the game leaves every list,
  All Games, Starred Games, Recents and Random Game included. The hidden list is kept on the game's own drive
  (`RIPPS2.HID` beside RIPPS2.LST), so it travels with the drive.
- **Settings > Game Sources > Hidden Games** lists every started drive's hidden games: Show Again, or Delete.

### Delete a game completely
- **Delete** now takes everything of the game's: every part of the image (ul.cfg rebuilt for a UL game), its CFG,
  its art and its cheats; on the internal HDD (APA) its partition, then its CFG, art and cheats in +OPL. Delete
  works on APA games, All Games and Starred Games rows (found on their drive at that moment), and hidden games.
- **Saves stay unless you say.** Its VMC, POPSTARTER saves and RIPSHOT pictures are kept unless you answer Yes,
  and a CFG or art another copy of the game still uses is kept and named. A last screen only START gets past.
- **Berion's APA check.** Before any partition goes (the HDD MANAGER's remove too), RIPPS2 walks the whole table:
  every header's magic and checksum, each link forward and back, every partition inside this disk, no size or
  alignment this disk cannot have, the chain closing at __mbr. A table written from an image of another disk size
  is refused with the reason, and nothing is touched. The walk runs again after, and `REMOVED.TXT` in mc0:/RIPPS2
  keeps what went, from where, the space freed and the table's state.

### A smaller RIPPS2.elf
- **One ELF, as before**, carrying BIBLE and Neutrino; POPSTARTER and Ember are found where you keep them, as
  since build 113. It is about 26 KB smaller than v1.1.3 with everything above in it: FreeType is started with only
  the modules RIPPS2 reads (TrueType, sfnt, the autohinter, the smooth renderer, CFF), so Type 1, CID, PFR, BDF,
  PCF, WinFNT, SDF and SVG leave the link, and the built-in fonts lose glyph names, extra name records and
  substitution tables (render-checked identical at 14 to 32 px).

### Safe launches, and the launch guard
- **No write runs into a launch.** FifthFox lost two card images and a USB stick, likely to a write cut by a launch's
  reset. A launch now stops RIPPS2's background writes the moment the game is picked (RIPPS2.LST, allgames.bin, the
  hidden lists, art, RIPSHOT, the games list cache), waits for one already started, and stops a drive's list read at its
  next entry.
- **Big writes start in step with the drive.** In the lab, a big write that started at an odd place in a file and ran
  across a 32 KB cluster now and then landed a cluster too early on exFAT, and the file's chain broke after it (found on
  a compressed game, studied on the PC). RIPPS2.LST, the list cache every started drive keeps since build 110, had that
  shape once a library's list passed one cluster: it is now one write from the file's start. Compression, RIPDISC's raw
  and audio rips, RIPSHOT's pictures and BIOS Music's WAV now write whole 256 KB pieces at multiples of it.
- **Every drive known for what it is.** RiptOPL's exFAT/FAT driver, as RIPPS2 builds it, now says a drive's format,
  cluster size and free space. STATUS shows them for every USB, MX4SIO, iLink and exFAT HDD drive. RIPDISC checks the
  room before a rip, and a game over 4 GB goes in 1 GB parts only on a drive that really is FAT32: an exFAT stick takes
  the ISO whole (before, the PS2 could not tell, so every drive but the internal HDD got parts). Memory Files checks the
  room and FAT32's 4 GB a file before a copy, and copies files over 2 GB right (a 32-bit count failed its own check).
  Compression, rips and copies write in whole clusters of the drive.
- **MMCE: mmceman brought up to ps2-mmce's main** (de28936f): its hook no longer blocks the second memory card port,
  which only MX4SIO needed. Compressing on an MMCE card renames the finished image into place, which sd2psXtd does from
  firmware 1.4.0 on. **Hotfix (10/24):** on an MMCE card RIPPS2 first writes and renames a tiny file beside the game, so
  older firmware is told in a second to update ([sd2psxtd.github.io/download](https://sd2psxtd.github.io/download)), with nothing changed, instead of
  after the whole work.
- **One background write at a time.** RIPPS2's own background writes now wait for each other (about 3 seconds at most;
  one that cannot wait is simply written next time), and none starts while Memory Files pastes, unpacks or deletes,
  while RIPDISC rips, or while a game is compressed.
- **RiptOPL's guarded exFAT driver.** RIPPS2 shipped the SDK's stock exFAT/FAT driver; it now ships the one RiptOPL's
  own releases build. A game on a damaged FAT chain is refused at launch (#986) instead of handing the game's
  driver wrong sectors to write its VMC to, and the merged RiptOPL's new VMC maker can reserve a card in one piece on
  USB and the other BDM drives (with the stock driver it refused).
- **The launch guard.** A game picked while RIPPS2 is still reading a drive or saving a list waits its turn: a glass
  panel fades in as RIPDISC's does, names what RIPPS2 is finishing, and RIPDISC's notches fill toward when it will be
  done (each drive's last list read is timed). The game starts by itself when the work is done. **START NOW** stops
  the work safely and starts at once; **Back** returns to the page the launch began on, unchanged. Music plays on.
- **Only when it is needed.** A wait of a second or two shows the loading icon over the page and nothing else; the
  panel fades in when the work will take longer, or has run past what it was expected to take.

### Settings, every page on one screen
- **Game Sources**: the BDM drives (USB, MX4SIO, PC Card, DESR, iLink) on a **BDM Devices** page of their own; the
  greyed Protocol row gone (the Network page has it). **Interface**: Video Mode, Widescreen, H-POS, V-POS and Overscan
  on a **Screen** page; VCD Games List Settings on PS Emulation only. **Flow and Grid** is **Layout**, with the
  category rows; **Colors and More** is **Colors and Text**, with **Text Weight**. Network keeps its rows and scrolls.
- The hub's names are shorter (PS Emulation, Controllers, Audio); General & System has its title; the POPSTARTER
  network page has one name and a notice that fits; the VCD list's label lines up; the Neutrino arguments page has
  its row's name; MMCE says On and Off; STATUS's BIBLE line fits; Artwork Settings gets **Missing Covers** (the Network
  page keeps its Cover Art download too); a game's options end with one **Achievements** row that opens the three.

### One HDD
- A PS2 has one internal HDD, APA or exFAT. **HDD Start Mode** (Off, Manual, Auto) is the drive's, whatever its format,
  and an exFAT drive no longer has an empty APA page beside it: Storage shows one HDD Games. An APA and exFAT hybrid
  keeps both pages, named by format. **BDM Devices Start Mode** Off turns off the drives on the BDM Devices page
  only: an exFAT internal HDD on Auto stays listed.
- **Network Connectivity** Off on Game Sources turns the network page off again (since the Protocol row moved, it
  had stayed in Storage until a restart).

### Colors
- **Color Theme** gains **Tangerine**, **Flamingo**, **Turquoise**, **Moonlight** (a ghostly white) and **Custom**:
  the new **Theme Color** picker shows each theme's color and is yours to pick on Custom, as the text colors are.
- **Color Sweep**: five colors the theme fades through, each for a few seconds, never fast enough to flash.
  **Rainbow**, then a sweep made from each Color Theme (an all-pink Flamingo, a ghostly Moonlight). **Sweep Colors**
  opens its five pickers and its speed (Slow, Normal, Lively), seen live; change one of RIPPS2's and it is kept as
  your own, under the name you give it (up to four; left as it is, "Rainbow" becomes "Rainbow 2").
- **Color Sweep, kinder**: a speed picked for one of RIPPS2's sweeps is kept as that sweep's own (no copy under a new
  name; a copy is made only when its colours change), and your own sweeps can be deleted (Sweep Colors > Delete This
  Sweep). While a sweep is on, Color Theme greys out and says Sweep, and the Theme Color box beside it shows plain
  grey; your Color Theme is kept and comes back when the sweep is Off.
- **The notch panels line up**: RIPDISC, the launch guard and compression share one frame, the same width and place,
  with the same wheel.

### The theme list
- **Hold SELECT** on a game list opens your themes in a glass panel, eight to a page, in the Settings font: pick one and
  the panel fades out and the theme loads (the one in use just refreshes the page). The built-in themes (RIPPS2, RIPFLOW,
  RIPGRID) come first, together, then the themes on your drives, in every theme list. **Settings > Interface > Hold
  SELECT**: List (the default), Cycle (the next theme, as before) or Off.

### Hide Game and Compression
- A game's Triangle options say **Hide Game and Compression** for an ISO or ZSO (USB, MX4SIO, iLink, the exFAT HDD,
  MMCE), named either way (Name.iso, or OPL Manager's SCUS_XXX.XX.Name.iso): **Hide Game** as before, **Compress to
  ZSO** (the game stays in your lists), **Hide and Compress** (hidden once the ZSO is made and checked; a cancel or a
  failure hides nothing), or for a ZSO **Uncompress to ISO**.
- **Room first.** Before anything starts, the drive is asked for its free space: the new image needs about the old one's
  size beside it while it works (the original stays to the end). Short of room, it says how much is needed and how much
  is free, and nothing changes. (RiptOPL's exFAT/FAT driver, as RIPPS2 builds it, now answers that question; MMCE cannot
  say, and there the work stops cleanly if the drive fills.)
- **Experimental, and asked twice**: a panel with RIPDISC's notches shows the game, its size, its drive and about how
  long it takes, and fills while you hold SELECT; then a second yes. A RIPPS2 progress bar runs the whole way
  (COMPRESSING 1 OF 2, 2 OF 2, CHECKING EVERY PIECE) with CANCEL, which removes what was written. In the lab a 1.2 GB
  game on the internal exFAT HDD took about 10 minutes and came out 82% of its size; the first estimate is set from
  that, and the bar's own estimate follows what it really gets.
- **Nothing is lost.** The ISO stays until the ZSO has been read back and every piece checked against it, and only then
  does RIPPS2 ask before removing it (Circle reads **Back (keeps both)** there: the ISO and the ZSO both stay). The lab showed why the check is there: written in pieces of any length, the
  driver now and then put a 32 KB cluster over the one before it, and the check caught it every time. The new image now
  goes to the drive in whole aligned 256 KB pieces, as RIPDISC's rips and Memory Files' copies always did. The ZSO starts with the OPL core (Neutrino does not read ZSO); its VMC, settings,
  art and cheats are the same game's. Uncompress makes the ISO again the same way.
- **Hidden Games too**: Settings > Game Sources > Hidden Games offers Compress to ZSO (or Uncompress to ISO) beside
  Show Again and Delete, and marks a compressed one PS2 ZSO. A hidden game stays hidden once compressed.

### Fonts
- **One Roboto Condensed 3.015** (SIL OFL), variable from 400 to 700, replaces the 2011 Bold and 2014 Regular for
  RIPFLOW and Settings; the Settings rows at 700 and 18 px.
- **A weight for any font**: themes can set `default_font_weight` and `font1_weight` ... `font15_weight` (100 to 900);
  `builtin:roboto` takes it as designed, any other face is drawn heavier in code.
- **Text Weight** (Colors and Text): Regular, Medium or Bold for the Settings tooltips, STATUS and About.
- **The language pack** carries the same Roboto, cut to each language's letters, for every Latin, Greek, Cyrillic and
  Vietnamese one, so Settings in Russian or Greek draw one typeface. RIPPS2-themes edition 114: Adapt and Adapt Rx
  use the built-in fonts (b.ttf, c.ttf and d.ttf gone), and the key glossary lists every built-in font.

### Achievements
- **BADGES starts Off**, and its note says what it gives: the games with achievements marked in your lists, with how
  many you have unlocked. It needs TELEMETRY: while TELEMETRY is off the row is greyed out, and it comes back with it.

### Credits
- **Neutrino beside RiptOPL** on the About page: rickgaiser's Neutrino named in the opening lines as the second
  game core, with its link, in a BUILT ON RIPTOPL, WITH NEUTRINO section.
- **TESTERS** closes with "Special thanks to all the YouTube love as well: glad to help however you reach me."

### Hotfixes in v1.1.4-beta (10/24 and 10/25)
- **No "400: hard drive not detected" box at boot on a console without an HDD** (a slim, or a fat with no network
  adapter). At boot RIPPS2 looks for an internal exFAT HDD whenever HDD Start Mode is not Off, and the boot folder
  search's last step loads the HDD driver too; with no HDD interface their failure came up as that box on every boot,
  HDD Start Mode Manual included (builds 113 and 114, found in the lab with the HDD taken out). Both checks are quiet
  now; an HDD page you start, or HDD Start Mode Auto, still says the drive is missing.
- **RIPGRID without Adapt's side bar**: the dark strip and its blue edge down the left are gone. RIPGRID has no
  sidebar; Circle picks the source there.
- **Compressing on an MMCE card asks the card first** whether it can rename (sd2psXtd 1.4.0 or newer), so older
  firmware is told in a second, not after the whole work.

### Underneath
- The new words in all 33 languages.
- Host test `test_ripps2_build114.py`: every part statically, the APA check against six synthetic disks, the
  master list's round trip and its refusal of a damaged or short file, the one-at-a-time write gate, the ZSO written in
  one stream, and elf/build.sh installing RiptOPL's guarded driver.

## Build 113 (beta, v1.1.3-beta), changes since build 112

The user's plans of 10/21 and 10/22: the Adapt sidebar, the legacy theme key, cutting the launchers RIPPS2 carried
but the user already has, the settings moves, and the RIPDISC hold.

### The category sidebar
- **Category Layout** (Colors and More: Theme, Across the Top, Sidebar; a theme sets `category_layout=sidebar`): the
  three categories as glyphs down the theme's side bar, in Adapt's frosted bar by default. On Launch Disc and Memory
  Files the bar runs the full height. No page titles anywhere: each category's name is the first item of its drawer.
- **Left on a list** (the cancel button on Launch Disc and Memory Files) focuses the glyphs: the game is let go and the
  hints are the sidebar's (Select, Back). Up and Down open each category's drawer beside its glyph; Cross enters it
  and Cross on an item goes there. Storage's drawer lists the sources (the two HDD pages read HDD Games (exFAT) and
  HDD Games (APA)); Circle on Storage opens it on the source you are on. The drawer is frosted like the bar and as
  wide as its longest name.
- The Adapt pack (edition 113) turns it on: `categories=three`, `category_layout=sidebar`, `sidebar_bar=pages`.

### Themes made for OPL
- **`categories=three` or `storage`.** A theme made for Open PS2 Loader (none of RIPPS2's keys) shows Storage alone:
  no category bar, Launch Disc and Memory Files first in the START menu, the cancel button back to Storage from
  either, L1 / R1 turning the list's pages as in OPL. A RIPPS2 theme from before the key keeps the three.

### Smaller ELF: the launchers you already have
- **Ember and POPSTARTER are found, not carried.** RIPPS2.elf no longer carries Ember Beta-2 or POPSTARTER (RIPPS2.elf
  goes from 3,197,444 to 2,738,756 bytes). A PS1 game starts with your own copy, found where RIPPS2 always looked
  (Ember in the drive's EMBER folder; POPSTARTER at the Settings path, in POPS, APPS or the top folder, as the game's
  own XX.<name>.ELF, or on the memory cards), and a missing one names the path it looked at. STATUS lost its two
  install rows. Neutrino and BIBLE are still carried. Both stay credited in About and the README.

### Settings, moved where they belong
- **Interface:** Hints and Glyphs (from Controller Settings) with Button Hints and D-pad Glyphs in it; Video Mode in
  the Display section with Widescreen and the offsets. Language is on Interface only.
- **Colors and More:** the category rows together (Category Layout, Category Bar, Category Order, Page Transition,
  Source Name) over the colours.
- **Game Sources:** Show Recents beside the Starred Games rows; BDM / ETH Prefix Path and HDD Spindown; and **Cache**:
  Fast Cache (each source's saved list, on by default; off reads every list from its source first, as before build
  110), Cache Game List (HDD APA) and Automatic Refresh, each saying what it does.
- **Game Launching:** In-Game Menu (with IGR Path, RIPSHOT and Develop Shots), GSM Defaults (only here now), and the
  BDM / HDD / SMB read-ahead caches (they act while a game runs, not on the lists). BOOT LOCK still fills an empty IGR
  Path.

### RIPDISC
- **The SELECT hold fills notches.** Twelve soft notches around the button fill clockwise as you hold, the one filling
  fading in, and HOLD sits clear of them (the old one-pixel ring wobbled and ran into the word).

### Underneath
- The new words in all 33 languages.

## Build 112 (beta, v1.1.2-beta), changes since build 111

The user (10/21): "i think were using the error red screen menu instead of the standard osdsys menu theme ... make it so you can select one other or both ripped ... make the osdsys one the default".

### BIOS Music
- **The menu music is the menu's own now.** Since build 100, BIOS Music ripped SNDWARNS: the music of the red screen, "Please insert a PlayStation or PlayStation 2 format disc", with that screen's tense opening and then waves. The browser's main menu plays the clock's piece, SNDCLOKS (5:04): the main menu's orbs are the clock (they stop when the clock battery is flat). Build 100 matched the two by their sound spectrum against a recording, and both pieces use one set of instruments, so the match could not tell them apart.
- **Choose which.** Audio Settings > BIOS Music asks: **THE MENU MUSIC (THE CLOCK)**, first and chosen, **THE RED SCREEN MUSIC (DISC WARNING)**, or **BOTH**, each with its length. The menu's goes in AUDIO as `bgm_00 Menu.wav`, the track RIPPS2 plays when no other is picked; the red screen's as `bgm_01 Red Screen.wav`, listed as Red Screen in Audio Settings > Music.
- **Ripped before?** Your `bgm_00 Menu.wav` is the red screen's piece. Rip again with THE MENU MUSIC to replace it, or BOTH to keep the red screen's as a track of its own.
- The clock's levels were measured the way build 100's were, on the PC (its hall and gain; the red screen's numbers came out exactly as before).

### Underneath
- The new words in all 33 languages.

### Hotfix (10/22/2026, still build 112)
- **The lengths in BIOS Music's chooser stay inside its box.** They began at the box's right edge and ran out of it (5:04 and 5:31 over the frame); they end inside it now.

## Build 111 (beta, v1.1.1-beta), changes since build 110

The user's notes of 10/21 and lukeatmynose's first report from a console (build 110).

### Music
- **The menu music you rip plays.** BIOS Music writes this console's menu music as a 24 kHz mono WAV, and the PS2's audio driver plays neither that rate nor one channel, so the rip was there (15 MB) and the menu stayed silent (lukeatmynose: "it generated a 15 MB .wav file, but the music does not play in the menu"). RIPPS2 now turns any 16-bit WAV in your AUDIO folder into 48 kHz stereo as it plays it: mono goes to both sides, another rate is filled in between its samples, and a 48 kHz file plays as it is.
- **Your music plays on every theme.** A theme from the pack (Adapt, Adapt Rx) without a `bgm.ogg` of its own played nothing; now it plays the track you picked in Audio settings > Music, or the one called Menu. A theme's own `bgm.ogg` and a Default Theme Music file still come first.

### Sounds
- **The same sounds are not loaded again.** Every theme change, the SELECT hold included, silenced every voice and wrote all 15 sounds back to the sound chip one by one: seconds from a memory card, with sounds cut off or late around it. RIPPS2 now checks which file each sound would come from (its path, size and date) and loads the set only when one of them changed. Stepping through RIPPS2, RIPGRID, RIPFLOW, Adapt and Adapt Rx with your AUDIO folder's sounds no longer touches them.

### Save Settings To
- **A drive you chose stays chosen with a memory card in** (lukeatmynose: "whenever a memory card is inserted, the system prioritizes saving to it, ignoring the specified save location"). At boot RIPPS2 looks for its save on a memory card first unless `config.path` beside the ELF points elsewhere, and that file can be out of reach at that moment (an HDD boot before its partition is up, a drive still starting), so the card's old settings won and the next save went back to the card. A save to a drive now leaves the same pointer in the card's RIPPS2 save, where the card check always sees it.
- **Choosing Memory Card again sticks.** The pointer to the drive was never removed, so the next boot followed it back there; Save Settings To > Memory Card now removes it.

### Look
- **The favourites star sits on its title's centreline**, on every theme (it sat with the icons, a few pixels low).
- **The highlight in Settings is centred on the choice's word** (it hung low, below the letters).

### Underneath
- lukeatmynose joins the testers on the About page.

## Build 110 (beta, v1.1.0-beta), changes since build 109

The user (10/21): speed every source up, and save the settings on any drive.

### Every source lists at once
- **Every source shows its last list the moment it answers.** Build 109 kept an MMCE card's game list on the card; now every source does. MMCE, USB, the internal exFAT HDD, MX4SIO, iLink and SMB keep `RIPPS2.LST` beside their CD and DVD folders, and the source is read again the next time you are idle on Storage, the list following whatever changed. With Write Operations Off no list is written.
- **The APA HDD's own list cache is on** (Settings > General & System > Cache Game List (HDD APA), switched on once for older settings), and the APA table is read again the next time you are idle, so a game installed from a PC still appears without a refresh.
- **MX4SIO pauses for the pads while it is read**, as MMCE does: both share the controllers' bus.

### Save Settings To, every drive
- **Settings > General > Save Settings To** offers USB Drive, MX4SIO, iLink and MMCE as well as Memory Card, Internal HDD and Custom Path, each with its own hint. A drive is saved by its type (`usb0:/RIPPS2`, `mx4sio0:/RIPPS2`, `ilink0:/RIPPS2`, `mmce0:/RIPPS2`) with its RIPPS2 folder made for it, so at boot only that drive's driver loads. A drive that is not connected says so and nothing changes. SMB and UDPBD cannot hold the settings: reaching them needs the settings.

### Info page
- **A game reached with the d-pad on the info page shows its size.** Square asked for it on the way in, so every game after the first read 0 MiB.

### Languages
- The new words in all 33 languages.

## Build 109 (beta, v1.0.9-beta), changes since build 108

From testers' reports (10/19-10/20).

### MMCE boots fast
- **A big MMCE library lists at once.** RIPPS2 keeps the card's game list on the card (`RIPPS2.LST`, beside its CD and DVD folders): at boot the games show from it straight away, then the card is read again in the background and the list follows whatever changed. A tester's 180 games took about 5 minutes to list on every boot, with nothing to press until then.
- **The pads keep working while a card is read.** An MMCE card shares its bus (SIO2) with the controllers; the list scan used to hold it from the first game to the last. It now pauses after each entry, and a frame after each game whose disc has to be read, so you can move around while it works.

### Save Settings To
- **Settings > General > Save Settings To:** Memory Card (RIPPS2's own save, as before), **Internal HDD** (a RIPPS2 folder on the internal exFAT HDD, else the APA HDD's OPL partition; the settings are read from there first) or Custom Path (the Custom Settings Path row, which now shows only for this choice). Every choice has its own hint. With no internal HDD it says so and changes nothing.

### Settings pages
- **A page's title stands clear of the line under it.** It sat on the line, which cut its descenders.

### Languages
- The new words read in all 33 languages.

### Hotfix (10/21/2026, still build 109)
- **Internal HDD is saved by the drive's type** (`ata0:/RIPPS2`), not by its mass slot (`mass0:/RIPPS2`). A slot number is only the order the drives came up in, so a USB stick could take it, and at boot an untyped slot made RIPPS2 try USB, MX4SIO, iLink and the HDD in turn (in PCSX2 the MX4SIO step froze the boot). Now only the HDD's own driver loads. If you chose Internal HDD on the first v1.0.9 ELF, choose it once more and Save Changes.

## Build 108 (beta, in v1.0.9-beta), changes since build 107

### RIPSHOT: screenshots from the in-game menu
- **SCREENSHOT is the in-game menu's third choice** (L1+L2+R1+R2+SELECT+START: RESUME, EXIT GAME, SCREENSHOT, ACHIEVEMENTS, POWER OFF). It takes **the exact frame that was on screen when the menu opened**, never a frame after it, and never the menu itself.
- **Pick where it goes:** ART (the game's screenshot art for your themes, at OPL Manager's 250 x 188), MEDIA (full size, in a folder named for the game) or BOTH. Each choice shows the file it will become (`SLUS_209.46_SCR3.PNG`, `SHOT 03.PNG`), its size, the drive and how many shots are left.
- **SAVE fades the menu off over the frame** and writes it then and there; **X KEEP / O DELETE** at the bottom decides, and the menu comes back with the count: `KEPT  4 LEFT`.
- **6 shots a game, on the game's roll.** Shots wait in `MEDIA/RIPSHOT` on the drive the game is on (each game with shots waiting holds about 4 MB; a blank roll is kept ready so a game starts at once) until they are developed. Developing frees the roll, so you can shoot, leave, come back and shoot again. A full roll says `ROLL FULL / DEVELOP IN MEMORY FILES`; a drive without room for a roll says `DRIVE FULL`.
- **Developing** turns a shot into an 8-bit palette PNG: `ART/<ID>_SCR.png`, then `_SCR2`, `_SCR3`... (the next free number, the one the menu showed), or `MEDIA/<game>/SHOT 01.png` at full size.
  - **Manual** (the default): open `MEDIA/RIPSHOT` in Memory Files. Each game's roll lists its shots; **VIEW** shows one full screen straight from the roll, **ACTIONS** develops it, develops them all or deletes it ("Delete this shot?" asks first). At startup a toast says `3 SHOTS ON THE ROLL` when any are waiting.
  - **Auto:** back in RIPPS2, once the game list is up, they develop in the background while you browse (`DEVELOPING 1 OF 2`, then `2 SHOTS SAVED`). Launching a game stops it; the rest go next time.
- **Where it works:** games on USB, the internal exFAT HDD, MX4SIO and iLink. A game on the APA HDD, an MMCE card or SMB, or from a disc, says `NOT FOR THIS GAME` for now.
- MEDIA's README.txt explains RIPSHOT (an older RIPPS2 README there is brought up to date).

### The in-game menu
- **It is silent now, and RESUME gives back the exact frame.** The game's sound stops while the menu is open (every voice held where it was) and starts again on RESUME, so nothing skips, loops or drifts out of sync; for a game with a roll the picture under the panel is put back before the game goes on.
- **On by default.** Build 87 kept it off "until consoles have shown it safe": it is no longer experimental, and a config saved by an older build gets it switched on once.
- **Settings > General > In-Game Menu** is a page of its own: **In-Game Menu** (On, Off), **RIPSHOT** (On, Off: no SCREENSHOT and no roll kept) and **Develop Shots** (Manual, Auto). Every choice has its own hint, which changes as you change the choice; RIPSHOT and Develop Shots grey out when they cannot apply.
- **Every settings page:** a row that cannot be changed now (a setting another one switches off) reads at half strength, its label too. It used to look like the rest and the cursor simply skipped it.
- **Found and fixed in the lab:** a game that sets its picture taller than the TV shows (POINIES POIN) put the panel off screen and the shot below the picture; the menu now stops at the raster's 480 (NTSC) or 576 (PAL) lines. GSM's data breakpoint caught the menu's own GS reads and froze it: the menu switches it off while it is open and back on as it closes.

### The `SCRn` theme key (RIPPS2-themes edition 108)
- **`pattern=SCRn` shows every screenshot a game has**, `_SCR` to `_SCR9`, each for 5 s with a 1 s crossfade. A second `SCRn` box on the page starts one shot later, so two boxes never show the same one; as a slide it shows the next shot each time the show comes round.
- **RIPPS2's info page slideshow, RIPGRID's and RIPFLOW's screenshot boxes, and Adapt and Adapt Rx use it**, so your RIPSHOT ART shows up as soon as it is developed. THEME_KEYS.md, the key glossary and the checker know it.

### Underneath
- **Games launch in PCSX2 with its host filesystem on.** PCSX2 answers every `host` device itself, so the image the game's IOP reboots from could not be found and the launch hung; RIPPS2 names that device `iprp` now.
- The in-game menu's stack and font sit after the game's modules (below 0xD0000, as LEFT TO HUNT's list does), which keeps ee_core inside its room.

### Found while making the reel
- **The info page no longer blinks** when a device rescan rebuilds the game list under it (all its art faded in again and the slideshow started over): it knows a game by its id and title, not by its row.
- **Shots developed while RIPPS2 runs show at once** in a theme's `SCRn` boxes and slides (an earlier "no such art" answer is asked again).
- **A developed PNG is checked on the drive** (its size must be what was written) and written once more if not. Once, an ART PNG came out empty and held its number; an empty file now counts as free and is written over.
- **`SCRn` finds the shots in order**, `_SCR` first, whatever order the reads come back in, and a slide or box shows only a shot known to be there.

### Languages
- RIPSHOT's words, the In-Game Menu page and its hints read in all 33 languages (ART and MEDIA stay as the folders are named). The in-game menu itself stays English.

## Build 107 (beta, v1.0.7-beta), changes since build 106

### Search in Memory Files
- **SEARCH FILES takes MC EXPLOIT INSTALLER's place** in Memory Files' settings grid (START in the browser), with a magnifier for its icon. Type part of a name on the keyboard: every drive the browser lists (memory cards, USB, the exFAT HDD, MX4SIO, iLink, MMCE, the HDD's OPL home) is searched for files and folders whose name holds it, in any case: media, saves, games, ELFs, art.
- **Results open where they are.** The list shows each name with the folder it is in under it; Cross (or Circle, with Circle as confirm) opens the file tree in that folder with the cursor on it, ready to copy, run or rename. L1 / R1 page through the results.
- **It keeps out of the drives' way:** one folder is open at a time (a memory card or MMCE driver never holds two), it goes ten folders deep and stops at 150 results, and the screen shows how many folders it has read. Back stops it and keeps what it found. A drive that is not started is not searched: START DRIVES in the drive list starts the rest.
- The memory card exploit installer launcher is gone (keep your installer ELF in APPS and run it from the browser, as any ELF).

### Fix
- **Build 105's time estimate** failed to build (a function used before it was declared); found by CI, fixed here.

## Build 106 (beta, in v1.0.7-beta), changes since build 105

### POWER OFF from the game
- **The in-game menu's last choice is POWER OFF** (L1+L2+R1+R2+SELECT+START opens the menu, with In-Game Menu on in Settings > General). Like EXIT GAME it asks first: the first press arms it and the panel says "PRESS X AGAIN TO TURN THE PS2 OFF" in red, the second turns the console off, the same way the power button's single press does. Unsaved progress is lost, and it says so.
- A game started from a disc keeps the console's own power button (the disc driver in the BIOS has no power-off call RIPPS2 can make); POWER OFF says so instead of doing nothing.

### The star on the left
- **A starred game's star now sits at the start of its row**, in a column of its own, so every title lines up whether it is starred or not. That is the default on every built-in theme and on Adapt.
- **Settings > Game Sources > Starred Games Star** (under Starred Games Page Start Mode): Theme, Left, Right (after the title, as before) or Hidden. Kept with your settings.
- **A theme's row icon moves out of its way:** with the star on the left, a list's per-game icon (the `decorator`) is drawn at the row's right end, so the two never overlap.

### New theme keys for the games list (RIPPS2-themes has them, in THEME_KEYS.md, the key glossary and the checker)
- `star`: `left` (the default), `right` or `hidden`. The user's setting wins.
- `star_image`: the star's own picture for that list (else the theme's `fav_mark.png`, else RIPPS2's).
- `highlight`: the selected row as `bar` (the PS2-blue bar, the default), `line` (a line under the row) or `none`.
- `decorator_all`: one picture as every row's icon; `decorator_ps2`, `decorator_ps1`, `decorator_app`: one for each kind of row. A game's own icon (`decorator=ICO`) comes first, then its kind's, then the one for all.

## Build 105 (beta, in v1.0.7-beta), changes since build 104

### RIPDISC: your disc, kept
- **Launch Disc offers to rip what is in the drive.** After 4.2 seconds on the page, when the disc can be ripped, a glass panel fades in at the centre: RIPDISC, "add this game to your storage" (or "this media to your files") and SELECT Hold. Hold SELECT for 4.2 seconds (a ring fills round the glyph) to open the confirm step.
- **The confirm step says what it will do before it starts:** what the disc is, its size, how long it should take and where it goes. Confirm, then START rips; back cancels at any point before. Left / Right picks the drive a game goes to when more than one is started.
- **How long, said up front.** The time comes from what the kind of storage can take: the PS2's USB is USB 1.1, about 1 MB a second at best, so a 4 GB DVD to a USB stick is over an hour, while the internal exFAT HDD keeps up with the drive (a DVD at up to 4x, a CD at up to 24x). After your first rip RIPPS2 remembers the speed it really got for that kind of drive and disc, so the next estimate is your console's own. While it runs: how much is done, the percentage and the time left (hours past 90 minutes). Cancelling asks first, then removes everything written.
- **PS2 games** become an ISO in the drive's DVD or CD folder (`<ID>.<Title>.iso`, or `<ID>.iso` when there is no title), where the games list finds it. A game over 4 GB going to a drive that may be FAT32 (USB, MX4SIO, iLink: the PS2 cannot tell FAT32 from exFAT) is saved as Open PS2 Loader's 1 GB parts with its ul.cfg entry instead, which every drive takes; on the internal exFAT HDD it stays one ISO. Dual-layer DVDs are measured layer by layer. An ESR disc rips as the game it is.
- **PS1 games** become a BIN and CUE (2352-byte sectors, every track, each data sector's sync put back) in `EMBER/games/<Title>/`, in the PS1 games list for Ember.
- **Audio CDs and DVD videos go to your files.** Confirm opens Memory Files on a new **MEDIA** folder (beside AUDIO), with the disc on the clipboard reading **RIPPED** where it would say COPIED. Go to any folder, Triangle, **PASTE**: the confirm step again, then START. An audio CD becomes a folder of WAVs (Track 01.wav..., CD quality) and the keyboard opens by itself to name the folder; a DVD video becomes its VIDEO_TS files (1 GB at most each, so FAT32 takes them). A bought film is copy protected: the drive refuses its video and the rip says so.
- **Checked in the lab:** a 1.2 GB PS2 game ripped from PCSX2's drive to an exFAT HDD came out byte for byte the source (same MD5).

### AUDIO and MEDIA explain themselves
- **Any .ogg or .wav in AUDIO is music**, listed in Settings > Audio Settings > Music by its own name: a track copied in from a ripped CD needs no renaming to `bgm_04`. (`bgm_01 Title.ogg` names still set the order and the title.)
- **README.txt in AUDIO and MEDIA**, written by RIPPS2 the first time it uses the folder (a CD track copy, the BIOS sound and music rips, RIPDISC): what goes where, the event names, how the music list works, how to rip a disc. Never written to a memory card.

### Languages
- RIPDISC's 42 new lines read in all 33 languages.

## Build 104 (beta, in v1.0.7-beta), changes since build 103

### RIPPS2 in your language
- **RIPPS2's own words translate now**, not only Open PS2 Loader's settings: the category pages, Storage, Memory Files and the card manager, the CD player, BIBLE and BOOT LOCK, the achievements pages, About, every hint and message. One ELF for every language; the words come from a language pack.
- **`RIPPS2-languages.zip`**, built with every RIPPS2: copy its `LNG` folder to the top of a USB drive, the HDD's OPL partition or an MMCE card (or its files to `mc0:/RIPPS2`), then pick the language in Settings > Display Settings > Language. The settings home's own `LNG` folder (mc?:/RIPPS2 first) is read too.
- **33 languages read RIPPS2 whole** (779 of its 800 strings; the other 21 are names that stay as they are): French, Spanish, German, Italian, Portuguese, Brazilian Portuguese, Dutch, Danish, Swedish, Polish, Czech, Hungarian, Romanian, Croatian, Serbian, Albanian, Galician, Greek, Russian, Bulgarian, Turkish, Indonesian, Vietnamese, Filipino, Cebuano, Laotian, Simplified and Traditional Chinese, Japanese, Korean, Ryukyuan (upstream's Okinawan, with Japanese for the rest), Arabic and Persian. Every one of them also fills the Open PS2 Loader settings its upstream file lacked (up to 650 of them for Galician).
- **The files are keyed by the English** (`#!RIPPS2LANG 1`: a hash of each English string, a tab, its translation), so a pack keeps working with the builds after it; a string a later build adds shows in English until the next pack. A translation whose `%d`/`%s` differ from its English is refused and shows in English rather than crash. Older line-numbered language files still load.
- **Every script draws:** a letter RIPPS2's fonts lack comes from the language's own font at that font's size; the capitals fonts, the hints' sentence case and the source toast handle accented, Greek and Cyrillic letters; Chinese, Japanese and Korean lines break between characters. The pack carries each language's font (a large CJK one cut to the letters it uses) and its licence.
- **Long words fit:** a theme's hint row that a translation makes too long even with its gaps closed up reads a size smaller instead of running off the screen (Russian on RIPGRID), and a settings hint in Chinese, Japanese or Korean fills each line instead of starting its first clause on a line of its own. RIPPS2 Sleek's lowercase б has its ascender (it read as в in the hints).
- **Arabic and Persian read right to left, their letters joined.** Each line is shaped into the joined letter forms (lam-alef as one letter, the vowel marks over and under their letter) and laid out right to left, with English words, numbers, sizes and paths kept in their own order inside it. Upstream's Arabic was always drawn left to right in loose letters; upstream's Persian file stored 249 of its lines already joined and reversed, which RIPPS2 now replaces with its own translations. The pack's `font_Arabic` and `font_Persian` are DejaVu Sans cut to the Arabic letters and their joined forms.
- **Laotian** is translated whole, in Noto Sans Lao (in the pack with its licence). Lao, like Chinese, has no spaces between words: its lines break between syllables, never before a vowel sign or tone mark nor after a leading vowel.
- Not yet: Arabic and Persian lines start from the left edge as the theme places them (a right-aligned layout for them is still to come). The in-game menu stays English.

## Build 103 (beta, in v1.0.7-beta), changes since build 102

### RiptOPL, brought up to date
- **RIPPS2 now carries RiptOPL up to 10/18/2026** (rebuild/main 3cd7f89, 548 commits since build 84's merge). Among them: in-game reset input that a busy game can no longer starve (#973), settings saves that survive a failed write (#971), safer IOP resets and VMC handling, UDPFS reconnects, RetroAchievements fixes and its achievement card, CFG Titles shown in lists (#918), a CJK title fallback font (#917), per-game parental locks, the option to hide logo art, and 3D save icons for PS1 games.
- **RIPPS2's own look and features stay as they were** where the two met: the in-game menu runs inside upstream's new reset thread, Show Recents sits on the new crash-safe favourites file code, the star stays after a game's title, RIPGRID keeps its own colours, and upstream's new favourites notices say Starred Games.
- Not taken up yet: upstream's built-in PSBBN Flow theme (its slot is RIPGRID's; its element types are in, for themes on a drive), and its achievement browser and network RA rows (RIPPS2's Achievements page covers them).
- **The in-game core keeps room for RIPPS2's in-game menu.** Upstream's fixes made the core (ee_core) 2.4 KB bigger, past the space under 0x97000 that the in-game menu and its 4 KB thread stack need. The core now leaves out functions and data nothing uses, which more than made up for it (11.4 KB of stack room, against 5.3 KB in build 102), and upstream's experimental Caduceus achievement card, which RIPPS2 has no setting for, is not built into it.
- The ELF is about 150 KB bigger (3.10 MB): upstream's RA edition now carries mbedTLS for its HTTPS game-ID lookup.

### The version tells the truth
- **About now reads "v1.0.3-beta, BUILD 103"**, and the Settings hub and the boot screen read **"RIPPS2 v1.0.3-beta (build 103) on RiptOPL v1.2.0-Beta-4032-3cd7f89"**. Every RIPPS2 up to build 102 said "RiptOPL v1.2.0-Beta-3-65d4b89" whatever upstream it carried, because the build only ever cloned the one pinned commit; the version now names the upstream actually merged (`elf/RIPTOPL_UPSTREAM`).

## Build 102 (beta, v1.0.2-beta), changes since build 101

### Sound
- **No more beeping while a read is stuck.** When the music's file read stalls (a drive still coming back after an in-game reset, a busy card, the ripped menu music read straight from a drive), audsrv ran out of music and played the last tenth of a second over and over: the beeping. The music now keeps audsrv fed with silence until its next piece arrives.
- **Switching away from stuck music no longer hangs the menu.** Stopping the music waited up to 3.2 seconds for each of its two threads while one sat in that read. A thread inside a read now gets 0.4 seconds; after that it is left to finish on its own, and the next music start waits for it and cleans up after it instead of starting a second stream over the same buffers.
- **The console boot sound starts with the towers**, on the intro's first frame, instead of the moment the sound had loaded (which could be before anything was on screen).
- **`sounds=audio`, a new theme key:** the theme always plays your AUDIO folder's sounds (your ripped map) and never a sound folder of its own. Adapt and Adapt Rx set it, so an Adapt copied over an older one (which shipped six sounds up to build 99) plays your rips.

### Every theme
- **No info page switches the source any more.** Left, Right, Up and Down go through the games on every theme (build 101 did it for RIPFLOW only).
- **The Colours page works on every theme.** On RIPGRID and on themes from a drive the colour rows were greyed out, so the cursor skipped them. Now they edit that theme's own colours, kept for that theme alone; Reset gives it back its own.
- **Reflections fade with their covers**, and a cover inside a case fades in with the rest of the page (a JPG cover popped in at full strength while its case faded; RIPPS2's info page case was the one you saw).
- **Long text slides smoothly**, a pixel at a time every frame, where it jumped a letter every fifth of a second; a long description rolls to the pixel too.
- **Two theme element keys (`blur`, `widecrop`) start off on every element** unless the theme sets them; they were never cleared, so an element could pick up a value left in memory.
- **About and STATUS read in RIPPS2's own faces on every theme**, as Settings has since build 96 (RIPFLOW's STATUS heading was in its capitals), their hint rows included. **About's credits wrap** to the column between words, so no line runs out of the panel.
- **An app's case is a PS1 square by default**, on every theme. Triangle on an app opens its menu (now also where RIPPS2 may not write, for this line alone) with **Case Shape: PS1 (square) / PS2 (tall) / Theme**, kept for that app.

### Memory Files
- **A game started from the file browser starts its drive's games itself.** A drive opened only through START DRIVES had its files readable but its games not started, so a launch from there failed until the drive was opened once in Storage. RIPPS2 now starts them and waits for the drive's list before launching.

### RIPFLOW
- **The White glyph set** (L3 and R3 included), and **the hints in RIPPS2 Sleek Case**, as on every other theme.
- **Badges and the rating at their images' own shapes:** badges 44 x 22, six apart, starting on the text's edge (they were 32 x 16 and overlapped by a pixel); the rating 143 x 18, ending on the description's right edge.

### RIPGRID
- **The Standard glyph set** (L3 and R3 included).
- **The grid sits 4 higher**, so the space above its first row (from the PS2 mark) matches the space under its last (to the game's name).
- **The info page lines up:** the screenshots stand flush with the text's glass, top and bottom, centred in the room beside it; the release date sits evenly between the developer and the genre.
- **The logo stands just above the text's glass**, every game's at the same height (a new key, `valign=bottom`, finds where each logo image's visible part ends, since some come with a lot of clear space round them and others with none).
- **The CD player and file tree read like RIPFLOW's, Launch Disc and Memory Files like RIPPS2's** (START LASER, START BROWSER and the disc line). RIPGRID's own text keeps its look.

### Adapt and Adapt Rx (RIPPS2-themes, edition 102)
- **The Standard glyph set**, **your ripped sounds** (`sounds=audio`) and **hints in RIPPS2 Sleek Case** on every page, the menus' hints included.
- **The apps page fits:** the games' glass and list (the apps' own glass ran up into the category bar), with the app's case under LAUNCH DISC as a PS1 square. The apps info page shows the case square too.
- **The info page's screenshots stand flush with the text's glass, and the logo just above it** (`valign=bottom`).
- **The disc and case line up with the list:** at real-life proportions to each other (a 120 mm disc over a 135 x 190 mm case), the disc's top level with the list glass's top and the case's foot with its foot. The disc no longer stands up by the category bar.

## Build 101 (beta, v1.0.1-beta), changes since build 100

### Sound that stays where it belongs
- **No sound turns up after its moment, and none plays from a half-loaded set.** Changing the theme (in Interface or by holding SELECT), an IOP reboot, a rip and the AUDIO folder found late on a drive all load the sounds again: every voice is keyed off and the sounds are written back one by one, which takes seconds when your rips are on a memory card. The menu kept playing through that, so cursor and page sounds were asked of a half-loaded set, and a confirm caught by the load was kept until its end and sounded seconds later, outside the menu it came from. Now nothing touches a voice while a load waits or runs: a cursor tick is dropped, and the newest confirm, cancel or page sound plays when the set is in only if it was pressed within the last 0.3 seconds. Every load also forgets which voice the sounds before it took, and the voices are turned down before the load's reset turns them all up, so no ringing tail flares.

### RIPFLOW
- **Left and Right go through the games on RIPFLOW's info page**, as on its carousel, and the info page stays; they no longer switch drives there. Other themes keep Left and Right for the drives.

### Hotfix (10/13/2026, still build 101)
- **The README and RIPPS2's About page credit xeRAbora by [hacan359](https://github.com/hacan359), and pin the release.** The RetroAchievements PC client and the console-side RA code RIPPS2 inherits through RiptOPL (MIT / AFL-3.0). **LEFT TO HUNT** reads the interface page's `GET /state` (port 18280), which is xeRAbora's own UI endpoint, not part of the documented console protocol, and can change between alphas, so it was pinned to **v0.1.0-alpha.10** (moved to alpha.18 on 10/17, below).

### Hotfix (10/17/2026, still build 101)
- **LEFT TO HUNT is pinned to xeRAbora [v0.1.0-alpha.18](https://github.com/hacan359/xerabora/releases/tag/v0.1.0-alpha.18)**, on its author's advice: alpha.10 is unstable and fixes land in every alpha. alpha.10 could not have worked anyway: the `checked_only` key RIPPS2 finds the game's set by is in `/state` only from alpha.11 on. alpha.18's `/state` was checked against RIPPS2's reader (the `game` object with `serial` and `checked_only`, then `achievements` with title, description, points and state); its new keys (`mode`, `rp`) are skipped. The About page names alpha.18.

## Build 100 (beta, v1.0.0-beta), changes since build 99

RIPPS2 leaves alpha: build 100 is the first beta, released as **v1.0.0-beta** (About reads BUILD 100 (BETA); first tagged v0.1.0-beta, renamed when the version came to follow the build number).

### Sound, cleaned up
- **The ripped boot and launch music no longer pop.** Three of the boot bank's instruments (the PS2 logo, the boot's low swells) were read as the SPU2's noise generator and played as a random level held for a tenth of a second: a pop at every step. They are a real recording at the start of the bank. Checked on the PC against a real console's recordings: boot went from 274 click points to 2, launch from 50 to 0. RIPPS2 Audio Studio's renderer is fixed the same way.
- **The beep after saving settings is gone.** Reloading the sounds (leaving Interface did it every time) let audsrv turn a still ringing voice back up to full while new sounds were written under it. Every voice now goes silent the moment a reload starts, only a voice with a sound playing is turned up, and only a new theme reloads the sounds at all.
- **One press, one sound.** A press that opens something (a message, the save prompt, a page) used to play its confirm and, a few milliseconds later, the sound of what it opened, cutting the first one off: a tick, then the second sound. Now the press waits for the end of its frame and what it opened sounds instead. Saving sounds once, with its own box. Circle on a setting sounds as a cancel, not a confirm.
- **Nothing sounds without a press.** The notices a drive scan raises (settings, themes or languages found) are silent, a drive that comes up because you pressed Start Device adds no connect sound, and turning a case over with the right stick is silent like its tilt.
- **No double sounds:** your AUDIO folder fills only what the theme's sounds leave silent. Adapt and Adapt Rx now ship no sounds of their own, so your rips play as they are.

### The menu music, ripped on its own
- **Audio settings > BIOS Music > RIP** writes your console's menu music, the browser's ambient piece (5:31), as `bgm_00 Menu.wav`, made from the BIOS's own notes. Its size (15.1 MB) is shown first and you pick where it goes: beside RIPPS2, or OPL's AUDIO folder on a started drive. A memory card is never offered (none has room). **BIOS Sounds > RIP** now makes only the sounds, under 1 MB.
- **The music plays from OPL's AUDIO folder too:** every started drive's OPL folder (USB, HDD, MMCE) adds its `bgm` tracks to the Music list beside RIPPS2's own, in file name order, and a drive that brings music starts it when nothing is playing.

### RIPPS2's own save
- **RIPPS2 keeps its settings in its own memory card save, `mc0:/RIPPS2`** (or the card you boot from): the dead elf's hat ringing its bell, the settings files and nothing else, about 55 KB. No more sharing settings files with another OPL beside the ELF. Your current settings are read once from where they were and saved there from then on; a Custom Settings Path still wins, and without a card nothing changes.
- **The hat icon is lighter:** 51 KB instead of 90 KB, and a card holding the old one gets the new one.

### Memory Files
- **Replacing a file is a clean erase, then the copy, then a check** that the new file is whole; the music lets go of a file being replaced, and a failure says so.
- **An ISO or ZSO starts where it is.** Outside the CD and DVD folders, or not yet in the drive's list, it starts all the same, with no "move it" message.
- **The text editor** draws every line in RIPPS2 Sleek's true case (Planet N's capitals were hard to tell apart). **The 3D icon viewer** turns the way you press.

### Storage and menus
- **POPSTARTER from USB remembers** whether your drive is FAT32 or exFAT and stops asking (and stops sounding as if it had never been set up) while the drive still matches.
- **A case turns over from the side you push**, to its back and home again.
- **The START menu, the game and app menus and the Settings hub** use Adapt's clear face on every theme.
- **Hotfix (10/12/2026, still build 100): RIPGRID's info page** draws its stars and badges at the default theme's sizes, side by side inside the glass panel, the stars starting at the text's edge. At the images' own sizes the badges (480P, 16:9, NTSC...) overlapped each other and covered the last stars of the rating (seen at 3:46 in the beta reel).

## Build 99 (testing), changes since build 98

### The music has a road of its own
- **The music no longer waits in line for the drive.** It used to ask the drive for 2 KB at a time, every few hundred milliseconds, each request queued behind whatever cover or list was loading, and under a burst of those it fell behind (the stutter and freezes on real consoles). Now the music file is read into memory in big pieces, 64 KB growing to 256 KB (about 16 seconds of a typical track per request), and a track up to 512 KB is held whole, so its loop never touches the drive again. A 1.1 MB track now takes 6 requests instead of 552. In the lab a pilot tone played 90 seconds through a button storm, tab switches and the track's loop without a single dropout.

### Names that mean what they say
- **Drives are named by what they are, not by their slot.** `mass0:` can be a USB stick, the internal exFAT hard drive, iLink or MX4SIO. YOUR ACCOUNT said a game was "on USB" when it was on the HDD, and STATUS offered the "USB" POPS and EMBER folders and a "USB" Neutrino whatever the drive was. They now say USB, HDD, iLINK, MX4SIO or UDPBD, MMCE reads 0 and 1 like the cards, and the PS1 launch report says which drive `mass0:` was.
- **A Grid tile without a cover shows a PS2 game ID or nothing.** A PS1 game named like a serial (`SCUS_949.00.Crash...`) showed its whole file name as one.
- **Checked against RiptOPL's rules** for art and settings names: a PS2 game by its ID, a VCD by its file name, an Ember game by its folder name, an app by its ELF name, and a PS1 disc ID never in their place. RIPPS2's own pages (Grid back covers, All Games, Starred, Recents, metadata, art fetch) follow them.

### From RiptOPL
- **PS1 games flash their real disc ID** for Pixel FX / RetroGEM / PS2Digital (RiptOPL #869), for POPSTARTER and Ember alike, read from the disc itself. The menu no longer flashes a PS1 game's file name as its ID.
- **A slow iLink drive is waited for** at start (RiptOPL d8b5016): a drive still spinning up is looked for again for 3 seconds instead of being missed.

## Build 98 (testing), changes since build 97

### Memory Files
- **Both memory cards stay after START DRIVES.** It pinged both card slots with MMCE commands whatever Game Sources said, and a plain card in slot 1 then dropped out for the session. It now asks exactly as Storage does. Cards read **MEMORY CARD 0** and **MEMORY CARD 1** everywhere, beside `mc0:/` and `mc1:/`.
- **Deleting is thorough and honest.** The music now lets go of a file you delete (error 16 was its open file) and comes back after; every removal is checked gone, and a failure says why in words, never a bare code.
- **Copying to a full card says so first:** CARD FULL with the KB it needs, before anything is written (error 999 was a full card), and a slow write is finished instead of stopping short.
- **Paste asks before it replaces:** YES, REPLACE IT / NO, KEEP IT / YES TO ALL. A folder merges, file by file.
- **Rest on a file for 0.42 s** to see its size and its created and modified times. Hold Up or Down and the list scrolls at your Storage scroll speed.
- **Games start right from Memory Files:** an ISO or ZSO in a drive's CD or DVD folder starts as it does from Storage (your Loader Core, VMCs and cheats), and a CUE or BIN in `EMBER/games/<game>/` starts with Ember. A CHD explains what to make instead.
- **3D save icons:** an `.ico` or `.icn` opens in 3D, textured, lit and animated over its own background. Turn it with the D-pad or right stick, L2/R2 zoom, Square stops the spin. **Actions > RIP 3D ICON** writes it out for a PC: an OBJ for each animation shape, the material and the texture as PNG, in `mass0:/RIPPS2/ICONS/`.
- **RIPPS2's own memory card folder has an icon:** the dead elf's hat ringing its bell. It used to show as corrupted data in the PS2 browser.
- **The text editor keeps your file as it was:** long lines, long files, blank lines at the end and missing final line breaks all come back exactly; a file it cannot hold is refused instead of cut.
- **The picture viewer** stays sharp zoomed right in (it used to shear), and both viewers show their buttons as glyphs.

### Sound and music
- **Half of all music never played, and now it does.** The PS2's Vorbis library refuses any Ogg stream whose serial number has its top bit set, and encoders pick that number at random. RIPPS2 now fixes it as it reads, and RIPPS2 Audio Studio no longer writes such files.
- Each sound comes from your theme first, then from your AUDIO folder (a theme with only a few sounds used to leave the rest silent).
- Previewing `.adp` sounds stands up to frantic play, stop and move.

### Grid, Flow and art
- **The game's background fades in as soon as it is decoded**, asked for right behind its cover instead of after everything else. The info page's background, disc and cover fade in together again, and its slideshow opens on the background.
- **L2 / R2 on the Grid turn a whole page.** **Widescreen Grid layout:** its own columns, rows and cover size for 720p, 1080i and widescreen.
- **Vignette Other Covers:** Off, Weak (new default, half as strong) or Full, without the bright line down a cover's side. **Background art blur:** Theme, Off, Weak, Normal or Strong.
- **RIPFLOW tilts and flips like RIPGRID:** the centre cover leans with the right stick and turns over on a hold; the info page's screenshots tip as one sheet.
- **Covers missing on a Grid** show the game's ID in one size, inside the tile, or a clear tile. RIPGRID is in capitals everywhere.
- **STATUS > DRIVES** names every drive RIPPS2 sees and what became of MX4SIO (off, not started, refused with its code, no card, or mounted).
- The theme pack is Adapt and Adapt Rx, each with a full key glossary at the top (RIPGRID is built in).

## Build 97 (testing), changes since build 96

### Grid and Flow
- **RIPGRID froze at 720p and is fixed.** A save state read against the build's symbols showed the menu waiting on a pad command the controller never answered while it was still starting up. Pad commands now wait for an idle pad. 480p, 720p and 1080i all lay out centred.
- **RIPGRID:** the name under the grid in RIPPS2 Sleek Bold, the grid centred on the content, and Right at the last column turns to the next page (Left to the previous) without wrapping.
- **Case flip on a 0.42 s right-stick hold** (was 2 s), RIPFLOW too, where it replaces the automatic crossfade. RIPFLOW's info page tilts its screenshots with the right stick.
- **A list page is always full.** It opened on your remembered game as its top row, so near the end of a list it showed a few games over empty rows, as if games were missing.
- Older OPL themes (Grunge, Adapt RiptOPL) draw their lists, menus and settings as RiptOPL does.

## Build 96 (testing), changes since build 95

### Settings and menus
- **Backing out of a submenu lands on the row that opened it**, not at the top of the page.
- **Settings read in one plain face on every theme** (Adapt's settings face), not each theme's styled fonts.
- **Colors and More:** a tooltip on every row, a **Theme** value on most rows, and the Grid backgrounds take the color theme.
- **Flow Cover Count** and **Flow Cover Size** for RIPFLOW. STATUS scrolls like the settings pages.
- **Devices:** auto start can be **Last Used**, the device and page you were on.
- **Page buttons:** Theme, L1 / R1 or L2 / R2 (theme key `page_buttons=l2r2`, which RIPGRID uses).
- Neutrino's automatic arguments are described plainly.

## Build 95 (testing), changes since build 94

### Sound effects that never stack, stall or come back
- **A held cursor no longer goes quiet in waves**, and old sounds no longer come back after. The console plays a sound only on a voice that has finished, and RIPPS2 used to set a voice's volume before asking: with the BIOS rips' long tails, a press often landed on a voice still ringing, lost its own sound and turned the old one back up. Now RIPPS2 knows when every voice ends, a sound takes only a finished one, and its volume is set once it is playing. In the lab, a held cursor went from six ticks and 0.8 s of silence, over and over, to every tick 60 ms apart.
- **No sounds are built in any more.** RIPPS2's sounds come from your `AUDIO` folder: **Audio Settings > BIOS Sounds > Rip** makes them from your own console, and RIPPS2 Audio Studio on a PC makes any others. Without them RIPPS2 is silent, and **STATUS** has a new **SOUNDS** section that says how many are loaded and where from, with **RIP THIS CONSOLE'S SOUNDS** right there.
- **The boot no longer reads the boot sound on its own.** Every sound file is read by the one worker that reads the drives. A ripped `boot.adp` (a few hundred KB) used to be read at boot while that worker was busy with the same memory card, which can hang a console. Each file is also checked first (a real `.adp`, at most 1 MB) and RIPPS2 makes sure the IOP has room for it before handing it over, so a bad or oversized file is skipped instead of stopping anything.
- **Ripped sounds end at silence:** each one fades out over its last 30 ms instead of stopping in its hall's tail. Rip again to get the new endings.
- **Memory Files plays `.adp` sounds:** Cross plays one (again), Back closes. Handy for checking a rip.

### Fixed
- **RIPFLOW is back**, and so is anything else that broke from build 93: libsmslite (the video player) carried its own copies of the C library's string functions, and they replaced the real ones for all of RIPPS2. RIPFLOW's theme stopped loading (a plain list over its background art), build 93 could hang at boot, and a count went wrong on the console. libsmslite keeps those to itself now, and the build fails if it ever does that again. MX4SIO, which FifthFox found missing everywhere, is identified by those same string functions: please check whether it is back.
- **JPG pictures open whole.** RIPPS2 reads the file completely before decoding it: a short read from a drive used to end a JPG early, leaving the top part only.
- **Game art can be JPG.** A cover (or any art) with no PNG is looked for as a JPG of the same name, so old OPL art packs show on every theme instead of the game's name.

### In-Game Menu
- Its tooltip now says it is experimental: some games skip their sound, or stop, if paused during a cutscene. With it **off (the default) the combo is OPL's trusted IGR**, and nothing of the pause menu or its achievement list is involved.

## Build 94 (testing), changes since build 93

### Spirit of RA: what is left to hunt
- **CHECK GAME SUPPORT now brings the game's whole set home.** With xeRAbora's **OPEN TO THE NETWORK** on (its settings), the check also asks xeRAbora's interface page for the game's achievements and keeps them beside the game's list as `RA/<serial>.ach`: each one's title, points, how it is earned and whether your account has it. With it off, the check works as before and nothing else changes.
- **Achievements > YOUR ACCOUNT:** a game's card says how many are left to hunt. Cross (or Circle, with Circle as confirm) opens **LEFT TO HUNT**: every locked achievement with its points and how to earn it, Up and Down to choose, L1 and R1 to page, Back to return.
- **In-game menu (Settings > General > In-Game Menu):** ACHIEVEMENTS says how many are left, and the confirm button opens LEFT TO HUNT in the pause menu itself: one achievement at a time, its title, its points and how it is earned, Up and Down (or confirm) for the next, Back to return to the menu, START back to the game. The list is the one the last CHECK GAME SUPPORT saw: run it again to bring it up to date.
- The pause menu's list travels with the game in the memory the game leaves alone, up to 8 KB of it (well over a hundred achievements). A game that needs that memory for itself, or a launch whose modules leave too little room, plays without the page.

## Build 93 (testing), changes since build 92

### Memory Files opens pictures and video
- **Pictures (PNG and JPG):** Cross opens one full screen, fitted to the screen. Hold R2 to zoom in and L2 to zoom out, move round with the D-pad, tilt it with the right stick, Triangle fits it again, Back closes it. A picture of any size opens: a big one is made smaller as it is read (up to 720 x 512 is kept), a row at a time, so it needs little memory. (Interlaced PNGs are the exception: save them without interlacing.)
- **Video (AVI, XviD or DivX, with MP3 or MP2 sound):** Cross plays it full screen, letterboxed to its own shape. **START pauses** and carries on; Back or SELECT stops. Nothing else on the pad is taken. The menu music stops for it and comes back after.
- The video player is **libsmslite**, the SMS player's core (Eugene Plotnikov and contributors), in RIPPS2's own fork (elf/libsmslite) with the pause added. Its core is AFL 2.0; its MPEG-4 and MP3 decoders come from ffmpeg and mpg123 under the LGPL 2.1, and it is built as a library of its own. About credits it.
- To make a video it plays: `ffmpeg -i in.mp4 -c:v libxvid -vf scale=640:-2 -r 25 -c:a libmp3lame -ar 48000 -b:a 128k out.avi`.

## Build 92 (testing), changes since build 91

### The category bar
- **LAUNCH DISC, STORAGE and MEMORY FILES look the same on every theme now**, in RIPPS2's own face. A theme that wants its own sets `category_font=theme`.
- **Themes can move and reword it:** `category_layout=column` stacks the three down the side (a sidebar) from `category_x` and `category_y`, `category_spacing` apart, with the mark riding beside them; in a row, `category_y` moves the bar down. `category_label_launch`, `category_label_storage` and `category_label_files` change the words.

### Page Transition
- **Colors and More > Page Transition:** Theme, None, Fade or Flash. Going to another category, the new page comes in from the theme's background colour (Fade) or out of a quick flash (Flash); the bar stays put. Themes pick their own with `category_transition=none|fade|flash`.

### The Grid look
- **A game with no cover shows its serial** (SLUS-20482) on its case, in the in-game menu's own pixel font, sized to fit: one line, or the code over the number. Themes ask for it with `coverless=serial` on their Grid.
- **The chosen game's name under the grid**, on its own line, with the highlight staying on the case (`title=1`, `title_y`, `title_font` on the Grid).
- **RIPgrid uses both.** Its info page shows the developer and the genre in RIPPS2 Sleek Bold (capitals) and the date in Planet N, as Adapt does. The theme pack's RIPgrid carries Planet N; the built-in `<RIPgrid>` uses RIPPS2 Sleek in its place, as Planet N (Iconian Fonts) is not RIPPS2's to build into the ELF.

## Build 91 (testing), changes since build 90

### The launch disc
- **As a game launches, its disc comes in** over the middle of the screen, where the launch's Please Wait used to sit. It is the game's own disc art (ICO) when you have it, else RIPPS2's disc.
- **Pop In** arrives the way the L3 logos do (a touch large, settling, with a glow), holds and fades. **Spin** arrives the same way, then turns faster and faster up to a steady spin and never fades: it is still turning when the game takes the screen.
- **RIPgrid pops its disc in; RIPFLOW spins its.** Other themes can ask for either with `launch_disc=pop` or `launch_disc=spin`. Off everywhere else unless you pick it in Flow and Grid.
- Real discs (Launch Disc, the DVD player) and PS1 disc images get RIPPS2's disc too. Programs (ELFs) get none.

### Interface > Flow and Grid (was Coverflow Settings)
- **Vignette Other Covers** replaces Dim Side Covers, in Flow and on the Grid: every cover but the chosen one darkens towards its edges, so the chosen one looks lit. On unless you turn it off.
- **Grid Layout:** Theme, 4 x 2, 5 x 2, 3 x 2 Large or 6 x 3 Compact, with RIPPS2's spacing. The grid keeps the theme's place on the page.
- **Launch Disc:** Theme, Off, Pop In or Spin.
- **RIPgrid is built in** as `<RIPgrid>`, next to `<RIPPS2>` and `<RIPFLOW>`: no theme folder needed.

### Settings pages
- **PS Emulation's USB BDMA Driver row is back.** It showed "<no values>" floating under VCD BDMA Apply on Launch: its ids were the same numbers as the VCD buttons beside it, so the page filled the buttons instead. Every settings id and every game's option id are now apart, and a test checks that no two ids match.
- **Rows that are hidden take no space.** With VCD BDMA Apply on Launch on, BDMA Source and Mode go away without leaving a gap, so USB BDMA Driver sits right under it. The same goes for HTTP's rows on Network when the share is SMB.
- **An empty value reads Default**, not "<no values>".
- **Network:** a line under the share's password, then POPSTARTER Network Settings, NBD Server, Cover Art and Achievements together, then one clear row before OK. Achievements opens the same page as from the Settings list.

### Memory Files
- **A folder is called a folder.** Copy, cut and paste say "FOLDER AND CONTENTS COPIED", "2 FOLDERS AND CONTENTS MOVED" or "1 FOLDER, 2 FILES PASTED", never counting what is inside.
- **The progress bar counts every file** as a paste goes, down every folder's tree: "12 / 48 FILES".

## Build 90 (testing), changes since build 89

### Hints and Glyphs (Controller Settings)
- **A new page for the button hints and glyphs.** Every row starts on **Theme**, which shows what the theme chose. Pick anything else and it is yours, and it wins over every theme.
- **Hint Layout:** Row (one line, as before) or Column (one hint a line, a list down the side).
- **Hint Labels:** Glyph and Label, Glyph Only for glyphs that carry their own words (a hint whose glyph the theme does not have keeps its label), or **Badges**: each hint's glyph and title together on one pill, in the glyph set's style. Badges are never on unless a theme asks for them or you pick them.
- **Menu (START), Refresh (SELECT), Star (R3) and View (L3)** each get a row to show or hide that hint. The buttons work either way.
- **Hint Order:** Theme, or your own order. Pick a hint for a place and the one that was there swaps into the picked hint's old place, so every hint is always there once.
- **Glyph Set:** the theme's own glyphs, RIPPS2's, **Standard** or **White**, on every page.

### Two new glyph sets, built in
- **Standard** is the Adapt theme's glyphs: dark glossy buttons with coloured symbols.
- **White** is the Grunge theme's: solid white with the symbols cut out.
- Both now have everything RIPPS2 draws, made to match their set: L1, R1, L2+R2, L3, R3 and the four D-pad directions.
- Every set, RIPPS2's own included, has a badge pill for Badges.

### For theme makers
- New `conf_theme.cfg` keys, each a default the user can override in Hints and Glyphs:
  - `hints_hide=star,view` leaves hints off the bar;
  - `hints_order=run,info,menu` puts the named hints first, with the rest after;
  - `hints_labels=0` shows glyphs only, and `hints_labels=badge` draws each hint as one badge (ship a `hint_badge.png` to give the pill your own look);
  - `hints_layout=column` (with `hints_spacing=28`) gives one hint a line from the hint element's x and y;
  - `glyph_set=theme|ripps2|standard|white` picks the glyphs.
- Hint names are `menu run info options refresh star view source`; the buttons' own names (`start select r3 l3 cross circle square triangle`) work too.
- The D-pad Up and Down glyphs now load with every theme, so Coverflow's drive glyphs show when D-Pad Glyphs is on.

### Tested
- Ember from an APA HDD partition (`__.EMBER`) boots Digimon World in PCSX2 on this build. FifthFox's report that Ember fails only on the HDD is for real hardware; a `LAUNCH.TXT` from that console would show what it saw.

## Build 89 (testing), changes since build 88

### Your console's sounds, all of them
- **BIOS Sounds > Rip now makes the boot and the game launch too.** On the console those are system music: notes played on the BIOS's own instruments. RIPPS2 plays them the way the console does (every instrument layer, its envelope, the noise voices, each channel's volume and pan, then a hall) and saves them as `boot.adp` and `launch.adp`. Fifteen sounds in all; a few seconds of work, with the progress on screen.

### PS1 games
- **RIPPOPS.** Sony's `POPS.ELF` and `POPS_IOX.PAK` are not in any PS2's BIOS, so they cannot be ripped from the console. When POPSTARTER finds them missing beside your games but you have them in a `POPS` folder on another drive (USB, MMCE, the HDD or a memory card), RIPPS2 offers to copy them over and start the game.

### Settings
- **A scroll bar** on any page that runs past the screen.
- **The right stick slides the page** up and down on its own, without moving the cursor and without the cursor sound. The D-pad (or the first confirm) brings the view back to the cursor.

### Neutrino
- The automatic `-logo` now comes after the `-bsd` options and before `-dvd`, as FifthFox asked for his iLink test. Neutrino reads all of its options before it does anything, so the position does not change when the logo plays; the argument preview just reads in that order.

### About
- Credits updated: ORBIT's Neutrino fork (the in-game menu's pause and drawing), the console-ripped sounds and RIPPS2 Audio Studio, Roboto Condensed (RIPFLOW's type), and MCKILLA, RIPPS2's card manager fork.

## Build 88 (testing), changes since build 87

### Audio
- **Audio settings > BIOS Sounds > Rip** writes your console's own menu sounds into the AUDIO folder as RIPPS2's sounds: cursor, confirm, cancel, pages in and out, category, messages, disc, error, save, drive in and out, and random. RIPPS2 reads them from the BIOS of the console it runs on, plays each one the way the console does (its envelope, its volume, a little of the hall the browser runs under its menus) and saves it as a sound file, so no one has to pass sound files around. It asks first, because files of those names in AUDIO are replaced.
- Boot and game launch stay as they are: on the console those are system music, not menu sounds.
- Consoles from SCPH-30000 on carry the sounds this way; the first models (BIOS 1.00) keep them elsewhere and are told so.
- **Music** plays the track called Menu first when you have not picked one (`bgm_03 Menu.ogg` in a pack that has it); otherwise the first track, as before.

## Build 87 (testing), changes since build 86

### In-game menu
- **Settings > General > In-Game Menu** (off until consoles have shown it safe: turn it on to test). With it on, **L1+L2+R1+R2+SELECT+START pauses the game** under a plain panel (no animation) instead of leaving it at once:
  - **Resume** goes back to the game.
  - **Achievements** is SpiritofRA for the game you are in: how many achievements you have (as your last CHECK GAME SUPPORT left them, plus the ones unlocked this session) and whether tracking is on.
  - **Exit Game** leaves for your Exit To path, as the combo always did: RIPPS2, the boot lock's loader or the browser. It takes a second press, so a slip does not cost your progress.
- Up and down choose, confirm picks, and the other face button or START resumes. The power button and L1+L2+R1+R2+L3+R3 (power off) work as before.
- For games RIPPS2 starts with its own loader (USB, internal HDD, SMB, MMCE, iLink, MX4SIO, and discs from Launch Disc with achievements). Neutrino games keep the old combo for now.
- The panel is drawn into the frame the game is showing. A game that shows its frame in a way RIPPS2 cannot see gets the old behavior: the combo leaves it. PCSX2 cannot show the menu (it has no data breakpoints), so this is for real consoles.

## Build 86 (testing), changes since build 85

### Memory Files: the CARD MANAGER
- **Square on a memory card** in the drive list opens the CARD MANAGER (as Square on the internal HDD opens the HDD MANAGER); a card image (VMC) has it in its Triangle actions. Every save with what it takes, the space left, and the card tools:
  - **Delete** a save.
  - **Back up the card to a VMC** on a drive (`VMC/CARD1-01.bin` and on): a blank 8 MB card image with every folder on the card copied in, the way Memory Files copies saves. The card stays as it is.
  - **Write a card image's saves to memory card 1 or 2.** A save already on the card is left as it is.
  - **Erase every game save**, keeping the folders that are not saves: boot loaders (BOOT, PS2BBL, FMCB, OSDMENU), SYS-CONF, APPS, RIPPS2, POPSTARTER and the folder RIPPS2 was started from.
  - **Format the card** (never the card RIPPS2 was started from).
- Delete, erase and format each take two screens, and the last one only START gets past.

### Neutrino
- The automatic `-logo` is sent first, right after `neutrino.elf`, NHDDL's order (for FifthFox's iLink test; Neutrino reads every option before it acts, so it is not a fix in itself).

## Build 85 (testing), changes since build 84

### PS1 games on a real console
- **A launch report.** Just before POPSTARTER or Ember takes over, RIPPS2 writes what it is about to do to `mc0:/RIPPS2/LAUNCH.TXT`: the file it is starting (its size and CRC, which tell which version it is), its arguments, Sony's POPS files or Ember's BIOS beside it, both cards' POPSTARTER folders, and the settings that steer it. A PS1 game that will not start says nothing on screen, and PCSX2 starts them fine, so this file is how a tester can show us what the console saw: open it in Memory Files, or post a photo.
- **POPS files, asked about first.** On USB, iLink, MX4SIO, exFAT HDD and MMCE, a POPSTARTER launch without POPS.ELF and POPS_IOX.PAK (the PS1 emulator from your own console) in the game's POPS folder now says so before the memory card is prepared, instead of going to a black screen. START launches anyway.

### Video modes
- **The 704-wide modes draw in one pass**, 16-bit like the HD modes. They were the last on gsKit's two-pass hires renderer, the one RIPPS2's towers overran in HD: confirming one, or letting the prompt time out, could freeze the console. The list no longer says HIRES.

### Launch Disc
- The CD player's button hints stay inside the TV-safe area; CLOSE no longer sits at the screen's edge (and a tight row says COPY for COPY TO AUDIO).

## Build 84 (testing), changes since build 83

### From RiptOPL
- **RiptOPL's latest** (33 commits, to e74ddce) is merged in. For PS1 games: the memory card's POPSTARTER folder is only made when there are modules to put in it, and never by just looking (an empty one was being made on every PS1 launch); PS1 "missing" messages name the file they looked for. Also: cheats on both cores, a VMC created on a game's first launch, Neutrino's argument preview, PS1/PS2 list labels you can turn off (Interface), and fixes for MX4SIO ZSO games.

## Build 83 (testing), changes since build 82

### Star your games
- **Favorite is now Star.** R3's hint says Star, and the list it fills is **Starred Games**: the source, its Pop In toast, L3's caption and the Settings rows. Only the words change; your starred games and settings carry over.

### YOUR ACCOUNT
- **Laid out like a RetroAchievements profile.** Unlocked, games and mastered across the top with one bar for everything; each game's count beside its name in the list; the chosen game's card with its unlocked / total, a bar, and Mastered, % complete or Not started. Long titles scroll and messages wrap, so nothing is cut off.
- Fixed: the card showed leftover text after a short title (KATAMARI DAMACY NTS 5 GAMES...), and the big total drew as a broken block.

### Any theme, any font
- **List titles sit in the middle of the highlight bar**, whatever font a theme uses: RIPPS2 measures the font's own centerline instead of a nudge tuned to its own face. Adapt's bar no longer rides above its titles, and your own themes need no adjusting.

### RIPgrid (theme pack)
- The covers sit a little lower and smaller, so the chosen one clears the category bar and the PS2 mark and the rest never touch it; the hints (list and info page), tooltips and YOUR ACCOUNT use RIPPS2 Sleek's lowercase face.

## Build 82 (testing), changes since build 81

### HD text fixed
- **720p and 1080i text is the right size again.** Since build 75 drew those modes 640 wide for the GS to stretch, the fonts took the pixel shape upside down: text came out four times too wide at 720p (two and a quarter at 1080i) and spilled over every panel. Now it matches 480p, as it should.

### RIPgrid
- **Turn the case over.** Hold the right stick to one side for 2 seconds and the chosen case flips to its back cover, the way you lean. It stays turned on the grid when you move on and when you come back; hold again to turn it home. The back cover is asked for as soon as the front is in, and the flip waits for it.
- **Pages slide.** The grid moves by whole pages now, and a new page slides in as the old one slides away, eased like RIPFLOW's carousel (off when Coverflow's animation speed is 0).
- Themes: a Grid's new `back_pattern` key picks what a turned case shows (`COV2`, the back cover, unless a theme says otherwise; `SCR` puts a screenshot there; `0` turns the flip off). The back covers get a cache of their own, a page and two deep.

### Theme pack
- **RIPPS2-themes for build 82**: everything since the build 80 pack in one download. Adapt's case shows the front, then the back; its info page sits opposite the list; Adapt Rx keeps its side bar on the left, and both keep the disc under LAUNCH DISC; RIPgrid is set in RIPPS2 Sleek with the Grunge theme's button glyphs; every image is an 8-bit PNG.

### US spellings
- What the menus say is in US English: canceled (the CD copy too), color, license, behavior, center.

## Build 81 (testing), changes since build 80

### Game list
- **Source Name: Pop In is now a toast.** The source's name is no longer drawn over the list: it plays in the middle of the page the way L3 names the list, in the same big letters, the whole name in capitals (ALL GAMES, HDD GAMES, BDM GAMES; the GAMES tells it apart from L3's ALL). It comes on the first list after boot, whenever the source changes and when you come back to Storage from another tab, then holds and fades. Closing an info page or Settings does not repeat it. Themes with `source_name=pop` (Adapt, Adapt Rx, RIPgrid) get it too, so their static source line is gone.
- Long names (UDPFSBD GAMES) close their letters up to stay on screen.
- **One big face for the view word, on every theme**: L3's ALL / PS1 / PS2 and the Pop In toast both draw in RIPPS2 Sleek Bold at 64 px (they used to take a theme's `font14`), RIPFLOW included, so they look and move the same everywhere. A theme without a `font14` of its own also gets that face for the Achievements page's big numbers, instead of its small text font.

### Themes set the look, you keep the last word
- **A theme can now choose Colors and More for itself** in its `conf_theme.cfg`: `color_theme` (RIPPS2, Ember, Blood, Ectoplasm, Amethyst, Bone), `category_bar` and `button_hints` (shown, fade, hidden), `dpad_glyphs` (hidden, shown, fade_in, fade_out), `category_order` (launch_disc_first, memory_files_first), and `source_name` (shown, fade, hidden as well as pop). No rebuild of the ELF: any theme folder can do it.
- **Your settings always win.** RIPPS2 now remembers which Colors and More rows you have changed. A theme's choice shows only on a row you have never touched that is still at its default, so anything you pick, the default included, stays yours on every theme. Colors and More shows what is in effect.
- **RIPFLOW puts Memory Files first** on the category bar, unless you have picked an order.

## Build 80 (testing), changes since build 79

### STATUS
- **A new STATUS page** on the START menu, where Achievements was: the homebrew RIPPS2 carries (Neutrino 1.8.0, POPSTARTER, Ember Beta-2, BIBLE), each under its own name, with where it is installed now, a way to install RIPPS2's copy, and its settings from around the menus (Neutrino's, PS1 Settings, POPSTARTER's network files, MANAGE for the boot loader).

### Achievements
- **Achievements moved to Settings**, the last page after Audio Settings.
- **YOUR ACCOUNT**, its last row: every game you have checked, from every drive, with what your RetroAchievements account has unlocked (a bar per game, your totals, mastered games), as xeRAbora reported it at each game's last CHECK GAME SUPPORT. Opens with START, closes with BACK or START, and lets go of its list when it closes. Counts are kept from this build's checks on; xeRAbora versions that do not send the unlocked count show the total only.
- **Badges** stay on by default: they cost nothing until TELEMETRY is on and xeRAbora answers on your PC (then a quick file check per game when a list refreshes, in the background). The page says so.

### Settings
- **Network**: RIPPS2's rows (NBD server, Cover Art) under their own RIPPS2 header; the RA switches left for the Achievements page; a clear row before OK.
- **Colors and More**: Source Name sits under the D-pad glyphs; the Color Theme heads the colour pickers.

### Game list
- **Source Name: Pop In**: the source's name rises in letter by letter, the way L3's view word does, when the page opens or the source changes. Themes can make it their default (`source_name=pop`).
- **Coverflow and Grid themes: Circle cycles the sources** (Cross, with Circle to select), since every arrow browses games there; the hint row says Source. Inside a folder it climbs out first; on the info page it is still Back.
- **Grid**: with tilt on, only the chosen cover tips with the right stick.

## Build 79 (testing), changes since build 78

For the reworked Adapt, Adapt Rx, RIPgrid and RIPgrid Rx themes (RIPPS2-themes kit).

### Switch themes with SELECT
- **Hold SELECT for 4.2 seconds** on the game list and RIPPS2 steps to the next theme, once per hold, and remembers it. A shorter press still refreshes the list, when you let go; a hold that switched the theme does not refresh.
- The Theme setting's tip says so.

### Grid
- **No stock disc or case**: each cover eases in as its art arrives. A game with no cover shows as a clear glass tile with its name.
- **The selection breathes**: a soft glow in the theme's selection colour swells and eases under a crisp frame.

### Glass and art
- **Clear glass**: a theme can give a panel one even tint (`tint`, `tint_color`) and drop its frame (`frame=0`), for a full-screen frosted layer or a side bar.
- The frost **eases in with the art** under it instead of appearing at once.
- **`widecrop`**: on a 16:9 picture, a theme's background art shows its middle three quarters (a zoom) instead of stretching; frosted glass over it follows.
- Page morphs use the first framed glass panel, so frameless layers don't count.

## Build 78 (testing), changes since build 77

For the new themes: Adapt, Adapt Rx, RIPgrid and RIPgrid Rx (in the RIPPS2-themes kit).

### Theme engine
- **Grid** element: the game list as a page of covers in rows (columns, rows and spacing set by the theme). Left / Right step one cover, Up / Down one row, and past the top or bottom row a new press switches drive.
- **Frosted glass**: `blur=1` on a glass panel softens the game's own background art behind it, made again as you move between games.
- **`towers=0`**: a theme can keep the pillars off the game pages (its own colour shows where there is no art); Settings still show the pillars behind glass.

## Build 77 (alpha), changes since build 76

### Neutrino is built in
- **RIPPS2 carries Neutrino 1.8.0** (rickgaiser's PS2 device emulator, AFL-3.0), unmodified. When a game starts through Neutrino and there is no Neutrino where RIPPS2 looks, it asks: install it **on the game's drive** or **on memory card 1 or 2**, your pick. Then the game starts.
- Your own Neutrino always comes first (the path in Settings, the game's drive, the memory cards). Network game sources offer the memory cards.
- The copy is checked: an install cut short is never taken for a complete one.

## Build 76 (alpha), changes since build 75

### Guard rails (nothing on screen changes)
- **Every build now runs RiptOPL's 34 host checks** on RIPPS2's patched tree, plus RIPPS2's own: HD modes stay single-pass, every drawn shape checks the draw queue, All Games and Favorites never free a list under a reader, the AUDIO search order, BIBLE's HDD fallback and the quiet-boot marker. Where RIPPS2 differs from RiptOPL on purpose, `elf/tests/expected_failures.txt` says why; anything else that breaks fails the build.
- **A new compiler warning in a RIPPS2 file fails the build.**

## Build 75 (alpha), changes since build 74

### 720p and 1080i, drawn in one pass
- **HD is drawn the way 480p is**: one full frame, every animation at full detail, 60 fps. It used to be drawn three times over in bands from a small buffer (gsKit's "hires" mode), which is what crashed. Now RIPPS2 draws a 640-wide frame and the PS2's own video output stretches it to 1280 or 1920 wide, with all 720 lines kept (1080i: 540 per field, as before).
- Nothing is simplified for HD, and the towers stay alive behind every prompt.

### Booting from the HDD
- **The boot sound starts right away**, before the HDD's drivers come up to read your settings. If you turned the boot sound off, RIPPS2 leaves a small `RIPPS2/QUIETBOOT` marker on memory card 1 so it stays quiet then too.

### Neutrino (from RiptOPL)
- **Show Launch Arguments** (Settings > Game Launching > Neutrino Defaults): see every argument Neutrino will get before a launch, and go back if it looks wrong.

## Build 74 (alpha), changes since build 73

### 720p and 1080i
- **No more crashes in the HD modes.** They draw into a quarter of the memory the other modes get, and a busy RIPPS2 frame (towers, orbs, glass) could write past it. Now the towers draw simpler in HD, and a frame that still runs out drops detail instead of the console.
- **The menu no longer starves the drives and the music in HD.** Switching to 720p or 1080i left the menu running above everything else for the rest of the session (a gsKit setting that was never undone); it is put back now.

### Storage
- **Fixed a hang on the info page** (All Games and Favorites): the page could read a list that was being rebuilt in the background just as the disc and cover came in. Both lists are now swapped in whole.

### Your AUDIO folder, wherever it is
- RIPPS2 looks for `AUDIO` beside itself first, then on the memory cards, every started drive (its top or its `APPS` folder) and the HDD's OPL folder (where its ART is). Start RIPPS2 from a memory card for a quick boot and keep the music on the HDD or a USB drive: it starts as soon as that drive is up.

### BIBLE on the internal HDD
- **Works on HDDs without a `__sysconf` partition** ("could not open __sysconf" in build 73): RIPPS2 goes on `__common` instead and the config on a memory card, which PS2BBL reads first anyway.
- **RIPPS2 on a memory card stays first**: when you install from a card or USB drive, PS2BBL starts that copy (quicker than the HDD) and the HDD copy is the fallback.
- Errors now say which partition and error code.

## Build 73 (alpha), changes since build 72

### Cover Art (Settings > Network, after NBD Server)
- **Download** fetches a cover for every PS2 game in your started lists that has none, straight from the PS2 over HTTPS (xlenore's ps2-covers, the collection ORBIT's launcher uses), into that drive's own ART folder. Covers you already have are never touched.
- Each one is decoded on the PS2 and saved the way OPL's art collections are: a 140x200, 256-colour PNG of about 20 KB.
- Under the hood: BearSSL 0.6 (MIT) for TLS, and RIPPS2's network module no longer drops the end of a reply it could not carry in one piece.

### PS1 games
- **POPSTARTER is built in too.** Your own copy always comes first (the path in Settings, the drive's POPS, APPS or top folder, a game's own `XX.<name>.ELF`, the memory cards). Only when there is none does RIPPS2 write the POPSTARTER it carries to the drive's `POPS` folder (`__common/POPS` on the HDD), then start the game. It never writes over a file that is there.
- **PS1 games start from Memory Files**: a `.VCD` in a drive's `POPS` folder shows as a disc, and Cross plays it the way Storage does (USB and MMCE).

### BIBLE on the internal HDD
- **Boot Loader > Manage** now offers the **internal HDD** beside the memory cards: PS2BBL 1.2.0's HDD build goes in the HDD's boot area, RIPPS2 is copied to `__sysconf`, and the console is set to start its HDD at power on, so a fat PS2 with the network adapter boots straight into RIPPS2 with no card at all.
- The HDD's old boot program is read out first and kept (`__sysconf/RIPPS2/MBR-BACKUP.KELF`); **Restore** in the same list puts it back.
- RIPPS2's HDD driver allows exactly those writes (the boot area inside `__mbr`, and its pointer). The partition table stays fenced.

### HDD Manager
- **Removing a partition works.** It always said COULD NOT REMOVE: the HDD driver refused every delete. It now lets a user's own partition go (two screens and START, as before). System partitions (`__` names), RIPPS2's settings home and the partition RIPPS2 started from still stay, and one in use says so.

## Build 72 (alpha), changes since build 70

### PS1 games
- **Ember is built in.** RIPPS2 carries Ember (Gageformer's PS1 emulator) unmodified. The first time you start an Ember game from a drive, it writes Ember and its licence into that drive's `EMBER` folder, then starts the game. Ember games are listed even before Ember is there. Bring your own PS1 BIOS as `EMBER/bios.bin`.
- POPSTARTER still starts from your own copy, which RIPPS2 finds on your drives.
- **Ember Game Settings** save per game from Triangle, and PS1 rows explain their save-card menu (from RiptOPL).

### Memory Files
- **.elf and .ELF programs start from the internal HDD** (APA) as well as every other drive.

### Smoother
- **The music no longer stutters through big loads**: the decoder takes the CPU first whenever its reserve runs low, and frames give way instead.
- **The towers cost about half as much per frame**: far towers are drawn simpler, and every tower simpler still for a moment while the PS2 is busy.
- **One press, one sound**: with a custom AUDIO pack, a press that opens or leaves a page plays the page's sound alone.

### Colors and More (Settings > Interface)
- **Source Name**: Shown, Fade When Idle (with the category bar) or Hidden.
- **Show Recents**: 0 to 9 of your last launched games at the top of Favorites, newest first (0 turns it off).
- Every button hint reads in lowercase: the save prompt, the START menu and message boxes too.

### Neutrino (from RiptOPL)
- Every Neutrino argument can be edited from the game's settings, video modes are explained, and RIPPS2 warns before the arguments get too long to pass.

### Under the hood
- RiptOPL's latest `rebuild/main` (31 commits, to dc6206f) is merged in.

## Build 70 (alpha), changes since build 66

### Boot Lock and BIBLE
- **Settings > General & System > Boot Loader > Manage** shows what each memory card starts at power on (PS2BBL, FMCB, OSDMenu).
- **BIBLE** is El Isra's PS2BBL 1.2.0, set up by RIPPS2: no wait at power on, RIPPS2 first. It installs on the card you pick; whatever was there before is kept in a backup folder, and CIRCLE at power on still starts it.
- **Boot Lock** only edits a real PS2BBL now (it finds one beside itself and in the system-update folder), and cleans up the file build 68 wrote for FMCB cards.

### Achievements (SpiritofRA)
- **Achievements** in the START menu (where Start NBD Server was): telemetry and badges, a PC link test, and RetroAchievements for the disc in the tray. The PC side is the xeRAbora client on your network.
- **NBD Server** moved to **Settings > Network**, with the same status screen.

### Controls
- **L1 / R1** switch Launch Disc, Storage and Memory Files from any of them, the info page included.
- **Left / Right** switch drives on Storage and orb formations on Memory Files.
- **Scrolling is Fast** by default.

### RIPFLOW (Settings > Interface > Theme)
- The built-in cover carousel, renamed from Coverflow: just the covers, the source at the bottom centre, its own Roboto type, and its console frame on every tab and on the info page, with the drive's icons kept.
- **Left / Right** run the covers (hold to scroll); **Up / Down** switch sources.

### Colors and More (Settings > Interface)
- **Color Theme** for all three tabs: RIPPS2, Ember, Blood, Ectoplasm, Amethyst, Bone.
- **D-pad Glyphs** beside drive and formation names: Hidden (the new default), Shown, Fade In, Fade Out.
- **Button Hints** and **Category Bar**: Shown, Fade When Idle, Hidden.
- **Category Order**: Memory Files first and Launch Disc last (made for RIPFLOW).

### Look and feel
- Tooltips and button hints read in lowercase, and tooltips fade away after 4.2 seconds. Menus keep their capitals.
- Many shorter tooltips.
- **720p and 1080i turn Widescreen on by themselves** (4:3 modes turn it off; you can still set it by hand), and the towers and orbs keep their shape in widescreen.
- The orbs and towers are much lighter on the PS2 (the busiest formations went from 23 ms a frame to 7), for a steadier 60 fps.
- Launching keeps the towers and the loading mark moving until the game takes over.

### Memory Files
- **Orbit Settings** (START grid): cycle, speed, path lines, height, and which formations are in use, all live.
- **HDD Manager** is Square on an APA hard drive: fast now, and removing a partition takes two screens.
- Drives have real names (USB, MX4SIO, iLink, exFAT HDD), and **START DRIVES** starts them whatever Storage's start modes say.
- **The orbs, towers and CD visualiser no longer break after 72 minutes**: leave it on overnight.
- Ember started from the file browser works.

### Storage
- Saves and launches go ahead of background work, and art and game details never wait behind the music.
- The All Games list loads once, and the info page's art, logo, disc and cover come in together.
- MMCE: START copies to a memory-card home.

### Discs and PS1
- The CD player takes any CD with sound tracks (CD-Extra, mixed mode, burned CDs).
- The POPSTARTER path fills itself in from a POPSTARTER.ELF on your drives (POPS, APPS or the drive's top, or a game's own POPS/XX.name.ELF).

## Build 66 (alpha), changes since build 55

### Launch Disc
- **START LASER** (was START DISC). The drive is read once after boot and again when you close the tray, so moving between tabs never waits on the disc.
- **CD player:** put in an audio CD and press START LASER. A panel opens on the page, with the tabs still on top:
  - Cross plays and pauses, Square stops, Up / Down pick a track, Left / Right skip, L1 / R1 jump 10 seconds, Circle closes.
  - Triangle copies the picked track into the AUDIO folder as music, named on the keyboard.
- **The towers become a spectrum analyser** while a CD plays. Low notes stand on the left, high notes on the right, and the last second of music rolls back across the field. Hits send a ring of light back from the front; the loudest moments fire the launch beams. The right stick turns the view (slowly and steadily) and zooms.
- **DVD video** starts the player straight away (no ESR question). A disc with no DVD video on it, or one for another DVD region, says it is not compatible instead of hanging. ESR-patched games start through your own ESR.

### Sound and music
- **One AUDIO folder** beside RIPPS2.ELF holds your own sounds and music:
  - **RiptOPL's sound names:** `boot`, `cancel`, `confirm`, `cursor`, `message`, `transition`, `bd_connect`, `bd_disconnect` (.adp files).
  - **RIPPS2's new events:** `page_in`, `page_out`, `error`, `save`, `launch`, `disc`, `random`.
  - **Music:** bgm files in name order (`bgm_01 Title.ogg`, `bgm_02 Title.ogg`...).
  - Anything you leave out plays RIPPS2's own sound.
- **Settings > Audio Settings > Music** picks the track.
- **The boot sound plays as the towers rise**, plays out, and hands over to the music.
- **The music plays on every tab.** The CD player takes over only while it plays.
- New sounds for going into and out of pages, errors, saves, game launches, a disc going in and the random game pick.

### Storage
- **Settings saves no longer get stuck** behind background loading. A save goes to the front of the queue; if the background worker still does not pick it up, RIPPS2 saves it directly. The message then says what the worker was doing: send us a photo of it.
- Storage is home: the background drive checks slow down on the other tabs and pause while a CD plays or the file browser is in a drive.
- **L2 + R2** picks a random game on the info page too.
- Game art and the info page slideshow fade in instead of popping.
- Long descriptions scroll slowly so you can read them all.

### Settings
- **BOOT LOCK** (General & System, above IGR Path): with PS2BBL or PS2BBL Extended installed, the console starts straight into RIPPS2. Off puts back what PS2BBL started before. Turning it on fills an empty IGR Path with RIPPS2's path. Hold a PS2BBL hotkey at power on to reach anything else.

### Memory Files
- **EDIT** is the first action on a file and opens the text editor.
- Cleaner grid icons (the exit door and power symbol redrawn).

### Look
- The PS2 mark is thicker and drawn from the SVG. While something loads, it breathes in the corner (the swirl is gone). It flies smoothly between the tabs, with the coin flip end to end.
- **RIPPS2 Sleek:**
  - True lowercase on the keyboard and in typed text.
  - A flagged 1 (no more I/1 mix-ups).
  - Clean letter shapes: no nubs on R, no stray corners on the diagonals.
- Towers are drawn with softer, steadier edges for CRTs; the orbs' plasma tails grow out of the orb.
- Error messages put BACK where every other screen does.
- **About** shows the build number, and credits PS2BBL and the CD player.

### Known issues and asks
- If a settings save still shows "device busy", or "Settings saved ... (SAVED DIRECTLY: ...)", please send a photo: it says what the background worker was doing.
- If an audio CD says its table of contents could not be read, please send a photo: the message carries the disc's own bytes.
- The CD player's sound can only be checked on a console (PCSX2 cannot play audio CDs from images).
- BOOT LOCK needs PS2BBL already installed; writing its config can only be checked on a console.
