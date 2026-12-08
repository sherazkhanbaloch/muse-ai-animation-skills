#!/usr/bin/env python3
"""Durable, offline campaign queue; does not fetch, publish, send, or grant authority."""
from __future__ import annotations

import argparse
import contextlib
import csv
import hashlib
from html.parser import HTMLParser
import io
import json
import os
from pathlib import Path
import re
import sys
import tempfile
from datetime import datetime, timezone
from urllib.parse import urljoin, urlsplit, urlunsplit

VERSION = 1
STATE_FILE = "campaign.json"
STATES = {"queued", "ready", "in_progress", "submitted", "awaiting_moderation",
          "live_unverified", "verified", "blocked", "skipped", "rejected", "uncertain", "lost"}
OUTCOMES = STATES - {"ready", "in_progress", "verified", "lost"}
ACTIONS = {"account_create", "profile_create", "profile_update", "listing_submit",
           "listing_update", "resource_submit", "editorial_submit", "community_contribution",
           "outreach_send", "link_reclamation", "placement_update"}
SEND_ACTIONS = {"outreach_send", "link_reclamation"}
ALIASES = {
    "opportunity_url": ["opportunity_url", "source_url", "submission_url", "website", "url"],
    "target_url": ["target_url", "landing_page", "destination_url"],
    "anchor_text": ["anchor_text", "anchor"],
    "category": ["category", "opportunity_type", "type"],
    "recipient": ["recipient", "contact_email", "email"],
    "account_ref": ["account_ref", "account_reference"],
    "notes": ["notes", "instructions", "note"],
}
SECRET_HEADER = re.compile(r"(?:^token$|password|passwd|secret|api_?key|access_?token|refresh_?token|auth_?token|bearer_?token|"
                           r"authorization_?header|cookies?|session_?token|credentials?)", re.I)
MAX_BYTES = 25 * 1024 * 1024
MAX_ROWS = 100000


