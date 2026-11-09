"""Build 159 (the user's console notes, 11/09, on v1.5.8-beta with an SD2PSX):

- BIBLE's update from Settings > General was refused and the SD2PSX hid its cards until a power cycle; from STATUS it bound.
  The menu's music reads slowly from an MMCE card, and bgmStop leaves a reader still inside a read to finish: an IOP restart
  then came while that read was on the card. Both IOP restarts now stop the music, wait for its threads to be out of their
  reads (or restart nothing), and give the card a moment before the IOP goes. The bind's DIAG.TXT finds somewhere to go when
  the drive beside RIPPS2 has gone (a card's RIPPS2 folder, then USB).
- General & System's first open read both cards on the menu's thread (the lag): the IO worker reads them once the menu is up.
- BIBLE's settings page read the other regions' folders on every change: counted once.
- Other Regions is a page: this console's region in green, a row a region, the space the choices take, WRITE THESE CHANGES with
  the progress bar, and Back with changes unwritten asks first.
- Tooltip lines slide when they are longer than their box (Card Manager's "Not a game save: ERASE keeps it" was cut).
- A rip's destinations: every drive started first, every drive's RIPPS2 folder offered, need beside free; the folders above
  AUDIO made. One MEDIA a drive: the one it has, wherever it is, else the top.
- The ART Pack line looks for the pack: gone from a drive that is up, it is forgotten.
- A delete in Memory Files goes in DIAG.TXT, and a drive that stops answering is read again.
- Leaving the CD player stops the disc on its own thread and lets the towers settle before the menu takes the pad back.
- About: everyone thanked by name under the testers, no one's work listed like a changelog.

Static checks on the patched tree."""
import os
import sys
from pathlib import Path

root = Path(os.environ.get('RIPTOPL_DIR', '.'))
rd = lambda p: (root / p).read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n')
fail = []


def body(text, head):
    a = text.find(head)
    if a < 0:
        return ''
    b = text.find('\n}\n', a)
    return text[a:b + 3]


opl, snd, boot, status = rd('src/opl.c'), rd('src/sound.c'), rd('src/ripps2boot.c'), rd('src/ripps2status.c')
edit, card, files, bios, disc = rd('src/ripps2edit.c'), rd('src/ripps2card.c'), rd('src/ripps2files.c'), rd('src/ripps2biossnd.c'), rd('src/ripps2disc.c')
art, cd, about, inc = rd('src/ripps2artpack.c'), rd('src/ripps2cd.c'), rd('src/ripps2about.c'), rd('include/ripps2.h')

# ---- the bind's IOP restart waits for the music
wait = body(snd, 'int bgmWaitIdle(int ms)')
if 'bgmIoThreadRunning || bgmThreadRunning' not in wait or 'DelayThread(20000);' not in wait:
    fail.append('sound.c: bgmWaitIdle waits for both music threads')
for name in ('int ripps2RebootIopWith(const void *ioprp, int size)', 'int ripps2RebootIopForBind(const void *ioprp, int size)'):
    b = body(opl, name)
    if 'bgmWaitIdle(15000)' not in b or b.find('bgmWaitIdle(15000)') > b.find('audioEnd();'):
        fail.append('opl.c: %s waits for the music before audio goes' % name.split('(')[0])
    if 'DelayThread(300000);' not in b or b.find('DelayThread(300000);') > b.find('sysSetRebootImage(ioprp, size);'):
        fail.append('opl.c: %s lets the card settle before the restart' % name.split('(')[0])
if 'int ripps2DiagSaveAnywhere(char *where, int whereSize)' not in status or '"mc0:/RIPPS2/", "mc1:/RIPPS2/", "mass0:/"' not in status:
    fail.append('ripps2status.c: DIAG.TXT finds somewhere to go')
if 'ripps2DiagSaveAnywhere(where, sizeof(where))' not in body(boot, 'static void blInstallOn(int port, const blWhere_t *w, const char *alt)'):
    fail.append('ripps2boot.c: the bind writes its DIAG.TXT anywhere it can')

# ---- General & System: the cards read ahead
if 'void ripps2BootLockPrefetch(void)' not in boot or 'IO_CUSTOM_SIMPLEACTION, (void *)&blLockPrefetchWork' not in boot:
    fail.append('ripps2boot.c: the BOOT LOCK state is read on the IO worker')
