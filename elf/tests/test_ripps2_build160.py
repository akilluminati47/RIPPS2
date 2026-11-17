"""Build 160: STATUS's NETWORK section and the Downloads and Updates page (feature 1 of the nuld ideas), the shared HTTPS client.

- src/ripps2https.c: the cover art download's BearSSL client, shared: any host (name sent and checked), HTTP/1.0 GETs that follow
  a redirect to another host (GitHub's release downloads), reads that give up after 8 s of silence, the head parsed in one place.
  ripps2art.c keeps its one session for many covers on it.
- src/ripps2update.c: GitHub's latest-release answer read as JSON: the tag (the build by elf/build.sh's rule) and, from the
  "assets" array only, RIPPS2.elf's size, SHA-256 digest and address. By hand only (CHECK FOR UPDATES), once a boot; refused
  while a network game source owns the adapter.
- STATUS: NETWORK after DRIVES (the network's line, CHECK FOR UPDATES, NETWORK SETTINGS, COVER ART, ACHIEVEMENTS).
- The Downloads and Updates page in STATUS's look: START AND REFRESH EVERY DRIVE first (gold: recommended), RIPPS2, languages,
  themes, launchers.
- Boot: each source's start that takes 150 ms or more goes in DIAG.TXT (the HDD on Auto held a console's menu for 40 s).

Static checks, then the pure parsers compiled on the PC against GitHub's real answer and a hostile one."""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

root = Path(os.environ.get('RIPTOPL_DIR', '.'))
rd = lambda p: (root / p).read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n')
fail = []

https, upd, art, status, opl, mk = rd('src/ripps2https.c'), rd('src/ripps2update.c'), rd('src/ripps2art.c'), rd('src/ripps2status.c'), rd('src/opl.c'), rd('Makefile')

if 'ripps2https.o ripps2update.o' not in mk:
    fail.append('Makefile: the two new files are built')
for want, why in (('HS_MSG_DONTWAIT', 'reads poll'), ('RIPPS2_HTTPS_TIMEOUT_MS', 'and give up after the silence'),
                  ('br_ssl_client_reset(&hsSc, host, 0)', "the host's name sent and checked"),
                  ('"GET %s HTTP/1.0', 'HTTP/1.0: no chunked answers'), ('RIPPS2_HTTPS_HOPS', 'redirects followed')):
    if want not in https:
        fail.append('ripps2https.c: ' + why)
if 'ripps2HttpsOpen(ART_HOST, artFallback, 4, artNote, err, errSize)' not in art or 'br_sslio_read' in art:
    fail.append('ripps2art.c: the covers use the shared session')
if 'RIPPS2_UPDATE_API' not in upd or '"application/json"' not in upd:  # build 170: the feed, not GitHub's API
    fail.append("ripps2update.c: asks for the latest release's JSON")
if 'gNetworkProtocol == NET_PROTO_UDPFS' not in upd:
    fail.append('ripps2update.c: refused while a network game source owns the adapter')
for want, why in (('_t("NETWORK"), _t("the internet, for RIPPS2")', 'NETWORK in STATUS'),
                  ('_t("CHECK FOR UPDATES")', 'CHECK FOR UPDATES'), ('_t("START AND REFRESH EVERY DRIVE")', 'the Downloads page starts with the drives'),
                  ('r->gold = !stRefreshed;', 'marked recommended until it has run'), ('_t("DOWNLOADS AND UPDATES")', "the page's title"),
                  ('case ACT_NET_SETTINGS:', 'NETWORK SETTINGS'), ('case ACT_COVER_ART:', 'COVER ART'), ('case ACT_ACHIEVEMENTS:', 'ACHIEVEMENTS')):
    if want not in status:
        fail.append('ripps2status.c: ' + why)
if 'static void initStepDiag(const char *what, clock_t from)' not in opl or 'initStepDiag("the internal HDD (APA)", step);' not in opl:
    fail.append('opl.c: slow source starts go in DIAG.TXT')

