"""Lab only (build 170): the trust anchor header of a lab CA, for a RIPPS2 lab build that lets a PC stand in for
ripps2.pages.dev with the feed's own files (PCSX2's DNS hosts list sends the name to the PC). Never in a release.

    python tools/feed/make_lab_ta.py <labca.pem> <out.h>
    make ... RIPPS2_FEED_LAB=<out.h>      (tools/dev/wsl/build.ps1 -Flags "RIPPS2_FEED_LAB=/mnt/b/...")

The header holds the CA's public name and key only (RIPPS2_LAB_TAS); its private key never leaves the lab folder.
"""
import base64
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'elf', 'art'))
from make_trust_anchors import anchor, carray  # noqa: E402


def main():
    pem, out = sys.argv[1], sys.argv[2]
    body = re.search(r'-----BEGIN CERTIFICATE-----(.*?)-----END CERTIFICATE-----', open(pem).read(), re.S).group(1)
    dn, key = anchor(base64.b64decode(''.join(body.split())))
    lines = ['/* RIPPS2 lab build only: the lab CA (tools/feed/make_lab_ta.py). Never in a release. */',
             '#include <bearssl.h>', '', carray('LAB_DN', dn)]
    if key[0] == 'rsa':
        lines += [carray('LAB_RSA_N', key[1]), carray('LAB_RSA_E', key[2]),
                  'static const br_x509_trust_anchor RIPPS2_LAB_TAS[] = {{{(unsigned char *)LAB_DN, sizeof LAB_DN}, BR_X509_TA_CA, '
                  '{BR_KEYTYPE_RSA, {.rsa = {(unsigned char *)LAB_RSA_N, sizeof LAB_RSA_N, (unsigned char *)LAB_RSA_E, sizeof LAB_RSA_E}}}}};']
    else:
        lines += [carray('LAB_EC_Q', key[2]),
                  'static const br_x509_trust_anchor RIPPS2_LAB_TAS[] = {{{(unsigned char *)LAB_DN, sizeof LAB_DN}, BR_X509_TA_CA, '
                  '{BR_KEYTYPE_EC, {.ec = {%d, (unsigned char *)LAB_EC_Q, sizeof LAB_EC_Q}}}}};' % key[1]]
    lines += ['#define RIPPS2_LAB_TAS_NUM 1', '']
    open(out, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines))
    print('wrote', out)


if __name__ == '__main__':
    main()
