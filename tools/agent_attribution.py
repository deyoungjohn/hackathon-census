#!/usr/bin/env python3
"""Commit-attribution check used by the preflight (AGENTS.md §2). Reports only; nothing is blocked.

A valid commit message:
  * starts with "[<agent-id>] " (after an optional "fixup! ", "squash! " or "amend! " prefix);
  * has a trailer line "Agent-Id: <agent-id>" in its final paragraph;
  * uses the same identifier in both places;
  * names an identifier listed as active in AGENT_REGISTRY.md.

Usage:
  agent_attribution.py check-message <commit-msg-file>
  agent_attribution.py check-range <git-revision-range>     e.g. origin/main..HEAD
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = ROOT / "AGENT_REGISTRY.md"
ID_RE = r"[a-z0-9][a-z0-9-]{1,39}"
SUBJECT_RE = re.compile(rf"^(?:(?:fixup|squash|amend)! )*\[({ID_RE})\] \S")
TRAILER_RE = re.compile(rf"^Agent-Id: ({ID_RE})\s*$")


def registered_ids():
    ids = {}
    if not REGISTRY.exists():
        return ids
    for line in REGISTRY.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 7 and re.fullmatch(ID_RE, cells[0]):
            ids[cells[0]] = cells[6].lower()
    return ids


def problems_for(message, ids=None):
    ids = registered_ids() if ids is None else ids
    lines = [l for l in message.splitlines() if not l.startswith("#")]
    while lines and not lines[-1].strip():
        lines.pop()
    if not lines:
        return ["empty commit message"]
    out = []
    m = SUBJECT_RE.match(lines[0])
    subject_id = m.group(1) if m else None
    if not subject_id:
        out.append("subject must start with '[<agent-id>] ' (see AGENTS.md §2)")
    # final paragraph = trailer block
    block = []
    for l in reversed(lines):
        if not l.strip():
            break
        block.append(l)
    trailer_ids = [TRAILER_RE.match(l).group(1) for l in block if TRAILER_RE.match(l)]
    if len(trailer_ids) != 1:
        out.append("final paragraph must contain exactly one 'Agent-Id: <agent-id>' trailer")
    trailer_id = trailer_ids[0] if len(trailer_ids) == 1 else None
    if subject_id and trailer_id and subject_id != trailer_id:
        out.append(f"subject id '{subject_id}' differs from trailer id '{trailer_id}'")
    for ident in {i for i in (subject_id, trailer_id) if i}:
        status = ids.get(ident)
        if status is None:
            out.append(f"'{ident}' is not registered in AGENT_REGISTRY.md")
        elif status != "active":
            out.append(f"'{ident}' is registered with status '{status}', not active")
    return out


def check_message(path):
    probs = problems_for(Path(path).read_text(encoding="utf-8"))
    if probs:
        sys.stderr.write("Missing agent attribution (AGENTS.md §2):\n")
        for p in probs:
            sys.stderr.write(f"  - {p}\n")
        sys.stderr.write("Example:\n  [claude-lead] Short summary\n\n  Details.\n\n  Agent-Id: claude-lead\n")
        return 1
    return 0


def check_range(rev_range):
    shas = subprocess.run(["git", "-C", str(ROOT), "rev-list", rev_range], capture_output=True, text=True, check=True).stdout.split()
    ids = registered_ids()
    bad = 0
    for sha in shas:
        msg = subprocess.run(["git", "-C", str(ROOT), "log", "-1", "--format=%B", sha], capture_output=True, text=True, check=True).stdout
        probs = problems_for(msg, ids)
        if probs:
            bad += 1
            print(f"{sha[:10]} {msg.splitlines()[0] if msg else ''}")
            for p in probs:
                print(f"    - {p}")
    print(f"checked {len(shas)} commit(s) in {rev_range}: {bad} unattributed")
    return 1 if bad else 0


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "check-message":
        sys.exit(check_message(sys.argv[2]))
    if len(sys.argv) == 3 and sys.argv[1] == "check-range":
        sys.exit(check_range(sys.argv[2]))
    sys.stderr.write(__doc__)
    sys.exit(2)
