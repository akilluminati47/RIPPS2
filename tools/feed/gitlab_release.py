"""Publish a RIPPS2 release on GitLab (build 170 on): the tag, the files in the generic package registry, and the release
with its notes and file links, the way the migrated releases are made (package "release", version = the tag).

    python tools/feed/gitlab_release.py <tag> <commit> <title> <notes.md> <file> [<file> ...] [--dry]

Refuses when the tag or the release already exists, or when a file's upload comes back with another SHA-256. Then run
make_feed.py into the site folder and deploy it, so the PS2's CHECK FOR UPDATES sees the new release.
Token: GITLAB_TOKEN, else the DPAPI file %USERPROFILE%/.gitlab-migrate-token (api scope). Never printed.
"""
import hashlib, json, os, sys, urllib.error, urllib.parse, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_feed  # noqa: E402  (its token reader)

API = "https://gitlab.com/api/v4"
PROJECT = "akilluminati247/RIPPS2"
UA = "RIPPS2-release/1.0 (links.akilluminati47.pages.dev)"


def call(method, path, token, data=None, raw=None, ok404=False):
    body, headers = None, {"PRIVATE-TOKEN": token, "User-Agent": UA}
    if raw is not None:
        body, headers["Content-Type"] = raw, "application/octet-stream"
    elif data is not None:
        body, headers["Content-Type"] = json.dumps(data).encode(), "application/json"
    req = urllib.request.Request(API + path, data=body, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            t = r.read()
            return json.loads(t) if t[:1] in (b"{", b"[") else t
    except urllib.error.HTTPError as e:
        if e.code == 404 and ok404:
            return None
        raise SystemExit("%s %s -> %d %s" % (method, path.split("?")[0], e.code, e.read()[:300]))


def main():
    args = [a for a in sys.argv[1:] if a != "--dry"]
    dry = "--dry" in sys.argv
    if len(args) < 5:
        sys.exit(__doc__)
    tag, commit, title, notes, files = args[0], args[1], args[2], args[3], args[4:]
    q = lambda s: urllib.parse.quote(s, safe="")
    text = open(notes, encoding="utf-8").read()
    for f in files:
        if not os.path.isfile(f):
            sys.exit("no file " + f)
    token = os.environ.get("GITLAB_TOKEN", "").strip() or make_feed.token()
    pid = call("GET", "/projects/" + q(PROJECT), token)["id"]
    if call("GET", "/projects/%d/repository/tags/%s" % (pid, q(tag)), token, ok404=True):
        sys.exit("tag %s exists already" % tag)
    if call("GET", "/projects/%d/repository/commits/%s" % (pid, q(commit)), token, ok404=True) is None:
        sys.exit("commit %s is not on GitLab (push it first)" % commit)
    print("release %s at %s: %s, %d files, notes %d chars%s" % (tag, commit, title, len(files), len(text), " (dry run)" if dry else ""))
    if dry:
        return
    call("POST", "/projects/%d/repository/tags" % pid, token, {"tag_name": tag, "ref": commit})
    links = []
    for f in files:
        name, data = os.path.basename(f), open(f, "rb").read()
        sha = hashlib.sha256(data).hexdigest()
        res = call("PUT", "/projects/%d/packages/generic/release/%s/%s?select=package_file" % (pid, q(tag), q(name)), token, raw=data)
        if isinstance(res, dict) and res.get("file_sha256") not in (None, sha):
            sys.exit("%s came back with another SHA-256" % name)
        links.append({"name": name, "url": "https://gitlab.com/api/v4/projects/%d/packages/generic/release/%s/%s" % (pid, q(tag), q(name)),
                      "direct_asset_path": "/" + name, "link_type": "package"})
        print("  %-24s %9d  %s" % (name, len(data), sha[:16]))
    call("POST", "/projects/%d/releases" % pid, token, {"tag_name": tag, "name": title, "description": text, "assets": {"links": links}})
    print("published https://gitlab.com/%s/-/releases/%s" % (PROJECT, q(tag)))


if __name__ == "__main__":
    main()
