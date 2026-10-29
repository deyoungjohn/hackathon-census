#!/usr/bin/env python3
"""Generate the three-sheet review workbook from the canonical JSONL pair.

Port of build_review_workbook.mjs (which needs the unavailable @oai/artifact-tool
runtime) to openpyxl. Layout, sheet names, column order, widths, date formats,
array separators and the Summary table are preserved. Summary counts are written
as values computed from the same rows (as the original script did) and are
re-verified against the data sheets after saving. The workbook contains no
formulas, so it needs no recalculation; booleans stay native TRUE/FALSE cells.

Usage (from the package directory):
    python3 -I build_review_workbook.py
Optional preview PNGs: python3 -I build_review_workbook.py --previews
"""
import json
import re
import os
import subprocess
import sys
from datetime import datetime

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

HERE = os.path.dirname(os.path.abspath(__file__))
OUTPUT = os.path.join(HERE, "2026_census_review.xlsx")
FONT = "Arial"
NAVY, BLUE, WHITE, GREY = "17365D", "4472C4", "FFFFFF", "666666"
DATE_KEYS_SUFFIX = ("_date", "_deadline")
WIDE_TEXT = {"judging_criteria", "eligibility_notes", "notes", "problem", "solution", "differentiators", "evidence_notes"}
ARRAYS = {"winner_project_ids", "source_urls", "tech_stack", "tracks", "domains", "ecosystems", "sponsor_technologies"}
ACRONYMS = {"ai": "AI", "usd": "USD", "url": "URL", "id": "ID", "git": "Git"}


def read_jsonl(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def title(key):
    return " ".join(ACRONYMS.get(p, p[:1].upper() + p[1:]) for p in key.split("_"))


def is_date_key(key):
    return key.endswith(DATE_KEYS_SUFFIX) or key == "retrieved_at"


def excel_value(key, value):
    if value is None:
        return None
    if isinstance(value, list):
        return " | ".join(str(v) for v in value)
    if is_date_key(key) and isinstance(value, str) and len(value) == 10:
        try:
            return datetime.strptime(value, "%Y-%m-%d")
        except ValueError:
            return value
    return value


def header_style(cell, fill):
    cell.fill = PatternFill("solid", fgColor=fill)
    cell.font = Font(name=FONT, bold=True, color=WHITE)
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)


