#!/usr/bin/env python3
"""Fingerprint a review envelope. Does not authenticate, approve, or send."""

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

FIELDS = {
    "schema_version", "channel", "account_ref", "conversation_ref",
    "recipient_refs", "reply_to_ref", "draft_ref", "draft_version",
    "context_anchor_ref", "rendered_payload", "attachment_manifest",
}
SCHEME = "dot-envelope-v1-python-json-utf8-sortkeys"
MAX_SAFE_INTEGER = (1 << 53) - 1


def _pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON object key")
        result[key] = value
    return result


def _constant(_value):
    raise ValueError("Non-finite JSON number")


def _string(value):
    return isinstance(value, str) and bool(value.strip())


def _check_json(value):
    if value is None or isinstance(value, bool):
        return
    if isinstance(value, str):
        value.encode("utf-8", errors="strict")
        return
    if isinstance(value, int):
        if abs(value) > MAX_SAFE_INTEGER:
            raise ValueError("Large numeric values must be explicit strings")
        return
    if isinstance(value, list):
        for item in value:
            _check_json(item)
        return
    if isinstance(value, dict):
        for key, item in value.items():
            if not isinstance(key, str):
                raise ValueError("JSON object keys must be strings")
            _check_json(key)
            _check_json(item)
        return
    raise ValueError("Use strings for decimals; unsupported JSON value")


def validate(envelope):
    if not isinstance(envelope, dict) or set(envelope) != FIELDS:
        raise ValueError("Envelope must contain exactly the version 1 fields")
    _check_json(envelope)
    if envelope["schema_version"] != "1":
        raise ValueError("Unsupported envelope schema version")
    if envelope["channel"] not in ("whatsapp", "tawkto", "outlook"):
        raise ValueError("Unsupported channel")
    for key in ("account_ref", "conversation_ref", "draft_ref", "context_anchor_ref"):
        if not _string(envelope[key]):
            raise ValueError("Required reference is missing or empty")
    if envelope["reply_to_ref"] is not None and not _string(envelope["reply_to_ref"]):
        raise ValueError("Reply target must be a nonempty string or null")
    version = envelope["draft_version"]
    if type(version) is not int or version < 1:
        raise ValueError("Draft version must be a positive integer")
    recipients = envelope["recipient_refs"]
    if not isinstance(recipients, list) or not recipients or not all(_string(x) for x in recipients):
        raise ValueError("At least one actual recipient reference is required")
    if len(recipients) != len(set(recipients)):
        raise ValueError("Recipient references must be unique")
    if not isinstance(envelope["rendered_payload"], dict) or not envelope["rendered_payload"]:
        raise ValueError("Rendered payload must be a nonempty object")
    attachments = envelope["attachment_manifest"]
    if not isinstance(attachments, list):
        raise ValueError("Attachment manifest must be an array")
    for item in attachments:
        required = {"filename", "mime_type", "content_sha256"}
        allowed = required | {"provider_media_ref"}
        if not isinstance(item, dict) or not required <= set(item) <= allowed:
            raise ValueError("Attachment must include filename, MIME type and byte digest")
        if not all(_string(v) for v in item.values()):
            raise ValueError("Attachment fields must be nonempty strings")
        if re.fullmatch(r"[0-9a-f]{64}", item["content_sha256"]) is None:
            raise ValueError("Attachment digest must be lowercase SHA-256 hexadecimal")


def load_envelope(text):
    envelope = json.loads(text, object_pairs_hook=_pairs, parse_constant=_constant)
    validate(envelope)
    return envelope


def payload_digest(envelope):
    validate(envelope)
    encoded = json.dumps(envelope, sort_keys=True, ensure_ascii=False,
                         separators=(",", ":"), allow_nan=False).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("envelope", type=Path)
    args = parser.parse_args()
    try:
        if args.envelope.stat().st_size > 2 * 1024 * 1024:
            raise ValueError("Envelope exceeds the 2 MiB input limit")
        envelope = load_envelope(args.envelope.read_text(encoding="utf-8"))
        result = {"scheme": SCHEME, "sha256": payload_digest(envelope),
                  "authorization_granted": False, "message_sent": False}
    except (OSError, ValueError, UnicodeError) as exc:
        print("Invalid approval envelope: " + str(exc), file=sys.stderr)
        return 2
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
