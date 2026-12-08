#!/usr/bin/env python3
"""Offline JSON-LD hygiene checks; not a standards or rich-results validator."""
import argparse
import json
from pathlib import Path
import sys


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON object key: {key!r}")
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError(f"Non-JSON numeric constant: {value}")


def lint(document):
    errors, warnings, definitions, references, types = [], [], set(), [], set()
    count = 0

    def finding(bucket, path, code, message):
        bucket.append({"path": path, "code": code, "message": message})

    def visit(value, path="$", in_context=False):
        nonlocal count
        if in_context:
            return
        if isinstance(value, list):
            for index, child in enumerate(value):
                visit(child, f"{path}[{index}]")
        elif isinstance(value, dict):
            count += 1
            identifier = value.get("@id")
            if "@id" in value:
                if not isinstance(identifier, str) or not identifier.strip() or any(ord(c) < 32 for c in identifier):
                    finding(errors, path + ".@id", "id_shape", "Use a nonempty string identifier without control characters.")
                elif any(key not in ("@id", "@context") for key in value):
                    definitions.add(identifier)
                else:
                    references.append((path + ".@id", identifier))
            if "@type" in value:
                raw = value["@type"]
                values = raw if isinstance(raw, list) else [raw]
                if not values or any(not isinstance(t, str) or not t.strip() for t in values):
                    finding(errors, path + ".@type", "type_shape", "Use a nonempty type string or list of nonempty strings.")
                else:
                    types.update(values)
            if "@graph" in value and not isinstance(value["@graph"], (dict, list)):
                finding(errors, path + ".@graph", "graph_shape", "Use an object or array for @graph.")
            if "@context" in value and not isinstance(value["@context"], (str, dict, list, type(None))):
                finding(errors, path + ".@context", "context_shape", "Use a context string, object, array, or null.")
            for key, child in value.items():
                visit(child, f"{path}.{key}", key == "@context")
        elif isinstance(value, str):
            if any(marker in value for marker in ("TODO", "REPLACE_ME", "YOUR_DOMAIN", "INSERT_HERE")):
                finding(warnings, path, "placeholder", "Possible unresolved template placeholder; verify before publication.")

    if not isinstance(document, (dict, list)) or not document:
        finding(errors, "$", "document_shape", "Use a nonempty JSON object or array of node objects.")
    elif isinstance(document, list) and any(not isinstance(node, dict) for node in document):
        finding(errors, "$", "root_nodes", "Each top-level array item must be a node object in this lint profile.")
    visit(document)
    nodes = document if isinstance(document, list) else [document]
    if not any(isinstance(n, dict) and "@context" in n for n in nodes):
        finding(warnings, "$", "context_unverified", "No top-level context found; expansion/vocabulary interpretation was not checked.")
    for path, identifier in references:
        if identifier.startswith("#") and identifier not in definitions:
            finding(warnings, path, "local_reference", "Fragment-only reference has no matching definition in this document; verify base and entity source.")
    return {
        "tool": "muse-jsonld-lint", "scope": "offline hygiene only",
        "errors": errors, "warnings": warnings,
        "counts": {"objects": count, "defined_ids": len(definitions), "references": len(references), "types": sorted(types)},
        "not_checked": ["remote contexts/JSON-LD expansion", "complete JSON-LD compliance", "all Schema.org types and properties", "visible facts and provenance", "HTTP/access/indexing", "current rich-result eligibility", "actual search display"]
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="Standalone JSON file, not an HTML document")
    args = parser.parse_args(argv)
    try:
        document = json.loads(args.file.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_object, parse_constant=reject_constant)
    except (OSError, UnicodeError, ValueError) as exc:
        print(json.dumps({"tool": "muse-jsonld-lint", "input_error": str(exc)}, ensure_ascii=False))
        return 2
    report = lint(document)
    print(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False))
    return 1 if report["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
