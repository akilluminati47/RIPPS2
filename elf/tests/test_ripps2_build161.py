"""Build 161: UPDATE RIPPS2 (feature 1 of the nuld ideas, second half).

- src/ripps2update.c: from the Downloads page's RIPPS2 row, when GitHub's latest release is a later build. Refused, with the reason,
  before anything is written: no copy RIPPS2 can name, host:, a KELF, a test build, too little room (Memory Files offered there); a
  copy with a sound pack built in asks first. RIPPS2.elf over HTTPS, hashed as it comes, must be GitHub's size and digest, a MIPS
  ELF, and carry the tag's version string.
- The swap (pure, tested here): journal begun, RIPPS2.NEW written and read back, journal whole, BIBLE's AUTO key gets RIPPS2.NEW and
  RIPPS2.OLD after RIPPS2's own path, the copy -> RIPPS2.OLD, RIPPS2.NEW -> the copy, RIPPS2.OLD removed, BIBLE's file back, the
  journal removed. The next start finishes or undoes a swap a power cut stopped (opl.c, before the menu).
- Lab builds: RIPPS2_UPDATE_TEST=1 (build 100, a test card's copy), =2 (a digest that cannot match), RIPPS2_UPDATE_CUT=<step>.

Static checks, then on the PC: the swap over a fake card that loses power after any one operation (and again during the recovery),
or has any one operation fail; the journal written and read back, cut at every length; BIBLE's settings with the two paths added."""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

root = Path(os.environ.get('RIPTOPL_DIR', '.'))
rd = lambda p: (root / p).read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n')
fail = []

upd, status, opl, boot, mk, files = (rd('src/ripps2update.c'), rd('src/ripps2status.c'), rd('src/opl.c'), rd('src/ripps2boot.c'),
                                     rd('Makefile'), rd('src/ripps2files.c'))

for want, why in (('br_sha256_update(&dl->sha, d, n);', 'the download hashed as it comes'),
                  ('strcmp(got, want)', "GitHub's digest checked"), ('updElfOk(dl->head, dl->got)', 'a MIPS ELF'),
                  ('dl->lookLen > 0 && !dl->found', "the tag's version string inside it"),
                  ('!strncmp(u.dir, "host", 4)', 'host: refused'), ('#ifdef UPD_TEST_BUILD', 'test builds refused'),
                  ('memcmp(magic, "\\x7f" "ELF", 4)', 'a KELF refused'), ('updPackBaked()', 'a sound pack asks first'),
                  ('RIPPS2_UPDATE_FILES', 'no room: Memory Files there'), ('mcRename(', "a card's rename is mcman's own"),
                  ('ripps2SwapRun(&s, u.target, &step)', 'the swap'), ('updReadBack(u, p)', 'RIPPS2.NEW read back and hashed again'),
                  ('if ((fd = open(p, O_RDONLY)) < 0)\n        return; // the usual start: one open, nothing there', 'one open() on a usual start')):
    if want not in upd:
        fail.append('ripps2update.c: ' + why)
for want, why in (('_t("UPDATE RIPPS2")', 'the RIPPS2 row offers it when newer'), ('case ACT_DL_UPDATE:', 'its action'),
                  ('ripps2FilesOpenAt(stFilesDir);', 'Memory Files when there is no room'),
                  ('rel->build > ripps2UpdateThisBuild()', "the lab build's own number compared")):
    if want not in status:
        fail.append('ripps2status.c: ' + why)
if 'ripps2UpdateRecover(); // RIPPS2 build 161' not in opl:
    fail.append('opl.c: the start finishes a stopped update')
if 'ripps2UpdAutoPaths(blText, own, blOut, sizeof(blOut))' not in boot or 'return blIniFlushAs(quiet);' not in boot:
    fail.append("ripps2boot.c: BIBLE's two paths in and its file back")
if 'void ripps2FilesOpenAt(const char *dir)' not in files:
    fail.append('ripps2files.c: Memory Files on a folder')
if '-DRIPPS2_UPDATE_TEST=$(RIPPS2_UPDATE_TEST)' not in mk or '-DRIPPS2_UPDATE_CUT=$(RIPPS2_UPDATE_CUT)' not in mk:
    fail.append("Makefile: the updater's lab builds")

