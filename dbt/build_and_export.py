"""Extract dbt seeds from canonical YAML/TSV files, run dbt build, and export a summary.

Run via:
  uv run --with pyyaml --with duckdb --with dbt-duckdb python dbt/build_and_export.py
"""

from __future__ import annotations

import csv
import subprocess
import sys
from pathlib import Path

import duckdb
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
DBT_DIR = REPO_ROOT / "dbt"
SEEDS_DIR = DBT_DIR / "seeds"
DB_PATH = DBT_DIR / "kafbrand.duckdb"
SUMMARY_PATH = REPO_ROOT / "docs" / "generated-summary.md"


def _norm(value):
    if value is None or value == "":
        return ""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, list):
        return "; ".join(str(x) for x in value)
    return str(value)


def export_rights_seed() -> int:
    ledger_files = [
        ("chibi-voice-ledger-v0.yaml", REPO_ROOT / "rights" / "chibi-voice-ledger-v0.yaml"),
        ("comfyui-base-models-ledger-v0.yaml", REPO_ROOT / "rights" / "comfyui-base-models-ledger-v0.yaml"),
        ("haruka-character-ledger-v0.yaml", REPO_ROOT / "rights" / "haruka-character-ledger-v0.yaml"),
    ]
    rows = []
    for source_file, path in ledger_files:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        ledger_status = data.get("status", "")
        for entry in data.get("entries", []):
            rows.append(
                {
                    "asset_id": entry.get("asset_id", ""),
                    "source_file": source_file,
                    "ledger_status": ledger_status,
                    "domain": entry.get("domain", ""),
                    "rights_holder": entry.get("rights_holder", ""),
                    "license_type": entry.get("license_type", ""),
                    "commercial_allowed": _norm(entry.get("commercial_allowed")),
                    "derivative_allowed": _norm(entry.get("derivative_allowed")),
                    "redistribution_allowed": _norm(entry.get("redistribution_allowed")),
                    "entry_status": entry.get("status", ""),
                    "confirmed_date": _norm(entry.get("confirmed_date")),
                    "price_jpy": _norm(entry.get("price_jpy")),
                    "source_url": _norm(entry.get("source_url")),
                    "credit_required": _norm(entry.get("credit_required")),
                    "notes": _norm(entry.get("notes")),
                }
            )
    out = SEEDS_DIR / "raw_rights_assets.csv"
    with out.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    return len(rows)


