"""Jot down a thought from the terminal; read or search it later."""
from datetime import datetime

import tools


def add_args(p):
    p.add_argument("text", nargs="*")
    p.add_argument("--find", metavar="WORD", help="search all notes")


def run(args):
    folder = tools.DATA_DIR / "notes"
    folder.mkdir(parents=True, exist_ok=True)
    today = folder / f"{datetime.now():%Y-%m-%d}.md"
    if args.find:
        for f in sorted(folder.glob("*.md")):
            for line in f.read_text(encoding="utf-8").splitlines():
                if args.find.lower() in line.lower():
                    print(f"{f.stem}  {line}")
    elif args.text:
        with open(today, "a", encoding="utf-8") as f:
            f.write(f"- {datetime.now():%H:%M} {' '.join(args.text)}\n")
        print("Saved.")
    else:
        print(today.read_text(encoding="utf-8") if today.exists() else "No notes today.")
