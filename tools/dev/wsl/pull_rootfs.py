"""pull_rootfs.py out.tar: CI's pinned ps2dev image (build-elf.yml) as one root filesystem tar for `wsl --import`, straight from
Docker Hub's registry (anonymous pull, no Docker needed). Layers are merged in order with their whiteouts applied, so the
WSL distro has exactly the files a CI container starts with.

    python tools/dev/wsl/pull_rootfs.py B:/WSL/ripps2-build/ps2dev-rootfs.tar [--env-only] [--image repo@digest | repo:tag]

A container starts with its image's ENV (PS2DEV, PS2SDK, GSKIT, PATH); a rootfs does not carry it, so it is written beside
the tar as <out>.env (`export KEY='value'` lines) for setup.ps1 to put in the distro. --env-only fetches just that.
--image pulls another image (tests_setup.ps1: library/ubuntu, the host tests' system); a tag is resolved and its digest
printed, so the caller can pin it.
"""
import gzip
import hashlib
import json
import os
import sys
import tarfile
import urllib.request

REPO = 'ps2dev/ps2dev'
DIGEST = 'sha256:c64ae69c9817865ed98ff054e4ae5360b9e280ed952c97946bca95d9d35be995'  # build-elf.yml's container
UA = 'RIPPS2-research/1.0 (links.akilluminati47.pages.dev)'
ACCEPT = ', '.join(['application/vnd.oci.image.index.v1+json', 'application/vnd.docker.distribution.manifest.list.v2+json',
                    'application/vnd.oci.image.manifest.v1+json', 'application/vnd.docker.distribution.manifest.v2+json'])


def get(url, token, accept=None):
    h = {'User-Agent': UA, 'Authorization': 'Bearer ' + token}
    if accept:
        h['Accept'] = accept
    return urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=120)


def write_env(base, tok, m, out):
    d = m['config']['digest']
    raw = get(base + 'blobs/' + d, tok).read()
    assert hashlib.sha256(raw).hexdigest() == d.split(':')[1], d
    env = json.loads(raw).get('config', {}).get('Env') or []
    with open(out + '.env', 'w', newline='\n') as f:
        for e in env:
            k, v = e.split('=', 1)
            f.write("export %s='%s'\n" % (k, v.replace("'", "'\\''")))
    print('env', out + '.env', ', '.join(e.split('=', 1)[0] for e in env))


def main(out, env_only=False, repo=REPO, ref=DIGEST):
    tok = json.load(urllib.request.urlopen(urllib.request.Request(
        'https://auth.docker.io/token?service=registry.docker.io&scope=repository:%s:pull' % repo, headers={'User-Agent': UA})))['token']
    base = 'https://registry-1.docker.io/v2/%s/' % repo
    with get(base + 'manifests/' + ref, tok, ACCEPT) as r:
        if not ref.startswith('sha256:'):
            print('image', '%s@%s' % (repo, r.headers['Docker-Content-Digest']))
        m = json.load(r)
    if 'manifests' in m:  # an index: the linux/amd64 image
        d = next(x['digest'] for x in m['manifests'] if x.get('platform', {}).get('architecture') == 'amd64'
                 and x.get('platform', {}).get('os') == 'linux')
        m = json.load(get(base + 'manifests/' + d, tok, ACCEPT))
    write_env(base, tok, m, out)
    if env_only:
        return
    layers = [x['digest'] for x in m['layers']]
    work = os.path.join(os.path.dirname(os.path.abspath(out)), 'layers')
    os.makedirs(work, exist_ok=True)
    paths = []
    for i, d in enumerate(layers):  # download, each checked against its digest
        p = os.path.join(work, d.split(':')[1] + '.tar.gz')
        if not (os.path.exists(p) and hashlib.sha256(open(p, 'rb').read()).hexdigest() == d.split(':')[1]):
            with get(base + 'blobs/' + d, tok) as r, open(p + '.part', 'wb') as f:
                while True:
                    b = r.read(1 << 20)
                    if not b:
                        break
                    f.write(b)
            assert hashlib.sha256(open(p + '.part', 'rb').read()).hexdigest() == d.split(':')[1], d
            os.replace(p + '.part', p)
        paths.append(p)
        print('layer %d/%d %s %.1f MB' % (i + 1, len(layers), d[7:19], os.path.getsize(p) / 1e6))

    # which layer's copy of each path survives: later layers win, whiteouts (.wh.name, .wh..wh..opq) remove
    owner = {}
    for i, p in enumerate(paths):
        with tarfile.open(p, 'r:gz') as t:
            for ti in t:
                name = ti.name.lstrip('./')
                d, b = os.path.split(name)
                if b == '.wh..wh..opq':
                    pre = d + '/'
                    for k in [k for k in owner if k.startswith(pre)]:
                        del owner[k]
                    continue
                if b.startswith('.wh.'):
                    gone = os.path.join(d, b[4:]).replace('\\', '/')
                    for k in [k for k in owner if k == gone or k.startswith(gone + '/')]:
                        del owner[k]
                    continue
                owner[name] = i
    with tarfile.open(out, 'w', format=tarfile.PAX_FORMAT) as o:
        for i, p in enumerate(paths):
            with tarfile.open(p, 'r:gz') as t:
                for ti in t:
                    name = ti.name.lstrip('./')
                    if owner.get(name) != i or os.path.basename(name).startswith('.wh.'):
                        continue
                    ti.name = name
                    o.addfile(ti, t.extractfile(ti) if ti.isreg() else None)
    print('rootfs', out, '%.1f MB' % (os.path.getsize(out) / 1e6), len(owner), 'paths')


def image_arg(args):
    if '--image' not in args:
        return REPO, DIGEST
    img = args[args.index('--image') + 1]
    repo, ref = img.split('@', 1) if '@' in img else img.rsplit(':', 1)
    return (repo if '/' in repo else 'library/' + repo), ref


main(sys.argv[1], '--env-only' in sys.argv[2:], *image_arg(sys.argv[2:]))