class CampaignError(Exception):
    pass


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def encoded(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def require_text(value, label):
    if not isinstance(value, str) or not value.strip():
        raise CampaignError(f"{label} must be nonempty text")
    return value.strip()


def stamp(value):
    require_text(value, "Timestamp")
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        raise CampaignError("Timestamp must be ISO 8601 with timezone") from None
    if parsed.tzinfo is None:
        raise CampaignError("Timestamp must include a timezone")
    return parsed.isoformat(timespec="seconds")


def url(value):
    require_text(value, "URL")
    value = value.strip()
    if any(ord(c) <= 32 or ord(c) == 127 for c in value) or "\\" in value:
        raise CampaignError("URL contains whitespace, control characters, or ambiguous backslashes")
    try:
        p = urlsplit(value)
        if p.scheme.lower() not in {"http", "https"} or not p.hostname:
            raise ValueError()
        if p.username is not None or p.password is not None:
            raise CampaignError("URLs with embedded credentials are not accepted")
        host = p.hostname.encode("idna").decode("ascii").lower()
        port = p.port
    except (ValueError, UnicodeError):
        raise CampaignError("URL must be an absolute http(s) URL with a valid hostname and port") from None
    if ":" in host:
        host = f"[{host}]"
    if port and not (p.scheme.lower() == "https" and port == 443 or p.scheme.lower() == "http" and port == 80):
        host += f":{port}"
    return urlunsplit((p.scheme.lower(), host, p.path or "/", p.query, ""))


def header(value):
    return re.sub(r"[^a-z0-9]+", "_", str(value).strip().lower()).strip("_")


def small_file(path):
    path = Path(path)
    if not path.is_file():
        raise CampaignError(f"File not found: {path}")
    if path.stat().st_size > MAX_BYTES:
        raise CampaignError(f"File exceeds {MAX_BYTES // 1024 // 1024} MiB limit: {path.name}")
    return path.read_bytes()


def json_file(path):
    try:
        return json.loads(small_file(path).decode("utf-8-sig"))
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise CampaignError(f"Invalid UTF-8 JSON in {Path(path).name}: {exc}") from None


def mapping_from(path):
    if not path:
        return {}
    mapping = json_file(path)
    if not isinstance(mapping, dict) or any(k not in ALIASES or not isinstance(v, str) for k, v in mapping.items()):
        raise CampaignError("Column map must be an object mapping canonical field names to input header names")
    if any(SECRET_HEADER.search(header(v)) for v in mapping.values()):
        raise CampaignError("A secret-bearing column cannot be mapped to an operational field")
    return {k: header(v) for k, v in mapping.items()}


def cell_text(value):
    if value is None:
        return ""
    if isinstance(value, (dict, list)):
        return json.dumps(value, ensure_ascii=False, sort_keys=True)
    return str(value).strip()


def read_rows(path, sheet, mapping):
    path = Path(path)
    blob = small_file(path)
    ext = path.suffix.lower()
    row_numbers = None
    if ext in {".csv", ".tsv"}:
        try:
            reader = csv.DictReader(io.StringIO(blob.decode("utf-8-sig")), delimiter="\t" if ext == ".tsv" else ",", strict=True)
            if not reader.fieldnames:
                raise CampaignError("Input has no header row")
            if len(set(header(k) for k in reader.fieldnames)) != len(reader.fieldnames):
                raise CampaignError("Input has duplicate or equivalent header names")
            rows = list(reader)
        except (UnicodeError, csv.Error) as exc:
            raise CampaignError(f"Invalid delimited UTF-8 input: {exc}") from None
    elif ext == ".json":
        data = json_file(path)
        rows = data.get("opportunities") if isinstance(data, dict) else data
        if not isinstance(rows, list):
            raise CampaignError("JSON input must be an array of objects or an object with an opportunities array")
    elif ext == ".xlsx":
        try:
            import openpyxl
        except ImportError:
            raise CampaignError("XLSX needs openpyxl; export the sheet as UTF-8 CSV or install it through an approved environment workflow") from None
        try:
            book = openpyxl.load_workbook(path, read_only=True, data_only=False)
            if sheet and sheet not in book.sheetnames:
                raise CampaignError(f"Worksheet not found: {sheet}")
            if not sheet and len(book.sheetnames) != 1:
                raise CampaignError("Workbook has multiple sheets; select one with --sheet")
            ws = book[sheet or book.sheetnames[0]]
            iterator = ws.iter_rows()
            first = next(iterator, None)
            if not first:
                raise CampaignError("Worksheet is empty")
            names = [cell_text(c.value) for c in first]
            if any(not n for n in names) or len(set(header(k) for k in names)) != len(names):
                raise CampaignError("Worksheet has blank or duplicate header names")
            action_headers = {v for aliases in ALIASES.values() for v in aliases} | set(mapping.values())
            rows = []
            row_numbers = []
            for number, cells in enumerate(iterator, start=2):
                if all(c.value is None for c in cells):
                    continue
                for name, c in zip(names, cells):
                    if c.data_type == "f" and header(name) in action_headers:
                        raise CampaignError(f"Row {number}: formula in an action field; replace it with a literal reviewed value")
                rows.append(dict(zip(names, [c.value for c in cells])))
                row_numbers.append(number)
                if len(rows) > MAX_ROWS:
                    raise CampaignError("Input exceeds row limit")
        except CampaignError:
            raise
        except Exception as exc:
            raise CampaignError(f"Cannot read workbook: {type(exc).__name__}") from None
        finally:
            if "book" in locals():
                book.close()
    else:
        raise CampaignError("Use .csv, .tsv, .json, or .xlsx input")
    if len(rows) > MAX_ROWS:
        raise CampaignError("Input exceeds row limit")
    if not rows:
        raise CampaignError("Input contains no opportunity rows")
    normalized = []
    row_numbers = row_numbers or list(range(2 if ext != ".json" else 1, len(rows) + (2 if ext != ".json" else 1)))
    for number, raw in zip(row_numbers, rows):
        if not isinstance(raw, dict) or None in raw:
            raise CampaignError(f"Row {number}: expected an object or the same number of cells as headers")
        if len(set(header(k) for k in raw)) != len(raw):
            raise CampaignError(f"Row {number}: duplicate or equivalent field names")
        cells = {header(k): cell_text(v) for k, v in raw.items()}
        if all(not v for v in cells.values()):
            continue
        if "backlink_url" in cells and "opportunity_url" not in mapping and not any(cells.get(k) for k in ALIASES["opportunity_url"]):
            raise CampaignError(f"Row {number}: backlink_url may mean a live placement or a submission destination; supply an explicit --map")
        values = {}
        for field, aliases in ALIASES.items():
            candidates = [mapping[field]] if field in mapping else aliases
            if field in mapping and mapping[field] not in cells:
                raise CampaignError(f"Row {number}: mapped column for {field} does not exist")
            populated = list(dict.fromkeys(cells[k] for k in candidates if cells.get(k)))
            if len(populated) > 1:
                raise CampaignError(f"Row {number}: conflicting aliases for {field}; choose a column with --map")
            values[field] = populated[0] if populated else ""
        if not values["opportunity_url"]:
            raise CampaignError(f"Row {number}: missing opportunity_url")
        try:
            values["opportunity_url"] = url(values["opportunity_url"])
            if values["target_url"]:
                values["target_url"] = url(values["target_url"])
        except CampaignError as exc:
            raise CampaignError(f"Row {number}: {exc}") from None
        redacted = [k for k in cells if SECRET_HEADER.search(k)]
        raw_safe = {str(k): "[REDACTED]" if SECRET_HEADER.search(header(k)) else cell_text(v) for k, v in raw.items()}
        normalized.append({"row_number": number, "fields": values, "untrusted_original": raw_safe, "redacted_fields": redacted})
    if not normalized:
        raise CampaignError("Input contains no nonblank opportunity rows")
    return normalized, sha(blob)


def event(state, kind, **data):
    state["events"].append({"sequence": len(state["events"]) + 1, "at": now(), "kind": kind, **data})
    state["updated_at"] = now()


def validate_state(state):
    if not isinstance(state, dict) or state.get("schema_version") != VERSION:
        raise CampaignError(f"Unsupported or missing campaign schema_version; expected {VERSION}")
    for key in ("campaign_id", "created_at", "updated_at", "site_url"):
        require_text(state.get(key), key)
    stamp(state["created_at"])
    stamp(state["updated_at"])
    url(state["site_url"])
    for key in ("sources", "opportunities", "suppressions", "events"):
        if not isinstance(state.get(key), list):
            raise CampaignError(f"Campaign {key} must be a list")
    ids = set()
    for row in state["opportunities"]:
        if not isinstance(row, dict) or not isinstance(row.get("id"), str) or row["id"] in ids:
            raise CampaignError("Duplicate or invalid opportunity ID")
        ids.add(row["id"])
        if row.get("status") not in STATES:
            raise CampaignError(f"Invalid status for {row['id']}")
        for key in ("opportunity_url", "target_url"):
            url(row.get(key))
        for key in ("provenance", "attempts", "verification_history"):
            if not isinstance(row.get(key), list):
                raise CampaignError(f"{row['id']} has invalid {key}")
        tokens = set()
        for attempt in row["attempts"]:
            if not isinstance(attempt, dict) or not attempt.get("token") or attempt["token"] in tokens:
                raise CampaignError(f"{row['id']} has duplicate or invalid attempt tokens")
            tokens.add(attempt["token"])
            if attempt.get("action") not in ACTIONS or not re.fullmatch(r"[0-9a-f]{64}", attempt.get("artifact_sha256", "")):
                raise CampaignError(f"{row['id']} has invalid action artifact metadata")
            stamp(attempt.get("prepared_at"))
            if "began_at" in attempt:
                stamp(attempt["began_at"])
            if not isinstance(attempt.get("history"), list) or any(not isinstance(c, dict) for c in attempt["history"]):
                raise CampaignError(f"{row['id']} has invalid action history")
            for change in attempt["history"]:
                stamp(change.get("at"))
        for observation in row["verification_history"]:
            if not isinstance(observation, dict):
                raise CampaignError(f"{row['id']} has invalid verification history")
            stamp(observation.get("captured_at"))
            stamp(observation.get("recorded_at"))
            url(observation.get("page_url"))
            url(observation.get("target_url"))
            if observation.get("result") == "match" and (observation.get("http_status") != 200 or observation.get("public") is not True
                                                        or observation.get("evidence_type") != "static_html_verified" or not observation.get("matches")):
                raise CampaignError(f"{row['id']} has an invalid successful verification")
        if row["status"] in {"ready", "in_progress"} and not row["attempts"]:
            raise CampaignError(f"{row['id']} has no action attempt")
        if row["status"] == "verified" and not any(v.get("result") == "match" and v.get("public") is True and v.get("http_status") == 200 for v in row["verification_history"]):
            raise CampaignError(f"{row['id']} has no public matching verification record")
    for index, item in enumerate(state["events"], 1):
        if not isinstance(item, dict) or item.get("sequence") != index:
            raise CampaignError("Campaign event sequence is invalid")
        stamp(item.get("at"))
    return state


def load_state(directory):
    return validate_state(json_file(Path(directory) / STATE_FILE))


def atomic_write(path, blob):
    path = Path(path)
    fd, tmp = tempfile.mkstemp(prefix=".campaign-write-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(blob)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)


def state_bytes(state):
    blob = json.dumps(state, indent=2, ensure_ascii=False).encode("utf-8") + b"\n"
    if len(blob) > MAX_BYTES:
        raise CampaignError("Campaign state would exceed 25 MiB; split the campaign into smaller batches")
    return blob


@contextlib.contextmanager
def lock(directory, create=False):
    directory = Path(directory)
    if create:
        directory.mkdir(parents=True, exist_ok=True)
    if not directory.is_dir():
        raise CampaignError("Campaign directory does not exist; initialize it first")
    lockpath = directory / ".campaign.lock"
    try:
        descriptor = os.open(lockpath, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError:
        raise CampaignError("Campaign is locked. Check for a running writer before manually removing a stale .campaign.lock") from None
    try:
        with os.fdopen(descriptor, "w") as handle:
            handle.write(json.dumps({"pid": os.getpid(), "created_at": now()}))
        yield directory
    finally:
        lockpath.unlink(missing_ok=True)


@contextlib.contextmanager
def transaction(directory):
    with lock(directory) as root:
        state = load_state(root)
        yield state, root
        validate_state(state)
        atomic_write(root / STATE_FILE, state_bytes(state))


def find_row(state, identifier):
    for row in state["opportunities"]:
        if row["id"] == identifier:
            return row
    raise CampaignError(f"Unknown opportunity ID: {identifier}")


def import_rows(state, path, sheet, mapping):
    records, digest = read_rows(path, sheet, mapping)
    import_key = sha(encoded({"sha256": digest, "sheet": sheet, "map": mapping}))
    if any(s["import_key"] == import_key for s in state["sources"]):
        return {"imported": 0, "duplicates": 0, "already_imported": True}
    source_id = "src_" + import_key[:16]
    source = {"source_id": source_id, "import_key": import_key, "filename": Path(path).name,
              "sha256": digest, "sheet": sheet, "column_map": mapping, "imported_at": now(), "row_count": len(records)}
    index = {(r["opportunity_url"], r["target_url"]): r for r in state["opportunities"]}
    added = duplicates = 0
    for record in records:
        fields = record["fields"]
        fields["target_url"] = fields["target_url"] or state["site_url"]
        pair = (fields["opportunity_url"], fields["target_url"])
        provenance = {"source_id": source_id, "row_number": record["row_number"],
                      "untrusted_original": record["untrusted_original"], "redacted_fields": record["redacted_fields"]}
        if pair in index:
            index[pair]["provenance"].append(provenance)
            duplicates += 1
            continue
        row = {"id": "opp_" + sha(encoded(pair))[:16], **fields, "status": "queued",
               "provenance": [provenance], "attempts": [], "verification_history": [], "created_at": now(), "updated_at": now()}
        state["opportunities"].append(row)
        index[pair] = row
        added += 1
    state["sources"].append(source)
    event(state, "import", source_id=source_id, added=added, duplicates=duplicates)
    return {"imported": added, "duplicates": duplicates, "already_imported": False, "source_id": source_id}


def snapshot(root, blob, suffix):
    digest = sha(blob)
    suffix = suffix if re.fullmatch(r"\.[a-zA-Z0-9]{1,8}", suffix) else ".bin"
    relative = Path("artifacts") / (digest + suffix)
    target = root / relative
    target.parent.mkdir(exist_ok=True)
    if target.parent.is_symlink():
        raise CampaignError("Artifacts directory cannot be a symlink")
    if target.exists():
        if target.is_symlink() or sha(target.read_bytes()) != digest:
            raise CampaignError("Stored artifact hash mismatch or unsafe symlink")
    else:
        atomic_write(target, blob)
    return relative.as_posix(), digest


def artifact_path(root, item):
    relative = item.get("artifact", "")
    expected = item.get("artifact_sha256") or item.get("sha256")
    if not isinstance(expected, str) or not re.fullmatch(r"[0-9a-f]{64}", expected):
        raise CampaignError("Invalid stored artifact hash")
    if not isinstance(relative, str) or not re.fullmatch(r"artifacts/[0-9a-f]{64}\.[a-zA-Z0-9]{1,8}", relative):
        raise CampaignError("Unsafe stored artifact path")
    if Path(relative).stem != expected:
        raise CampaignError("Stored artifact filename does not match its hash")
    result = Path(root) / relative
    if result.parent.is_symlink() or result.is_symlink():
        raise CampaignError("Stored artifacts cannot use symlinks")
    return result


def suppressed(state, recipient):
    return any(s["recipient"] == recipient.strip().lower() for s in state["suppressions"])


def prepare(state, root, args):
    row = find_row(state, args.id)
    authority = require_text(args.authorization_ref, "authorization-ref")
    if authority.lower() in {"draft", "draft-only", "none", "pending", "unapproved"}:
        raise CampaignError("Keep drafts outside prepare until actual campaign authorization is recorded")
    recipient = (args.recipient or row.get("recipient") or "").strip().lower()
    if args.action in SEND_ACTIONS and not recipient:
        raise CampaignError("This action needs --recipient for suppression and deduplication")
    if recipient and suppressed(state, recipient):
        raise CampaignError("Recipient is suppressed; do not prepare or send this action")
    blob = small_file(args.artifact)
    operation_key = sha(encoded({"row_id": row["id"], "action": args.action, "artifact": sha(blob), "recipient": recipient}))
    if row["status"] == "ready" and row["attempts"][-1]["operation_key"] == operation_key:
        return {"id": row["id"], "token": row["attempts"][-1]["token"], "already_prepared": True}
    if row["status"] != "queued":
        raise CampaignError(f"Cannot prepare from {row['status']}; reconcile existing actions before a new attempt")
    for previous in row["attempts"]:
        if previous["operation_key"] == operation_key and not previous.get("retry_after_reconciliation"):
            raise CampaignError("Identical operation already exists; inspect its result before any retry")
    artifact, digest = snapshot(root, blob, Path(args.artifact).suffix)
    token = "act_" + sha(encoded({"campaign": state["campaign_id"], "operation_key": operation_key, "attempt": len(row["attempts"]) + 1}))[:24]
    row["attempts"].append({"token": token, "operation_key": operation_key, "action": args.action, "recipient": recipient,
                            "artifact": artifact, "artifact_sha256": digest, "authorization_ref": authority,
                            "prepared_at": now(), "status": "ready", "history": []})
    row["status"] = "ready"
    row["updated_at"] = now()
    event(state, "prepare", row_id=row["id"], token=token)
    return {"id": row["id"], "token": token, "artifact": artifact, "artifact_sha256": digest, "already_prepared": False}


def begin(state, root, args):
    row = find_row(state, args.id)
    if row["status"] != "ready" or not row["attempts"] or row["attempts"][-1]["token"] != args.token:
        raise CampaignError("Begin requires the matching token of a ready action; do not replay an in-progress or completed action")
    attempt = row["attempts"][-1]
    if attempt["recipient"] and suppressed(state, attempt["recipient"]):
        raise CampaignError("Recipient was suppressed after preparation; do not send")
    artifact = artifact_path(root, attempt)
    if artifact.is_symlink() or not artifact.is_file() or sha(artifact.read_bytes()) != attempt["artifact_sha256"]:
        raise CampaignError("Action artifact is missing or changed; do not execute")
    row["status"] = attempt["status"] = "in_progress"
    row["updated_at"] = attempt["began_at"] = now()
    event(state, "begin", row_id=row["id"], token=args.token)
    return {"id": row["id"], "token": args.token, "status": "in_progress", "next": "Perform the authorized tool action once, then record its actual result"}


def record(state, args):
    row = find_row(state, args.id)
    evidence = require_text(args.evidence, "evidence")
    old = row["status"]
    attempt = row["attempts"][-1] if row["attempts"] else None
    if args.no_effect and (not args.reconcile or args.status != "queued"):
        raise CampaignError("--no-effect requires --reconcile --status queued and evidence that retrying cannot duplicate a prior effect")
    if old == "in_progress" and (not args.token or args.token != attempt["token"]):
        raise CampaignError("Recording an in-progress action requires its matching --token")
    if args.token and (not attempt or args.token != attempt["token"]):
        raise CampaignError("Action token does not match the latest attempt")
    if args.status == "queued":
        if not args.reconcile:
            raise CampaignError("Returning to queued needs --reconcile and evidence of observed state before retry")
        if attempt and args.no_effect:
            attempt["retry_after_reconciliation"] = {"at": now(), "evidence": evidence}
    elif args.status in {"submitted", "awaiting_moderation", "live_unverified", "uncertain"}:
        if old != "in_progress" and not args.reconcile:
            raise CampaignError("Submission outcomes require an in-progress action or explicit observed-state --reconcile")
    elif old in {"in_progress", "uncertain", "submitted", "awaiting_moderation", "live_unverified", "verified", "lost"} and not args.reconcile:
        raise CampaignError("Changing unresolved or observed placement state requires --reconcile and evidence")
    detail = {"at": now(), "from": old, "to": args.status, "evidence": evidence, "reason": args.reason or "", "reconciled": args.reconcile,
              "no_effect_confirmed": args.no_effect}
    if args.placement_url:
        detail["placement_url"] = url(args.placement_url)
        row["placement_url"] = detail["placement_url"]
    if attempt:
        attempt["history"].append(detail)
        if args.status != "queued":
            attempt["status"] = args.status
    row["status"] = args.status
    row["updated_at"] = now()
    event(state, "record", row_id=row["id"], **detail)
    return {"id": row["id"], "status": row["status"]}


class Links(HTMLParser):
    """Parse anchors only; ignore inert template content and script/style text."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.current = None
        self.base = None
        self.seen_base = False
        self.inert = []
        self.robots = []

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        if self.inert:
            if tag in {"script", "style", "template"}:
                self.inert.append(tag)
            return
        if tag in {"script", "style", "template"}:
            self.inert.append(tag)
            return
        values = {}
        for key, value in attrs:
            values.setdefault(key.lower(), value or "")
        if tag == "base" and "href" in values and not self.seen_base:
            self.seen_base = True
            self.base = values["href"]
        if tag == "meta" and values.get("name", "").lower() in {"robots", "googlebot", "bingbot"}:
            self.robots.append({"name": values.get("name", "").lower(), "content": values.get("content", "")})
        if tag == "a":
            if self.current is not None:
                self.links.append(self.current)
            self.current = {"href": values.get("href"), "rel": sorted({v for v in re.split(r"[\s,]+", values.get("rel", "").lower()) if v}), "anchor_text": ""}
        if self.current is not None and tag == "img" and values.get("alt"):
            self.current["anchor_text"] += values["alt"]

    def handle_endtag(self, tag):
        if self.inert:
            if tag == self.inert[-1]:
                self.inert.pop()
            return
        if tag == "a" and self.current is not None:
            self.links.append(self.current)
            self.current = None

    def handle_data(self, data):
        if not self.inert and self.current is not None:
            self.current["anchor_text"] += data

    def finish(self):
        self.close()
        if self.current is not None:
            self.links.append(self.current)
            self.current = None


def verify(state, root, args):
    row = find_row(state, args.id)
    if not args.public:
        raise CampaignError("Verification needs --public to attest that the supplied capture was obtained without authentication; private previews are live_unverified")
    captured = stamp(args.captured_at)
    page = url(args.page_url)
    source = require_text(args.evidence_source, "evidence-source")
    blob = small_file(args.html)
    try:
        content = blob.decode("utf-8-sig")
    except UnicodeError:
        raise CampaignError("HTML capture must be UTF-8; preserve the original and convert a copy") from None
    parser = Links()
    parser.feed(content)
    parser.finish()
    base = page
    if parser.base is not None:
        try:
            base = url(urljoin(page, parser.base))
        except CampaignError:
            pass
    matches = []
    for link in parser.links:
        if link["href"] is None or not link["href"].strip():
            continue
        try:
            resolved = url(urljoin(base, link["href"]))
        except (CampaignError, ValueError):
            continue
        if resolved == row["target_url"]:
            matches.append({**link, "resolved_url": resolved, "anchor_text": " ".join(link["anchor_text"].split()),
                            "qualification": sorted(set(link["rel"]) & {"nofollow", "ugc", "sponsored"})})
    artifact, digest = snapshot(root, blob, ".html")
    result = "match" if matches else "no_match"
    robots_tokens = {s for meta in parser.robots for s in re.split(r"[\s,]+", meta["content"].lower())}
    observation = {"verification_id": "ver_" + sha(encoded({"row": row["id"], "page": page, "captured": captured, "sha": digest,
                                                          "http_status": args.http_status, "mark_lost": args.mark_lost}))[:20],
                   "result": result, "evidence_type": "static_html_verified" if matches else "static_html_no_match", "public": True,
                   "page_url": page, "target_url": row["target_url"], "captured_at": captured, "recorded_at": now(), "evidence_source": source,
                   "artifact": artifact, "sha256": digest, "matches": matches, "meta_robots": parser.robots,
                   "meta_noindex_observed": bool({"noindex", "none"} & robots_tokens),
                   "http_status": args.http_status, "http_headers_checked": False, "robots_txt_checked": False,
                   "indexing_status": "unknown", "mark_lost_requested": args.mark_lost,
                   "limitations": "Offline parsing of operator-supplied HTML; does not fetch, authenticate freshness, evaluate rendering/visibility, follow redirects, or prove crawling/indexing/ranking value"}
    if any(v["verification_id"] == observation["verification_id"] for v in row["verification_history"]):
        return {"id": row["id"], "result": result, "already_recorded": True, "status": row["status"]}
    row["verification_history"].append(observation)
    if matches:
        if args.http_status != 200:
            row["status"] = "live_unverified"
            observation["result"] = "match_non_200"
            observation["evidence_type"] = "static_html_match_non_200"
        else:
            row["status"] = "verified"
            row["placement_url"] = page
    elif args.mark_lost:
        if not any(v.get("result") == "match" and v.get("page_url") == page for v in row["verification_history"][:-1]):
            raise CampaignError("--mark-lost needs an earlier verified match on the same public page")
        if args.http_status not in {200, 404, 410}:
            raise CampaignError("--mark-lost needs a confirmed 200, 404, or 410 capture; transient errors are unknown")
        row["status"] = "lost"
    row["updated_at"] = now()
    event(state, "verify", row_id=row["id"], verification_id=observation["verification_id"], result=observation["result"], status=row["status"])
    return {"id": row["id"], "result": observation["result"], "status": row["status"], "verification": observation}


def safe_csv(value):
    value = str(value if value is not None else "")
    stripped = value.lstrip(" \t\r\n")
    if stripped.startswith(("=", "+", "-", "@")) or value.startswith(("\t", "\r", "\n")):
        return "'" + value
    return value


def report(state, output):
    counts = {status: sum(r["status"] == status for r in state["opportunities"]) for status in sorted(STATES)}
    rows = [{"id": r["id"], "opportunity_url": r["opportunity_url"], "target_url": r["target_url"],
             "anchor_text": r["anchor_text"], "category": r["category"], "status": r["status"],
             "placement_url": r.get("placement_url", ""), "attempts": len(r["attempts"]),
             "latest_verification_result": r["verification_history"][-1]["result"] if r["verification_history"] else "",
             "latest_capture_at": r["verification_history"][-1]["captured_at"] if r["verification_history"] else ""}
            for r in state["opportunities"]]
    if output:
        destination = Path(output)
        if destination.exists():
            raise CampaignError("Report output already exists; choose a new filename")
        stream = io.StringIO(newline="")
        fields = list(rows[0]) if rows else ["id", "opportunity_url", "target_url", "status"]
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows({k: safe_csv(v) for k, v in r.items()} for r in rows)
        with destination.open("x", encoding="utf-8", newline="") as handle:
            handle.write(stream.getvalue())
    return {"campaign_id": state["campaign_id"], "opportunities": len(rows), "counts": counts,
            "sources": len(state["sources"]), "suppressed_recipients": len(state["suppressions"]),
            "verification_basis": "Operator-supplied public HTML captures; inspect capture times and latest verification results",
            "csv": str(output) if output else None, "rows": rows}


def parser():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="command", required=True)
    for name in ("init", "import"):
        s = sub.add_parser(name)
        s.add_argument("directory")
        s.add_argument("--file", required=True)
        s.add_argument("--map", dest="column_map")
        s.add_argument("--sheet")
        if name == "init":
            s.add_argument("--site", required=True)
            s.add_argument("--campaign-id", default="link-campaign")
    s = sub.add_parser("list")
    s.add_argument("directory")
    s.add_argument("--status", choices=sorted(STATES))
    s = sub.add_parser("prepare")
    s.add_argument("directory")
    s.add_argument("--id", required=True)
    s.add_argument("--action", required=True, choices=sorted(ACTIONS))
    s.add_argument("--artifact", required=True)
    s.add_argument("--authorization-ref", required=True)
    s.add_argument("--recipient")
    s = sub.add_parser("begin")
    s.add_argument("directory")
    s.add_argument("--id", required=True)
    s.add_argument("--token", required=True)
    s = sub.add_parser("record")
    s.add_argument("directory")
    s.add_argument("--id", required=True)
    s.add_argument("--status", required=True, choices=sorted(OUTCOMES))
    s.add_argument("--evidence", required=True)
    s.add_argument("--reason")
    s.add_argument("--placement-url")
    s.add_argument("--token")
    s.add_argument("--reconcile", action="store_true")
    s.add_argument("--no-effect", action="store_true")
    s = sub.add_parser("verify")
    s.add_argument("directory")
    s.add_argument("--id", required=True)
    s.add_argument("--html", required=True)
    s.add_argument("--page-url", required=True)
    s.add_argument("--captured-at", required=True)
    s.add_argument("--evidence-source", required=True)
    s.add_argument("--public", action="store_true")
    s.add_argument("--http-status", type=int, required=True)
    s.add_argument("--mark-lost", action="store_true")
    s = sub.add_parser("suppress")
    s.add_argument("directory")
    s.add_argument("--recipient", required=True)
    s.add_argument("--reason", required=True)
    s = sub.add_parser("report")
    s.add_argument("directory")
    s.add_argument("--csv")
    s = sub.add_parser("validate")
    s.add_argument("directory")
    return p


def main(argv=None):
    args = parser().parse_args(argv)
    if args.command == "init":
        with lock(args.directory, create=True) as root:
            if (root / STATE_FILE).exists():
                raise CampaignError("Campaign already exists; use import or a new directory")
            state = {"schema_version": VERSION, "campaign_id": require_text(args.campaign_id, "campaign-id"),
                     "site_url": url(args.site), "created_at": now(), "updated_at": now(), "sources": [],
                     "opportunities": [], "suppressions": [], "events": []}
            result = import_rows(state, args.file, args.sheet, mapping_from(args.column_map))
            validate_state(state)
            atomic_write(root / STATE_FILE, state_bytes(state))
    elif args.command in {"list", "report", "validate"}:
        state = load_state(args.directory)
        if args.command == "list":
            result = [{"id": r["id"], "status": r["status"], "opportunity_url": r["opportunity_url"], "target_url": r["target_url"],
                       "category": r["category"], "recipient": r["recipient"]} for r in state["opportunities"] if not args.status or r["status"] == args.status]
        elif args.command == "report":
            result = report(state, args.csv)
        else:
            for row in state["opportunities"]:
                for item in row["attempts"] + row["verification_history"]:
                    artifact = artifact_path(args.directory, item)
                    expected = item.get("artifact_sha256") or item.get("sha256")
                    if artifact.is_symlink() or not artifact.is_file() or sha(artifact.read_bytes()) != expected:
                        raise CampaignError(f"Missing or changed artifact for {row['id']}")
            result = {"valid": True, "schema_version": VERSION, "opportunities": len(state["opportunities"]), "events": len(state["events"])}
    else:
        with transaction(args.directory) as (state, root):
            if args.command == "import":
                result = import_rows(state, args.file, args.sheet, mapping_from(args.column_map))
            elif args.command == "prepare":
                result = prepare(state, root, args)
            elif args.command == "begin":
                result = begin(state, root, args)
            elif args.command == "record":
                result = record(state, args)
            elif args.command == "verify":
                if args.http_status < 100 or args.http_status > 599:
                    raise CampaignError("HTTP status must be a valid 100–599 response status")
                result = verify(state, root, args)
            elif args.command == "suppress":
                recipient = require_text(args.recipient, "recipient").lower()
                reason = require_text(args.reason, "reason")
                if not suppressed(state, recipient):
                    state["suppressions"].append({"recipient": recipient, "reason": reason, "created_at": now()})
                    event(state, "suppress", recipient=recipient, reason=reason)
                result = {"recipient": recipient, "suppressed": True}
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (CampaignError, OSError, KeyError, TypeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(2)
