#!/usr/bin/env python3
"""Install only the STINK.FM skills; no device or network access."""
import argparse
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAMES = ("stink-fm-foundation", "stink-fm-development", "stink-fm-device-safety")

def install(dest, *, copy=False, dry_run=False):
    dest = Path(dest).expanduser().resolve()
    pairs = [(ROOT / "skills" / name, dest / name) for name in NAMES]
    for source, target in pairs:
        if not (source / "SKILL.md").is_file():
            raise ValueError(f"Missing source: {source}")
        if target.exists() or target.is_symlink():
            if not copy and target.is_symlink() and target.resolve() == source.resolve():
                continue
            raise ValueError(f"Existing skill (not overwritten): {target}")
    created = []
    try:
        if not dry_run:
            dest.mkdir(parents=True, exist_ok=True)
        for source, target in pairs:
            if target.is_symlink() and target.resolve() == source.resolve():
                print(f"Already linked: {target}")
                continue
            print(f"{'Would ' if dry_run else ''}{'copy' if copy else 'link'}: {target} <- {source}")
            if dry_run:
                continue
            if copy:
                target.mkdir()  # exclusive; do not overwrite a concurrent install
                created.append(target)
                shutil.copytree(source, target, dirs_exist_ok=True)
            else:
                target.symlink_to(source, target_is_directory=True)
                created.append(target)
    except OSError:
        for target in reversed(created):
            if target.is_symlink():
                target.unlink()
            else:
                shutil.rmtree(target)
        raise

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--dest", type=Path)
    group.add_argument("--target", choices=("universal", "opencode"), default="universal")
    parser.add_argument("--copy", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    dest = args.dest or Path.home() / (".config/opencode/skills" if args.target == "opencode" else ".agents/skills")
    try:
        install(dest, copy=args.copy, dry_run=args.dry_run)
    except (ValueError, OSError) as exc:
        parser.exit(1, f"Install stopped: {exc}\n")

if __name__ == "__main__":
    main()
