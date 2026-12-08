#!/usr/bin/env python3
"""Local integrity checks only; no provider calls or approval decisions."""

import copy
import json
import unittest
from pathlib import Path

from payload_digest import load_envelope, payload_digest


class PayloadDigestTests(unittest.TestCase):
    def setUp(self):
        path = Path(__file__).resolve().parents[1] / "assets/approval-envelope.example.json"
        self.envelope = load_envelope(path.read_text(encoding="utf-8"))

    def test_object_order_is_stable(self):
        reversed_keys = dict(reversed(list(self.envelope.items())))
        self.assertEqual(payload_digest(self.envelope), payload_digest(reversed_keys))

    def test_changes_bind_identity_and_context(self):
        baseline = payload_digest(self.envelope)
        for field in ("account_ref", "conversation_ref", "draft_ref", "reply_to_ref", "context_anchor_ref"):
            with self.subTest(field=field):
                changed = copy.deepcopy(self.envelope)
                changed[field] += "-changed"
                self.assertNotEqual(baseline, payload_digest(changed))

    def test_changed_recipient_version_and_text(self):
        baseline = payload_digest(self.envelope)
        for field, value in (("recipient_refs", ["another-customer"]), ("draft_version", 2),
                             ("rendered_payload", {"text": {"body": "Changed reply"}})):
            changed = copy.deepcopy(self.envelope)
            changed[field] = value
            self.assertNotEqual(baseline, payload_digest(changed))

    def test_template_variables_and_links_are_bound(self):
        a = copy.deepcopy(self.envelope)
        a["rendered_payload"] = {"type": "template", "name": "example", "parameters": ["A"], "url": "https://example.com/a"}
        b = copy.deepcopy(a)
        b["rendered_payload"]["parameters"] = ["B"]
        self.assertNotEqual(payload_digest(a), payload_digest(b))
        b = copy.deepcopy(a)
        b["rendered_payload"]["url"] = "https://example.com/b"
        self.assertNotEqual(payload_digest(a), payload_digest(b))

    def test_attachment_bytes_are_bound(self):
        a = copy.deepcopy(self.envelope)
        a["attachment_manifest"] = [{"filename": "example.txt", "mime_type": "text/plain", "content_sha256": "a" * 64}]
        b = copy.deepcopy(a)
        b["attachment_manifest"][0]["content_sha256"] = "b" * 64
        self.assertNotEqual(payload_digest(a), payload_digest(b))

    def test_exact_unicode_and_whitespace_are_preserved(self):
        a = copy.deepcopy(self.envelope)
        a["rendered_payload"] = {"text": "سلام\nExample"}
        b = copy.deepcopy(a)
        b["rendered_payload"]["text"] += " "
        self.assertNotEqual(payload_digest(a), payload_digest(b))
        self.assertEqual(payload_digest(a), payload_digest(load_envelope(json.dumps(a))))

    def test_duplicate_keys_rejected(self):
        for text in ('{"schema_version":"1","schema_version":"2"}', '{"outer":{"x":1,"x":2}}'):
            with self.assertRaises(ValueError):
                load_envelope(text)

    def test_invalid_numbers_and_unknown_fields_rejected(self):
        for value in (True, 0, -1, 1.5, 2**60):
            changed = copy.deepcopy(self.envelope)
            changed["draft_version"] = value
            with self.assertRaises(ValueError):
                payload_digest(changed)
        changed = copy.deepcopy(self.envelope)
        changed["approved"] = True
        with self.assertRaises(ValueError):
            payload_digest(changed)
        with self.assertRaises(ValueError):
            load_envelope('{"value":NaN}')

    def test_missing_and_duplicate_recipients_rejected(self):
        for value in ([], [""], ["same", "same"]):
            changed = copy.deepcopy(self.envelope)
            changed["recipient_refs"] = value
            with self.assertRaises(ValueError):
                payload_digest(changed)


if __name__ == "__main__":
    unittest.main()
