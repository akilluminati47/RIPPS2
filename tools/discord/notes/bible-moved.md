# Moved: BIBLE is on GitLab, the same signed build

## Where BIBLE lives now
- **Source and releases:** [gitlab.com/akilluminati247/BIBLE](https://gitlab.com/akilluminati247/BIBLE): every commit, and the signed release that rolls.
- **Website:** [bible-ps2.pages.dev](https://bible-ps2.pages.dev/): its splash on a Trinitron and a BRAVIA, and every setting.
- GitHub hid the akilluminati47 account in November 2026: the old links answer 404 to anyone not signed in. A BIBLE you installed keeps working; it never looks online.

## The build: 7671a5d, signed by akilluminati47
- **The AUTO list moves on when a drive is slow to answer.** The first entry on each kind of drive waits for it (MMCE 2 s, USB and the HDD 5 s, MX4SIO 3 s), then BIBLE goes on down the list. Later entries on the same drive do not wait again; Retry and recovery come only after the last entry.
- **One settings file on a card** (a060790): `PS2BBL.INI` from this console's region folder first, then the other regions', then `SYS-CONF`.

## Attached here
- `BIBLE-signed.zip` ({mb:BIBLE-signed.zip} MB): the four signed builds (memory card, MX4SIO, MMCE, the HDD's boot area) for KELFBinder and other installers.
- `BIBLE-ELF.zip` ({mb:BIBLE-ELF.zip} MB): the same builds as plain ELFs (`BOOT/BOOT.ELF` is the MMCE build) for **OpenTuna, FunTuna** or any launcher.
- `SHA256SUMS.txt`: every file's digest.

## With RIPPS2
- **RIPPS2 v1.7.0 beta** carries BIBLE 7671a5d: **Settings > General > Boot Loader > Manage** installs and updates it, with Other Regions, Power-on Wait and Launch Keys on one page.
- RIPPS2 moved too: {ripps2_post}

## Thanks
- El Isra for PS2BBL and KELFBinder, saildot4k for PS2BBL Extended. BIBLE is GPL-3.0, its source on GitLab.

## Test list
- **Install** from `BIBLE-signed.zip` (KELFBinder) or with RIPPS2's Manage: does your console boot BIBLE?
- **AUTO with E1 gone and E2 on an SD2PSX or a MemCard PRO 2**: does it start without Retry?
- **A drive that answers late** (USB, MX4SIO, the HDD): does BIBLE wait for it, then move on?
- **A PAL or Japanese console**, or one that boots the card in another region's folder: does BIBLE read its settings?
- **`BOOT/BOOT.ELF` from FunTuna or OpenTuna**: does the plain ELF start?

## Report
Post here with your **console model and ROM**, which build you installed (memory card, MX4SIO, MMCE or HDD) and how, and a photo of anything odd on the screen.