HARNESS = r'''
#include <stdio.h>
#include <string.h>
#include <setjmp.h>
#include "include/ripps2update.h"

enum { NONE = 0, OLDC, NEWC, PART };
#define NEWSIZE 3000
static int T, N, O, J, B; /* the copy, RIPPS2.NEW, RIPPS2.OLD; journal 0 none, 1 begun, 2 whole, 3 whole half written; BIBLE's lines */
static int ops, cutAt, failAt, bad;
static jmp_buf cut;

static int *slot(const char *n)
{
    if (!strcmp(n, "RIPPS2.ELF")) return &T;
    if (!strcmp(n, RIPPS2_UPD_NEW)) return &N;
    if (!strcmp(n, RIPPS2_UPD_OLD)) return &O;
    return NULL;
}
/* at every instant: the boot name starts a whole copy, or BIBLE's extra paths do */
static void inv(void)
{
    if (!(T == OLDC || T == NEWC || (B && (N == NEWC || O == OLDC)))) {
        printf("no whole copy to start (T%d N%d O%d B%d) after op %d\n", T, N, O, B, ops);
        bad = 1;
    }
}
static int op(void) { ops++; return !(failAt && ops == failAt); }
static void after(void) { inv(); if (cutAt && ops == cutAt) longjmp(cut, 1); }

static int fExists(void *c, const char *n) { int *s = slot(n); (void)c; return s && *s != NONE; }
static long long fSize(void *c, const char *n) { int *s = slot(n); (void)c; return !s || *s == NONE ? -1 : *s == PART ? 100 : NEWSIZE; }
static int fRename(void *c, const char *f, const char *t)
{
    int *a = slot(f), *b = slot(t);
    (void)c;
    if (!op()) return 0;
    if (!a || !b || *a == NONE || *b != NONE) return 0; /* as mcman and FAT: never over a name that is there */
    *b = *a; *a = NONE; after(); return 1;
}
static int fRemove(void *c, const char *n) { int *s = slot(n); (void)c; if (!op()) return 0; *s = NONE; after(); return 1; }
static int fWriteNew(void *c)
{
    (void)c;
    if (!op()) return 0;
    N = PART; after();
    if (!op()) return 0;
    N = NEWC; after(); return 1;
}
static int fJournal(void *c, int stage)
{
    (void)c;
    if (!op()) return 0;
    if (stage < 0) { J = 0; after(); return 1; }
    if (stage == 0) { J = 1; after(); return 1; }
    J = 3; after();
    if (!op()) return 0;
    J = 2; after(); return 1;
}
static int fBible(void *c, int in)
{
    (void)c;
    if (!op()) return in ? -1 : 0;
    B = in; after(); return 1;
}
static ripps2_swap_t S = {NULL, fExists, fSize, fRename, fRemove, fWriteNew, fJournal, fBible, NULL};

static void recover(void)
{
    if (J == 0) return;
    if (!ripps2SwapRecover(&S, "RIPPS2.ELF", NEWSIZE, J == 2, J == 2)) { printf("recovery failed (T%d N%d O%d J%d B%d)\n", T, N, O, J, B); bad = 1; }
}
static void clean(int want, const char *what, int k)
{
    if (!(T == want && N == NONE && O == NONE && J == 0 && B == 0)) {
        printf("%s %d: left T%d N%d O%d J%d B%d, wanted the copy %d alone\n", what, k, T, N, O, J, B, want);
        bad = 1;
    }
}

static void swapTests(void)
{
    int k, k2, step, r, want, total;
    /* a clean run: how many operations it takes */
    T = OLDC; N = O = J = B = 0; ops = cutAt = failAt = 0;
    r = ripps2SwapRun(&S, "RIPPS2.ELF", &step);
    total = ops;
    if (r != RIPPS2_SWAP_DONE || step != 9) { printf("clean run: %d at step %d\n", r, step); bad = 1; }
    clean(NEWC, "clean run", 0);
    /* a power cut after each operation, then the next start; and a second cut during that start's recovery */
    for (k = 1; k <= total; k++)
        for (k2 = 0; k2 <= 12; k2++) {
            T = OLDC; N = O = J = B = 0; ops = 0; cutAt = k; failAt = 0;
            if (!setjmp(cut))
                ripps2SwapRun(&S, "RIPPS2.ELF", &step);
            want = T == NONE ? NEWC : T; /* between the renames the new copy is whole and gets the name */
            ops = 0; cutAt = k2; failAt = 0;
            if (k2 && !setjmp(cut))
                recover();
            ops = 0; cutAt = 0;
            recover();
            clean(want, "cut after operation", k * 100 + k2);
        }
    /* any one operation fails (the card says no) */
    for (k = 1; k <= total; k++) {
        T = OLDC; N = O = J = B = 0; ops = 0; cutAt = 0; failAt = k;
        r = ripps2SwapRun(&S, "RIPPS2.ELF", &step);
        want = r == RIPPS2_SWAP_DONE ? NEWC : r == RIPPS2_SWAP_UNCHANGED ? OLDC : NEWC;
        if (r == RIPPS2_SWAP_UNCHANGED && T != OLDC) { printf("fail %d: unchanged, but the copy is %d\n", k, T); bad = 1; }
        ops = 0; failAt = 0;
        recover();
        clean(want, "failed operation", k);
    }
}

static void journalTests(void)
{
    static char text[4096], saved[] = "KEY_READ_WAIT_TIME = 0\r\nLK_AUTO_E1 = mc?:/RIPPS2/RIPPS2.ELF\r\n\nend\n# a line like the end";
    ripps2_upd_journal_t j, r;
    int n, k, got;
    memset(&j, 0, sizeof(j));
    strcpy(j.target, "RIPPS2.ELF");
    j.newSize = 2857524; j.oldSize = 2848580;
    strcpy(j.sha256, "4d4f04cc7fa89b61aaaabbbbccccddddeeeeffff00001111222233334444abcd");
    strcpy(j.ini, "mc0:/BEEXEC-SYSTEM/PS2BBL.INI");
    j.saved = saved; j.savedLen = (int)strlen(saved);
    n = ripps2UpdJournalText(text, sizeof(text), &j, 1);
    got = ripps2UpdJournalRead(text, n, &r);
    if (got != 1 || strcmp(r.target, j.target) || r.newSize != j.newSize || r.oldSize != j.oldSize || strcmp(r.sha256, j.sha256) ||
        strcmp(r.ini, j.ini) || r.savedLen != j.savedLen || memcmp(r.saved, saved, j.savedLen)) { printf("journal: not read back as written\n"); bad = 1; }
    for (k = 0; k < n; k++) /* cut short anywhere: never taken for whole */
        if (ripps2UpdJournalRead(text, k, &r) == 1) { printf("journal cut at %d read as whole\n", k); bad = 1; }
    n = ripps2UpdJournalText(text, sizeof(text), &j, 0);
    if (ripps2UpdJournalRead(text, n, &r) != 0 || strcmp(r.target, "RIPPS2.ELF")) { printf("journal begun: wrong\n"); bad = 1; }
    strcpy(j.target, "../X.ELF");
    n = ripps2UpdJournalText(text, sizeof(text), &j, 1);
    if (ripps2UpdJournalRead(text, n, &r) != -1) { printf("journal: a path for a target is taken\n"); bad = 1; }
    if (ripps2UpdJournalRead("OPL UPDATE\n", 11, &r) != -1) { printf("journal: someone else's file taken\n"); bad = 1; }
}

static void autoTest(const char *name, const char *in, const char *own, const char *want)
{
    static char out[8192];
    int n = ripps2UpdAutoPaths(in, own, out, sizeof(out));
    if (want == NULL ? n != 0 : (n <= 0 || strcmp(out, want))) { printf("AUTO paths, %s: got %d\n[%s]\n", name, n, n > 0 ? out : ""); bad = 1; }
}

static void autoTests(void)
{
    /* a BIBLE RIPPS2 set up, with BOOT LOCK on: the lock's lines stay as they are, the paths after RIPPS2's move down two */
    autoTest("BOOT LOCK",
             "KEY_READ_WAIT_TIME = 0\r\n\r\n#RIPPS2 BOOT LOCK: RIPPS2 starts first.\r\nNAME_AUTO = RIPPS2\r\nLK_AUTO_E1 = mc?:/RIPPS2/RIPPS2.ELF\r\n"
             "#RIPPS2# LK_AUTO_E1 = $OSDSYS\r\nLK_AUTO_E2 = mc?:/BOOT/BOOT.ELF\r\nARG_AUTO_E2 = -x\r\nLK_AUTO_E3 = $OSDSYS\r\nLK_R1_E1 = mc?:/BOOT/ULE.ELF\r\n",
             "mc?:/RIPPS2/RIPPS2.ELF",
             "KEY_READ_WAIT_TIME = 0\r\n\r\n#RIPPS2 BOOT LOCK: RIPPS2 starts first.\r\nNAME_AUTO = RIPPS2\r\nLK_AUTO_E1 = mc?:/RIPPS2/RIPPS2.ELF\r\n"
             "LK_AUTO_E2 = mc?:/RIPPS2/RIPPS2.NEW\r\nLK_AUTO_E3 = mc?:/RIPPS2/RIPPS2.OLD\r\n"
             "#RIPPS2# LK_AUTO_E1 = $OSDSYS\r\nLK_AUTO_E4 = mc?:/BOOT/BOOT.ELF\r\nARG_AUTO_E4 = -x\r\nLK_AUTO_E5 = $OSDSYS\r\nLK_R1_E1 = mc?:/BOOT/ULE.ELF\r\n");
    /* RIPPS2 second, a key's case and spacing as people type them, no newline at the end */
    autoTest("second path",
             "LK_AUTO_E1 = $OSDSYS\nlk_auto_e2=MASS:/RIPPS2/RIPPS2.ELF\n  LK_AUTO_E3 =  mass:/APPS/X.ELF",
             "mass:/RIPPS2/RIPPS2.ELF",
             "LK_AUTO_E1 = $OSDSYS\nlk_auto_e2=MASS:/RIPPS2/RIPPS2.ELF\nLK_AUTO_E3 = mass:/RIPPS2/RIPPS2.NEW\nLK_AUTO_E4 = mass:/RIPPS2/RIPPS2.OLD\n"
             "  LK_AUTO_E5 =  mass:/APPS/X.ELF");
    autoTest("not in AUTO", "LK_AUTO_E1 = $OSDSYS\nLK_R1_E1 = mc?:/RIPPS2/RIPPS2.ELF\n", "mc?:/RIPPS2/RIPPS2.ELF", NULL);
    autoTest("only in a comment", "#LK_AUTO_E1 = mc?:/RIPPS2/RIPPS2.ELF\nLK_AUTO_E1 = $OSDSYS\n", "mc?:/RIPPS2/RIPPS2.ELF", NULL);
    autoTest("nine paths", "LK_AUTO_E1 = mc?:/RIPPS2/RIPPS2.ELF\nLK_AUTO_E9 = $OSDSYS\n", "mc?:/RIPPS2/RIPPS2.ELF", NULL);
    autoTest("E10 is no E1", "LK_AUTO_E10 = mc?:/RIPPS2/RIPPS2.ELF\n", "mc?:/RIPPS2/RIPPS2.ELF", NULL);
}

int main(void)
{
    swapTests();
    journalTests();
    autoTests();
    printf("%s\n", bad ? "FAILED" : "ok");
    return bad;
}
'''

cc = shutil.which('gcc') or shutil.which('cc')
if cc and not fail:
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        (td / 't.c').write_text(HARNESS)
        exe = td / 't.exe'
        r = subprocess.run([cc, '-std=gnu99', '-Wall', '-Werror', '-DRIPPS2_UPDATE_HOST_TEST', '-I', str(root),
                            str(td / 't.c'), str(root / 'src/ripps2update.c'), '-o', str(exe)], capture_output=True, text=True)
        if r.returncode:
            fail.append('the swap must build on the PC: ' + r.stderr[-800:])
        else:
            r = subprocess.run([str(exe)], capture_output=True, text=True)
            if r.returncode:
                fail.append('the swap, the journal or BIBLE\'s paths:\n' + r.stdout[-3000:])
elif not cc:
    print('build161: no host C compiler, the compiled checks are skipped')

if fail:
    print('\n'.join('FAIL: ' + f for f in fail))
    sys.exit(1)
print('build161: UPDATE RIPPS2, a swap that survives a power cut at every step, its journal and BIBLE\'s two paths OK')
