"""Main-census dossier and gap files for 2026-11-28.

Reads main_deep_review_dossiers_2026_11_27.jsonl and main_deep_review_gaps_2026_11_27.jsonl and keeps only records
that are in projects.jsonl. On 2026-11-28 the 29 Superteam side-track units (194 records) were moved out of the main
census to special-events/superteam-sidetracks-10-2026/, which keeps their dossiers. No dossier content is changed.

Usage: python3 -I build_dossiers_2026_11_28.py
"""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
ids = [json.loads(l)["project_id"] for l in (HERE / "projects.jsonl").open(encoding="utf-8")]
keep = set(ids)
for src, dst in (("main_deep_review_dossiers_2026_11_27.jsonl", "main_deep_review_dossiers_2026_11_28.jsonl"),
                 ("main_deep_review_gaps_2026_11_27.jsonl", "main_deep_review_gaps_2026_11_28.jsonl")):
    rows = [json.loads(l) for l in (HERE / src).open(encoding="utf-8")]
    out = [r for r in rows if r["project_id"] in keep]
    assert {r["project_id"] for r in out} == keep, (src, len(out), len(keep))
    (HERE / dst).write_text("".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n" for r in out), encoding="utf-8")
print(json.dumps({"kept": len(keep), "dropped": len(rows) - len(keep)}))
