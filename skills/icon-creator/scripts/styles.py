#!/usr/bin/env python3
"""Manage Icon Creator design styles and Apple material presets."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil

ID = r"[a-z0-9]+(?:-[a-z0-9]+)*"
BUILTIN = Path(__file__).resolve().parents[1] / "styles"
USER = Path(os.getenv("XDG_CONFIG_HOME") or Path.home() / ".config") / "icon-creator" / "styles"


def valid(key):
    if not re.fullmatch(ID, key):
        raise ValueError(f"Invalid style ID: {key!r}. Use lowercase letters, digits and hyphens.")
    return key


def current():
    path = USER / "default.txt"
    return valid((path if path.is_file() else BUILTIN / "default.txt").read_text().strip())


def resolve(key=None):
    key = valid(current() if key is None else key)
    for root in (BUILTIN, USER):
        folder = root / key
        if (folder / "STYLE.md").is_file():
            return folder
    raise ValueError(f"Unknown style: {key}. Run styles.py list to see installed styles.")


def material(folder):
    path = folder / "apple.json"
    values = json.loads((BUILTIN / "_template" / "apple.json").read_text())
    if path.is_file():
        custom = json.loads(path.read_text())
        if not isinstance(custom, dict) or custom.keys() - values.keys():
            raise ValueError(f"Invalid Apple material fields in {path}")
        values.update(custom)
    for key in ("glass", "specular"):
        if type(values[key]) is not bool:
            raise ValueError(f"{key} must be a boolean in {path}")
    opacity = values["shadowOpacity"]
    if type(opacity) not in (int, float) or not 0 <= opacity <= 1:
        raise ValueError(f"shadowOpacity must be between 0 and 1 in {path}")
    for key in ("light", "dark"):
        if not isinstance(values[key], str) or not re.fullmatch(r"#[\da-fA-F]{6}(,#[\da-fA-F]{6})?", values[key]):
            raise ValueError(f"Invalid {key} background in {path}")
    return values


def create(key, base=None):
    target = USER / valid(key)
    if (BUILTIN / key).exists() or target.exists():
        raise ValueError(f"Style already exists: {key}")
    source = resolve(base) if base else BUILTIN / "_template"
    if not (source / "STYLE.md").is_file():
        raise ValueError(f"Missing STYLE.md in {source}")
    if source.is_symlink() or any(p.is_symlink() for p in source.rglob("*")):
        raise ValueError("Cannot copy linked assets")
    shutil.copytree(source, target)
    return target


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="command", required=True)
    actions.add_parser("list")
    for cmd in ("show", "default"):
        actions.add_parser(cmd).add_argument("id", nargs="?")
    new = actions.add_parser("create")
    new.add_argument("id")
    new.add_argument("--from", dest="base")
    args = parser.parse_args()
    try:
        if args.command == "list":
            names = {path.parent.name for root in (BUILTIN, USER) for path in root.glob("*/STYLE.md")
                     if re.fullmatch(ID, path.parent.name)}
            active = current()
            for key in sorted(names):
                print("*" if key == active else "-", key, resolve(key) / "STYLE.md")
        elif args.command == "create":
            print(create(args.id, args.base) / "STYLE.md")
        elif args.command == "show":
            path = resolve(args.id) / "STYLE.md"
            print(path)
            print(path.read_text())
        else:
            if args.id:
                folder = resolve(args.id)
                material(folder)
                USER.mkdir(parents=True, exist_ok=True)
                (USER / "default.txt").write_text(args.id + "\n")
            print(resolve().name)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