cc = shutil.which('gcc') or shutil.which('cc')
if cc and not fail:
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        answer = (Path(__file__).resolve().parent / 'data' / 'github-latest-v1.5.7-beta.json')
        (td / 't.c').write_text(r'''
#include <stdio.h>
#include <string.h>
#include "include/ripps2update.h"
#include "include/ripps2https.h"
int main(int argc, char **argv)
{
    static char buf[1 << 18];
    FILE *f = fopen(argv[1], "rb");
    int n = (int)fread(buf, 1, sizeof(buf) - 1, f), ok, bad = 0;
    ripps2_release_t r;
    ripps2_http_head_t h;
    char host[128], path[1024];
    (void)argc;
    fclose(f);
    buf[n] = 0;
    ok = ripps2ReleaseParse(buf, n, &r);
    bad |= !ok || strcmp(r.tag, "v1.5.7-beta") || r.build != 157 || r.elf.size != 2847140 ||
           strcmp(r.elf.sha256, "49ada5c80815df28cba7d70cf689a560768bbc9143f77b40d7b06e59395a2df1") || !strstr(r.elf.url, "/download/v1.5.7-beta/RIPPS2.elf");
    bad |= (ripps2UpdateBuildOfTag("v1.5.8-beta") != 158) << 1 | (ripps2UpdateBuildOfTag("v2.0.0-beta") != 200) << 1 | (ripps2UpdateBuildOfTag("v1.10.0") != 0) << 1;
    {
        const char *hostile = "{\"tag_name\":\"v1.6.0-beta\",\"body\":\"RIPPS2.elf sha256:aaaa \\\"name\\\":\\\"RIPPS2.elf\\\"\","
                              "\"assets\":[{\"name\":\"x.zip\",\"size\":5},{\"uploader\":{\"login\":\"a\",\"size\":1},\"name\":\"RIPPS2.elf\",\"size\":3000000}]}";
        ok = ripps2ReleaseParse(hostile, (int)strlen(hostile), &r);
        bad |= (!ok || r.elf.size != 3000000 || r.elf.sha256[0]) << 2; /* the notes never give a digest */
        ok = ripps2ReleaseParse("{\"tag_name\":\"v1.6.0-beta\",\"assets\":[{\"name\":", 42, &r);
        bad |= ok << 3; /* a cut answer is not half believed */
    }
    ok = ripps2UrlSplit("https://release-assets.githubusercontent.com/a/b?x=1", host, sizeof(host), path, sizeof(path));
    bad |= (!ok || strcmp(host, "release-assets.githubusercontent.com") || strcmp(path, "/a/b?x=1")) << 4;
    bad |= ripps2UrlSplit("http://x/y", host, sizeof(host), path, sizeof(path)) << 5;
    ok = ripps2HttpParseHead("HTTP/1.1 302 Found\r\nLocation: https://x.y/z\r\nContent-Length: 0\r\n\r\n", &h);
    bad |= (!ok || h.status != 302 || strcmp(h.location, "https://x.y/z")) << 6;
    ok = ripps2HttpParseHead("HTTP/1.0 200 OK\r\nContent-Length: 12589\r\n\r\n", &h);
    bad |= (!ok || h.status != 200 || h.length != 12589 || h.chunked) << 7;
    printf("%d\n", bad);
    return bad;
}
''')
        exe = td / 't.exe'
        r = subprocess.run([cc, '-std=gnu99', '-Wall', '-Werror', '-DRIPPS2_UPDATE_HOST_TEST', '-DRIPPS2_HTTPS_HOST_TEST', '-I', str(root),
                            str(td / 't.c'), str(root / 'src/ripps2update.c'), str(root / 'src/ripps2https.c'), '-o', str(exe)],
                           capture_output=True, text=True)
        if r.returncode:
            fail.append('the parsers must build on the PC: ' + r.stderr[-500:])
        else:
            r = subprocess.run([str(exe), str(answer)], capture_output=True, text=True)
            if r.returncode:
                fail.append('the parsers read the answers wrong (bits %s)' % r.stdout.strip())
elif not cc:
    print('build160: no host C compiler, the compiled checks are skipped')

if fail:
    print('\n'.join('FAIL: ' + f for f in fail))
    sys.exit(1)
print('build160: NETWORK in STATUS, the Downloads and Updates page, the shared HTTPS client, the release answer read, slow starts logged OK')
