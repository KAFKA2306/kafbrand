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


# ComfyUI 出力テンプレート（templates/comfyui/live2d-costume）の構造検査。
# 値は ComfyUI 0.50.0 のノード定義（nodes.py / comfy_extras/nodes_mask.py）と照合した最小集合。
# 型: None = リテラル入力、文字列 = そのノードの出力型のリンクが必須。
COMFY_NODES = {
    "LoadImage": {"inputs": {"image": None}, "outputs": ["IMAGE", "MASK"]},
    "LoadImageMask": {"inputs": {"image": None, "channel": None}, "outputs": ["MASK"]},
    "UNETLoader": {"inputs": {"unet_name": None, "weight_dtype": None}, "outputs": ["MODEL"]},
    "CLIPLoader": {"inputs": {"clip_name": None, "type": None}, "outputs": ["CLIP"]},
    "VAELoader": {"inputs": {"vae_name": None}, "outputs": ["VAE"]},
    "CLIPTextEncode": {"inputs": {"text": None, "clip": "CLIP"}, "outputs": ["CONDITIONING"]},
    "VAEEncode": {"inputs": {"pixels": "IMAGE", "vae": "VAE"}, "outputs": ["LATENT"]},
    "KSampler": {
        "inputs": {
            "model": "MODEL", "seed": None, "steps": None, "cfg": None, "sampler_name": None,
            "scheduler": None, "positive": "CONDITIONING", "negative": "CONDITIONING",
            "latent_image": "LATENT", "denoise": None,
        },
        "outputs": ["LATENT"],
    },
    "VAEDecode": {"inputs": {"samples": "LATENT", "vae": "VAE"}, "outputs": ["IMAGE"]},
    "ImageCompositeMasked": {
        "inputs": {"destination": "IMAGE", "source": "IMAGE", "x": None, "y": None, "mask": "MASK"},
        "outputs": ["IMAGE"],
    },
    "SaveImage": {"inputs": {"images": "IMAGE", "filename_prefix": None}, "outputs": []},
}
REQUIRED_OUTPUT_PREFIXES = {
    "live2d_costume/front", "live2d_costume/turn",
    "live2d_costume/mouth_normal", "live2d_costume/mouth_discovery",
}


def is_link(value):
    return isinstance(value, list) and len(value) == 2 and isinstance(value[0], str) and isinstance(value[1], int)


def check_image_provenance():
    schema_path = SCHEMAS / "generated-image-provenance.schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    try:
        jsonschema.Draft202012Validator.check_schema(schema)
        schema_ok, schema_detail = True, []
    except jsonschema.SchemaError as exc:
        schema_ok, schema_detail = False, [str(exc.message)]
    check(schema_ok, f"{rel(schema_path)} is a valid draft 2020-12 schema", schema_detail)

    template = ROOT / "templates/distribution/generated-image-provenance.template.yaml"
    errors = schema_errors(load_yaml(template), "generated-image-provenance.schema.json")
    check(not errors, f"{rel(template)} matches generated-image-provenance.schema.json", errors)
    workflow_ref = [a.get("workflow_file") for a in load_yaml(template)["assets"]]
    missing = [w for w in workflow_ref if not (ROOT / str(w)).is_file()]
    check(not missing, "generated-image-provenance template workflow_file exists in repository", missing)


def check_comfy_workflow(ledger_entries):
    base = ROOT / "templates/comfyui/live2d-costume"
    graph = json.loads((base / "workflow.api.json").read_text(encoding="utf-8"))
    example = load_yaml(base / "inputs.example.yaml")["inputs"]
    problems = []
    classes = {}
    for node_id, node in graph.items():
        ct = node.get("class_type")
        if ct not in COMFY_NODES:
            problems.append(f"node {node_id}: unknown class_type {ct!r}")
        else:
            classes[node_id] = ct

    titled_inputs = {}
    for node_id, node in graph.items():
        ct = node.get("class_type")
        if ct not in COMFY_NODES:
            continue
        spec = COMFY_NODES[ct]["inputs"]
        inputs = node.get("inputs", {})
        for name in spec:
            if name not in inputs:
                problems.append(f"node {node_id} ({ct}): missing input {name}")
        for name, value in inputs.items():
            if is_link(value):
                src, slot = value
                if src not in classes:
                    problems.append(f"node {node_id}.{name}: link to missing node {src}")
                    continue
                outputs = COMFY_NODES[classes[src]]["outputs"]
                if slot >= len(outputs):
                    problems.append(f"node {node_id}.{name}: node {src} ({classes[src]}) has no output {slot}")
                    continue
                expected = spec.get(name)
                if expected is None:
                    problems.append(f"node {node_id}.{name}: literal input is linked from node {src}")
                elif outputs[slot] != expected:
                    problems.append(f"node {node_id}.{name}: expects {expected}, node {src} gives {outputs[slot]}")
            elif isinstance(spec.get(name), str):
                problems.append(f"node {node_id}.{name}: expects a {spec[name]} link")
        if ct in {"LoadImage", "LoadImageMask"}:
            title = node.get("_meta", {}).get("title", "")
            if not title.startswith("INPUT "):
                problems.append(f"node {node_id}: image input title must start with 'INPUT '")
            else:
                titled_inputs[title[len("INPUT "):]] = inputs.get("image")
            if not str(inputs.get("image", "")).startswith("REPLACE_"):
                problems.append(f"node {node_id}: image must be a REPLACE_ placeholder (no real material in repository)")
        if ct in {"UNETLoader", "CLIPLoader", "VAELoader"}:
            filename = inputs.get("unet_name") or inputs.get("clip_name") or inputs.get("vae_name")
            notes = [str(e.get("notes", "")) for e in ledger_entries]
            if not any(filename in n for n in notes):
                problems.append(f"node {node_id}: model file {filename} is not recorded in any rights ledger entry")

    check(not problems, "comfyui live2d-costume workflow: nodes, links, types, placeholders and model rights", problems)

    example_problems = []
    if set(titled_inputs) != set(example):
        example_problems.append(f"workflow INPUT titles {sorted(titled_inputs)} != inputs.example.yaml keys {sorted(example)}")
    for name, spec in example.items():
        file_value = spec.get("file", "")
        if not str(file_value).startswith("REPLACE_"):
            example_problems.append(f"inputs.example.yaml {name}: file must be a REPLACE_ placeholder")
        if name in titled_inputs and titled_inputs[name] != file_value:
            example_problems.append(f"inputs.example.yaml {name}: file differs from workflow image value")
    check(not example_problems, "comfyui inputs.example.yaml matches workflow INPUT nodes (placeholders only)", example_problems)

    prefixes = {
        n["inputs"]["filename_prefix"]
        for n in graph.values() if n.get("class_type") == "SaveImage"
    }
    missing_outputs = sorted(REQUIRED_OUTPUT_PREFIXES - prefixes)
    check(not missing_outputs, "comfyui workflow saves front, turn and both mouth variants", missing_outputs)


def main():
    check_parse()
    ledger_entries = check_rights_ledgers()
    check_canon_voice_link(ledger_entries)
    check_provenance(ledger_entries)
    check_distribution_hashes()
    check_manifest_fixtures()
    check_image_provenance()
    check_comfy_workflow(ledger_entries)
    if failures:
        print(f"\n{len(failures)} check(s) failed")
        return 1
    print("\nall checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
