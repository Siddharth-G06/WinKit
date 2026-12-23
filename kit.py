"""WinKit: small personal automations. Each file in tools/ is one command."""
import argparse
import importlib
import pkgutil
import sys

import tools


def main(argv=None):
    # Odd characters in file names must not crash redirected or scheduled runs.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    parser = argparse.ArgumentParser(prog="kit", description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for info in pkgutil.iter_modules(tools.__path__):
        mod = importlib.import_module(f"tools.{info.name}")
        cmd = sub.add_parser(info.name, help=mod.__doc__, description=mod.__doc__)
        mod.add_args(cmd)
        cmd.set_defaults(run=mod.run)
    args = parser.parse_args(argv)
    args.run(args)


if __name__ == "__main__":
    main()
