#!/usr/bin/env python3
"""Repository preflight. Run before starting work and before pushing.

    python3 -I tools/preflight.py [--range origin/main..HEAD]

Checks:
  1. the commit hook is enabled (core.hooksPath = .githooks);
  2. release.json points at files that exist;
  3. root copies are byte-identical to the current package copies;
  4. the canonical corpus validator passes and matches release.json counts;
  5. root SHA256SUMS.txt entries match;
  6. every commit not yet on origin/main carries a registered agent identifier.
Exits nonzero if any check fails.
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import agent_attribution  # noqa: E402

results = []


def record(name, ok, detail=""):
    results.append((name, ok, detail))


def git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True)


def main():
    rev_range = "origin/main..HEAD"
    if "--range" in sys.argv:
        rev_range = sys.argv[sys.argv.index("--range") + 1]

    hooks = git("config", "core.hooksPath").stdout.strip()
    record("commit hook enabled", hooks == ".githooks", f"core.hooksPath={hooks or '(unset)'}; run: git config core.hooksPath .githooks")

    release = json.loads((ROOT / "release.json").read_text(encoding="utf-8"))
    pkg = ROOT / release["package_dir"]
    missing = [n for n in (release["package_dir"], release["package_zip"], release["strategy"],
                           release["nested_census"], release["compact_corpus"]) if not (ROOT / n).exists()]
    record("release.json targets exist", not missing, ", ".join(missing))

    mismatched = [n for n in release["root_copies_must_match_package"]
                  if not (ROOT / n).is_file() or not (pkg / n).is_file() or (ROOT / n).read_bytes() != (pkg / n).read_bytes()]
    record("root copies match package", not mismatched, ", ".join(mismatched))

    v = subprocess.run(["node", "validate_corpus.mjs"], cwd=pkg, capture_output=True, text=True)
    try:
        out = json.loads(v.stdout.strip().splitlines()[-1])
    except (ValueError, IndexError):
        out = {}
    c = release["counts"]
    ok = (v.returncode == 0 and out.get("status") == "PASS" and out.get("hackathons") == c["award_units"]
          and out.get("projects") == c["rewarded_submissions"] and out.get("verified_pre_event_commits") == c["verified_pre_start_flags"])
    record("corpus validator", ok, (v.stdout.strip() or v.stderr.strip())[-300:] + ("" if ok else " (or counts differ from release.json)"))

    bad = []
    sums = ROOT / "SHA256SUMS.txt"
    for line in sums.read_text(encoding="utf-8").splitlines() if sums.exists() else []:
        digest, name = line.split("  ", 1)
        f = ROOT / name
        if not f.is_file() or hashlib.sha256(f.read_bytes()).hexdigest() != digest:
            bad.append(name)
    record("root SHA256SUMS.txt", sums.exists() and not bad, ", ".join(bad))

    if git("rev-parse", "--verify", "-q", rev_range.split("..")[0]).returncode == 0:
        r = subprocess.run([sys.executable, "-I", str(ROOT / "tools" / "agent_attribution.py"), "check-range", rev_range],
                           capture_output=True, text=True)
        record("commit attribution", r.returncode == 0, r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr.strip())
        if r.returncode:
            print(r.stdout)
    else:
        record("commit attribution", False, f"cannot resolve {rev_range}; run git fetch origin main")

    width = max(len(n) for n, _, _ in results)
    for name, ok, detail in results:
        print(f"{'PASS' if ok else 'FAIL'}  {name.ljust(width)}  {detail if not ok or name in ('corpus validator', 'commit attribution') else ''}".rstrip())
    failed = [n for n, ok, _ in results if not ok]
    print("PREFLIGHT " + ("PASSED" if not failed else f"FAILED ({len(failed)})"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
