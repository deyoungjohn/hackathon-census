#!/usr/bin/env python3
"""Build comparative deep-review dossiers and gap items for records that lack them.

Inputs (package directory):
  hackathons.jsonl, projects.jsonl                       canonical records
  main_deep_review_dossiers_2026_11_26.jsonl, main_deep_review_gaps_2026_11_26.jsonl
                                                         previous dossiers/gaps (kept unless listed in REFRESH)
  main_deep_review_repository_evidence_2026_10_29.json, _2026_11_06.json, _2026_11_16.json, _2026_11_26.json, _2026_11_27.json
                                                         static repository/demo evidence (the later file wins)
Outputs:
  main_deep_review_dossiers_2026_11_27.jsonl, main_deep_review_gaps_2026_11_27.jsonl
  (previous objects in order, with REFRESH records rebuilt in place, then one object per newly covered record)
Usage: python3 -I build_dossiers_2026_11_27.py
Patch phase (2026-11-27): records whose award-time code was read on 2026-11-27 keep their dossier but gain
development_evidence["award_time_code_read_2026_11_27"], and their gap list drops the code-read and repository labels it settles.
The dossiers are source-bounded: static repository reads, HTTP checks and recorded evidence only.
No code execution, video viewing, wallet connection or payout verification.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATE = "2026-11-27"
REFRESH = set()
SELECTION = {
    "solana-hackathons:stocklana:main-2026": "Panel-judged main track on hackathons.solana.com; placements published by the organizer.",
    "solana-hackathons:stocklana:clawpump-2026": "Sponsor-judged bounty within the Stocklana event; single published recipient.",
    "nimiq:mini-apps-competition:2026:cycle1": "Nimiq Community Council scoring of all cycle submissions; overall places plus Council special mentions.",
    "nimiq:mini-apps-competition:2026:cycle2": "Nimiq Community Council scoring of all cycle submissions; overall places plus Council special mentions.",
    "hedera:scaffold-hbar-template-bounty:2026": "Pass/fail eligibility gate, then a judging panel scoring templates out of 100; five equal awards.",
    "bnb:tokenized-stocks-2026": "Organizer screening, then panel judging with published weights; five ranked main-track places plus two cross-submission special prizes.",
    "solana-hackathons:stocklana:meteora-dbc-2026": "Sponsor-judged bounty within the Stocklana event (Meteora); five paid awards recorded on the platform.",
    "solana-hackathons:stocklana:prestocks-2026": "Sponsor-judged bounty within the Stocklana event (PreStocks); three paid awards recorded on the platform.",
    "solana-hackathons:stocklana:tessera-2026": "Sponsor-judged bounty within the Stocklana event (Tessera); single recipient recorded on the platform.",
    **{f"monad:metropolis-2026:track-0{i}": "Monad Metropolis per-track panel judging (14–27 Oct 2026) on five weighted criteria; three equal $10,000 winners." for i in range(1, 5)},
    "monad:metropolis-2026:grand-champion": "Monad Metropolis overall winner picked across all four tracks.",
    **{f"monad:metropolis-2026:{b}": "Sponsor-judged Monad Metropolis partner bounty; recipients listed on the official Metropolis page." for b in ["bounty-envio", "bounty-cleanverse", "bounty-kuru-a", "bounty-kuru-b", "bounty-dynamic", "bounty-chainlink", "bounty-perpl-a", "bounty-perpl-b", "bounty-privy", "bounty-nansen", "bounty-agora-trading", "bounty-agora-payments", "bounty-mera-ux", "bounty-mera-keys", "bounty-metamask", "bounty-monad-foundation-5k", "bounty-aurora-intents"]},
    "solana-mobile:clock-in-2026:main": "Panel of seven judges (Solana, Helius, Solana Foundation, Solana Mobile, EthelSec) ranking all CLOCK IN submissions; ten paid places published by Solana Mobile.",
    "solana-mobile:clock-in-2026:skr-integration": "Separate $10,000 SKR prize for the most creative and meaningful SKR integration among all CLOCK IN entries; single published winner.",
    "superteam:listing:fc4526b4-8b27-4cee-92c7-ae0d9c662a0d": "Superteam Germany judging of Superteam Earn submissions against six published criteria; ten ranked places.",
}


def jsonl(name):
    return [json.loads(l) for l in (HERE / name).read_text(encoding="utf-8").splitlines() if l.strip()]


H = {h["hackathon_id"]: h for h in jsonl("hackathons.jsonl")}
P = jsonl("projects.jsonl")
old_d = jsonl("main_deep_review_dossiers_2026_11_26.jsonl")
old_g = jsonl("main_deep_review_gaps_2026_11_26.jsonl")
EV = json.loads((HERE / "main_deep_review_repository_evidence_2026_10_29.json").read_text(encoding="utf-8"))
EV.update(json.loads((HERE / "main_deep_review_repository_evidence_2026_11_06.json").read_text(encoding="utf-8")))
EV.update(json.loads((HERE / "main_deep_review_repository_evidence_2026_11_16.json").read_text(encoding="utf-8")))
EV.update(json.loads((HERE / "main_deep_review_repository_evidence_2026_11_26.json").read_text(encoding="utf-8")))
EV27 = json.loads((HERE / "main_deep_review_repository_evidence_2026_11_27.json").read_text(encoding="utf-8"))
EV.update(EV27)
KEYS = list(old_d[0])
have = {d["project_id"] for d in old_d} - REFRESH
refreshed_d, refreshed_g = {}, {}
new_d, new_g = [], []
for p in P:
    if p["project_id"] in have:
        continue
    h = H[p["hackathon_id"]]
    ev = EV.get(p["project_id"], {})
    peers = [x for x in h["winner_project_ids"] if x != p["project_id"]]
    sha = (ev.get("deadline_bounded_commit") or "").split(" ")[0] or None
    interp = p["differentiators"] or p["solution"]
    if ev.get("status") == "cloned":
        if sha:
            attribution = (f"Default-branch commit {sha} ({ev['deadline_bounded_commit'].split(' ')[1]}) is the last one at or before the "
                           f"{ev['deadline_boundary']} boundary; README present at that commit: {ev.get('readme_at_deadline')}. "
                           f"{ev.get('commits_after_deadline_default_branch', 0)} default-branch commits follow it. Not a certified submitted SHA.")
            check = (f"Run the documented core flow at commit {sha[:12]} with test fixtures in an isolated environment and compare it with the awarded description; "
                     "no funds, wallets or accounts.")
        else:
            attribution = f"No default-branch commit exists at or before the {ev.get('deadline_boundary')} boundary; the public repository postdates the deadline."
            check = "Locate the submitted source revision; the public repository was created after the deadline."
        boundary = f"Deadline boundary {ev.get('deadline_boundary')}; earliest visible commit {ev.get('earliest', '').split(' ')[-1]}."
    else:
        attribution = {"not_publicly_retrievable": "Submitted repository not publicly retrievable on " + DATE + ".",
                       "no_repository": "No public repository linked.",
                       "not_a_repository_url": "Linked URL is a profile, not a repository."}.get(ev.get("status"), "Repository not checked.")
        boundary = "No repository history available."
        check = "Obtain the submitted repository or a reviewer build and confirm the core flow shown in the demo."
    refs = ev.get("sponsor_refs_at_deadline") or []
    demo = (f"HTTP {ev['demo_http']} on {DATE}; no audiovisual or core-flow observation" if ev.get("demo_http")
            else ("Demo URL recorded but not checked" if p["demo_url"] else "No demo URL recorded"))
    d = {
        "project_id": p["project_id"], "project": p["project"], "hackathon_id": p["hackathon_id"],
        "placement": p["placement"], "track": p["track"], "problem": p["problem"], "recorded_solution": p["solution"],
        "judging_alignment": {
            "selection_mechanism": SELECTION.get(p["hackathon_id"], "Sponsor judging of Superteam Earn listing submissions; roster from the public active-winner endpoint." if p["hackathon_id"].startswith("superteam:listing:") else "See hackathon record."),
            "published_criteria": h["judging_criteria"],
            "researcher_inference": ("Researcher interpretation: " + interp) if interp else None,
            "decisive_next_check": check, "actual_judge_scores": None, "same_unit_comparator_ids": peers},
        "sponsor_usage": {
            "recorded_assessment": p["sponsor_technology_use"], "declared_technologies": p["tech_stack"],
            "source_file_references": refs, "execution_verified": False},
        "differentiation": {"researcher_interpretation": ("Researcher interpretation: " + interp) if interp else None,
                            "independent_outcome_validation": False},
        "demo_evidence": {"recorded_url": p["demo_url"], "state": demo, "full_video_reviewed": False, "core_flow_replicated": False},
        "development_evidence": {"pre_start_verified": p["commits_before_hackathon_start"], "boundary": boundary,
                                 "award_time_attribution": attribution, "repository": p["repo_url"]},
        "documented_limits": (p["evidence_notes"] or "") + (" Static sponsor references at the deadline-bounded commit are file matches only, not runtime integration." if refs else ""),
        "prior_strategy_coding": None, "review_status": "source_bounded_comparative_dossier", "fully_replicated": False,
        "source_urls": p["source_urls"], "reviewed_at": DATE,
    }
    assert list(d) == KEYS
    target_d = refreshed_d if p["project_id"] in REFRESH else None
    missing = ["Direct demo/video inspection", "Independent core-flow validation"] + ([] if (ev.get("status") == "cloned" and sha) else ["Award-time source not attributable" if ev.get("status") in ("cloned", "not_publicly_retrievable", "not_a_repository_url") else "Awarded revision attribution"])
    if p["team_size"] is None:
        missing.append("Human team size")
    if p["deployed_contracts"] is not True:
        missing.append("Deployment verification")
    if ev.get("status") != "cloned":
        missing.append("Public source repository")
    if p["project"].startswith("Colosseum Arena project"):
        missing.append("Public project name")
    gap = {"project_id": p["project_id"], "project": p["project"], "missing_evidence": missing,
           "decisive_next_check": check, "source_urls": p["source_urls"]}
    if target_d is not None:
        refreshed_d[p["project_id"]], refreshed_g[p["project_id"]] = d, gap
    else:
        new_d.append(d)
        new_g.append(gap)
old_d = [refreshed_d.get(x["project_id"], x) for x in old_d]
old_g = [refreshed_g.get(x["project_id"], x) for x in old_g]
assert set(refreshed_d) == REFRESH

CODE_GAPS = {"accessible bounded code evidence", "award-era source/version attribution", "Awarded revision attribution"}
REPO_GAPS = {"attributable public repository", "Public source repository"}
Pn = {p["project_id"]: p for p in P}
patched = 0
for dd, gg in zip(old_d, old_g):
    assert dd["project_id"] == gg["project_id"]
    ev = EV27.get(dd["project_id"])
    if not ev:
        continue
    st = ev.get("status"); sha = (ev.get("deadline_bounded_commit") or "").split(" ")[0] or None
    if st == "cloned" and sha:
        summary = {"status": "read_at_deadline_commit", "repository": ev.get("repo"), "deadline_boundary": ev.get("deadline_boundary"), "boundary_rule": ev.get("boundary_rule"),
                   "deadline_bounded_commit": ev.get("deadline_bounded_commit"), "commits_by_deadline": ev.get("commits_by_deadline"), "commits_after_deadline_default_branch": ev.get("commits_after_deadline_default_branch"),
                   "earliest_commit": ev.get("earliest"), "authors_by_deadline": ev.get("authors_by_deadline"), "ai_coauthored_by_deadline": ev.get("ai_coauthored_by_deadline"),
                   "source_files": ev.get("source_files"), "test_files": ev.get("test_files"), "contract_files": ev.get("contract_files"), "languages": ev.get("languages"),
                   "readme_at_deadline": ev.get("readme_at_deadline"), "readme_head_at_deadline": ev.get("readme_head_at_deadline"), "sponsor_refs_at_deadline": ev.get("sponsor_refs_at_deadline"),
                   "note": "Static read of the default branch at the last commit at or before the boundary; not a certified submitted SHA. No code executed."}
        drop = CODE_GAPS | REPO_GAPS; add = []
    else:
        reason = {"not_publicly_retrievable": "The linked repository is private or removed (clone refused without credentials) on 2026-11-27.",
                  "not_a_repository_url": "The linked URL is not a repository.",
                  "cloned": "The public repository has no commit at or before the deadline boundary; it postdates the submission.",
                  "no_deadline_recorded": "No submission deadline is recorded, so no award-time commit can be bounded."}.get(st, "Not checked.")
        summary = {"status": "award_time_source_not_attributable", "repository": ev.get("repo"), "reason": reason, "earliest_commit": ev.get("earliest"), "deadline_boundary": ev.get("deadline_boundary")}
        drop = CODE_GAPS | (REPO_GAPS if st == "cloned" else set()); add = ["Award-time source not attributable"]
    dd["development_evidence"] = {**dd["development_evidence"], "award_time_code_read_2026_11_27": summary}
    dd["reviewed_at"] = DATE
    if Pn[dd["project_id"]]["repo_url"] and dd["development_evidence"].get("repository") is None and "repository" in dd["development_evidence"]:
        dd["development_evidence"]["repository"] = Pn[dd["project_id"]]["repo_url"]
    gg["missing_evidence"] = [x for x in gg["missing_evidence"] if x not in drop] + [a for a in add if a not in gg["missing_evidence"]]
    if Pn[dd["project_id"]]["team_size"] is not None:
        gg["missing_evidence"] = [x for x in gg["missing_evidence"] if x != "Human team size"]
    patched += 1
for name, rows in (("main_deep_review_dossiers_2026_11_27.jsonl", old_d + new_d), ("main_deep_review_gaps_2026_11_27.jsonl", old_g + new_g)):
    (HERE / name).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
ids = {d["project_id"] for d in old_d + new_d}
assert ids == {p["project_id"] for p in P}, "dossier coverage does not match canonical projects"
print(json.dumps({"previous": len(old_d), "refreshed": len(refreshed_d), "patched_2026_11_27": patched, "added": len(new_d), "total": len(old_d) + len(new_d), "canonical_projects": len(P)}))
