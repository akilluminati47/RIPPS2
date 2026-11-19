"""Build 171 (ahavasi, 11/18: on 1.7 Cover Art Download failed, STOP did nothing, the console had to be reset; the user, 11/18:
"it should be like the oplmanager set"): STOP was read once a cover, a frame's press at most, and never while DNS or a
connect blocked; a run ended only after three failed opens with no cover saved, and never on a 403 or 429. COVER ART became
GAME ART: a page of toggles kept between runs, a game's own or every started list's, SELECT for the whole library, and the
pieces from OPL Manager's art backup on archive.org (byte ranges of one zip, found through ripps2.pages.dev/art/oplm).

Static checks (the shared HTTPS asks the page's STOP while it waits and between addresses, gives up after a second slow
connect, says "Stopped."; GAME ART's page, its kept choices, the game menu's entry; the run's phases and how they end; a
piece read out of the zip; the new words in every language), the index tool over a zip made here, then on the PC: BearSSL
0.6 set up as the PS2 sets it up, over the chains of the covers' host (raw.githubusercontent.com), archive.org and its
download server as served on 11/18."""
import io
import os
import re
import shutil
import struct
import subprocess
import sys
import tarfile
import tempfile
import zipfile
from pathlib import Path

root = Path(os.environ.get('RIPTOPL_DIR', '.'))
here = Path(__file__).resolve().parent
pillars = here.parent.parent
raw = lambda p: (root / p).read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n')
fail = []


def body(src, head):
    """The function whose definition starts with head, to its closing brace at column 0."""
    i = src.find(head)
    if i < 0:
        return ''
    j = src.find('\n}\n', i)
    return src[i:j + 2] if j > 0 else ''


# ---- the shared HTTPS: STOP
h = raw('include/ripps2https.h')
for want in ('void ripps2HttpsSetStop(int (*fn)(void));', 'int ripps2HttpsStopped(void);', 'void ripps2HttpsWhy(char *err, int errSize);',
             'const char *const *ripps2HttpsFallbacks(const char *host, int *n);'):
    if want not in h:
        fail.append('ripps2https.h: declares ' + want)

https = raw('src/ripps2https.c')
rd = body(https, 'static int hsSockRead(')
if not re.search(r'for \(;;\) \{\s*if \(hsStop\(0\)\)\s*return -1;', rd):
    fail.append('ripps2https.c: a read asks STOP on every pass of its wait, before recv')
op = body(https, 'int ripps2HttpsOpen(')
lookup = op.find('hsLookup(host)')
first = op.find('hsStop(1)')
if lookup < 0 or first < 0 or first > lookup:
    fail.append('ripps2https.c: the open asks STOP before DNS')
loop = op[op.find('for (k = 0; k < n && !ok; k++)'):]
if loop.find('hsStop(1)') < 0 or loop.find('hsStop(1)') > loop.find('connect('):
    fail.append('ripps2https.c: the open asks STOP before each address')
if '++slow >= 2' not in op or 'RIPPS2_HTTPS_TIMEOUT_MS / 1000.0' not in op:
    fail.append('ripps2https.c: a second connect that waits out the retries ends the open')
if 'if (ok && hsStop(1))' not in op:
    fail.append('ripps2https.c: a STOP during the last connect closes it before TLS')
why = body(https, 'void ripps2HttpsWhy(')
if not (why.find('hsStopped') < why.find('hsTimeout') < why.find('Connection lost')) or '_t("Stopped.")' not in why:
    fail.append('ripps2https.c: ripps2HttpsWhy says Stopped first, then the silence, then the session')
for name in ('int ripps2HttpsReadHead(', 'int ripps2HttpsGet('):
    f = body(https, name)
    if 'ripps2HttpsWhy(err, errSize);' not in f or '_t("No answer for %d seconds.")' in f:
        fail.append('ripps2https.c: %s says why through ripps2HttpsWhy' % name.split()[-1][:-1])
