#!/usr/bin/env python3
"""Compact a hackathon-census JSONL (guide line + competition_with_projects lines)
into one Markdown file: event table (tracks, criteria, sponsor tech) + winners table
(track, placement, mechanism tags, mechanism, sponsor use) + mechanism density.

Usage: python3 -I compact_corpus.py <input.jsonl> <output.md>
"""
import json, re, sys, collections

# Mechanism taxonomy: tag -> regex over problem/solution/differentiators/name/track.
TAGS = [
    ("GATE",      r"polic|guard|preflight|firewall|kill switch|spending limit|budget|approv|mandate|fail-closed|refus|constrain|bounded|permission|session key|limits|intercept|before execution|screen(?:ing)? (?:transactions?|payments?|actions?|execution|intents?)"),
    ("RECEIPT",   r"receipt|attest|proof|verifiab|audit|provenance|evidence|tamper|traceab"),
    ("ESCROW",    r"escrow|bond|dispute|refund"),
    ("PAY",       r"payment|x402|pay-per|paid|settle|checkout|subscription|payroll|invoice|remittance|stablecoin|usdc|usdt|merchant|loyalty|cashback|reward points|fiat"),
    ("MARKET",    r"marketplace|hire|hiring|agent services|service market|bounty|procurement"),
    ("PRIVACY",   r"confidential|encrypt|\bfhe\b|private|privacy|zero-knowledge|\bzk|\btee\b|secret|hidden"),
    ("CREDIT",    r"lend|credit|loan|collateral|debt|borrow|liquidat|underwrit|microcredit"),
    ("TRADING",   r"\btrad(?:e|es|ing|er|ers)\b|derivativ|\boptions?\b|perp|yield|vault|portfolio|swap|liquidity|rebalanc|prediction[- ]market|\bdex\b|\bfx\b|hedg|insurance|coverage|launchpad"),
    ("IDENTITY",  r"identity|reputation|\bens\b|passport|\bkyc\b|credential|\bname\b|subdomain|\bdid\b"),
    ("DEVTOOL",   r"\bmcp\b|\bsdk\b|skill|toolkit|\bcli\b|developer|node for|plugin|linter|framework|library|\bapis?\b|workflow|pull requests?|code migration|n8n|node editor"),
    ("DATA",      r"index|analytic|monitor|risk scor|intelligence|oracle|signal|dashboard|research|insight|detect"),
    ("RWA",       r"real-world|\brwa\b|tokeniz|receivable|real estate|tokenized (?:shares|equities)|equities"),
    ("CHANNEL",   r"\bsms\b|telegram|browser extension|extension|hardware|\bvoice\b|keypad|\batm\b|\bgsm\b|whatsapp|\bline\b beta|slack|discord|phone|device|esp32|arduino|insole"),
    ("GAME",      r"\bgame|gameplay|player|\bplay\b|poker|blackjack|lottery|\bprize[- ]linked\b|\bprize (?:savings|pools?)\b"),
    ("MEMORY",    r"memory"),
    ("MULTIAGENT",r"multi-agent|multiple agents|agents? (?:coordinat|cooperat|council|swarm)|four agents|specialist agents|orchestrat"),
    ("VERTICAL",  r"health|clinic|medical|patient|therap|veterin|education|learner|student|farm|agri|irrigat|\besg\b|supply chain|donat|charit|\baid\b|wedding|travel|real estate|creator|music|audio|fashion|property|elder|employee|onboarding|maritime|expedition|photo|flower|residential|cooking|inheritance|ticket|livestream|kids|meet new people|social app"),
    ("WORKSPACE", r"\bworkspaces?\b|\b(?:task|project|product)[ -]planning\b"),
]
TAGRX = [(t, re.compile(p, re.I)) for t, p in TAGS]
LEGEND = {
    "GATE": "Policy/limit/approval/fail-closed boundary between intent and execution",
    "RECEIPT": "Verifiable receipt, attestation, proof or audit trail",
    "ESCROW": "Escrow, bonds, refunds or dispute handling",
    "PAY": "Payments, settlement, billing, payroll, stablecoin flows",
    "MARKET": "Marketplace / hiring / procurement between parties or agents",
    "PRIVACY": "Confidential compute, encryption, FHE, ZK, TEE",
    "CREDIT": "Lending, credit, collateral, liquidation protection",
    "TRADING": "Trading, vaults, yield, derivatives, liquidity, prediction markets",
    "IDENTITY": "Identity, reputation, names, credentials",
    "DEVTOOL": "SDK, MCP server, agent skill, CLI, developer tooling",
    "DATA": "Indexing, analytics, monitoring, oracles, signals",
    "RWA": "Real-world assets, tokenized receivables/equities",
    "CHANNEL": "Delivered through an existing channel or device (SMS, Telegram, extension, hardware)",
    "GAME": "Game, arena, lottery or prize mechanics",
    "MEMORY": "Persistent agent memory",
    "MULTIAGENT": "Multiple cooperating/specialist agents",
    "VERTICAL": "Non-crypto domain vertical (health, education, agri, creators...)",
    "WORKSPACE": "Persistent workspaces organizing task context, collaboration, planning or editable assets",
}

