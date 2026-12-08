#!/usr/bin/env python3
"""Validate the distributable skill catalog without running bundled skill code."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import sys
from urllib.parse import unquote, urlsplit


class CatalogError(ValueError):
    """The distribution is incomplete or unsafe to copy."""


NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
HASH = re.compile(r"[0-9a-f]{64}\Z")
LINK = re.compile(r"\[[^\]\n]*\]\(([^)\n]+)\)")
GROUPS = {"animation", "seo", "support"}


def digest(path: Path) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            hasher.update(block)
    return hasher.hexdigest()


def safe_relative(value: object, label: str) -> PurePosixPath:
    if not isinstance(value, str) or not value or "\\" in value or "\x00" in value:
        raise CatalogError(f"{label}: expected a nonempty relative POSIX path")
    path = PurePosixPath(value)
    if path.is_absolute() or any(p in {"", ".", "..", ".git"} for p in value.split("/")) or ":" in value:
        raise CatalogError(f"{label}: absolute, traversal, and repository-internal paths are forbidden")
    return path


def file_inventory(directory: Path) -> dict[str, str]:
    if directory.is_symlink() or not directory.is_dir():
        raise CatalogError(f"Expected a real skill directory: {directory}")
    result = {}
    for path in sorted(directory.rglob("*")):
        if path.is_symlink():
            raise CatalogError(f"Symlinks are not supported: {path}")
        if path.is_dir():
            continue
        if not path.is_file():
            raise CatalogError(f"Unsupported file type: {path}")
        result[path.relative_to(directory).as_posix()] = digest(path)
    return result


def _scalar(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def frontmatter_check(path: Path, expected_name: str) -> None:
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeError as exc:
        raise CatalogError(f"{path}: SKILL.md must be UTF-8") from exc
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        raise CatalogError(f"{path}: missing YAML frontmatter")
    try:
        end = lines.index("---", 1)
    except ValueError as exc:
        raise CatalogError(f"{path}: frontmatter is not closed") from exc
    front = lines[1:end]
    names = [line.split(":", 1)[1].strip() for line in front if line.startswith("name:")]
    descriptions = [(i, line.split(":", 1)[1].strip()) for i, line in enumerate(front) if line.startswith("description:")]
    if len(names) != 1 or _scalar(names[0]) != expected_name:
        raise CatalogError(f"{path}: frontmatter name differs from catalog")
    if len(descriptions) != 1:
        raise CatalogError(f"{path}: one description field is required")
    index, description = descriptions[0]
    if description in {"|", "|-", "|+", ">", ">-", ">+"}:
        meaningful = any(line.startswith((" ", "\t")) and line.strip() for line in front[index + 1:])
    else:
        meaningful = bool(_scalar(description)) and description not in {"null", "~"}
    if not meaningful:
        raise CatalogError(f"{path}: description must contain text")


def resource_check(markdown: Path, root: Path) -> int:
    count = 0
    text = markdown.read_text(encoding="utf-8")
    for raw in LINK.findall(text):
        target = raw.strip()
        if target.startswith("<") and ">" in target:
            target = target[1:target.index(">")]
        else:
            target = re.split(r'\s+["\']', target, maxsplit=1)[0]
        parts = urlsplit(target)
        if parts.scheme or parts.netloc or not parts.path:
            continue
        relative = unquote(parts.path)
        if relative.startswith(("/", "\\")) or "\\" in relative:
            raise CatalogError(f"{markdown}: absolute resource link {target}")
        resolved = (markdown.parent / relative).resolve()
        if not resolved.is_relative_to(root):
            raise CatalogError(f"{markdown}: resource escapes the distribution: {target}")
        if not resolved.exists():
            raise CatalogError(f"{markdown}: missing local resource {target}")
        count += 1
    return count


def validate(root: Path) -> tuple[dict, dict]:
    root = root.expanduser().resolve()
    manifest = root / "catalog.json"
    if manifest.is_symlink() or not manifest.is_file():
        raise CatalogError("catalog.json is missing or is a symlink")
    try:
        catalog = json.loads(manifest.read_text(encoding="utf-8"))
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise CatalogError(f"Cannot read catalog.json: {exc}") from exc
    if not isinstance(catalog, dict) or type(catalog.get("schema_version")) is not int or catalog["schema_version"] != 1:
        raise CatalogError("Unsupported catalog schema_version; expected 1")
    if catalog.get("name") != "muse-dot-ai-skills":
        raise CatalogError("Unexpected catalog name")
    for key in ("version", "license"):
        if not isinstance(catalog.get(key), str) or not catalog[key].strip():
            raise CatalogError(f"Catalog {key} is required")
    groups = catalog.get("groups")
    if not isinstance(groups, dict) or set(groups) != GROUPS:
        raise CatalogError("Catalog groups must be animation, seo, and support")
    skills = catalog.get("skills")
    if not isinstance(skills, list) or not skills:
        raise CatalogError("Catalog must contain a nonempty skills array")
    skill_root = root / "skills"
    if skill_root.is_symlink() or not skill_root.is_dir():
        raise CatalogError("skills/ must be a real directory")
    seen = set()
    total_files = python_files = local_links = 0
    grouped = {key: [] for key in groups}
    for skill in skills:
        if not isinstance(skill, dict):
            raise CatalogError("Each skill entry must be an object")
        name = skill.get("name")
        if not isinstance(name, str) or len(name) > 64 or not NAME.fullmatch(name) or name in seen:
            raise CatalogError(f"Invalid or duplicate skill name: {name!r}")
        seen.add(name)
        for key in ("display_name", "description"):
            if not isinstance(skill.get(key), str) or not skill[key].strip():
                raise CatalogError(f"{name}: missing {key}")
        group = skill.get("group")
        if group not in groups:
            raise CatalogError(f"{name}: unknown group")
        grouped[group].append(name)
        relative = safe_relative(skill.get("path"), f"{name} path")
        if relative.as_posix() != f"skills/{name}":
            raise CatalogError(f"{name}: path must be skills/{name}")
        folder = root / relative
        files = skill.get("files")
        if not isinstance(files, list) or not files or type(skill.get("file_count")) is not int or skill["file_count"] != len(files):
            raise CatalogError(f"{name}: invalid files or file_count")
        expected = {}
        for item in files:
            if not isinstance(item, dict):
                raise CatalogError(f"{name}: invalid file entry")
            entry = safe_relative(item.get("path"), f"{name} file").as_posix()
            checksum = item.get("sha256")
            if entry in expected or not isinstance(checksum, str) or not HASH.fullmatch(checksum):
                raise CatalogError(f"{name}: duplicate file or invalid checksum for {entry}")
            expected[entry] = checksum
        if "SKILL.md" not in expected:
            raise CatalogError(f"{name}: SKILL.md is required")
        actual = file_inventory(folder)
        if actual != expected:
            missing = sorted(set(expected) - set(actual))
            extra = sorted(set(actual) - set(expected))
            changed = sorted(k for k in actual.keys() & expected.keys() if actual[k] != expected[k])
            raise CatalogError(f"{name}: file inventory mismatch; missing={missing}, extra={extra}, changed={changed}")
        frontmatter_check(folder / "SKILL.md", name)
        for filename in actual:
            path = folder / filename
            if path.suffix == ".py":
                try:
                    compile(path.read_bytes(), str(path), "exec")
                except (SyntaxError, ValueError) as exc:
                    raise CatalogError(f"{name}: Python syntax failure in {filename}: {exc}") from exc
                python_files += 1
            if path.suffix.lower() == ".md":
                local_links += resource_check(path, root)
        metadata = folder / "agents" / "openai.yaml"
        if metadata.exists():
            for line in metadata.read_text(encoding="utf-8").splitlines():
                match = re.match(r"\s*icon_(?:small|large):\s*(.+)$", line)
                if match:
                    icon = _scalar(match.group(1))
                    resource = (folder / icon).resolve()
                    if not resource.is_relative_to(folder.resolve()) or not resource.is_file():
                        raise CatalogError(f"{name}: missing or unsafe icon resource {icon}")
        total_files += len(actual)
    for group, details in groups.items():
        if not isinstance(details, dict) or not isinstance(details.get("description"), str) or not details["description"].strip():
            raise CatalogError(f"{group}: group description is required")
        members = details.get("skills")
        if not isinstance(members, list) or any(not isinstance(n, str) for n in members) or len(members) != len(set(members)) or set(members) != set(grouped[group]):
            raise CatalogError(f"{group}: group membership does not match skill entries")
    actual_folders = {p.name for p in skill_root.iterdir()}
    if actual_folders != seen:
        raise CatalogError("skills/ contains unlisted or missing entries")
    return catalog, {"valid": True, "version": catalog["version"], "skills": len(skills), "files": total_files,
                     "groups": {g: len(names) for g, names in grouped.items()},
                     "python_files_compiled": python_files, "local_resource_links_checked": local_links}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1], help="Distribution root (defaults to this checkout)")
    args = parser.parse_args(argv)
    _, report = validate(args.root)
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (CatalogError, OSError, UnicodeError, ValueError) as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        sys.exit(2)
