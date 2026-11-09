<p align="center"><img src="https://raw.githubusercontent.com/akilluminati47/RIPPS2/6e932a41303f86a7aafcd4830ec616fbc697151a/media/ripps2-test-me.png" alt="RIPPS2: Rip it, build 158"></p>

## Rip it: RIPPS2 v1.5.8 beta (build 158)

**[Download RIPPS2.elf](https://github.com/akilluminati47/RIPPS2/releases/download/v1.5.8-beta/RIPPS2.elf)** (one file, 2,782 KB) and put it in place of your old one. Your settings stay where they were. **[RIPPS2-languages.zip](https://github.com/akilluminati47/RIPPS2/releases/download/v1.5.8-beta/RIPPS2-languages.zip)** has RIPPS2 in 33 languages, and the **[theme pack](https://github.com/akilluminati47/RIPPS2-themes/releases/latest)** is unchanged.

One build since [1.5.7](https://github.com/akilluminati47/RIPPS2/releases/tag/v1.5.7-beta): About says what RIPPS2 supports and thanks its newest testers, Power-on Wait takes any wait, colour rows line up with their colours in a tip, and the languages caught up.

### About: what RIPPS2 supports, and its testers
- **RIPPS2 supports Neutrino, POPSTARTER and Ember from your drives.** About said RIPPS2 had Neutrino "as its second game core", as if it came inside. It does not: get [Neutrino](https://github.com/rickgaiser/neutrino/releases), [POPSTARTER](https://www.psx-place.com/resources/popstarter.683/) and [Ember](https://github.com/Gageformer/Ember/releases) from their own pages, put them on your drive, and RIPPS2 finds them. Only BIBLE rides inside the ELF.
- **Testers and thanks:** Berion (the APA check) and Warksmith join the testers, with a thanks line for Warksmith's UDPFS and in-game return.

<p align="center"><img src="https://raw.githubusercontent.com/akilluminati47/RIPPS2/3de1aac676bbe8e5430634f730bf2e53675dbd05/media/b158/about-supports-testers.jpg" width="49%" alt="About: RIPPS2 supporting Neutrino, POPSTARTER and Ember from your drives, and the testers with Berion and Warksmith"> <img src="https://raw.githubusercontent.com/akilluminati47/RIPPS2/3de1aac676bbe8e5430634f730bf2e53675dbd05/media/b158/about-testers-thanks.jpg" width="49%" alt="About: the testers, then the thanks, Warksmith for UDPFS and the in-game return"></p>

### Manage: any Power-on Wait
- **Left and Right** step through 0, 500, 1000, 2000, 3000, 6000 and 10000 ms. 500 ms is PS2BBL Extended's floor; BIBLE allows 0.
- **The confirm button types any wait**: up to seven digits are kept as typed, and a longer number becomes 9999999 ms. A typed wait shows with its unit. [BIBLE's website](https://akilluminati47.github.io/BIBLE/) offers the same.

<p align="center"><img src="https://raw.githubusercontent.com/akilluminati47/RIPPS2/6e932a41303f86a7aafcd4830ec616fbc697151a/media/b158/power-on-wait-500.jpg" width="49%" alt="BIBLE's Settings: Power-on Wait at 500 ms, the confirm button reads Type a wait"> <img src="https://raw.githubusercontent.com/akilluminati47/RIPPS2/6e932a41303f86a7aafcd4830ec616fbc697151a/media/b158/type-a-wait.jpg" width="49%" alt="The keyboard titled Power-on Wait (ms)"></p>

### Colours that line up
- **BIBLE's Sky Color** shows its value where every other row does. Rest on the row and a tip opens under it, the way Memory Files shows a file's details: the sky as BIBLE draws it, top to horizon to floor, with each colour's hex. It stays up while Left and Right step the Color Themes, so the sky changes in it.
- **Colors and Text and Sweep Colors** draw each colour box where the words of the other rows start, in rows as tall as the rest. Rest on one and a tip opens beside it: the colour large, its hex, and a sample line in the page's own colours, before you save.

<p align="center"><img src="https://raw.githubusercontent.com/akilluminati47/RIPPS2/6e932a41303f86a7aafcd4830ec616fbc697151a/media/b158/bible-settings.jpg" width="49%" alt="BIBLE's Settings in Manage: every value in one column, Update BIBLE, BOOT LOCK, Other Regions and Launch Keys"> <img src="https://raw.githubusercontent.com/akilluminati47/RIPPS2/6e932a41303f86a7aafcd4830ec616fbc697151a/media/b158/sky-color-tip.jpg" width="49%" alt="Sky Color on Ember, its tip showing the sky with Top, Horizon and Floor"></p>
<p align="center"><img src="https://raw.githubusercontent.com/akilluminati47/RIPPS2/6e932a41303f86a7aafcd4830ec616fbc697151a/media/b158/colors-and-text-tip.jpg" width="49%" alt="Colors and Text: the boxes in line with the words, Text Color's tip with its hex and a sample line"> <img src="https://raw.githubusercontent.com/akilluminati47/RIPPS2/6e932a41303f86a7aafcd4830ec616fbc697151a/media/b158/color-sweep-tip.jpg" width="49%" alt="Color Sweep: the five colours in line, the second colour's tip"></p>

### Languages
- **The 44 strings builds 144 to 157 left in English** are in all 32 translations: the colour picker, Button Map, Other Regions, Back's Accept and Discard, and the rest. Names and tokens stay as they are.
- Power-on Wait's and Sky Color's tips fit in two lines in every language.

#### What was tested
| What | Where | Result |
|---|---|---|
| Build 158 starts; About shows v1.5.8-beta, the supports line, Berion and Warksmith with the testers and Warksmith's thanks | PCSX2 lab, NTSC | Pass |
| Power-on Wait: Left and Right step the waits, 500 ms among them; the confirm button opens the keyboard | PCSX2 lab | Pass |
| Typed waits: 6000111 and 1234567 kept as typed; 60001111 became 9999999 ms on screen and on the card | PCSX2 lab | Pass |
| Sky Color's tip under the row, changing as the themes step; it closes on the next row | PCSX2 lab | Pass |
| Colors and Text and Sweep Colors: boxes in line, rows even, the tips' hex and sample lines | PCSX2 lab | Pass |
| Every host test (253) | CI | Pass |
| **A typed wait at power on, on a console** | | **Not run yet: your reports count** |

#### Known
- **The typed waits have only been in the lab.** BIBLE takes the number as written; a long one has not been timed on a console yet.
- From 1.5.7, still waiting for reports: a ripped `.wav` from an SD2PSX, BIBLE `a060790` bound on a console, and MX4SIO saves.
