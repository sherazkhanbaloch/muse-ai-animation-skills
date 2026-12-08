#!/usr/bin/env python3
"""Copy verified skill folders to an explicit self-managed agent directory."""
from __future__ import annotations

import argparse
import contextlib
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile

sys.dont_write_bytecode = True
from validate_catalog import CatalogError, file_inventory, validate


class InstallError(ValueError):
    pass


def selection(catalog: dict, group: str | None, names: list[str] | None) -> list[dict]:
    by_name = {skill["name"]: skill for skill in catalog["skills"]}
    if names:
        unknown = sorted(set(names) - set(by_name))
        if unknown:
            raise InstallError(f"Unknown skills: {', '.join(unknown)}")
        wanted = set(names)
        return [by_name[name] for name in sorted(wanted)]
    group = group or "all"
    return [skill for skill in sorted(catalog["skills"], key=lambda s: s["name"]) if group == "all" or skill["group"] == group]


def destination_path(raw: Path, source_root: Path) -> Path:
    expanded = raw.expanduser()
    if ".." in expanded.parts:
        raise InstallError("Destination traversal components are not accepted; supply its direct path")
    absolute = expanded.absolute()
    if any(part.lower() == "remote-skills" for part in absolute.parts):
        raise InstallError("Managed remote-skills directories require the host's skill installation workflow; use an explicit self-managed destination")
    for path in (absolute, *absolute.parents):
        if path.is_symlink():
            raise InstallError(f"Destination uses a symlink: {path}")
    resolved = absolute.resolve()
    if resolved == source_root or resolved.is_relative_to(source_root):
        raise InstallError("Destination cannot be inside the source distribution")
    if resolved.exists() and not resolved.is_dir():
        raise InstallError("Destination exists and is not a directory")
    return resolved


def expected_files(skill: dict) -> dict[str, str]:
    return {entry["path"]: entry["sha256"] for entry in skill["files"]}


def preflight(destination: Path, chosen: list[dict]) -> tuple[list[dict], list[str]]:
    pending, unchanged = [], []
    for skill in chosen:
        target = destination / skill["name"]
        if target.is_symlink():
            raise InstallError(f"Refusing symlink destination: {target}")
        if target.exists():
            if not target.is_dir() or file_inventory(target) != expected_files(skill):
                raise InstallError(f"Existing skill differs: {target}. Move or back up the existing folder before installing; no files were overwritten")
            unchanged.append(skill["name"])
        else:
            pending.append(skill)
    return pending, unchanged


@contextlib.contextmanager
def install_lock(destination: Path):
    lock = destination / ".muse-dot-install.lock"
    try:
        descriptor = os.open(lock, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except FileExistsError as exc:
        raise InstallError("Another install lock exists. Confirm no installer is running before removing a stale .muse-dot-install.lock") from exc
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8") as handle:
            handle.write(json.dumps({"pid": os.getpid()}))
        yield
    finally:
        lock.unlink(missing_ok=True)


def install(root: Path, destination: Path, chosen: list[dict], dry_run: bool = False) -> dict:
    root = root.resolve()
    destination = destination_path(destination, root)
    pending, unchanged = preflight(destination, chosen)
    report = {"destination": str(destination), "selected": [s["name"] for s in chosen], "unchanged": unchanged,
              "installed": [], "would_install": [s["name"] for s in pending], "dry_run": dry_run}
    if dry_run or not pending:
        return report
    existed = destination.exists()
    destination.mkdir(parents=True, exist_ok=True)
    created: list[tuple[Path, dict, tuple[int, int]]] = []
    try:
        with install_lock(destination):
            pending, unchanged = preflight(destination, chosen)
            report["unchanged"] = unchanged
            with tempfile.TemporaryDirectory(prefix=".muse-dot-stage-", dir=destination) as stage_dir:
                stage = Path(stage_dir)
                for skill in pending:
                    staged = stage / skill["name"]
                    shutil.copytree(root / skill["path"], staged)
                    if file_inventory(staged) != expected_files(skill):
                        raise InstallError(f"Source changed while copying {skill['name']}; installation stopped")
                try:
                    for skill in pending:
                        target = destination / skill["name"]
                        target.mkdir(exist_ok=False)
                        stat = target.stat()
                        created.append((target, skill, (stat.st_dev, stat.st_ino)))
                        os.replace(stage / skill["name"], target)
                        stat = target.stat()
                        created[-1] = (target, skill, (stat.st_dev, stat.st_ino))
                        report["installed"].append(skill["name"])
                except Exception:
                    for target, skill, identity in reversed(created):
                        if target.is_symlink() or not target.is_dir():
                            continue
                        stat = target.stat()
                        if (stat.st_dev, stat.st_ino) != identity:
                            continue
                        actual = file_inventory(target)
                        if not actual or actual == expected_files(skill):
                            shutil.rmtree(target)
                    raise
        report["would_install"] = []
        return report
    finally:
        if not existed:
            with contextlib.suppress(OSError):
                destination.rmdir()


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1], help="Distribution root (defaults to this checkout)")
    parser.add_argument("--destination", type=Path, help="Required for copying or dry-run; never inferred from your home directory")
    filters = parser.add_mutually_exclusive_group()
    filters.add_argument("--group", choices=["all", "animation", "seo", "support"], help="Bundle to install; default all")
    filters.add_argument("--skill", action="append", help="One skill name; repeat to select several")
    parser.add_argument("--list", action="store_true", help="List selected skills without requiring a destination")
    parser.add_argument("--dry-run", action="store_true", help="Validate and show changes without creating files")
    args = parser.parse_args(argv)
    if not args.list and args.destination is None:
        parser.error("--destination is required for installation and dry-run")
    catalog, validation = validate(args.root)
    chosen = selection(catalog, args.group, args.skill)
    if args.list:
        report = {"version": catalog["version"], "selected": len(chosen),
                  "skills": [{key: skill[key] for key in ("name", "display_name", "group", "description")} for skill in chosen]}
    else:
        report = install(args.root.resolve(), args.destination, chosen, args.dry_run)
        report["version"] = catalog["version"]
        report["catalog_validated"] = validation["valid"]
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (CatalogError, InstallError, OSError, ValueError) as exc:
        print(f"Install failed: {exc}", file=sys.stderr)
        sys.exit(2)
