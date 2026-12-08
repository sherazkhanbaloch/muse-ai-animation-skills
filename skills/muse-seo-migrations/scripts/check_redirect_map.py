#!/usr/bin/env python3
"""Validate a permanent-migration CSV plan offline; never requests URLs."""
import argparse
import csv
import json
from pathlib import Path
import sys
from urllib.parse import urlsplit, urlunsplit


def csv_rows(path, required):
    with path.open(newline="", encoding="utf-8-sig") as stream:
        reader = csv.DictReader(stream)
        headers = reader.fieldnames or []
        if len(headers) != len(set(headers)):
            raise ValueError(f"Duplicate CSV column in {path.name}")
        missing = sorted(set(required) - set(headers))
        if missing:
            raise ValueError(f"Missing columns in {path.name}: {', '.join(missing)}")
        rows = list(reader)
        if any(None in row or any(v is None for v in row.values()) for row in rows):
            raise ValueError(f"Uneven CSV row in {path.name}")
        return rows


def url_key(value):
    if not value or value != value.strip() or any(c.isspace() or ord(c) < 32 for c in value) or "\\" in value:
        raise ValueError("Use a nonempty URL without whitespace, controls, or backslashes.")
    parts = urlsplit(value)
    port = parts.port
    if parts.scheme.lower() not in ("http", "https") or not parts.hostname:
        raise ValueError("Use an absolute HTTP(S) URL with a host.")
    if parts.username is not None or parts.password is not None or parts.fragment:
        raise ValueError("Credentials and fragments are unsupported in this migration-map profile.")
    host = parts.hostname.lower()
    netloc = f"[{host}]" if ":" in host else host
    if port is not None and (parts.scheme.lower(), port) not in (("http", 80), ("https", 443)):
        netloc += f":{port}"
    return urlunsplit((parts.scheme.lower(), netloc, parts.path or "/", parts.query, "")), host


def check(rows, inventory=None, allowed_hosts=None):
    errors, warnings, mapping = [], [], {}
    allowed_hosts = {h.lower() for h in (allowed_hosts or [])}

    def add(bucket, row, code, message):
        bucket.append({"row": row, "code": code, "message": message})

    if not rows:
        add(errors, None, "empty_map", "The map contains no URL rows.")
    for number, row in enumerate(rows, 2):
        try:
            old, _ = url_key(row["old_url"])
            new, host = url_key(row["new_url"]) if row["new_url"] else (None, None)
        except ValueError as exc:
            add(errors, number, "url", str(exc))
            continue
        if old in mapping:
            add(errors, number, "duplicate_source", f"Source repeats after scheme/host/default-port normalization: {old}")
            continue
        action, status = row["action"], row["status"]
        valid = True
        if action == "redirect":
            if status not in ("301", "308") or new is None:
                add(errors, number, "redirect_profile", "Permanent redirects need status 301/308 and a destination.")
                valid = False
            elif old == new:
                add(errors, number, "self_redirect", "Source and destination are the same URL.")
                valid = False
        elif action == "keep":
            if status != "200" or new != old:
                add(errors, number, "keep_profile", "Keep rows need status 200 and identical source/destination URLs.")
                valid = False
        elif action == "gone":
            if status not in ("404", "410") or new is not None:
                add(errors, number, "gone_profile", "Gone rows need status 404/410 and an empty destination.")
                valid = False
        else:
            add(errors, number, "action", "Use redirect, keep, or gone.")
            valid = False
        if host and allowed_hosts and host not in allowed_hosts:
            add(errors, number, "destination_host", f"Destination host is outside the allowlist: {host}")
        mapping[old] = {"new": new, "action": action, "row": number, "valid": valid}

    # Resolve the graph once; memoized suffixes avoid repeated long-chain traversal.
    resolved, reported_cycles = {}, set()
    for source in mapping:
        if source in resolved:
            continue
        path, position, current = [], {}, source
        while True:
            if current in resolved:
                depth, terminal, fault = resolved[current]
                break
            if current in position:
                cycle = tuple(sorted(path[position[current]:]))
                if cycle not in reported_cycles:
                    reported_cycles.add(cycle)
                    add(errors, mapping[current]["row"], "loop", "Redirect loop: " + " -> ".join(path[position[current]:] + [current]))
                depth, terminal, fault = 0, current, "loop"
                break
            record = mapping.get(current)
            if record is None:
                depth, terminal, fault = 0, current, None
                break
            if not record["valid"] or record["action"] != "redirect":
                depth, terminal, fault = 0, current, ("gone" if record["action"] == "gone" else "invalid" if not record["valid"] else None)
                break
            position[current] = len(path)
            path.append(current)
            current = record["new"]
        for node in reversed(path):
            depth += 1
            resolved[node] = (depth, terminal, fault)
        if not path:
            resolved[source] = (depth, terminal, fault)

    for source, record in mapping.items():
        if record["action"] != "redirect" or not record["valid"]:
            continue
        depth, terminal, fault = resolved.get(source, (0, None, None))
        if fault == "gone":
            add(errors, record["row"], "gone_destination", f"Redirect ends at a URL marked gone: {terminal}")
        elif fault == "invalid":
            add(errors, record["row"], "invalid_destination", "Redirect reaches a source row with invalid mapping data.")
        elif fault is None and depth > 1:
            add(warnings, record["row"], "chain", f"{depth} redirects reach {terminal}; prefer a direct relevant destination.")

    if inventory is not None:
        inventory_keys = set()
        for number, row in enumerate(inventory, 2):
            try:
                key, _ = url_key(row["url"])
                inventory_keys.add(key)
            except ValueError as exc:
                add(errors, number, "inventory_url", str(exc))
        for key in sorted(inventory_keys - set(mapping)):
            add(errors, None, "inventory_unmapped", f"Inventory URL has no explicit disposition: {key}")
    return {"tool": "muse-redirect-map-check", "scope": "offline permanent-migration plan", "rows": len(rows), "errors": errors, "warnings": warnings, "not_checked": ["live HTTP responses", "routing/regex implementation", "content relevance", "canonical/indexability", "search-engine processing"]}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("map", type=Path)
    parser.add_argument("--inventory", type=Path, help="Optional CSV with a url column")
    parser.add_argument("--allowed-host", action="append", default=[], help="Allowed destination hostname; repeat as needed")
    args = parser.parse_args(argv)
    try:
        rows = csv_rows(args.map, ("old_url", "new_url", "status", "action"))
        inventory = csv_rows(args.inventory, ("url",)) if args.inventory else None
        report = check(rows, inventory, args.allowed_host)
    except (OSError, UnicodeError, ValueError, csv.Error) as exc:
        print(json.dumps({"tool": "muse-redirect-map-check", "input_error": str(exc)}, ensure_ascii=False))
        return 2
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 1 if report["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
