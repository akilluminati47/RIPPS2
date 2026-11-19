"""Build 172: an answer's head of any length (the lab, 11/19: v1.7.1 against the real site, GAME ART's every piece "would not
decode" when archive.org sent the console to ia600701, whose 206 head runs past 2 KB with a 1.6 KB Content-Security-Policy;
build 171 read a head into 2 KB, so the head's end was read as the picture).

Compiled on the PC: ripps2HttpHeadByte fed archive.org's real heads (data/, as served on 11/19) and then a body, a byte at a
time as ripps2HttpsReadHead feeds it. It must stop exactly at the body, keep the status, Content-Length and Location, and
refuse a head past RIPPS2_HTTPS_HEAD_MAX."""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

root = Path(os.environ.get('RIPTOPL_DIR', '.'))
here = Path(__file__).resolve().parent
raw = lambda p: (root / p).read_text(encoding='utf-8', errors='replace').replace('\r\n', '\n')
fail = []

https = raw('src/ripps2https.c')
rh = https[https.find('int ripps2HttpsReadHead('):]
rh = rh[:rh.find('\n}\n')]
if 'static char head[2048]' in https or 'ripps2HttpHeadByte(&r, c)' not in rh or 'ripps2HttpParseHead(r.kept, h)' not in rh:
    fail.append('ripps2https.c: ripps2HttpsReadHead feeds ripps2HttpHeadByte, no 2 KB head')
if https.find('int ripps2HttpHeadByte(') > https.find('#ifndef RIPPS2_HTTPS_HOST_TEST'):
    fail.append('ripps2https.c: ripps2HttpHeadByte is with the parsers the host tests build')

cc = shutil.which('gcc') or shutil.which('cc')
if cc and not fail:
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        crlf = lambda b: b.replace(b'\r\n', b'\n').replace(b'\n', b'\r\n')  # git may keep these as LF
        heads = [crlf((here / 'data' / n).read_bytes()) for n in ('archive-ia600701-206-head-2026-11-19.bin', 'archive-org-302-head-2026-11-19.bin')]
        big = b'HTTP/1.1 200 OK\r\nX-Huge: ' + b'a' * (70 * 1024) + b'\r\nContent-Length: 5\r\n\r\n'
        lf = b'HTTP/1.1 206 Partial Content\nContent-Length: 7\nLocation: https://x.example/y\n\n'
        for i, b in enumerate(heads + [big, lf]):
            (td / ('h%d.bin' % i)).write_bytes(b + b'PK\x03\x04body')
        (td / 'h.c').write_text(r'''
#include <stdio.h>
#include <string.h>
#include "include/ripps2https.h"
int main(int argc, char **argv)
{
    static unsigned char b[1 << 17];
    static ripps2_head_rd_t r;
    ripps2_http_head_t h;
    FILE *f = fopen(argv[1], "rb");
    int n = (int)fread(b, 1, sizeof(b), f), i, k = 0;
    fclose(f);
    ripps2HttpHeadStart(&r);
    for (i = 0; i < n && k == 0; i++)
        k = ripps2HttpHeadByte(&r, b[i]);
    if (k != 1) {
        printf("end %d at %d\n", k, i);
        return 0;
    }
    if (!ripps2HttpParseHead(r.kept, &h)) {
        printf("parse no\n");
        return 0;
    }
    printf("end 1 rest %.4s status %d length %lld location %s\n", (char *)b + i, h.status, h.length, h.location);
    return 0;
}
''')
        exe = td / 'h.exe'
        r = subprocess.run([cc, '-std=gnu99', '-Wall', '-Werror', '-DRIPPS2_HTTPS_HOST_TEST', '-I', str(root), str(td / 'h.c'),
                            str(root / 'src/ripps2https.c'), '-o', str(exe)], capture_output=True, text=True)
        if r.returncode:
            fail.append('the head reader must build on the PC: ' + r.stderr[-600:])
        else:
            out = [subprocess.run([str(exe), str(td / ('h%d.bin' % i))], capture_output=True, text=True).stdout.strip() for i in range(4)]
            if not re.match(r'^end 1 rest PK\x03\x04 status 206 length 104 location$', out[0]):
                fail.append("ia600701's 2 KB head (206): %r" % out[0])
            if not re.match(r'^end 1 rest PK\x03\x04 status 302 length -1 location https://dn\d+\.\w+\.archive\.org/\S+\.zip$', out[1]):
                fail.append("archive.org's redirect: %r" % out[1])
            if not out[2].startswith('end -1'):
                fail.append('a head past 64 KB is refused: %r' % out[2])
            if out[3] != 'end 1 rest PK\x03\x04 status 206 length 7 location https://x.example/y':
                fail.append('a head with bare LF lines: %r' % out[3])
elif not cc:
    print('build172: no host C compiler, the compiled checks are skipped')

if fail:
    print('\n'.join('FAIL: ' + f for f in fail))
    sys.exit(1)
print('build172: a head of any length, its end exactly before the body OK')
