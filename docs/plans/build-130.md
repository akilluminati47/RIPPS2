# Build 130 plan (11/01, not started: the user said plan only)

## 1. START {drive} rows (the user's idea, 11/01)
All Games always comes up and shows each Manual drive's saved games; with nothing saved (a fresh card) a Manual drive
leaves nothing, so the list is blank with no hint, and a Manual drive's own page with nothing saved shows only a START
hint.
- All Games: each Manual drive that is not started and has no saved rows gets a row "START HDD" / "START USB" /
  "START MX4SIO" / "START MMCE" / "START NETWORK" (the drive's name as build 99 names drives). Cross starts that drive;
  its games replace the row once listed. Empty list: these rows are the list; otherwise they sit at the end.
- A Manual drive's own page with nothing saved: one "START {DRIVE}" row instead of the blank page.
- Rows draw with the drive's icon (RIPFLOW / RIPGRID: a drive-icon case); Square, star, art and Set Metadata do nothing
  on them; never written to RIPPS2.LST / allgames.bin, never counted, searched or picked by random game. "START %s"
  through the language kit.
- Code: opl.c pageCacheBuild / mixPageObject (rows of All Games' kind), mixWaitForRow (Cross starts the drive).
- Check: host test (rows come and go with the drive's state); lab, fresh card, every drive Manual: only START rows,
  Cross on START HDD brings its games; the saved-rows path unchanged.
- Lab note: takes_v4's $alldrives (copied into takes_sd129.ps1) sets every drive to 1 = MANUAL. Use 2 (Auto) for
  every-source shots. The lab also spends about 8 s in DEV9 setup on each boot (PCSX2), before the HDD loads.

## 2. Video stops at "Opening the video" (ahavasi on 128: 640x272, 994 MB, made with Media Studio; SMS plays it)
- Suspect: libsmslite/src/demux/avi.c _Load_idx1 builds an entry per idx1 record, video and audio, growing the
  array one entry at a time (SMS_Realloc). A feature-length file has about 170k video + 170k audio chunks: several MB
  of index on the EE beside the menu's textures and caches. SMS has the whole RAM; RIPPS2 does not.
- First: reproduce in the lab (ffmpeg makes a 2 h 640x272 XviD + MP3 AVI the way Media Studio does; host: or the
  exFAT image), with the debug build's log around the open.
- Fix candidates: keep only video keyframes in the index (seeking needs those; audio follows the interleave); size the
  array once from idx1's length; if the index cannot fit, play without seeking instead of hanging; show the open's
  progress (bytes of index read) so a long open never looks frozen.
- The user's asks, after the fix: a scrub bar and a time estimate for long files; DVD ISO video with the pad as a
  remote (perhaps the lite build, which has room). Test files: the user's 1080p two-hour movie, ahavasi's file details.

## 3. PS1 names from POPStarterGameInstaller (ahavasi on 128: still the codes)
- The installer names a game's files with a code (XX.HWC4C2U6UTC225UT52.ELF, HWC4C2U6UTC225UT52.VCD, its cheats and
  VMC folders) and writes "<name>=mass:/POPS/XX.<code>.ELF" into conf_apps.cfg. Build 126 matches those lines
  (vcdsupport.c vcdAppsTitle), but reads conf_apps.cfg only from RIPPS2's settings home (configGetByType(CONFIG_APPS):
  mc0:/RIPPS2 or the drive picked under Save Settings To). The installer's file is OPL's, on the USB drive.
- Fix: also read (read-only, display only) conf_apps.cfg from the drive the POPS folder is on (its root and its OPL
  folder), merged with the home's; match by code as now. Nothing renamed: art, cheats, VMC and launch keep the code.
- Ask ahavasi where their conf_apps.cfg is (mass:/conf_apps.cfg or mass:/OPL/conf_apps.cfg) to confirm.
- "PS1 games only on All Games": a drive's page shows PS1 after L3 (the "L3 PS1" hint). Consider a one-time hint
  when a page has PS1 games in its other view.
- Sort audit (the user's reply to ahavasi): Apps / PS1 / All Games gaps, POPSTARTER shortcuts vs VCD rows, Hide
  POPSTARTER games.
