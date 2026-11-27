#!/usr/bin/env python3
"""Push local git HEAD to GitHub via REST API (no `git push` needed)."""
import base64
import json
import subprocess
import sys
import urllib.request

REPO = "gskfork1-dotcom/coba1"
BRANCH = "main"
CWD = "/root/.picoclaw/workspace/coba1"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=CWD, text=True).strip()


def gh_api(method, path, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(
        f"https://api.github.com/repos/{REPO}/{path}",
        data=data,
        method=method,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {GH_TOKEN}",
            "Content-Type": "application/json",
            "User-Agent": "picoclaw",
        },
    )
    with urllib.request.urlopen(req) as r:
        body = r.read().decode()
    return json.loads(body) if body else {}


# token from gh hosts.yml
hosts = open("/root/.config/gh/hosts.yml").read()
GH_TOKEN = None
for line in hosts.splitlines():
    if "oauth_token:" in line:
        GH_TOKEN = line.split("oauth_token:", 1)[1].strip()
if not GH_TOKEN:
    sys.exit("no token found")

head = git("rev-parse", "HEAD")
print(f"local HEAD: {head}")

# base state on remote
try:
    ref = gh_api("GET", f"git/ref/heads/{BRANCH}")
    base_commit = ref["object"]["sha"]
    base_tree = gh_api("GET", f"git/commits/{base_commit}")["tree"]["sha"]
    print(f"remote {BRANCH}: {base_commit}")
except urllib.error.HTTPError as e:
    if e.code == 404:
        base_commit = None
        base_tree = None
        print("remote branch missing -> creating new")
    else:
        raise

# create blobs + tree entries for every file in HEAD
entries = []
files = git("ls-tree", "-r", "HEAD", "--name-only").splitlines()
for path in files:
    blob = git("show", f"HEAD:{path}")
    raw = subprocess.check_output(["git", "show", f"HEAD:{path}"], cwd=CWD)
    created = gh_api("POST", "git/blobs", {
        "content": base64.b64encode(raw).decode(),
        "encoding": "base64",
    })
    mode = "100755" if path.endswith(".py") or path.endswith(".sh") else "100644"
    entries.append({"path": path, "mode": mode, "type": "blob", "sha": created["sha"]})
    print(f"  blob {path} -> {created['sha'][:7]}")

tree = gh_api("POST", "git/trees", {"base_tree": base_tree, "tree": entries})
print(f"tree: {tree['sha']}")

msg = git("log", "-1", "--pretty=%B")
commit = gh_api("POST", "git/commits", {
    "message": msg,
    "tree": tree["sha"],
    "parents": [base_commit] if base_commit else [],
})
print(f"commit: {commit['sha']}")

if base_commit:
    gh_api("PATCH", f"git/refs/heads/{BRANCH}", {"sha": commit["sha"], "force": True})
else:
    gh_api("POST", "git/refs", {"ref": f"refs/heads/{BRANCH}", "sha": commit["sha"]})

print(f"PUSHED {head[:7]} -> {BRANCH} ({commit['sha'][:7]})")