if '!hsTimeout && !hsStopped && ripps2HttpsLastError() == BR_ERR_IO' not in https:
    fail.append('ripps2https.c: a STOP mid-body is never taken for the end of an answer with no length')
if 'hsStopped = 0;' not in body(https, 'void ripps2HttpsSetStop('):
    fail.append('ripps2https.c: a new STOP hook starts unstopped')

# ---- GAME ART
art = raw('src/ripps2art.c')
stop = body(art, 'static int artStop(')
if 'getKeyOn' in stop or 'getKeyPressed(key)' not in stop or 'artArmed' not in stop or '_t("Stopping...")' not in stop:
    fail.append('ripps2art.c: artStop latches a press seen after the button was up, and says Stopping...')
if 'artCancelled' in art:
    fail.append('ripps2art.c: the once-a-cover STOP is gone')
# the lab, 11/18: a 150 ms tap was missed, as about 2 of a cover's 3 seconds go to the picture's own work
for name in ('static int artDecode(', 'static int artQuantize(', 'static int artEncode('):
    if 'artPoll();' not in body(art, name):
        fail.append('ripps2art.c: %s reads STOP as it works' % name.split()[-1][:-1])
run = body(art, 'static void artRun(')
a, b = run.find('ripps2HttpsSetStop(artStop);'), run.find('ripps2HttpsSetStop(NULL);')
if not (0 <= a < b) or run.find('artFronts(body, rgb);') < a or run.find('artOplm(body);') < a:
    fail.append('ripps2art.c: the run hands its STOP to the HTTPS around both parts and takes it back')
if '_t("Stopped: %d new pictures.")' not in run or '_t("%d new pictures. %d were in neither collection%s%s.")' not in run:
    fail.append('ripps2art.c: the run says what it fetched, or that it stopped')
fronts = body(art, 'static void artFronts(')
if 'if (!opened)\n                break;' not in fronts:
    fail.append('ripps2art.c: no connection ends the HD fronts at once')
if '++bad >= 3' not in fronts or 'artFailed >= 3 && artGot == 0' in art:
    fail.append('ripps2art.c: three failures in a row end the HD fronts, covers saved or not')
if '_t("GitHub said %d. Try again later.")' not in fronts or "t->want &= ~(1 << AK_COV);" not in fronts:
    fail.append("ripps2art.c: the HD fronts say GitHub's refusal, and a front saved is no longer wanted")
oplm = body(art, 'static void artOplm(')
if 'if (!connected) // no connection' not in oplm or 'if (++bad >= 3) {' not in oplm or \
        'if (asked || !artNode(host, sizeof(host), path, sizeof(path), err, sizeof(err)))' not in oplm:
    fail.append("ripps2art.c: OPL Manager's pieces end on no connection, and on three failures in a row once another server failed too")
keep = body(art, 'static int artKeep(')
if 'clen > bufSize * 4' not in keep or re.search(r'printf\([^;]*%ll', art) or 'artU64(a, (unsigned long long)from);' not in keep:
    fail.append('ripps2art.c: a range is written out by hand (no %lld), and an answer far past the buffer is never read through')
piece = body(art, 'static int artPiece(')
for want in ("buf[0] != 'P' || buf[1] != 'K' || buf[2] != 3 || buf[3] != 4", '(buf[8] | buf[9] << 8) != 0',
             'start = len >= 30 ? 30 + (buf[26] | buf[27] << 8) + (buf[28] | buf[29] << 8) : len;', 'memcmp(buf + start, pngSig, 8)',
             'if (status != 206)'):
    if want not in piece:
        fail.append('ripps2art.c: a piece is read out of the zip by its own local header: ' + want)
wr = body(art, 'static int artWrite(')
if 'snprintf(part, sizeof(part), "%s.part", file);' not in wr or 'rename(part, file) != 0' not in wr or 'open(part,' not in wr:
    fail.append('ripps2art.c: a piece is written as .part and renamed once whole (a reset never leaves a cut picture)')
