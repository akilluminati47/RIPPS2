"""RIPPS2's download feed on ripps2.pages.dev, made from the GitLab releases (build 170).

The PS2 asks https://ripps2.pages.dev/feed/... instead of GitLab: one host, no redirects, no per-IP limit (GitLab.com answers
429 to an address past 60 anonymous requests an hour, a PC on the same router included). GitLab stays the source: this script
reads the newest RIPPS2 release (a vN.N.N tag with RIPPS2.elf) and RIPPS2-themes' `rolling` release, downloads every file
over the API, checks each against the SHA-256 GitLab's package registry holds for it, and writes:

  feed/ripps2/latest.json              the release in the shape RIPPS2's parser reads (tag_name; assets: name, size,
  feed/ripps2/<tag>/<file>             digest "sha256:...", browser_download_url)
  feed/themes/rolling.json             the same for the themes
  feed/themes/rolling/<file>

Usage:  python tools/feed/make_feed.py <site dir>     (writes <site dir>/feed, replacing the old one)
Then deploy the site dir (npx wrangler pages deploy <site dir> --project-name ripps2 --branch main).
Token: GITLAB_TOKEN, else the DPAPI file %USERPROFILE%/.gitlab-migrate-token (read_api is enough). Never printed.
"""
import hashlib, json, os, re, shutil, subprocess, sys, urllib.parse, urllib.request

API = "https://gitlab.com/api/v4"
OWNER = "akilluminati247"
SITE = "https://ripps2.pages.dev"
UA = "RIPPS2-feed/1.0 (links.akilluminati47.pages.dev)"
TAG = re.compile(r"^v\d+\.\d\.\d(-[a-z]+)?$")


def token():
    t = os.environ.get("GITLAB_TOKEN", "").strip()
    if t:
        return t
    f = os.path.join(os.path.expanduser("~"), ".gitlab-migrate-token")
    ps = ("$s = Get-Content -LiteralPath '%s' | ConvertTo-SecureString; [Console]::Out.Write("
          "[Runtime.InteropServices.Marshal]::PtrToStringBSTR([Runtime.InteropServices.Marshal]::SecureStringToBSTR($s)))" % f)
    r = subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True, text=True)
    if r.returncode or len(r.stdout.strip()) < 10:
        sys.exit("no GitLab token (set GITLAB_TOKEN or the DPAPI file)")
    return r.stdout.strip()


TOKEN = None


def get(url, raw=False):
    req = urllib.request.Request(url if url.startswith("http") else API + url,
                                 headers={"PRIVATE-TOKEN": TOKEN, "User-Agent": UA})
    with urllib.request.urlopen(req, timeout=300) as r:
        data = r.read()
    return data if raw else json.loads(data)


def q(s):
    return urllib.parse.quote(s, safe="")


def release_files(repo, pick):
    """The chosen release of akilluminati247/<repo> and, for each of its package links, (name, bytes, sha256)."""
    pid = get("/projects/" + q(OWNER + "/" + repo))["id"]
    rels = get("/projects/%d/releases?per_page=100&order_by=released_at&sort=desc" % pid)
    rel = pick(rels)
    if rel is None:
        sys.exit("%s: no release to publish" % repo)
    files = []
    for link in rel["assets"]["links"]:
        m = re.match(r"https://gitlab\.com/api/v4/projects/%d/packages/generic/([^/]+)/([^/]+)/([^/?]+)$" % pid, link["url"])
        if not m:
            sys.exit("%s %s: %s is not a package file" % (repo, rel["tag_name"], link["name"]))
        pkg, ver, name = (urllib.parse.unquote(g) for g in m.groups())
        pk = [p for p in get("/projects/%d/packages?package_type=generic&package_name=%s&per_page=100" % (pid, q(pkg)))
              if p["version"] == ver]
        if len(pk) != 1:
            sys.exit("%s: package %s %s found %d times" % (repo, pkg, ver, len(pk)))
        pf = [f for f in get("/projects/%d/packages/%d/package_files?per_page=100" % (pid, pk[0]["id"])) if f["file_name"] == name]
        if not pf:
            sys.exit("%s: %s is not in package %s %s" % (repo, name, pkg, ver))
        want = max(pf, key=lambda f: f["id"])  # the registry serves the newest upload of a name
        data = get(link["url"], raw=True)
        sha = hashlib.sha256(data).hexdigest()
        if sha != want["file_sha256"] or len(data) != want["size"]:
            sys.exit("%s: %s downloaded as %d bytes %s, the registry says %d %s" % (repo, name, len(data), sha[:16], want["size"],
                                                                                   want["file_sha256"][:16]))
        files.append((link["name"], data, sha))
    return rel, files


def write(out, sub, rel, files, repo):
    d = os.path.join(out, "feed", sub)
    fd = os.path.join(d, rel["tag_name"])
    os.makedirs(fd, exist_ok=True)
    assets = []
    for name, data, sha in files:
        if "/" in name or "\\" in name or name.startswith("."):
            sys.exit("odd file name " + name)
        open(os.path.join(fd, name), "wb").write(data)
        assets.append({"name": name, "size": len(data), "digest": "sha256:" + sha,
                       "browser_download_url": "%s/feed/%s/%s/%s" % (SITE, sub, q(rel["tag_name"]), q(name))})
    doc = {"tag_name": rel["tag_name"], "name": rel["name"], "released_at": rel["released_at"],
           "html_url": "https://gitlab.com/%s/%s/-/releases/%s" % (OWNER, repo, q(rel["tag_name"])),
           "assets": assets}
    name = "latest.json" if sub == "ripps2" else rel["tag_name"] + ".json"
    open(os.path.join(d, name), "w", encoding="utf-8", newline="\n").write(json.dumps(doc, indent=1) + "\n")
    for a in assets:
        print("  %-28s %9d  %s" % (a["name"], a["size"], a["digest"][7:23]))
    return os.path.join(d, name)


def main():
    global TOKEN
    if len(sys.argv) != 2 or not os.path.isdir(sys.argv[1]):
        sys.exit(__doc__)
    out = os.path.abspath(sys.argv[1])
    TOKEN = token()
    newest = lambda rels: next((r for r in rels if TAG.match(r["tag_name"]) and not r.get("upcoming_release")
                                and any(l["name"] == "RIPPS2.elf" for l in r["assets"]["links"])), None)
    rolling = lambda rels: next((r for r in rels if r["tag_name"] == "rolling"), None)
    rel, files = release_files("RIPPS2", newest)
    trel, tfiles = release_files("RIPPS2-themes", rolling)
    shutil.rmtree(os.path.join(out, "feed"), ignore_errors=True)
    print("RIPPS2 %s" % rel["tag_name"])
    write(out, "ripps2", rel, files, "RIPPS2")
    print("RIPPS2-themes %s" % trel["tag_name"])
    write(out, "themes", trel, tfiles, "RIPPS2-themes")


if __name__ == "__main__":
    main()
