from pathlib import Path

# Personal data lives outside the repo, so it never gets committed by accident.
DATA_DIR = Path.home() / ".winkit"
