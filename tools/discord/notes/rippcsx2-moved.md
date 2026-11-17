# Moved: RIPPCSX2 is on GitLab, its newest build attached

## Where RIPPCSX2 lives now
- **Source and releases:** [gitlab.com/akilluminati247/RIPPCSX2](https://gitlab.com/akilluminati247/RIPPCSX2), with the rolling release: the Windows zip and the Linux AppImage.
- **Website:** [rippcsx2.pages.dev](https://rippcsx2.pages.dev/): take a PS2 apart, or blow one up, with everything about RIPPCSX2 in its Info panel.
- GitHub hid the akilluminati47 account in November 2026: the old links answer 404 to anyone not signed in.

## What it is
- **PCSX2 2.9.96 for PS2 homebrew testing and development**, made to be driven by you or by an AI agent.
- **HD video modes** shown, captured and screenshotted the way an HDTV shows them, and the EE's **hardware data breakpoint**, so in-game menus and video tools that hook the GS (OPL's GSM, RIPPS2's in-game menu) work as they do on a console.
- **It runs `.elf` programs** (System > Start File, or `-fastboot -elf <your.elf>`) and behaves like the hardware: an ELF that launches another hands the machine over, a power off closes the VM. It is the RIPPS2 lab.

## Attached: the rolling build, in 20 MB parts
- **Windows** x64 AVX2 zip ({mb:RIPPCSX2-windows-x64-avx2.zip} MB): `.zip.001` to `.003`. **Linux** AppImage ({mb:RIPPCSX2-linux-x64.AppImage} MB): `.AppImage.001` to `.004`.
- **Join:** put a file's parts in one folder; 7-Zip opens the `.001` and joins the rest. Or Windows `copy /b` the parts with `+` in order; Linux `cat RIPPCSX2-linux-x64.AppImage.0* > RIPPCSX2-linux-x64.AppImage`, then `chmod +x`.
- **SHA-256** of the joined files: Windows `{sha256:RIPPCSX2-windows-x64-avx2.zip}`, Linux `{sha256:RIPPCSX2-linux-x64.AppImage}`.

## Set up
- **Windows** 10 or 11, x64, a CPU with AVX2: unzip anywhere, start `pcsx2-qtx64-avx2.exe`, point it at your own BIOS dump. It keeps its settings in its own folder, so a PCSX2 you have installed is left alone.
- **Linux**: x64, AVX2. Built by the same steps as the Windows zip, not run on a Linux machine yet: please tell us how it goes.

## Test list
- **Windows**: unzip, start, point it at your BIOS. Does it boot to the PS2's menu?
- **Linux**: does the AppImage start?
- **An `.elf`** (System > Start File): does it boot as from a memory card?
- **RIPPS2 v1.7.0 beta** in it: does CHECK FOR UPDATES reach ripps2.pages.dev?
- **An HD mode** (OPL's GSM 1080i, or RIPPS2's in-game menu over a game): shown and captured as on an HDTV?
- **Your games**: anything plain PCSX2 runs that this does not?

## Report
Post here with your **OS, CPU and GPU**, what you ran, and what happened. Issues also welcome on GitLab.