if 'akAlt[k]' not in body(art, 'static int artHas(') or 'artFind(artPackNames, artPackN, name)' not in body(art, 'static int artHas('):
    fail.append("ripps2art.c: a piece counts as there under OPL's name too, and in the ART Pack")
if 'vcdExtractGameId(startup, t->id, sizeof(t->id))' not in body(art, 'static void artAddRow('):
    fail.append("ripps2art.c: a PS1 game's art goes by its ID")
page = body(art, 'static void artPage(')
for want in ('ripps2PageSetSelect(_t("WHOLE LIBRARY"));', 'action == RIPPS2_PAGE_SELECT', 'artAskLibrary()', 'saveConfig(CONFIG_OPL, 0);',
             'gRipps2ArtPieces ^= pieceBit[pick - 2];', 'rows[1].steps = 1;'):
    if want not in page:
        fail.append('ripps2art.c: the GAME ART page: ' + want)
if 'ripps2AskHold(' not in body(art, 'static int artAskLibrary('):
    fail.append('ripps2art.c: the whole library is asked on the hold panel')
for want, why in (('#define OPLM_SHARD  "/art/oplm/%.7s.txt"', 'the index files'), ('#define OPLM_MARK   "#OPLM_ART_2024_09"', 'their mark'),
                  ('#define OPLM_PATH   "/download/OPLM_ART_2024_09/OPLM_ART_2024_09.zip"', 'the backup')):
    if want not in art:
        fail.append('ripps2art.c: ' + why)
opl = raw('src/opl.c')
for want in ('configGetInt(configOPL, "ripps2_art_front", &gRipps2ArtFront);', 'configGetInt(configOPL, "ripps2_art_pieces", &gRipps2ArtPieces);',
             'configSetInt(configOPL, "ripps2_art_front", gRipps2ArtFront);', 'configSetInt(configOPL, "ripps2_art_pieces", gRipps2ArtPieces);'):
    if want not in opl:
        fail.append("opl.c: GAME ART's choices are kept: " + want)
menu = raw('src/menusys.c')
if 'submenuAppendItem(&gameMenu, -1, NULL, GAME_ART, _STR_RIPPS2_COVER_ART);' not in menu or 'ripps2ArtGame(selected_item->item->userdata' not in menu:
    fail.append("menusys.c: a game's options open GAME ART for it")
if re.search(r'GAME_ART,.*\n(?:.*\n)*?\s*GAME_HIDE_GAME', menu):
    fail.append('menusys.c: GAME_ART comes after the ids the menu spacing keys on')
pg = raw('src/ripps2edit.c')
if 'pgSelect != NULL && getKeyOn(KEY_SELECT)' not in pg or '*action = RIPPS2_PAGE_SELECT;' not in pg:
    fail.append('ripps2edit.c: a page given a word for it returns SELECT')
if 'string: Game ART' not in raw('lng_tmpl/_base.yml'):
    fail.append('_base.yml: the settings pages say Game ART')

# ---- the RIPPS2.elf download's STOP
upd = raw('src/ripps2update.c')
ustop = body(upd, 'static int updStop(')
if 'getKeyPressed(updDl->u->backKey)' not in ustop or 'armed' not in ustop:
    fail.append('ripps2update.c: updStop latches the back key once seen up')
dl = body(upd, 'static int updDownload(')
a, g, z = dl.find('ripps2HttpsSetStop(updStop);'), dl.find('ripps2HttpsGet(u->rel->elf.url'), dl.find('ripps2HttpsSetStop(NULL);')
if not (0 <= a < g < z):
    fail.append("ripps2update.c: the RIPPS2.elf download's STOP works while it connects and waits")
if 'getKeyOn(dl->u->backKey)' in upd:
    fail.append('ripps2update.c: the sink uses the latched STOP')

# ---- the anchors: archive.org's root
ta = raw('include/ripps2art_ta.h')
if 'Go Daddy Root Certificate Authority - G2' not in re.findall(r'^/\* (.+?) \*/$', ta, re.M):
    fail.append("ripps2art_ta.h: no anchor for archive.org's Go Daddy Root Certificate Authority - G2")

