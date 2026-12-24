# kafbrand agent rules

- Public repository: do **not** commit personal/private data (raw voice recordings, face photos, consent documents, unpublished character material, `local_only` datasets, API keys, credentials).
- Treat `templates/canon/` and `templates/rights/ledger.template.yaml` as the canonical schema until approved values are copied into `canon/`.
- Every derived asset needs a manifest entry and a rights-ledger entry; missing license/consent or provenance blocks publication and training.
- Keep generated-AI provenance with the asset (model, version, seed, prompt, LoRA hash, workflow version, human edits, allowed uses).
- Use Japanese for human-facing docs; YAML/JSON keys and schema fields are English snake_case.
- Keep one canonical `main` branch; do not add unreviewed binary/model files.
- Validate JSON/YAML against `schemas/` before merging: run `python scripts/validate_repo.py` (CI runs it on every PR).
