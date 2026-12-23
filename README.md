# WinKit

Small automations for my Windows laptop. Python 3.8+, no extra packages.

| Command | What it does |
|---|---|
| `kit organize` | Preview sorting Downloads by file type |
| `kit organize --apply` | Move the files |
| `kit organize --undo` | Put the last batch back |
| `kit dupes` | Find duplicate files (never deletes) |
| `kit repos` | Find uncommitted or unpushed git work |
| `kit start study` | Open your study sites, folders and apps |
| `kit note "idea"` | Save a timestamped note |

## Setup
1. Install Python (tick **Add to PATH**) and Git.
2. In Command Prompt, inside this folder: `kit --help`
   (In PowerShell, type `.\kit --help`.)

Settings and notes are stored in `%USERPROFILE%\.winkit`, outside this repo.

## Run organize every evening
In Command Prompt, using your real path:

    schtasks /Create /SC DAILY /ST 21:00 /TN "WinKit organize" /TR "\"C:\path\to\winkit\kit.bat\" organize --apply --older-than 1"

On a laptop, open Task Scheduler and check the task's power settings, and turn on
"Run task as soon as possible after a scheduled start is missed".

## Add your own command
Create `tools/yourname.py` with a docstring, `add_args(parser)` and `run(args)`.
It shows up in `kit --help` automatically.

