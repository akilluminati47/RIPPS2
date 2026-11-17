# Build 170: RIPPS2 moved to GitLab, and it updates itself again.

## Moved (170)
- GitHub hid the akilluminati47 account: the repo, releases and site answer 404 to anyone not signed in, so CHECK FOR UPDATES on 159 to 169 finds nothing.
- Everything is at **gitlab.com/akilluminati247** now, the website at **ripps2.pages.dev**.
- Build 170 asks GitLab through the site: one address, no redirects, no hourly limit. Every file is still checked against GitLab's SHA-256.
- Put this RIPPS2.elf in place of yours by hand once; from then on it updates itself.

## Since 1.5.8 (159 to 169)
- USB pads: found when already in; Xbox 360 and wired Xbox One / Series pads set up by themselves (166, 168).
- CONTROLLERS in the in-game menu (165). Themes straight from a .tar (164).
- All Games keeps your place (167); tar art shows at once in a mixed list (169).
- Save icon, safe launches for exFAT, RiptOPL's looks (163); THEMES one by one (162); UPDATE RIPPS2 (161); STATUS > NETWORK (160); BIBLE for every region (159).

## Test list
- **CHECK FOR UPDATES** (STATUS > NETWORK): does it say up to date with v1.7.0-beta? Any TLS or DNS error? A photo helps.
- **The same with DHCP and with a typed IP**: both get through?
- **THEMES**: does the list say ON GITLAB with sizes? Install one: "Downloading <name>", then Current?
- **A theme you installed**: in Settings > Interface > Theme at once? Its sounds and music play?
- **About**: SUPPORT shows gitlab.com/akilluminati247/RIPPS2 and ripps2.pages.dev?
- **UPDATE RIPPS2** (when a newer release is out): download, check, swap, "Start it now?". RIPPS2.ELF the new one after?
- **Your USB pad** plugged in before Set Up A USB Pad opens: found? Its ID?
- **An Xbox 360 or wired Xbox One / Series pad**: light on, set up already, sticks right in Try it?
- **A pad with the Pad Emulator on** in a game: does it play? (Venão's report: DS2 works, USB pad not yet)
- **CONTROLLERS** in the in-game menu: swap Cross and Circle, RESUME: does the game follow?
- **All Games while it loads**: does it keep the game you are on?
- **Art from art.tar** with HDD and MMCE games in one list: shows quickly?
- **An exFAT card**: launch, IGR back, launch another. Read-only chkdsk after: clean?

## Report
Post here with your **console model and ROM**, your network (DHCP or typed IP), your pads (model and the ID the setup screen shows), and `DIAG.TXT` (STATUS > SAVE DIAGNOSTICS) for anything odd. Issues also welcome on GitLab.