def clean(s, n=None):
    if s is None:
        return ""
    s = re.sub(r"Researcher interpretation:\s*", "", str(s))
    s = re.sub(r"\s+", " ", s).strip().replace("|", "/")
    if n and len(s) > n:
        s = s[: n - 1].rsplit(" ", 1)[0] + "…"
    return s

def sponsor_use(p):
    label = p.get("sponsor_technology_use")
    ev = p.get("evidence_notes") or ""
    all_ev = ev
    # Prefer the newest dated review; earlier references do not certify this review.
    reviews = list(re.finditer(r"(?:Deep review|Review)\s*(\d{4}-\d{2}-\d{2}):", ev, re.I))
    if reviews:
        latest = max(range(len(reviews)), key=lambda i: (reviews[i].group(1), i))
        start = reviews[latest].end()
        end = reviews[latest + 1].start() if latest + 1 < len(reviews) else len(ev)
        ev = ev[start:end]
    matches = re.findall(r"sponsor-source references\s+(.+?)(?=\.\s+(?:Demo:|Pre-start|Static)|\n|$)", ev, re.I)
    last = matches[-1].strip() if matches else ""
    has_file = bool(re.search(r"(?:[\w@.+-]+/)*[\w@.+-]+\.(?:tsx?|jsx?|mjs|cjs|py|rs|go|sol|move|json|toml|yaml|yml|sh|md|sql|html|css)\b", last, re.I))
    if last and "not established" not in last.lower() and has_file:
        code = "code refs found"
    elif "builder_or_organizer_description_only" in all_ev:
        code = "description only"
    else:
        code = "unverified"
    lab = {"load_bearing": "load-bearing (assessed)", "unknown": "unassessed"}.get(label, label)
    return f"{lab}; {code}" if lab else ""

def money(v):
    return "" if v is None else f"${v:,.0f}"

