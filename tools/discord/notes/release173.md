<p align="center"><img src="https://gitlab.com/akilluminati247/RIPPS2/-/raw/7ed3372528831be68fd2ef6eef78a6f12c48c446/media/b173/parked-banner.png" alt="RIPPS2: Parked, build 173"></p>

## Parked: RIPPS2 v1.7.3 beta (build 173)

**[Download RIPPS2.elf](https://gitlab.com/akilluminati247/RIPPS2/-/releases/v1.7.3-beta/downloads/RIPPS2.elf)**, or on build 170 or later just use **UPDATE RIPPS2** (STATUS > NETWORK > CHECK FOR UPDATES): it downloads this one, checks it and puts it in place. Builds 159 to 169 still ask GitHub: put this RIPPS2.elf in place of yours by hand once. Your settings stay where they were. **[RIPPS2-languages.zip](https://gitlab.com/akilluminati247/RIPPS2/-/releases/v1.7.3-beta/downloads/RIPPS2-languages.zip)** has RIPPS2 in 33 languages, and the **[themes](https://gitlab.com/akilluminati247/RIPPS2-themes/-/releases/rolling)** install one by one from inside RIPPS2.

### Fixed: the internal HDD is parked before a game powers off
- GabrielEleres's report: powering off from the in-game menu made the internal HDD's emergency-park sound. With a game on an **APA (HDL) internal HDD**, the in-game menu's **POWER** and the **power button** during a game wrote the drive's cache out, then cut its power with the heads still loaded. The STANDBY IMMEDIATE meant to come in between was only sent for a drive marked as found, and the in-game driver never marked it.
- **It is sent now**, once the drive has come up, the way the RIPPS2 menu's own power off always did: the cache written out, the heads parked, then the power cut.
- **Your saves were not at risk**: the cache was always written out first.
- **exFAT internal HDDs** were already parked; their write cache is now written out first too, as on APA.
- Until you update: EXIT GAME, then power off from the RIPPS2 menu, which parks the drive properly.

### Tested
Built the way CI builds it (no new warnings), and the PC tests pass (268, the new one holding the order: flush, park, then power off). **Not on a real PS2 yet, so your reports count.** If your PS2's HDD can go in a PC, read its **SMART attribute 192** (Power-off Retract Count) with CrystalDiskInfo or smartctl, power off from a few games, and read it again: on build 173 it should not go up. Post what you find in the [psx-place thread](https://www.psx-place.com/threads/ripps2-a-ps2-front-end-in-one-elf-launch-disc-storage-memory-files.51316/) or as a [GitLab issue](https://gitlab.com/akilluminati247/RIPPS2/-/issues), with your console model, your HDD and your `DIAG.TXT` (STATUS > SAVE DIAGNOSTICS).
