# Standing instruction: regenerate the compact winners corpus

Every time you finish an update to the hackathon census (new award units, new winners, corrected fields, or a new JSONL export), also regenerate the compact corpus. Do this as the last step of the update, before you report back.

## What the compact corpus is

One Markdown file that other agents use to generate hackathon ideas. It holds:
1. A "How to read" section with the dataset caveats.
2. A mechanism legend with density counts: how many winners and award units carry each mechanism tag.
3. An events table: one row per award unit with key, name, platform, results date, cash pool, winner count, submissions, duration, tracks, judging criteria, sponsor tech, existing-project rule and solo rule.
4. A winners table: one row per rewarded submission with event key, project, track, placement, mechanism tags, a short "what it does → differentiator" line, sponsor use and AI/Web3 role.

It is produced by a script, `compact_corpus.py`. Never write or edit the compact file by hand.

## Steps

1. Export the updated census as JSONL in the usual format (first line `record_type: dataset_guide`, then one `competition_with_projects` line per award unit), with the guide's `counts` updated.
2. Run:
   ```
   python3 -I compact_corpus.py <census.jsonl> hackathon_winners_compact_corpus_<YYYY_MM_DD>.md
   ```
   Use the same date stamp as the census export.
3. Read the script output. It ends with `CHECK PASSED` or `CHECK FAILED` and a list of problems.
   - **Count mismatch with the guide:** the guide's `counts` or the export is wrong. Fix the census, not the script, then rerun.
   - **Malformed rows:** a field contains something the cleaner didn't handle. Fix the `clean()` function in the script, then rerun.
   - **More than 15% of winners have no mechanism tag:** new kinds of projects are entering the corpus. Follow "Maintaining the tags" below.
4. Open the output and spot-check five random winners against the census: correct event key, placement, track, and a mechanism line that matches the record. Check that new award units appear in the events table.
5. Deliver the new compact file alongside the census, and report the change summary described at the end.

## When the census schema changes

If you rename, remove or add fields, or add a new record type, update the field mapping in `compact_corpus.py` in the same change. Keep the output columns, column order, section headings and tag names unchanged, because downstream agents rely on them. Rules for the mapping:
- `Mechanism` comes from `differentiators`, falling back to `solution`; the "what" prefix comes from `solution`. Strip "Researcher interpretation:" prefixes. Keep the truncation lengths (170 and 110 characters).
- `Sponsor use` combines `sponsor_technology_use` with the evidence notes: "code refs found" only when the latest review lists sponsor-source file references.
- `Cash pool` uses `cash_prize_pool_usd` only. Never substitute a mixed or advertised headline value.
- Blank or null stays blank. Never invent counts, amounts, links or placements.

If you can't map a new field cleanly, leave it out of the compact file and say so in your report.

## Maintaining the tags

Tags come from the `TAGS` list of regexes in the script, with a plain-English line for each in `LEGEND`.
- Look at the untagged winners and the newest winners. If a recurring mechanism has no tag (it appears in 5 or more winners across at least 3 award units), add a new tag: a regex in `TAGS` and a one-line meaning in `LEGEND`.
- If an existing regex produces obvious false positives (for example a short word matching inside longer words), tighten it with word boundaries.
- Do not rename or delete existing tags. If one becomes useless, say so in the report instead.
- After any tag change, rerun and confirm the density table still looks plausible: no tag should jump or collapse by more than half without an explanation.

## Report back

End your update report with a short "Compact corpus" section:
- File name, award-unit count and winner count, and the CHECK result.
- Award units added or removed since the previous compact file.
- Density changes worth noting (any tag that moved by 5 or more winners).
- Any script edits (schema mapping, cleaner, tags), with one line on why.
- Anything you couldn't map or verify.
