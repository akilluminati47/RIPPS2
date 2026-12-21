# Build 174: fight sticks, Xbox pads of every generation, and Sony's other devices.

## Fixed (174)
- **A pad with a headset jack is found** (Davor000's report: a HORI Fighting Stick Alpha in PS4 or PS5 mode was "not a pad (USB class 01)"). The DualSense and most PS4 and PS5 fight sticks and wheels put their audio first; RIPPS2 now reads the pad behind it.
- **XInput pads that wait to be asked** (the same stick in PC mode was found but never sent a button) are asked what a PC asks first. A 360 pad's ring now lights at its port's player, and its LED report no longer reads as the d-pad held.
- **The Xbox 360 wireless receiver and original Xbox pads** (through an adapter, GP2040-CE in OG Xbox mode) are pads now, set up by themselves on Set Up A USB Pad.
- **Xbox One and Series pads** are started as Linux starts them now (LED and "auth done" for every pad).
- **Sony's other devices** set up like any pad: DualSense, DualSense Edge, PS3 drums, DJ Hero, the PlayStation Classic pad.

## Test list
- **UPDATE RIPPS2** from 170 to 173 (STATUS > NETWORK > CHECK FOR UPDATES): does it find v1.7.4-beta and swap?
- **A fight stick in PS4 or PS5 mode** (one with a headset jack): does Set Up A USB Pad find it and learn every button?
- **A stick or pad in PC (XInput) mode**: does it come set up, does what you hold light up, and does it play in games with the Pad Emulator on?
- **A wired Xbox 360 pad**: does its ring light, and does the d-pad stay still when nothing is held?
- **An Xbox 360 wireless pad through the receiver**, or **an original Xbox pad through an adapter**: set up by itself, and in games?
- **An Xbox One or Series pad** (HORI, PDP, PowerA, 8BitDo in X mode): does it light and report?
- **A DualSense, PS3 drums or another Sony device**: can you set it up now?
- **The pads that worked before** (DualShock 3 and 4, your saved .pad files): still the same?

## Report
Post here with your **console model and ROM**, the pad's name, its mode and the ID Set Up A USB Pad shows (VVVV:PPPP), what worked and what did not, and `DIAG.TXT` (STATUS > SAVE DIAGNOSTICS) for anything odd. Issues also welcome on GitLab.
