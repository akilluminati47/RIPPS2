"""Build 170 (GitHub hid the akilluminati47 account, 11/2026; the repos moved to gitlab.com/akilluminati247): the PS2's
CHECK FOR UPDATES, UPDATE RIPPS2 and THEMES read the GitLab releases through RIPPS2's site, ripps2.pages.dev/feed
(ps2-pillars tools/feed/make_feed.py copies each release there with GitLab's own SHA-256 of each file): one host, no
redirects, and none of gitlab.com's 60 anonymous requests an hour per address.

Static checks (the feed's addresses, no akilluminati47 GitHub address left in the ELF's words, the anchors, the About page,
the languages), then on the PC: the release readers over the feed's real answers, and BearSSL 0.6 (elf/bearssl) set up as
the PS2 sets it up (br_ssl_client_init_full with RIPPS2's anchors) checking ripps2.pages.dev's chain as served on 11/17."""
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

root = Path(os.environ.get('RIPTOPL_DIR', '.'))
here = Path(__file__).resolve().parent
pillars = here.parent.parent
raw = lambda p: (root / p).read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n')
fail = []

FEED = 'https://ripps2.pages.dev/feed/'
upd_h = raw('include/ripps2update.h')
if '#define RIPPS2_UPDATE_API "%sripps2/latest.json"' % FEED not in upd_h:
    fail.append('ripps2update.h: the update check asks the feed')
if '#define RIPPS2_THEMES_API  "%sthemes/rolling.json"' % FEED not in upd_h:
    fail.append('ripps2update.h: THEMES asks the feed')
https = raw('src/ripps2https.c')
if 'if (strcmp(host, "ripps2.pages.dev"))' not in https or '"172.66.46.252"' not in https or 'hsGitHub' in https:
    fail.append("ripps2https.c: the addresses tried after DNS are the feed host's")
upd = raw('src/ripps2update.c')
if upd.count('"application/json"') != 2 or 'vnd.github' in upd:
    fail.append('ripps2update.c: both requests ask for plain JSON')
if '60 questions an hour' in upd:
    fail.append("ripps2update.c: GitHub's hourly limit is no longer told apart")

# no address of the old GitHub account in anything the ELF says or writes (comments may keep the history)
for src in sorted((root / 'src').glob('ripps2*.c')) + [root / 'include/ripps2update.h']:
    for n, line in enumerate(src.read_text(encoding='utf-8', errors='replace').splitlines(), 1):
        code = re.sub(r'//.*$', '', line)
        if line.lstrip().startswith(('*', '/*', '//')):
            continue
        for s in re.findall(r'"((?:[^"\\]|\\.)*)"', code):
            if re.search(r'github\.com/akilluminati47|akilluminati47\.github\.io|api\.github\.com|repos/akilluminati47', s):
                fail.append('%s:%d still names the GitHub account: %s' % (src.name, n, s[:80]))
            # the name in any case ("ON GITHUB"), not other people's addresses (github.com/rickgaiser, sd2psxtd.github.io);
            # the cover art's own lines name GitHub, where xlenore's covers are (build 171: its answer when it refuses)
            art = src.name == 'ripps2art.c' and s in ('Connecting to GitHub...', 'GitHub said %d. Try again later.')
            if re.search(r'\bgithub\b(?!\.(?:com|io))', s, re.I) and 'xlenore' not in s and not art:
                fail.append('%s:%d says GitHub: %s' % (src.name, n, s[:80]))

about = raw('src/ripps2about.c')
for want, why in (('{\'T\', "gitlab.com/akilluminati247/RIPPS2"}', 'the repo'), ('{\'T\', "ripps2.pages.dev"}', 'the site'),
                  ('N_("source: gitlab.com/akilluminati247/BIBLE")', "BIBLE's source"),
                  ('N_("Thanks to everyone testing on Discord and opening issues on GitLab:")', 'issues on GitLab')):
    if want not in about:
        fail.append('ripps2about.c: About names ' + why)
if '(gitlab.com/akilluminati247/BIBLE)' not in raw('src/ripps2boot.c'):
    fail.append("ripps2boot.c: BIBLE's settings file names its GitLab source")

