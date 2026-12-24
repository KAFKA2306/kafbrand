#!/usr/bin/env python3
"""Fail-closed checks for manifest-to-rights linkage and provenance completeness."""
import json
import sys
from pathlib import Path


def validate(document):
    errors = []
    rights = document.get("rights_records", [])
    manifests = document.get("manifest_entries", [])
    if not isinstance(rights, list) or not isinstance(manifests, list):
        return ["rights_records and manifest_entries must be arrays"]
    ids = [entry.get("asset_id") for entry in rights if isinstance(entry, dict)]
    for index, entry in enumerate(manifests):
        label = f"manifest_entries[{index}]"
        if not isinstance(entry, dict):
            errors.append(f"{label} must be an object")
            continue
        link = entry.get("rights_record_id")
        if not isinstance(link, str) or not link:
            errors.append(f"{label}.rights_record_id is required")
        elif ids.count(link) != 1:
            errors.append(f"{label}.rights_record_id must resolve to exactly one rights record")
        provenance = entry.get("provenance")
        required = ("source_asset", "author", "tool", "model", "version", "seed", "prompt", "workflow", "human_edits")
        if not isinstance(provenance, dict):
            errors.append(f"{label}.provenance is required")
        else:
            for key in required:
                if key not in provenance or provenance[key] is None or provenance[key] == "":
                    errors.append(f"{label}.provenance.{key} is required and must be non-empty")
    return errors


def main():
    if len(sys.argv) != 2:
        print("usage: validate_manifest_rights.py FIXTURE.json", file=sys.stderr)
        return 2
    try:
        document = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"invalid input: {exc}", file=sys.stderr)
        return 2
    errors = validate(document)
    if errors:
        print("FAIL")
        print("\n".join(f"- {error}" for error in errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
