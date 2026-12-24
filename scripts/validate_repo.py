#!/usr/bin/env python3
"""Fail-closed repository gate for kafbrand.

AGENTS.md requires JSON/YAML to be validated against schemas/ before merging.
This script runs that check, plus the cross-references between canon/, rights/,
provenance records and the distribution scope. It changes nothing on disk.

Run from the repository root:
    python scripts/validate_repo.py

Requires PyYAML and jsonschema (see .github/workflows/validate.yml).
"""
import hashlib
import importlib.util
import json
import re
import sys
from pathlib import Path

import jsonschema
import yaml

ROOT = Path(__file__).resolve().parent.parent
SCHEMAS = ROOT / "schemas"
failures = []


def check(ok, label, details=()):
    print(("OK   " if ok else "FAIL ") + label)
    for detail in details:
        print(f"       - {detail}")
    if not ok:
        failures.append(label)
    return ok


def rel(path):
    return path.relative_to(ROOT).as_posix()


def load_yaml(path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def schema_errors(instance, schema_name):
    schema = json.loads((SCHEMAS / schema_name).read_text(encoding="utf-8"))
    validator = jsonschema.Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(instance), key=lambda e: [str(p) for p in e.path])
    return [f"{'/'.join(str(p) for p in e.path) or '<root>'}: {e.message}" for e in errors]


def check_parse():
    bad = []
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or ".git" in path.relative_to(ROOT).parts:
            continue
        try:
            if path.suffix in {".yaml", ".yml"}:
                yaml.safe_load(path.read_text(encoding="utf-8"))
            elif path.suffix == ".json":
                json.loads(path.read_text(encoding="utf-8-sig"))
        except (OSError, ValueError, yaml.YAMLError) as exc:
            bad.append(f"{rel(path)}: {exc}")
    check(not bad, "all YAML/JSON files parse", bad)


def check_rights_ledgers():
    entries = []
    for path in sorted((ROOT / "rights").glob("*.yaml")):
        for entry in (load_yaml(path) or {}).get("entries", []):
            errors = schema_errors(entry, "rights-ledger.schema.json")
            check(not errors, f"{rel(path)}: {entry.get('asset_id')} matches rights-ledger.schema.json", errors)
            entries.append(entry)
    ids = [entry.get("asset_id") for entry in entries]
    duplicates = sorted({i for i in ids if ids.count(i) > 1})
    check(not duplicates, "rights asset_id values are unique across rights/*.yaml", duplicates)
    return entries


def check_canon_voice_link(ledger_entries):
    voice = load_yaml(ROOT / "canon" / "voice.yaml")
    asset_id = voice["tts_voice"]["rights_ledger_asset_id"]
    matches = [e for e in ledger_entries if e.get("asset_id") == asset_id]
    check(len(matches) == 1, f"canon/voice.yaml tts_voice.rights_ledger_asset_id ({asset_id}) resolves to one rights entry")


def check_provenance(ledger_entries):
    path = ROOT / "docs/licenses/chibi-voice/provenance-example.yaml"
    record = load_yaml(path)
    errors = schema_errors(record, "generated-audio-provenance.schema.json")
    check(not errors, f"{rel(path)} matches generated-audio-provenance.schema.json", errors)

    template = ROOT / "templates/distribution/generated-audio-provenance.template.yaml"
    errors = schema_errors(load_yaml(template), "generated-audio-provenance.schema.json")
    check(not errors, f"{rel(template)} matches generated-audio-provenance.schema.json", errors)

    # Rights ledger cue entries record each WAV's sha256 in notes; provenance must point at those bytes.
    ledger_sha = set()
    for entry in ledger_entries:
        ledger_sha.update(re.findall(r"sha256=([0-9a-f]{64})", str(entry.get("notes", ""))))
    missing = [a["asset_id"] for a in record.get("assets", []) if a.get("wav_sha256") not in ledger_sha]
    check(not missing, "every provenance wav_sha256 appears in a rights ledger entry", missing)


def check_distribution_hashes():
    path = ROOT / "docs/licenses/chibi-voice/distribution-scope-v0.yaml"
    scope = load_yaml(path)
    problems, checked = [], 0
    for item in scope.get("package_files", []):
        name = item["name"]
        if name.startswith("<"):
            continue  # local-only placeholder paths are not present in the repository
        target = ROOT / name
        checked += 1
        if not target.is_file():
            problems.append(f"{name}: missing")
            continue
        data = target.read_bytes()
        if hashlib.sha256(data).hexdigest() != item["sha256"]:
            problems.append(f"{name}: sha256 differs from distribution-scope")
        if len(data) != item["size_bytes"]:
            problems.append(f"{name}: size_bytes differs from distribution-scope")
    check(not problems and checked > 0, f"distribution-scope package_files hashes match repository files ({checked} checked)", problems)


def check_manifest_fixtures():
    spec = importlib.util.spec_from_file_location("validate_manifest_rights", ROOT / "scripts/validate_manifest_rights.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    base = ROOT / "fixtures/manifest-validation"
    complete = json.loads((base / "complete.json").read_text(encoding="utf-8"))
    incomplete = json.loads((base / "incomplete.json").read_text(encoding="utf-8"))
    check(module.validate(complete) == [], "manifest fixture complete.json passes")
    check(bool(module.validate(incomplete)), "manifest fixture incomplete.json fails closed")


def main():
    check_parse()
    ledger_entries = check_rights_ledgers()
    check_canon_voice_link(ledger_entries)
    check_provenance(ledger_entries)
    check_distribution_hashes()
    check_manifest_fixtures()
    if failures:
        print(f"\n{len(failures)} check(s) failed")
        return 1
    print("\nall checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
