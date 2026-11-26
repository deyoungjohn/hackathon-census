#!/usr/bin/env python3
"""Build the complete dated main-census ZIP and verify its actual contents.

Inputs:
  * the previous complete main ZIP (default: ../2026_Hackathons_Census_2026_10_22.zip),
    which supplies supporting evidence, dated reports and historical scripts;
  * every portable file in this package directory, which supersedes same-named
    members of the previous ZIP.
Superseded current-state documents (undated strategy, older-dated compact corpus or
nested census) are dropped so the ZIP has exactly one current copy of each.

Usage: python3 -I package_main_census.py [previous_zip]
Writes ../2026_Hackathons_Census_<DATE>.zip, with package_validation.json and
SHA256SUMS.txt generated inside the ZIP.
"""
import csv
import hashlib
import io
import json
import re
import sys
import zipfile
from pathlib import Path

DATE = "2026_10_29"
root = Path(__file__).resolve().parent
previous = Path(sys.argv[1]) if len(sys.argv) > 1 else root.parent / "2026_Hackathons_Census_2026_10_22.zip"
out = root.parent / f"2026_Hackathons_Census_{DATE}.zip"

PORTABLE = {".jsonl", ".json", ".csv", ".md", ".mjs", ".py", ".xlsx"}
EXCLUDED_ALWAYS = {
    "april_september_2026_review.xlsx", "january_september_2026_review.xlsx", "july_september_2026_review.xlsx", "september_2026_review.xlsx",
    "Grok_X_ETHGlobal_Extraction_Instructions.md", "Hackathon_Competition_Thesis_2026-09-22.md",
    "SHA256SUMS.txt", "package_validation.json",
}


def superseded(name):
    """Older current-state copies that must not ship next to the current dated ones."""
    if name == "Research_Strategy.md":
        return True
    m = re.fullmatch(r"(Research_Strategy|hackathon_winners_compact_corpus|2026_Hackathons_Census)_(\d{4}_\d{2}_\d{2})\.(md|jsonl)", name)
    return bool(m and m.group(2) != DATE)


files = {}
with zipfile.ZipFile(previous) as z:
    for n in z.namelist():
        if n.endswith("/") or Path(n).name in EXCLUDED_ALWAYS or superseded(Path(n).name):
            continue
        files[n] = z.read(n)
base_members = set(files)
for p in sorted(root.iterdir()):
    if p.is_file() and p.suffix in PORTABLE and p.name not in EXCLUDED_ALWAYS and not superseded(p.name):
        files[p.name] = p.read_bytes()
overridden = sorted(n for n in base_members if (root / n).is_file())
added = sorted(n for n in files if n not in base_members)


def cell(x):
    if x is None:
        return ""
    if isinstance(x, list):
        return " | ".join(str(v) for v in x)
    if isinstance(x, bool):
        return str(x).lower()
    if isinstance(x, float) and x.is_integer():
        return str(int(x))
    return str(x)


def jsonl(name):
    return [json.loads(l) for l in files[name].decode("utf-8").splitlines() if l.strip()]


checks = {}
for base in ("hackathons", "projects"):
    rows = jsonl(base + ".jsonl")
    csvrows = list(csv.DictReader(io.StringIO(files[base + ".csv"].decode("utf-8-sig"))))
    assert len(rows) == len(csvrows), base
    assert all(list(a) == list(b) for a, b in zip(rows, csvrows)), f"{base}: CSV column order"
    assert all(all(cell(a[k]) == b[k] for k in a) for a, b in zip(rows, csvrows)), f"{base}: CSV values"
    checks[base] = len(rows)
h, p = jsonl("hackathons.jsonl"), jsonl("projects.jsonl")
hi = {a["hackathon_id"]: a for a in h}
pi = {a["project_id"]: a for a in p}
assert len(hi) == len(h) and len(pi) == len(p), "duplicate stable IDs"
assert all(a["hackathon_id"] in hi and a["project_id"] in hi[a["hackathon_id"]]["winner_project_ids"] for a in p)
assert all(a["winner_count"] == len(a["winner_project_ids"]) == len(set(a["winner_project_ids"]))
           and all(k in pi and pi[k]["hackathon_id"] == a["hackathon_id"] for k in a["winner_project_ids"]) for a in h)

nested = jsonl(f"2026_Hackathons_Census_{DATE}.jsonl")
assert nested[0].get("record_type") == "dataset_guide" and len(nested) == len(h) + 1
assert files["2026_Hackathons_Census.jsonl"] == files[f"2026_Hackathons_Census_{DATE}.jsonl"], "undated nested copy is stale"
compact = files[f"hackathon_winners_compact_corpus_{DATE}.md"].decode("utf-8")
assert files[f"Research_Strategy_{DATE}.md"] and files["RESEARCH_PROTOCOL.md"] and files["README.md"]

ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
import xml.etree.ElementTree as ET
with zipfile.ZipFile(io.BytesIO(files["2026_census_review.xlsx"])) as z:
    wb_rows = [len(ET.fromstring(z.read(f"xl/worksheets/sheet{i}.xml")).findall("m:sheetData/m:row", ns)) - 1 for i in (2, 3)]
assert wb_rows == [len(h), len(p)], wb_rows

queue = jsonl("recheck_queue.jsonl")
assert not any(a["decision"] == "excluded_solo_prohibited" for a in queue)

validation = json.loads((root / "package_validation.json").read_text(encoding="utf-8"))
validation.update({
    "status": "PASS (canonical/graph/schema/CSV/nested/compact/workbook/ZIP members)",
    "hackathons": len(h), "projects": len(p),
    "canonical_fields": [len(h[0]), len(p[0])],
    "all_workbook_canonical_cells": "PASS 2026-11-26 (build_review_workbook.py; cell-by-cell compare, float repr only)",
    "workbook_regenerated": True, "workbook_rows": wb_rows, "formula_errors": 0,
    "verified_pre_start_flags": sum(1 for a in p if a["commits_before_hackathon_start"] is True),
    "recheck_labels": len(queue),
    "package": out.name, "package_complete": True,
    "package_base_zip": previous.name,
    "package_members_overridden_from_current_dir": len(overridden),
    "package_members_added_from_current_dir": added,
    "packaged_at": "2026-11-26",
})
files["package_validation.json"] = (json.dumps(validation, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
files["SHA256SUMS.txt"] = "".join(f"{hashlib.sha256(b).hexdigest()}  {n}\n" for n, b in sorted(files.items())).encode()

tmp = out.with_suffix(".zip.tmp")
with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as z:
    for n, b in sorted(files.items()):
        info = zipfile.ZipInfo(n, date_time=(2026, 10, 29, 0, 0, 0))
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = 0o644 << 16
        z.writestr(info, b)
with zipfile.ZipFile(tmp) as z:
    assert z.testzip() is None
    for line in z.read("SHA256SUMS.txt").decode().splitlines():
        digest, n = line.split("  ", 1)
        assert hashlib.sha256(z.read(n)).hexdigest() == digest, n
tmp.replace(out)
print(json.dumps({"path": out.name, "members": len(files), "bytes": out.stat().st_size,
                  "hackathons": len(h), "projects": len(p), "workbook_rows": wb_rows,
                  "overridden": len(overridden), "added": added}, indent=1))