ta = raw('include/ripps2art_ta.h')
names = re.findall(r'^/\* (.+?) \*/$', ta, re.M)
for want in ('ISRG Root X1', 'ISRG Root X2', 'GTS Root R1', 'GTS Root R4', 'SSL.com TLS RSA Root CA 2022', 'SSL.com TLS ECC Root CA 2022'):
    if want not in names:
        fail.append('ripps2art_ta.h: no anchor for ' + want)
if '#define RIPPS2_TAS_NUM %d' % ta.count('BR_X509_TA_CA') not in ta:
    fail.append('ripps2art_ta.h: RIPPS2_TAS_NUM is not the number of anchors')

# the languages: every translation of a moved line moved with it, and the dropped one is gone
try:
    import yaml
    lang = pillars / 'elf' / 'lang'
    if lang.is_dir():
        for p in sorted(lang.glob('[A-Z]*.yml')):
            d = yaml.safe_load(p.read_text(encoding='utf-8'))['strings']
            for k, v in d.items():
                if ('GitLab' in k or 'gitlab.com/akilluminati247' in k) and ('GitHub' in str(v) or 'github.com/akilluminati47' in str(v)):
                    fail.append('%s: %r still says GitHub' % (p.name, k[:60]))
                if '60 questions an hour' in k:
                    fail.append('%s: the dropped hourly-limit line is still there' % p.name)
except ImportError:
    print('build170: no PyYAML, the language checks are skipped')

