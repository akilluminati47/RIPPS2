# v1.6.2 beta: builds 159 to 162. RIPPS2 checks GitHub and updates itself, themes install one by one, STATUS shows your network, and BIBLE copies itself for every region.

## RIPPS2 updates itself (160, 161)
- **STATUS > NETWORK**: your network's line, CHECK FOR UPDATES, NETWORK SETTINGS, COVER ART and ACHIEVEMENTS in one place. Nothing goes online until you choose CHECK FOR UPDATES.
- **Downloads and Updates**: START AND REFRESH EVERY DRIVE first, then RIPPS2 (this copy and the latest release), the languages, the themes and the launchers it finds.
- **UPDATE RIPPS2**: when a newer release is out, RIPPS2 downloads it over HTTPS, checks it against GitHub's own SHA-256 digest, and puts it in place of the copy you started. Nothing on the card changes until the whole file is in and checked.
- **Safe against a power cut**: the old copy keeps its name until the new one is whole, BIBLE gets two fallback paths for the moment of the swap, and the next start finishes or undoes a swap a power cut stopped. Nothing is left beside RIPPS2 afterwards.
- It refuses, with the reason, when it cannot do it cleanly: a KELF copy, a test build, a PC (host:), or too little room (it offers Memory Files there).

## Themes, one by one (162)
- **Downloads and Updates > THEMES**: every theme on RIPPS2-themes, each Current, Update or Not installed, installed on its own and checked against GitHub's digest. Themes you added by hand get their own section.
- The THEMES line counts your themes. A new theme shows in Settings > Interface > Theme at once.

## BIBLE and the rips (159)
- **Other Regions**: your console's region in green, a row for each other region, the space they take, and a bar in KB while they are written.
- **Rip destinations**: Audio's rips list every drive and card the set fits on, with what it needs.

## RiptOPL legacy (161)
- The menus say RiptOPL legacy instead of a stale RiptOPL number; About names the upstream commit merged. RIPPS2 keeps merging RiptOPL legacy's upstream fixes while RiptOPL carries on in C++.

## Languages
- The new strings of builds 159 to 161 are in all 32 translations; 162's follow.

## Test list
- **CHECK FOR UPDATES**: STATUS > NETWORK. Does it say "Up to date" (or that a newer one is out)? With a typed IP, does it still reach GitHub?
- **UPDATE RIPPS2** (when a newer release is out): on a memory card copy. Does the bar run, does it say it is in place, and does the new one start?
- **Pull the power mid-update** (only if you are brave, on a spare card): does the next power on start RIPPS2, and is nothing left beside it?
- **A copy on USB, MMCE or the HDD**: does the update put the new one in place there?
- **No room**: a nearly full card. Does it say how much it needs and offer Memory Files?
- **THEMES**: install Adapt Rx. Does it say installed, and is it in Settings > Interface > Theme straight away?
- **A theme you copied by hand**: is it under ADDED BY HAND?
- **NETWORK line**: does it show your IP, or that UDPFS or UDPBD has the adapter?
- **Other Regions**: add one region, write, then take it away. Does BIBLE still start RIPPS2 on your console?
- **Rip destinations**: does the BIOS sounds rip list your drives and cards with the space needed?
- **About**: does the version line read "on RiptOPL legacy"?
- **Your language**: anything cut off on the new pages?

## Report
Post here with your **console model and ROM**, which drives you use (USB, HDD, MMCE, MX4SIO, network), and your `DIAG.TXT` (STATUS > SAVE DIAGNOSTICS) for anything odd.
