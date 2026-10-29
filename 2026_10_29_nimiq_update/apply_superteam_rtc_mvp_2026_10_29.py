#!/usr/bin/env python3
"""Idempotently upsert the reviewed Superteam Germany Road to Colosseum: Build your MVP unit and its ten winners.

Reads superteam_rtc_mvp_additions_2026_10_29.json; upserts by stable ID into hackathons.jsonl and
projects.jsonl, preserving existing record order and appending new records at the end.
Usage: python3 -I apply_superteam_rtc_mvp_2026_10_29.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
STYLE = {"ensure_ascii": False, "separators": (",", ":")}
payload = json.loads((HERE / "superteam_rtc_mvp_additions_2026_10_29.json").read_text(encoding="utf-8"))
for fname, key, items in (("hackathons.jsonl", "hackathon_id", payload["hackathons"]), ("projects.jsonl", "project_id", payload["projects"])):
    path = HERE / fname
    rows = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
    template = list(rows[0])
    idx = {r[key]: i for i, r in enumerate(rows)}
    for it in items:
        assert list(it) == template, f"{fname}: key order mismatch for {it[key]}"
        if it[key] in idx:
            rows[idx[it[key]]] = it
        else:
            rows.append(it)
    path.write_text("".join(json.dumps(r, **STYLE) + "\n" for r in rows), encoding="utf-8")
print(json.dumps({"hackathons": len(payload["hackathons"]), "projects": len(payload["projects"])}))
