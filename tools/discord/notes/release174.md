<p align="center"><img src="https://gitlab.com/akilluminati247/RIPPS2/-/raw/635888dc2b8a33efda9a54ee9b94d56fc6135afa/media/b174/fight-sticks-banner.png" alt="RIPPS2: Fight sticks, build 174"></p>

## Fight sticks: RIPPS2 v1.7.4 beta (build 174)

**[Download RIPPS2.elf](https://gitlab.com/akilluminati247/RIPPS2/-/releases/v1.7.4-beta/downloads/RIPPS2.elf)**, or on build 170 or later just use **UPDATE RIPPS2** (STATUS > NETWORK > CHECK FOR UPDATES): it downloads this one, checks it and puts it in place. Builds 159 to 169 still ask GitHub: put this RIPPS2.elf in place of yours by hand once. Your settings stay where they were. **[RIPPS2-languages.zip](https://gitlab.com/akilluminati247/RIPPS2/-/releases/v1.7.4-beta/downloads/RIPPS2-languages.zip)** has RIPPS2 in 33 languages, and the **[themes](https://gitlab.com/akilluminati247/RIPPS2-themes/-/releases/rolling)** install one by one from inside RIPPS2.

### Fixed: fight sticks in every mode
- Davor000's report: a **HORI Fighting Stick Alpha** in PS4 or PS5 mode was "not a pad (USB class 01)" on Set Up A USB Pad. The stick has a headset jack, so its audio comes first over USB and the pad after it, and RIPPS2 looked only at the first part. It now reads the pad behind it, on the setup screen and in games. The **DualSense** and most PS4 and PS5 fight sticks and wheels are built the same way.
- In PC mode the same stick was found but never sent a button. Some Xbox 360 style (XInput) pads report only once they are asked what a PC asks first; RIPPS2 asks it now, as Linux does for every such pad.
- A wired 360 pad's ring now lights at its port's player, and its LED report no longer reads as the d-pad held.

### New: more Xbox pads, and Sony's other devices
- **The Xbox 360 wireless receiver** (its first pad) and **original Xbox pads** through an adapter (pads, arcade sticks, dance pads, a GP2040-CE board in OG Xbox mode) are pads now, and come set up on Set Up A USB Pad like an XInput pad.
- **Xbox One and Series pads** are started the way Linux starts them now: every one is sent its LED and "auth done" packets, and HORI's and PDP's that need it an acknowledgement first.
- **Sony's other devices can be set up like any pad**: a DualSense, the DualSense Edge, PS3 drums, the DJ Hero turntable, the PlayStation Classic pad. Until now the screen said "a Sony device this screen cannot set up".
- A wheel a game supports by itself (Gran Turismo and Logitech wheels) should have no `.pad`: a profiled device is the Pad Emulator's, and the game no longer sees it.

### Tested
Built the way CI builds it (no new warnings), and the PC tests pass (269, the new one running the pad finder over the stick's three modes, a DualSense, the receiver, an original Xbox pad, keyboards, mice and headsets, and checking every packet each Xbox pad is sent). **Not on a real PS2 with these pads yet, so your reports count.** Post what worked in the [psx-place thread](https://www.psx-place.com/threads/ripps2-a-ps2-front-end-in-one-elf-launch-disc-storage-memory-files.51316/) or as a [GitLab issue](https://gitlab.com/akilluminati247/RIPPS2/-/issues), with your console model, the pad, its mode, the ID Set Up A USB Pad shows, and your `DIAG.TXT` (STATUS > SAVE DIAGNOSTICS).
