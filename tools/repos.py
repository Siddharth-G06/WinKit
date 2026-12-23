"""Show which git projects have uncommitted or unpushed work."""
import os
import subprocess
from pathlib import Path


def add_args(p):
    p.add_argument("folder", nargs="?", default=str(Path.home()))
    p.add_argument("--depth", type=int, default=3)


def git(repo, *cmd):
    r = subprocess.run(["git", "-C", str(repo), *cmd], capture_output=True,
                       text=True, encoding="utf-8", errors="replace")
    return r.stdout.strip() if r.returncode == 0 else None


def find_repos(root, depth):
    for current, dirs, _ in os.walk(root):
        path = Path(current)
        if ".git" in dirs:
            yield path
            dirs[:] = []
            continue
        if len(path.relative_to(root).parts) >= depth:
            dirs[:] = []
        dirs[:] = [d for d in dirs
                   if not d.startswith(".") and d not in {"AppData", "node_modules"}]


def run(args):
    root = Path(args.folder).expanduser().resolve()
    found = 0
    for repo in find_repos(root, args.depth):
        found += 1
        status = git(repo, "status", "--porcelain")
        if status is None:
            print(f"{repo.name:30} could not read")
            continue
        notes = []
        if status:
            notes.append(f"{len(status.splitlines())} uncommitted")
        ahead = git(repo, "rev-list", "--count", "@{u}..HEAD")
        if ahead is None:
            notes.append("no upstream (not pushed?)")
        elif ahead != "0":
            notes.append(f"{ahead} unpushed")
        print(f"{repo.name:30} {', '.join(notes) or 'clean'}")
    if not found:
        print(f"No git repos found under {root}")