def export_pronunciation_seed() -> int:
    tsv_path = REPO_ROOT / "evals" / "pronunciation-regression-eval-v0.tsv"
    out = SEEDS_DIR / "raw_pronunciation_eval.csv"
    with tsv_path.open("r", encoding="utf-8", newline="") as fin:
        reader = csv.DictReader(fin, delimiter="\t")
        rows = list(reader)
        fieldnames = reader.fieldnames
    with out.open("w", encoding="utf-8", newline="") as fout:
        writer = csv.DictWriter(fout, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    return len(rows)


def export_voice_seed() -> int:
    voice_path = REPO_ROOT / "canon" / "voice.yaml"
    data = yaml.safe_load(voice_path.read_text(encoding="utf-8"))
    tts = data.get("tts_voice", {})
    disc = data.get("disclosure", {})
    rows = [
        {
            "voice_key": "default_narrator",
            "status": _norm(data.get("status")),
            "language": _norm(data.get("language")),
            "voice_status": _norm(tts.get("voice_status")),
            "engine": _norm(tts.get("engine")),
            "model": _norm(tts.get("model")),
            "model_version": _norm(tts.get("model_version")),
            "speaker_id": _norm(tts.get("speaker_id")),
            "rights_ledger_asset_id": _norm(tts.get("rights_ledger_asset_id")),
            "prohibited_imitations": _norm(data.get("prohibited_imitations")),
            "synthetic_voice_notice": _norm(disc.get("synthetic_voice_notice")),
            "credit_text": _norm(disc.get("credit_text")),
        }
    ]
    out = SEEDS_DIR / "raw_voice_config.csv"
    with out.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    return len(rows)


def export_brand_decisions_seed() -> int:
    rows = [
        {
            "decision_id": "brand_primary_color",
            "topic": "color",
            "decision_value": "#A8DDF4 (ラムネ水色)",
            "status": "approved",
            "source_doc": "docs/color-system.md",
            "notes": "面・縁取り・アクセント用。文字色には使わない（白地対比1.47:1）。",
        },
        {
            "decision_id": "brand_base_background",
            "topic": "color",
            "decision_value": "#FFFFFF (白ベース)",
            "status": "approved",
            "source_doc": "docs/brand/brand-guide.md",
            "notes": "明るく爽やかな基本の地。",
        },
        {
            "decision_id": "brand_flagship_character",
            "topic": "character",
            "decision_value": "日向はるか",
            "status": "draft",
            "source_doc": "docs/brand/haruka-character-design.md",
            "notes": "読み『ヒナタハルカ』と権利帰属はオーナー最終確認待ち。",
        },
        {
            "decision_id": "brand_voice_provisional",
            "topic": "voice",
            "decision_value": "chibi-tts-torano / torano",
            "status": "draft",
            "source_doc": "canon/voice.yaml",
            "notes": "仮の声の正本。yt3が参照する契約のため変更禁止。",
        },
        {
            "decision_id": "brand_bgm_spec",
            "topic": "bgm",
            "decision_value": "120-160 BPM / 四つ打ちユーロビート・レイヴ系",
            "status": "draft",
            "source_doc": "docs/brand/brand-guide.md",
            "notes": "制作手段・音量比・権利登録は未確定。",
        },
        {
            "decision_id": "comfyui_ae_vae_hold",
            "topic": "rights",
            "decision_value": "commercial_allowed=false (保留)",
            "status": "draft",
            "source_doc": "rights/comfyui-base-models-ledger-v0.yaml",
            "notes": "FLUX.1-dev と FLUX.1-schnell の両方に同一sha256が存在するため商用保留。",
        },
    ]
    out = SEEDS_DIR / "raw_brand_decisions.csv"
    with out.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    return len(rows)


def run_dbt_build() -> None:
    cmd = ["dbt", "build", "--profiles-dir", str(DBT_DIR), "--project-dir", str(DBT_DIR)]
    result = subprocess.run(cmd, cwd=DBT_DIR, check=False)
    if result.returncode != 0:
        sys.exit(result.returncode)


def export_markdown_summary() -> None:
    con = duckdb.connect(str(DB_PATH), read_only=True)
    overview = con.execute("SELECT * FROM mart_kafbrand_overview ORDER BY metric_key").fetchall()
    rights_rows = con.execute(
        "SELECT asset_id, domain, entry_status, commercial_allowed, license_type, source_file "
        "FROM mart_rights_catalog ORDER BY source_file, asset_id"
    ).fetchall()
    eval_rows = con.execute(
        "SELECT category, total_cases, match_cases, diff_cases FROM mart_voice_eval_status ORDER BY category"
    ).fetchall()
    con.close()

    lines = [
        "# kafbrand 自動生成サマリー",
        "",
        "このファイルは `dbt/build_and_export.py` が DuckDB (`dbt/kafbrand.duckdb`) の mart から自動生成します。手で編集しないでください。",
        "",
        "## 全体状況 (`mart_kafbrand_overview`)",
        "",
        "| 指標 | 値 |",
        "| --- | ---: |",
    ]
    for key, val in overview:
        lines.append(f"| `{key}` | {val} |")

    lines += [
        "",
        "## 権利台帳一覧 (`mart_rights_catalog`)",
        "",
        "| アセットID | 分野 | 状態 | 商用可 | ライセンス | 出典ファイル |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for asset_id, domain, entry_status, commercial_allowed, license_type, source_file in rights_rows:
        comm = "未確認" if commercial_allowed is None else ("可" if commercial_allowed else "保留/不可")
        lic_short = (license_type or "")[:40]
        lines.append(f"| `{asset_id}` | {domain} | {entry_status} | {comm} | {lic_short} | `{source_file}` |")

    lines += [
        "",
        "## 音声発音評価 (`mart_voice_eval_status`)",
        "",
        "| カテゴリ | 件数 | カナ一致 | 差分あり |",
        "| --- | ---: | ---: | ---: |",
    ]
    for cat, total, match_c, diff_c in eval_rows:
        lines.append(f"| {cat} | {total} | {match_c} | {diff_c} |")

    lines.append("")
    SUMMARY_PATH.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    SEEDS_DIR.mkdir(parents=True, exist_ok=True)
    n_rights = export_rights_seed()
    n_eval = export_pronunciation_seed()
    n_voice = export_voice_seed()
    n_brand = export_brand_decisions_seed()
    print(f"Seeds exported: rights={n_rights}, eval={n_eval}, voice={n_voice}, brand={n_brand}")
    run_dbt_build()
    export_markdown_summary()
    print(f"Exported summary to {SUMMARY_PATH}")


if __name__ == "__main__":
    main()