if 'blLockWait();' not in body(boot, 'int ripps2BootLockKnown(void)'):
    fail.append('ripps2boot.c: an open while the worker reads waits for it')
if 'ripps2BootLockPrefetch(); // build 159' not in snd:
    fail.append('sound.c: the read starts once the menu is up')

# ---- BIBLE's settings page and Other Regions
menu = body(boot, 'static void blBibleMenu(int boot, int removed)')
if 'if (regions < 0)' not in menu or 'regions = blRegionCount(port);' not in menu:
    fail.append('ripps2boot.c: the other regions are counted once, not on every change')
page = body(boot, 'static void blRegionsPage(int port)')
for want, why in (('rows[n].ok = 1;', "this console's region in green"),
                  ('_t("WRITE THESE CHANGES")', 'a row to write the changes'),
                  ('_t("Leave without writing the changes marked *?")', 'Back asks before it drops changes'),
                  ('ripps2DrawProgress(', 'the progress bar while it writes'),
                  ('_t("%d KB needed, %d KB free")', 'what the copies take beside what is free'),
                  ('blHomeLeave(port, other)', "the settings leave a region's folder before it goes")):
    if want not in page:
        fail.append('ripps2boot.c: Other Regions: ' + why)
if 'int ok;' not in inc or 'r->ok ? ED_OK' not in edit:
    fail.append('a page row can be drawn in STATUS\'s green')

# ---- tooltips slide
if '_t("Not a game save: ERASE keeps it") : _t("A game save"), CM_SOFT, 1);' not in card:
    fail.append("ripps2card.c: the Card Manager's tip line slides")
if 'fbTipLine[i], FB_SOFT, 1);' not in files:
    fail.append("ripps2files.c: Memory Files' tip lines slide")
if 'if (row == 2 && rmUnScaleX(fntCalcDimensions(RIPPS2_DIA_FONT, p)) > width)' not in edit:
    fail.append("ripps2edit.c: a page tip's third line takes the rest and slides it")

# ---- rips
pick = body(bios, 'static int rbsPickHome(char *base, int size, int needKb)')
for want, why in (('ripps2StartDrives();', 'every drive started first'),
                  ('"%sRIPPS2/", root', "every drive's RIPPS2 folder"),
                  ('_t(" (%d KB needed, %d KB free)")', 'need beside free on a card')):
    if want not in pick:
        fail.append('ripps2biossnd.c: ' + why)
if 'ripps2CardFolderIcon(path);' not in body(bios, 'static int rbsMakeDir(const char *dir)'):
    fail.append('ripps2biossnd.c: the folders above AUDIO are made, a card folder with its icon')
mp = body(disc, 'int ripps2MediaParent(const char *root, char *out, int size)')
if '{"", "RIPPS2/", "APPS/"}' not in mp:
    fail.append("ripps2disc.c: a drive's MEDIA is the one it has, wherever it is")
if 'ripps2StartDrives();' not in body(disc, 'static int rdMediaBase(char *out, int size)'):
    fail.append('ripps2disc.c: every drive is started before MEDIA is chosen')

# ---- ART Pack, deletes, CD
if '_t("Not found: %s was removed. Each picture is read from its own ART folder.")' not in body(art, 'void ripps2ArtPackDescribe(char *out, int size)'):
    fail.append('ripps2artpack.c: a removed pack is not described as in use')
if 'did not answer after the delete' not in body(files, 'static void fbDeleteWork(void)'):
    fail.append('ripps2files.c: a drive that stops answering after a delete is read again')
close = body(cd, 'static int cdClosingStep(void)')
if 'CD_SETTLE_S' not in close or close.find('cdState != CD_STOPPED') > close.find('cdOpen = 0;'):
    fail.append('ripps2cd.c: the disc stops and the towers settle before the menu takes the pad')
if 'cdPost(CD_CMD_STOP, 0);' not in body(cd, 'static void cdClose(void)'):
    fail.append("ripps2cd.c: leaving stops the disc on the player's thread")

# ---- About
if 'Thanks to Warksmith for' in about:
    fail.append("ripps2about.c: no one's work listed like a changelog in the thanks")
for name in ('danielnuld (NULD)', 'darkladark (LUNA)', 'Roger', 'thetechnomaniac'):
    if name not in about:
        fail.append('ripps2about.c: %s thanked' % name)

if fail:
    print('\n'.join('FAIL: ' + f for f in fail))
    sys.exit(1)
print('build 159: ok')