def main(src, dst):
    lines = [json.loads(l) for l in open(src, encoding="utf-8") if l.strip()]
    guide = next((l for l in lines if l.get("record_type") == "dataset_guide"), {})
    comps = [l for l in lines if l.get("record_type") == "competition_with_projects"]
    comps.sort(key=lambda c: (c["hackathon"].get("results_date") or "", c["hackathon"]["name"]))

    ev_rows, win_rows = [], []
    tag_projects = collections.Counter()
    tag_events = collections.defaultdict(set)
    n_proj = 0
    for i, c in enumerate(comps, 1):
        h = c["hackathon"]
        key = f"E{i:02d}"
        ev_rows.append("| " + " | ".join([
            key, clean(h["name"]), clean(h.get("platform")), clean(h.get("results_date")),
            money(h.get("cash_prize_pool_usd")), clean(h.get("winner_count")),
            clean(h.get("submissions")), clean(h.get("duration_days")),
            clean("; ".join(h.get("tracks") or [])),
            clean(h.get("judging_criteria")),
            clean(", ".join(h.get("sponsor_technologies") or [])),
            clean(h.get("existing_project_allowed")), clean(h.get("solo_allowed")),
        ]) + " |")
        for p in c["projects"]:
            n_proj += 1
            text = " ".join(clean(p.get(k)) for k in ("project", "problem", "solution", "differentiators", "track"))
            tags = [t for t, rx in TAGRX if rx.search(text)]
            for t in tags:
                tag_projects[t] += 1
                tag_events[t].add(key)
            mech = clean(p.get("differentiators") or p.get("solution"), 170) or "(not recovered)"
            what = clean(p.get("solution"), 110) if p.get("differentiators") else ""
            win_rows.append("| " + " | ".join([
                key, clean(p["project"]), clean(p.get("track")), clean(p.get("placement"), 60),
                " ".join(tags) or "—",
                (what + " → " if what else "") + mech,
                sponsor_use(p),
                f"{p.get('ai_role') or '?'}/{p.get('web3_role') or '?'}",
            ]) + " |")

    out = []
    out.append("# Hackathon Winners — Compact Corpus\n")
    out.append(f"Source: `{src.split('/')[-1]}` (census exported {guide.get('exported_at','?')}, research update {guide.get('last_research_update','?')}). "
               f"{len(comps)} award units, {n_proj} rewarded submission records. Generated by `compact_corpus.py`.\n")
    out.append("## How to read this file\n")
    award_unit_note = guide.get("award_unit_note") or "**Award unit ≠ parent hackathon.** Sponsor tracks of one event (e.g. ETHGlobal Lisbon — The Graph vs 0G) are separate units. The same product can win in several units (e.g. Bundie, buddy., StableCorp, The Credit Capsule)."
    out.append("- " + award_unit_note)
    out.append("- **Descriptions are entrant/organizer claims**, condensed. They are not performance audits. A win does not imply a viable product.")
    out.append("- **No causal win model.** Only winners are listed; losing submissions with the same idea are invisible (survivorship bias).")
    out.append("- **Mechanism tags** are keyword-derived (see legend); treat them as a map for clustering, not ground truth. `Mechanism` = what it does → what set it apart, as recorded.")
    out.append("- **Sponsor use**: `load-bearing (assessed)` = researcher judged the sponsor tech essential; `unassessed` = not judged. Second half: `code refs found` = sponsor references seen in the public repo; `description only` = only claimed in text; `unverified` = no evidence either way.")
    out.append("- **Cash pool** uses only `cash_prize_pool_usd`; it never substitutes an advertised headline. Blank means unavailable, not zero. Consult the canonical notes for token valuation, mixed benefits and payment uncertainty.")
    out.append("- `AI/Web3` = recorded role of AI and of blockchain in the project (core/supporting/none/unknown).\n")

    out.append("## Mechanism legend and density\n")
    out.append("Density = keyword-tagged rewarded submission records and distinct recorded award units. Repeated products and overlapping tags are counted. Density does not establish judge preferences, future competition, unique-product prevalence or winning odds.\n")
    out.append("| Tag | Meaning | Winning projects | Award units |")
    out.append("|---|---|---|---|")
    for t, _ in TAGS:
        out.append(f"| {t} | {LEGEND[t]} | {tag_projects[t]} | {len(tag_events[t])} |")
    out.append("")

    out.append("## Events (award units)\n")
    out.append("| Key | Event / award unit | Platform | Results | Cash pool | Winners | Submissions | Days | Tracks | Judging criteria | Sponsor tech | Existing project allowed | Solo |")
    out.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    out.extend(ev_rows)
    out.append("")
    out.append("## Winners\n")
    out.append("| Event | Project | Track | Placement | Mechanism tags | Mechanism (what → differentiator) | Sponsor use | AI/Web3 |")
    out.append("|---|---|---|---|---|---|---|---|")
    out.extend(win_rows)
    out.append("")
    open(dst, "w", encoding="utf-8").write("\n".join(out))
    print(f"wrote {dst}: {len(comps)} events, {n_proj} projects")

    # Self-check: counts vs guide, table shape, untagged share.
    problems = []
    counts = guide.get("counts") or {}
    exp_u = counts.get("competitions_or_independently_judged_award_units")
    exp_p = counts.get("rewarded_submission_records")
    if exp_u is not None and exp_u != len(comps):
        problems.append(f"award units: guide says {exp_u}, found {len(comps)}")
    if exp_p is not None and exp_p != n_proj:
        problems.append(f"projects: guide says {exp_p}, found {n_proj}")
    for name, rows, cols in (("events", ev_rows, 13), ("winners", win_rows, 8)):
        bad = [r for r in rows if r.count("|") != cols + 1]
        if bad:
            problems.append(f"{len(bad)} malformed {name} rows")
    no_tags = sum(1 for r in win_rows if r.split(" | ")[4].strip() == "—")
    print(f"rows with no mechanism tag: {no_tags} ({no_tags / max(n_proj, 1):.0%})")
    if no_tags / max(n_proj, 1) > 0.15:
        problems.append("more than 15% of winners have no mechanism tag; review the TAGS taxonomy")
    if problems:
        print("CHECK FAILED:\n- " + "\n- ".join(problems))
        sys.exit(1)
    print("CHECK PASSED")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
