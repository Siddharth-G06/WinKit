"""Find identical files that are wasting disk space (report only, never deletes)."""
import hashlib
import os
from collections import defaultdict
from pathlib import Path

IGNORE = {".git", "node_modules", "venv", ".venv", "__pycache__", "AppData"}


def add_args(p):
    p.add_argument("folder", nargs="?", default=str(Path.home() / "Downloads"))


def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(1 << 20):
            h.update(chunk)
    return h.hexdigest()


def run(args):
    by_size = defaultdict(list)
    for root, dirs, files in os.walk(Path(args.folder).expanduser()):
        dirs[:] = [d for d in dirs if d not in IGNORE]
        for name in files:
            path = Path(root) / name
            try:
                if not path.is_symlink() and path.stat().st_size:
                    by_size[path.stat().st_size].append(path)
            except OSError:
                pass
    wasted = 0
    for size, paths in sorted(by_size.items(), reverse=True):
        if len(paths) < 2:
            continue
        same = defaultdict(list)
        for p in paths:
            try:
                same[digest(p)].append(p)
            except OSError:
                pass
        for group in same.values():
            if len(group) > 1:
                wasted += size * (len(group) - 1)
                print(f"\n{size / 1e6:.2f} MB each:")
                for p in group:
                    print(f"  {p}")
    print(f"\nSpace you could free: {wasted / 1e6:.2f} MB")