cc = shutil.which('gcc') or shutil.which('cc')
bear = pillars / 'elf' / 'bearssl' / 'bearssl-0.6.tar.gz'
if cc and not fail:
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        # ---- the readers over the feed's own answers
        (td / 'p.c').write_text(r'''
#include <stdio.h>
#include <string.h>
#include "include/ripps2update.h"
#include "include/ripps2https.h"
static char buf[1 << 18];
static int rd(const char *p)
{
    FILE *f = fopen(p, "rb");
    int n = f ? (int)fread(buf, 1, sizeof(buf) - 1, f) : -1;
    if (f)
        fclose(f);
    buf[n > 0 ? n : 0] = 0;
    return n;
}
int main(int argc, char **argv)
{
    ripps2_release_t r;
    ripps2_asset_t a[RIPPS2_ASSETS_MAX];
    char host[128], path[1024];
    int n, bad = 0, i, tars = 0, list = 0;
    (void)argc;
    n = rd(argv[1]);
    bad |= (!ripps2ReleaseParse(buf, n, &r) || strcmp(r.tag, "v1.5.8-beta") || r.build != 158 || r.elf.size != 2848580 ||
            strcmp(r.elf.sha256, "4d4f04cc7fa89b61f773974914377c84dfc8c2354d2997517dd78bba1f87dd60") ||
            strcmp(r.elf.url, "https://ripps2.pages.dev/feed/ripps2/v1.5.8-beta/RIPPS2.elf") || r.lang.size != 2862566) << 0;
    n = rd(argv[2]);
    n = ripps2ReleaseAssets(buf, n, a, RIPPS2_ASSETS_MAX);
    for (i = 0; i < n; i++) {
        tars += !strncmp(a[i].name, "thm_", 4) && strlen(a[i].sha256) == 64 && a[i].size > 0 &&
                !strncmp(a[i].url, "https://ripps2.pages.dev/feed/themes/rolling/thm_", 49);
        list += !strcmp(a[i].name, RIPPS2_THEMES_LIST) && strlen(a[i].sha256) == 64;
    }
    bad |= (n != 7 || tars != 6 || list != 1) << 1;
    bad |= (!ripps2UrlSplit(RIPPS2_UPDATE_API, host, sizeof(host), path, sizeof(path)) || strcmp(host, "ripps2.pages.dev") ||
            strcmp(path, "/feed/ripps2/latest.json")) << 2;
    bad |= (!ripps2UrlSplit(RIPPS2_THEMES_API, host, sizeof(host), path, sizeof(path)) || strcmp(path, "/feed/themes/rolling.json")) << 3;
    /* the site answers a path it does not have with its home page (200, HTML): never a release */
    bad |= ripps2ReleaseParse("<!doctype html><html>", 21, &r) << 4;
    bad |= (ripps2ReleaseAssets("<!doctype html><html>", 21, a, RIPPS2_ASSETS_MAX) >= 0) << 5;
    printf("%d\n", bad);
    return bad;
}
''')
        exe = td / 'p.exe'
        r = subprocess.run([cc, '-std=gnu99', '-Wall', '-Werror', '-DRIPPS2_UPDATE_HOST_TEST', '-DRIPPS2_HTTPS_HOST_TEST', '-I', str(root),
                            str(td / 'p.c'), str(root / 'src/ripps2update.c'), str(root / 'src/ripps2https.c'), '-o', str(exe)],
                           capture_output=True, text=True)
        if r.returncode:
            fail.append('the readers must build on the PC: ' + r.stderr[-500:])
        else:
            r = subprocess.run([str(exe), str(here / 'data' / 'feed-ripps2-latest-v1.5.8-beta.json'),
                                str(here / 'data' / 'feed-themes-rolling.json')], capture_output=True, text=True)
            if r.returncode:
                fail.append("the readers read the feed's answers wrong (bits %s)" % r.stdout.strip())

        # ---- BearSSL as the PS2 sets it up, over ripps2.pages.dev's chain (leaf, YE2, Root YE, ISRG Root X2 by X1)
        if bear.exists():
            with tarfile.open(bear) as t:
                t.extractall(td, filter='data')
            b = td / 'bearssl-0.6'
            pem = (here / 'data' / 'ripps2-pages-dev-chain-2026-11-17.pem').read_text()
            ders = [__import__('base64').b64decode(''.join(m.split())) for m in
                    re.findall(r'-----BEGIN CERTIFICATE-----(.*?)-----END CERTIFICATE-----', pem, re.S)]
            for i, d in enumerate(ders):
                (td / ('c%d.der' % i)).write_bytes(d)
            (td / 'x.c').write_text(r'''
#include <stdio.h>
#include <string.h>
#include <bearssl.h>
#include "include/ripps2art_ta.h"
static br_ssl_client_context sc;
static br_x509_minimal_context xc;
/* days since 1 January of year 0, as BearSSL counts */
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
    for (i = 1; i < argc; i++) {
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
    int ok = check("ripps2.pages.dev", days(2026, 11, 18), argc, argv);
    int other = check("api.github.com", days(2026, 11, 18), argc, argv);
    int early = check("ripps2.pages.dev", days(2026, 10, 1), argc, argv);
    printf("%d %d %d\n", ok, other, early);
    return !(ok == 0 && other == BR_ERR_X509_BAD_SERVER_NAME && early == BR_ERR_X509_EXPIRED);
}
''')
            srcs = [str(p) for p in sorted((b / 'src').rglob('*.c'))]
            exe = td / 'x.exe'
            r = subprocess.run([cc, '-std=gnu99', '-O1', '-w', '-I', str(b / 'inc'), '-I', str(b / 'src'), '-I', str(root),
                                str(td / 'x.c')] + srcs + ['-o', str(exe)], capture_output=True, text=True)
            if r.returncode:
                fail.append('BearSSL must build on the PC: ' + r.stderr[-500:])
            else:
                r = subprocess.run([str(exe)] + [str(td / ('c%d.der' % i)) for i in range(len(ders))], capture_output=True, text=True)
                if r.returncode:
                    fail.append("RIPPS2's anchors and BearSSL do not take ripps2.pages.dev's chain as they should (ok, wrong name, "
                                'before its dates): %s' % r.stdout.strip())
        else:
            print('build170: no elf/bearssl tarball, the chain check is skipped')
elif not cc:
    print('build170: no host C compiler, the compiled checks are skipped')

if fail:
    print('\n'.join('FAIL: ' + f for f in fail))
    sys.exit(1)
print('build170: the network pages read the GitLab releases through ripps2.pages.dev, its chain trusted, the words say GitLab OK')
