"""Open everything you need for a task (sites, folders, apps) with one command."""
import json
import os
import shutil
import subprocess
import webbrowser

import tools

SAMPLE = {
    "study": {"urls": ["https://github.com", "https://leetcode.com"],
              "folders": ["~/Documents"], "apps": [["notepad"]]},
    "code": {"urls": ["https://github.com"], "folders": [], "apps": [["code"]]},
}


def add_args(p):
    p.add_argument("profile", nargs="?")


def run(args):
    path = tools.DATA_DIR / "start.json"
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(SAMPLE, indent=2), encoding="utf-8")
        print(f"Created {path}. Edit it to match your setup.")
    config = json.loads(path.read_text(encoding="utf-8-sig"))
    if args.profile not in config:
        print("Profiles:", ", ".join(config))
        return
    profile = config[args.profile]
    for url in profile.get("urls", []):
        webbrowser.open(url)
    for folder in profile.get("folders", []):
        try:
            os.startfile(os.path.expanduser(folder))
        except OSError as e:
            print(f"Could not open {folder}: {e}")
    for cmd in profile.get("apps", []):
        exe = shutil.which(cmd[0]) or cmd[0]
        try:
            subprocess.Popen([exe, *cmd[1:]])
        except OSError as e:
            print(f"Could not start {cmd[0]}: {e}")