# ---- the languages
try:
    import yaml
    lang = pillars / 'elf' / 'lang'
    if lang.is_dir():
        for p in sorted(lang.glob('[A-Z]*.yml')):
            d = yaml.safe_load(p.read_text(encoding='utf-8'))
            for k in ('Stopping...', 'GitHub said %d. Try again later.', 'Stopped: %d new pictures.', 'GAME ART', 'Front Cover', 'Screenshots',
                      'WHOLE LIBRARY', '%d new pictures. %d were in neither collection%s%s.', 'download missing art'):
                v = d['strings'].get(k)
                if not v or re.findall(r'%[sd]', v) != re.findall(r'%[sd]', k) or '—' in v:
                    fail.append('%s: %r' % (p.name, k))
            if d['labels'].get('RIPPS2_COVER_ART') != 'Game ART' or 'GAME ART' not in d['labels'].get('HINT_RIPPS2_COVER_ART', ''):
                fail.append('%s: the Game ART labels' % p.name)
except ImportError:
    print('build171: no PyYAML, the language checks are skipped')

# ---- the index tool, over a stored zip made here (an extra field in each local header, as the backup has)
sys.path.insert(0, str(pillars / 'tools' / 'feed'))
try:
    import make_oplm_index as M
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        png = lambda n: b'\x89PNG\r\n\x1a\n' + bytes([n]) * (40 + n)
        names = {'PS2/SLUS_203.98/SLUS_203.98_COV.png': png(1), 'PS2/SLUS_203.98/SLUS_203.98_BG_00.png': png(2),
                 'PS2/SLUS_203.98/SLUS_203.98_SCR_03.png': png(3), 'PS1/SCES_003.21/SCES_003.21_LGO.png': png(4),
                 'PS2/bad/bad_COV.png': png(5), 'PS2_LIST.csv': b'x'}
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, 'w', zipfile.ZIP_STORED) as z:
            for n, data in names.items():
                zi = zipfile.ZipInfo(n)
                zi.extra = struct.pack('<HH', 0x5455, 5) + b'\x01\0\0\0\0'  # a timestamp, as many zips carry
                z.writestr(zi, data)
        blob = buf.getvalue()
        eocd = blob.rfind(b'PK\x05\x06')
        cd_size, cd_off = struct.unpack_from('<II', blob, eocd + 12)
        (td / 'x.dir').write_bytes(blob[cd_off:cd_off + cd_size])
        site = td / 'site'
        r = subprocess.run([sys.executable, str(pillars / 'tools' / 'feed' / 'make_oplm_index.py'), str(site), str(td / 'x.dir')],
                           capture_output=True, text=True)
        shards = sorted(p.name for p in (site / 'art' / 'oplm').glob('*.txt')) if r.returncode == 0 else []
        if shards != ['SCES_00.txt', 'SLUS_20.txt']:
            fail.append('make_oplm_index.py: an index file a 7-character prefix, only for real IDs: %s %s' % (shards, r.stderr[-300:]))
        else:
            text = (site / 'art' / 'oplm' / 'SLUS_20.txt').read_text()
            line = text.splitlines()[1] if text.startswith('#' + M.ITEM) else ''
            if not line.startswith('SLUS_203.98 COV=') or 'BG_00=' not in line or 'SCR_03' in line:
                fail.append('make_oplm_index.py: a line is the ID and the pieces GAME ART fetches: %r' % text[:200])
            for k, v in re.findall(r'(\w+)=(\d+,\d+)', line):
                off, size = map(int, v.split(','))
                nl, el = struct.unpack_from('<HH', blob, off + 26)
                if blob[off:off + 4] != b'PK\x03\x04' or blob[off + 30 + nl + el:off + 30 + nl + el + size] != names['PS2/SLUS_203.98/SLUS_203.98_%s.png' % k]:
                    fail.append('make_oplm_index.py: %s does not point at its local header' % k)
except ImportError as e:
    fail.append('make_oplm_index.py: ' + str(e))

