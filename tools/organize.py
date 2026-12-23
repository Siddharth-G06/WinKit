"""Sort a messy folder into subfolders by file type (preview first, undo anytime)."""
import json
import shutil
import time
from datetime import datetime
from pathlib import Path

import tools

CATEGORIES = {
    "Images": "jpg jpeg png gif webp bmp svg heic",
    "Documents": "pdf doc docx ppt pptx xls xlsx txt md csv",
    "Videos": "mp4 mkv mov avi webm",
    "Audio": "mp3 wav m4a flac",
    "Archives": "zip rar 7z tar gz",
    "Installers": "exe msi",
    "Code": "py ipynb java c cpp js ts html css json sql",
}
BY_EXT = {ext: name for name, exts in CATEGORIES.items() for ext in exts.split()}
SKIP = {"crdownload", "part", "tmp", "ini", "lnk"}


def add_args(p):
    p.add_argument("folder", nargs="?", default=str(Path.home() / "Downloads"))
    p.add_argument("--apply", action="store_true", help="actually move files")
    p.add_argument("--undo", action="store_true", help="reverse the last run")
    p.add_argument("--older-than", type=float, default=0, metavar="DAYS")


def free_name(path):
    n, candidate = 1, path
    while candidate.exists():
        candidate = path.with_name(f"{path.stem} ({n}){path.suffix}")
        n += 1
    return candidate


def undo():
    logs = sorted((tools.DATA_DIR / "undo").glob("*.json"))
    if not logs:
        print("Nothing to undo.")
        return
    left = []
    for src, dst in reversed(json.loads(logs[-1].read_text(encoding="utf-8"))):
        try:
            if Path(src).exists():
                raise OSError("a file with the old name exists")
            shutil.move(dst, src)
            print(f"restored {Path(src).name}")
        except OSError as e:
            left.insert(0, [src, dst])
            print(f"skipped  {Path(dst).name}: {e}")
    if left:
        logs[-1].write_text(json.dumps(left), encoding="utf-8")
    else:
        logs[-1].unlink()


def run(args):
    if args.undo:
        return undo()
    folder = Path(args.folder).expanduser().resolve()
    if not folder.is_dir():
        raise SystemExit(f"Not a folder: {folder}")
    cutoff = time.time() - args.older_than * 86400
    log_path = tools.DATA_DIR / "undo" / f"{datetime.now():%Y%m%d-%H%M%S-%f}.json"
    moves = []
    count = 0
    for f in sorted(folder.iterdir()):
        ext = f.suffix.lower().lstrip(".")
        if not f.is_file() or f.name.startswith(".") or ext in SKIP:
            continue
        if args.older_than and f.stat().st_mtime > cutoff:
            continue
        target = free_name(folder / BY_EXT.get(ext, "Other") / f.name)
        count += 1
        print(f"{f.name}  ->  {target.parent.name}/")
        if not args.apply:
            continue
        try:
            target.parent.mkdir(exist_ok=True)
            shutil.move(str(f), str(target))
        except OSError as e:
            print(f"  skipped (is it open?): {e}")
            continue
        moves.append([str(f), str(target)])
        log_path.parent.mkdir(parents=True, exist_ok=True)
        log_path.write_text(json.dumps(moves), encoding="utf-8")
    if args.apply:
        print(f"Moved {len(moves)} file(s).")
    else:
        print(f"Preview: {count} file(s) would move. Add --apply to do it.")
