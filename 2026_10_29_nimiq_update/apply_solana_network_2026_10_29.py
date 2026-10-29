#!/usr/bin/env python3
"""Apply the reviewed Solana launch-network backfill (Research_Strategy §37).

Reads solana_network_backfill_2026_10_29.json and, for each listed project:
  * replaces any existing leading "Solana network:" line in evidence_notes with the reviewed line;
  * sets deployed_contracts to true only where the payload records verified deployment
    of the project's own program (never sets it false);
  * appends explorer URLs for verified programs to source_urls (deduplicated);
  * sets retrieved_at to the check date.
Idempotent: rerunning produces identical output. Preserves key order and all other values.
Usage: python3 -I apply_solana_network_2026_10_29.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAYLOAD = json.loads((HERE / "solana_network_backfill_2026_10_29.json").read_text(encoding="utf-8"))
STYLE = {"ensure_ascii": False, "separators": (",", ":")}
PREFIX = "Solana network: "

path = HERE / "projects.jsonl"
rows = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
by_id = {r["project_id"]: r for r in rows}
changed = 0
for item in PAYLOAD["records"]:
    p = by_id[item["project_id"]]
    before = json.dumps(p, **STYLE)
    notes = p["evidence_notes"] or ""
    if notes.startswith(PREFIX):
        notes = notes.split("\n", 1)[1] if "\n" in notes else ""
    p["evidence_notes"] = item["network_line"] + ("\n" + notes if notes else "")
    if item["deployed_contracts"] is True:
        p["deployed_contracts"] = True
    for u in item["add_source_urls"]:
        if u not in p["source_urls"]:
            p["source_urls"].append(u)
    p["retrieved_at"] = "2026-10-29"
    changed += json.dumps(p, **STYLE) != before
path.write_text("".join(json.dumps(r, **STYLE) + "\n" for r in rows), encoding="utf-8")
print(json.dumps({"records_in_payload": len(PAYLOAD["records"]), "records_changed": changed}))