# ---- the chains, as the PS2 checks them
cc = shutil.which('gcc') or shutil.which('cc')
bear = pillars / 'elf' / 'bearssl' / 'bearssl-0.6.tar.gz'
CHAINS = (('raw.githubusercontent.com', 'raw-githubusercontent-chain-2026-11-18.pem'), ('archive.org', 'archive.org-chain-2026-11-18.pem'),
          ('dn721905.ca.archive.org', 'dn721905.ca.archive.org-chain-2026-11-18.pem'))
if cc and bear.exists() and not fail:
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        with tarfile.open(bear) as t:
            t.extractall(td, filter='data')
        b = td / 'bearssl-0.6'
        (td / 'x.c').write_text(r'''
#include <stdio.h>
#include <string.h>
#include <bearssl.h>
#include "include/ripps2art_ta.h"
static br_ssl_client_context sc;
static br_x509_minimal_context xc;
static unsigned days(int y, int m, int d)
{
    static const int cum[] = {0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334};
    unsigned n = (unsigned)y * 365 + (y + 3) / 4 - (y + 99) / 100 + (y + 399) / 400 + cum[m - 1] + d - 1;
    if (m > 2 && ((y % 4 == 0 && y % 100 != 0) || y % 400 == 0))
        n++;
    return n;
}
static int check(const char *name, unsigned day, int argc, char **argv)
{
    static unsigned char der[8192];
    const br_x509_class **v = &xc.vtable;
    int i;
    br_ssl_client_init_full(&sc, &xc, RIPPS2_TAS, RIPPS2_TAS_NUM);
    br_x509_minimal_set_time(&xc, day, 12 * 3600);
    (*v)->start_chain(v, name);
    for (i = 2; i < argc; i++) {
        FILE *f = fopen(argv[i], "rb");
        size_t n = fread(der, 1, sizeof(der), f);
        fclose(f);
        (*v)->start_cert(v, (uint32_t)n);
        (*v)->append(v, der, n);
        (*v)->end_cert(v);
    }
    return (int)(*v)->end_chain(v);
}
int main(int argc, char **argv)
{
    int ok = check(argv[1], days(2026, 11, 18), argc, argv);
    int other = check("ripps2.invalid", days(2026, 11, 18), argc, argv);
    printf("%d %d\n", ok, other);
    return !(ok == 0 && other == BR_ERR_X509_BAD_SERVER_NAME);
}
''')
        srcs = [str(p) for p in sorted((b / 'src').rglob('*.c'))]
        exe = td / 'x.exe'
        r = subprocess.run([cc, '-std=gnu99', '-O1', '-w', '-I', str(b / 'inc'), '-I', str(b / 'src'), '-I', str(root),
                            str(td / 'x.c')] + srcs + ['-o', str(exe)], capture_output=True, text=True)
        if r.returncode:
            fail.append('BearSSL must build on the PC: ' + r.stderr[-500:])
        else:
            for host, pem_name in CHAINS:
                pem = (here / 'data' / pem_name).read_text()
                ders = [__import__('base64').b64decode(''.join(m.split())) for m in
                        re.findall(r'-----BEGIN CERTIFICATE-----(.*?)-----END CERTIFICATE-----', pem, re.S)]
                files = []
                for i, d in enumerate(ders):
                    (td / ('%s-%d.der' % (host, i))).write_bytes(d)
                    files.append(str(td / ('%s-%d.der' % (host, i))))
                r = subprocess.run([str(exe), host] + files, capture_output=True, text=True)
                if r.returncode:
                    fail.append("RIPPS2's anchors and BearSSL do not take %s's chain as they should (ok, wrong name): %s" % (host, r.stdout.strip()))
elif not cc:
    print('build171: no host C compiler, the chain checks are skipped')

if fail:
    print('\n'.join('FAIL: ' + f for f in fail))
    sys.exit(1)
print("build171: STOP works while the network waits, GAME ART's page and OPL Manager's pieces, the chains trusted OK")
