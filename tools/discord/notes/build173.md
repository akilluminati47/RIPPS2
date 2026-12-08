# Build 173: the internal HDD is parked before a game powers off.

## Fixed (173)
- **In-game POWER and the power button** during a game now park an **APA (HDL) internal HDD** before the power is cut (GabrielEleres's report: the drive's emergency-park sound). Saves were never at risk: the cache was written out first.
- **exFAT internal HDDs** were already parked; their write cache is now written out first too, as on APA.

## Test list
- **UPDATE RIPPS2** from 170 to 172 (STATUS > NETWORK > CHECK FOR UPDATES): does it find v1.7.3-beta and swap?
- **An APA game, in-game menu POWER**: does the drive spin down quietly, without the loud click?
- **The power button during an APA game**: the same?
- **SMART 192** (Power-off Retract Count), if your HDD can go in a PC: read it, power off from a few games, read it again. Does it stay the same?
- **An exFAT internal HDD game, in-game power off**: quiet, and is your last save there on the next boot?
- **EXIT GAME, then power off from the RIPPS2 menu**: still parks as before?
- **A game from USB, MMCE or SMB, in-game power off**: still powers off normally?

## Report
Post here with your **console model and ROM**, your HDD (model, APA or exFAT), what you heard at power off, the SMART 192 numbers before and after if you can read them, and `DIAG.TXT` (STATUS > SAVE DIAGNOSTICS) for anything odd. Issues also welcome on GitLab.