def build():
    hackathons = read_jsonl("hackathons.jsonl")
    projects = read_jsonl("projects.jsonl")
    wb = Workbook()
    summary = wb.active
    summary.title = "Summary"
    base = Font(name=FONT)

    # Data sheets first so Summary formulas can reference them.
    sheet_info = {}
    for sheet_name, rows in (("Hackathons", hackathons), ("Winners", projects)):
        keys = list(rows[0].keys())
        for r in rows:
            if list(r.keys()) != keys:
                raise SystemExit(f"{sheet_name}: non-uniform key order in {r.get('hackathon_id') or r.get('project_id')}")
        ws = wb.create_sheet(sheet_name)
        for c, k in enumerate(keys, 1):
            header_style(ws.cell(1, c, title(k)), NAVY)
        for r_i, row in enumerate(rows, 2):
            for c, k in enumerate(keys, 1):
                cell = ws.cell(r_i, c, excel_value(k, row[k]))
                cell.font = base
                cell.alignment = Alignment(vertical="top", wrap_text=True)
                if is_date_key(k):
                    cell.number_format = "yyyy-mm-dd"
        for c, k in enumerate(keys, 1):
            col = get_column_letter(c)
            if is_date_key(k):
                width = 14
            elif k in ("name", "project", "hackathon_name"):
                width = 30
            elif k in WIDE_TEXT:
                width = 42
            elif k in ARRAYS:
                width = 34
            else:
                width = 18
            ws.column_dimensions[col].width = width
        ws.freeze_panes = "A2"
        ws.auto_filter.ref = f"A1:{get_column_letter(len(keys))}{len(rows) + 1}"
        sheet_info[sheet_name] = (keys, len(rows))

    # Summary
    summary.merge_cells("A1:D1")
    summary["A1"] = "2026 Hackathon Census — Main Corpus Review"
    summary["A1"].fill = PatternFill("solid", fgColor=NAVY)
    summary["A1"].font = Font(name=FONT, bold=True, color=WHITE, size=16)
    summary["A1"].alignment = Alignment(horizontal="center", vertical="center")
    summary.row_dimensions[1].height = 28

    h_keys, h_n = sheet_info["Hackathons"]
    p_keys, p_n = sheet_info["Winners"]
    metrics = [
        ("Metric", "Value"),
        ("Competition records", h_n),
        ("Rewarded submissions", p_n),
        ("Prize band", "$1,000–$50,000 standard; $51,000–$100,000 extended review"),
        ("Pre-start commit findings", sum(1 for p in projects if p["commits_before_hackathon_start"] is True)),
        ("Coverage", "Continuous from January 2026 (results announced from 2026-01-01 onward)"),
    ]
    for i, (a, b) in enumerate(metrics, 3):
        summary.cell(i, 1, a).font = base
        summary.cell(i, 1).alignment = Alignment(vertical="top")
        summary.cell(i, 2, b).font = base
        summary.cell(i, 2).alignment = Alignment(horizontal="left", wrap_text=True)
    header_style(summary["A3"], BLUE)
    header_style(summary["B3"], BLUE)

    summary.merge_cells("A9:D9")
    summary["A9"] = "Counts include independently judged prize tracks and repeated products across competitions."
    summary["A9"].font = Font(name=FONT, size=10, color=GREY)
    summary["A9"].alignment = Alignment(wrap_text=True, vertical="top")
    summary.row_dimensions[9].height = 30

    for c, h in enumerate(("Results month", "Hackathon", "Cash prize pool USD", "Winner count"), 1):
        header_style(summary.cell(10, c, h), BLUE)
    ordered = sorted(hackathons, key=lambda h: h["results_date"])
    for r, h in enumerate(ordered, 11):
        summary.cell(r, 1, h["results_date"][:7]).font = base
        summary.cell(r, 2, h["name"]).font = base
        cash = summary.cell(r, 3, h["cash_prize_pool_usd"])
        cash.font = base
        cash.number_format = "$#,##0"
        summary.cell(r, 4, h["winner_count"]).font = base
        for c in range(1, 5):
            summary.cell(r, c).alignment = Alignment(vertical="top", wrap_text=(c == 2))
    summary.column_dimensions["A"].width = 27
    summary.column_dimensions["B"].width = 50
    summary.column_dimensions["C"].width = 20
    summary.column_dimensions["D"].width = 20
    summary.freeze_panes = "A2"
    for ws in wb.worksheets:
        ws.page_setup.orientation = "landscape"
        ws.page_setup.fitToWidth = 1
        ws.page_setup.fitToHeight = 0
        ws.sheet_properties.pageSetUpPr.fitToPage = True

    wb.save(OUTPUT)
    verify(hackathons, projects)
    print(json.dumps({"output": os.path.basename(OUTPUT), "hackathons": h_n, "projects": p_n,
                      "hackathon_columns": len(h_keys), "project_columns": len(p_keys),
                      "expected_prestart_true": sum(1 for p in projects if p["commits_before_hackathon_start"] is True)}))


ERRORS = re.compile(r"^#(REF!|DIV/0!|VALUE!|NAME\?|N/A|NUM!|NULL!|SPILL!|CALC!)$")


def verify(hackathons, projects):
    wb = load_workbook(OUTPUT)
    s = wb["Summary"]
    assert s["B4"].value == len(hackathons) == wb["Hackathons"].max_row - 1
    assert s["B5"].value == len(projects) == wb["Winners"].max_row - 1
    ws = wb["Winners"]
    keys = list(projects[0].keys())
    col = keys.index("commits_before_hackathon_start") + 1
    assert s["B7"].value == sum(1 for r in range(2, ws.max_row + 1) if ws.cell(r, col).value is True)
    for sheet_name, rows in (("Hackathons", hackathons), ("Winners", projects)):
        ws = wb[sheet_name]
        assert [c.value for c in ws[1]] == [title(k) for k in rows[0].keys()]
    bad = [(w.title, c.coordinate) for w in wb for row in w.iter_rows() for c in row
           if c.data_type == "f" or (isinstance(c.value, str) and ERRORS.match(c.value))]
    assert not bad, bad
    print("workbook verification passed: counts, headers, no formulas, no error values")


def previews():
    out = os.path.join(HERE, "previews")
    os.makedirs(out, exist_ok=True)
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", out, OUTPUT],
                   check=True, capture_output=True)
    pdf = os.path.join(out, "2026_census_review.pdf")
    subprocess.run(["pdftoppm", "-png", "-r", "80", "-f", "1", "-l", "3", pdf, os.path.join(out, "page")], check=True)
    print(out)


if __name__ == "__main__":
    build()
    if "--previews" in sys.argv:
        previews()
