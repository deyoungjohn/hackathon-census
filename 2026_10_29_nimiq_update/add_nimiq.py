import json, pathlib

root = pathlib.Path('.')
hs = [json.loads(l) for l in (root/'hackathons.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()]
ps = [json.loads(l) for l in (root/'projects.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()]
HKEYS = list(hs[0].keys()); PKEYS = list(ps[0].keys())

C1='nimiq:mini-apps-competition:2026:cycle1'
C2='nimiq:mini-apps-competition:2026:cycle2'
B1='https://www.nimiq.com/blog/mini-apps-competition-cycle-1-winner-announcement'
B2='https://www.nimiq.com/blog/mini-apps-competition-cycle-2-winner-announcement'
RULES='https://miniappscompetition.com/rules'
SCORE='https://miniappscompetition.com/scoring'
CYCLES='https://miniappscompetition.com/cycles'
XSPEC='https://x.com/nimiq/status/2111049515037753803'
X2='https://x.com/nimiq/status/2108197679004078195'

cycle1 = {
 'hackathon_id': C1,
 'name': 'Nimiq Mini Apps Competition — Cycle 1',
 'organizer': 'Nimiq Foundation / Nimiq Community Council',
 'platform': 'Other',
 'status': 'completed',
 'results_date': '2026-08-14',
 'winner_count': 5,
 'winner_project_ids': [
   'nimiq:mini-apps-competition:2026:cycle1:nimiq-space',
   'nimiq:mini-apps-competition:2026:cycle1:nimjump',
   'nimiq:mini-apps-competition:2026:cycle1:nimquest',
   'nimiq:mini-apps-competition:2026:cycle1:nimiq-bazar',
   'nimiq:mini-apps-competition:2026:cycle1:nimble',
 ],
 'prize_pool_usd': 17000,
 'cash_prize_pool_usd': 17200,
 'prize_review_band': '$1k–$50k',
 'largest_individual_prize_usd': 10000,
 'prize_type': 'cash_or_token',
 'registrations': None,
 'submissions': 62,
 'track_count': 2,
 'tracks': ['Overall', 'Community Council Special Mention'],
 'judging_criteria': 'The Nimiq Community Council scored all 62 submissions across four categories. The published scoring guide lists functionality, reliability and usefulness; Nimiq Pay and Nimiq integration; real usage; design and UX; and the builder promotion checklist. Exact Cycle 1 numeric weights were not recovered.',
 'domains': ['Web3', 'Blockchain', 'Consumer'],
 'ecosystems': ['Nimiq', 'Nimiq Pay'],
 'sponsor_technologies': ['Nimiq Pay', 'Nimiq Mini Apps Framework', 'NIM', 'USDT'],
 'start_date': '2026-07-06',
 'submission_deadline': '2026-07-31',
 'duration_days': 26,
 'geographic_restrictions': '18+; open worldwide except OFAC-sanctioned jurisdictions; individuals or teams of up to 5; one submission per team per cycle; public GitHub repository under MIT; Nimiq wallet required for payout.',
 'student_friendly': 'yes',
 'existing_project_allowed': 'yes_conditional',
 'original_build_required': 'partial',
 'open_source_required': 'yes',
 'solo_allowed': 'yes',
 'max_team_size': 5,
 'required_ecosystem_knowledge': 'low_to_moderate',
 'eligibility_notes': 'Cycle 1 ran 2026-07-06 to 2026-07-31. Entry was free. Builders could adapt existing apps or templates when Nimiq Pay was a meaningful core integration and rights were cleared; winning apps could not be resubmitted in later cycles, while non-winners could re-enter with significant improvements. A public MIT-licensed GitHub repository and Nimiq wallet were required.',
 'competition_signal': 'moderate',
 'technical_barrier': 'low_to_moderate',
 'resource_requirement': 'low_to_moderate',
 'established_team_presence': 'low',
 'solo_feasibility': 'good',
 'beginner_accessibility': 'good',
 'small_team_fit': 'good',
 'prize_opportunity_density': 'moderate',
 'submission_to_registration_ratio': None,
 'prize_per_submission_usd': 277.42,
 'average_prize_per_winner_usd': 3440,
 'bounty_density': None,
 'research_status': 'deep_researched',
 'source_urls': [B1, RULES, SCORE, CYCLES, XSPEC,
   'https://miniappscompetition.com/submissions/cycle1/Harlski',
   'https://miniappscompetition.com/submissions/cycle1/emrealt34',
   'https://miniappscompetition.com/submissions/cycle1/mystiquemide'],
 'retrieved_at': '2026-10-29',
 'notes': 'Five rewarded projects: three overall winners ($10,000 / $5,000 / $2,000) plus two $100 Community Council special mentions announced 2026-10-16. prize_pool_usd preserves the advertised $17,000 cycle pool; cash_prize_pool_usd adds the $200 special-mention allocation. 62 submissions. Prizes were reported as paid in three equal monthly instalments; settlement was not independently verified. Special mentions were selected separately by the Community Council and are attached to this cycle so the complete rewarded roster is represented. Cycle 3 opened 2026-10-14 and has no results. No video or product verification was performed.',
}

cycle2 = {
 'hackathon_id': C2,
 'name': 'Nimiq Mini Apps Competition — Cycle 2',
 'organizer': 'Nimiq Foundation / Nimiq Community Council',
 'platform': 'Other',
 'status': 'completed',
 'results_date': '2026-10-08',
 'winner_count': 10,
 'winner_project_ids': [
   'nimiq:mini-apps-competition:2026:cycle2:knock',
   'nimiq:mini-apps-competition:2026:cycle2:blacktop',
   'nimiq:mini-apps-competition:2026:cycle2:nimiq-kids',
   'nimiq:mini-apps-competition:2026:cycle2:proof',
   'nimiq:mini-apps-competition:2026:cycle2:savanna-run',
   'nimiq:mini-apps-competition:2026:cycle2:nimbooks',
   'nimiq:mini-apps-competition:2026:cycle2:nimhunt',
   'nimiq:mini-apps-competition:2026:cycle2:nimiq-names',
   'nimiq:mini-apps-competition:2026:cycle2:nimmultisend',
   'nimiq:mini-apps-competition:2026:cycle2:pact',
 ],
 'prize_pool_usd': 17000,
 'cash_prize_pool_usd': 17600,
 'prize_review_band': '$1k–$50k',
 'largest_individual_prize_usd': 7000,
 'prize_type': 'cash_or_token',
 'registrations': None,
 'submissions': 142,
 'track_count': 2,
 'tracks': ['Overall', 'Community Council Special Mention'],
 'judging_criteria': 'The Nimiq Community Council scored all 142 submissions across five categories. The published scoring guide lists functionality, reliability and usefulness; Nimiq Pay and Nimiq integration; real usage; design and UX; and the builder promotion checklist. Exact Cycle 2 numeric weights were not recovered.',
 'domains': ['Web3', 'Blockchain', 'Consumer'],
 'ecosystems': ['Nimiq', 'Nimiq Pay'],
 'sponsor_technologies': ['Nimiq Pay', 'Nimiq Mini Apps Framework', 'NIM', 'USDT'],
 'start_date': '2026-08-24',
 'submission_deadline': '2026-09-18',
 'duration_days': 26,
 'geographic_restrictions': '18+; open worldwide except OFAC-sanctioned jurisdictions; individuals or teams of up to 5; one submission per team per cycle; public GitHub repository under MIT; Nimiq wallet required for payout.',
 'student_friendly': 'yes',
 'existing_project_allowed': 'yes_conditional',
 'original_build_required': 'partial',
 'open_source_required': 'yes',
 'solo_allowed': 'yes',
 'max_team_size': 5,
 'required_ecosystem_knowledge': 'low_to_moderate',
 'eligibility_notes': 'Cycle 2 ran 2026-08-24 to 2026-09-18. Entry was free. Existing apps or templates could be adapted when Nimiq Pay was a meaningful core integration and rights were cleared. Winning apps could not be resubmitted in later cycles; non-winners could re-enter with significant improvements. A public MIT-licensed GitHub repository and Nimiq wallet were required.',
 'competition_signal': 'high',
 'technical_barrier': 'low_to_moderate',
 'resource_requirement': 'low_to_moderate',
 'established_team_presence': 'low',
 'solo_feasibility': 'good',
 'beginner_accessibility': 'good',
 'small_team_fit': 'good',
 'prize_opportunity_density': 'moderate',
 'submission_to_registration_ratio': None,
 'prize_per_submission_usd': 123.94,
 'average_prize_per_winner_usd': 1760,
 'bounty_density': None,
 'research_status': 'deep_researched',
 'source_urls': [B2, RULES, SCORE, CYCLES, X2, XSPEC,
   'https://miniappscompetition.com/submissions/cycle2/kaichaosun',
   'https://miniappscompetition.com/submissions/cycle2/Jayobebe',
   'https://miniappscompetition.com/submissions/cycle2/Andjroo111',
   'https://miniappscompetition.com/submissions/cycle2/LegendaryTunzeverywhere'],
 'retrieved_at': '2026-10-29',
 'notes': 'Ten rewarded projects: four overall winners ($7,000; two shared $4,000 second places; $2,000 third) plus six $100 Community Council special mentions announced 2026-10-16. prize_pool_usd preserves the advertised $17,000 cycle pool; cash_prize_pool_usd adds the $600 special-mention allocation. 142 submissions. Prizes were reported as paid in three equal monthly instalments; settlement was not independently verified. Special mentions were selected separately by the Community Council and are attached to this cycle so the complete rewarded roster is represented. No video or product verification was performed.',
}

def P(**kw):
    missing=[k for k in PKEYS if k not in kw]
    if missing: raise SystemExit('missing project keys '+repr(missing))
    return {k:kw.get(k) for k in PKEYS}

def main_proj(pid, project, hid, hname, placement, track, sub, repo, pre, demo, problem, solution, diff, tech, ai, complexity, polish, sc, aic, infra, conf, evid, urls, research='deep_researched'):
    return P(project_id=pid, project=project, hackathon_id=hid, hackathon_name=hname,
             placement=placement, track=track, submission_url=sub, repo_url=repo,
             commits_before_hackathon_start=pre, demo_url=demo, team_size=None, solo=None,
             problem=problem, solution=solution, differentiators=diff, tech_stack=tech,
             deployed_contracts=None, ai_role=ai, web3_role='core', complexity=complexity,
             frontend_polish=polish, smart_contract_complexity=sc, ai_complexity=aic,
             infrastructure_requirements=infra, sponsor_technology_use='load_bearing',
             assessment_confidence=conf, evidence_notes=evid, research_status=research,
             source_urls=urls, retrieved_at='2026-10-29')

c1name=cycle1['name']; c2name=cycle2['name']
projects=[]

projects.append(main_proj(
 'nimiq:mini-apps-competition:2026:cycle1:nimiq-space','Nimiq Space',C1,c1name,
 '1st Place — $10,000','Overall',
 'https://miniappscompetition.com/submissions/cycle1/Harlski',
 'https://github.com/Harlski/nspace',True,'https://nimiqminiapps.com/apps/nimiq-space',
 'The Nimiq community lacked a shared, persistent world inside Nimiq Pay where wallet-signed players could meet and build together.',
 'An open multiplayer isometric world with wallet-signed players, a persistent 500x500 collaborative Pixel room, seasonal Play Field soccer, and live-synced blocks, gates, signposts and teleporters.',
 'Persistent collaborative world with live sync and wallet identity, distributed through Nimiq Pay.',
 ['TypeScript','Nimiq Pay','Nimiq Mini Apps Framework','Nimiq Wallet'],
 'none','high','high','none','none','moderate','high',
 'Public Git history: repository created 2026-04-10; earliest commit 9c1c75ef0d4d at 2026-04-10T06:25:40Z, before the 2026-07-06 start, so a public pre-start commit is verified. The project was therefore a pre-existing codebase adapted for Cycle 1. Demo/app URL recorded; video and runtime were not independently reviewed. No payout verification.',
 ['https://www.nimiq.com/blog/mini-apps-competition-cycle-1-winner-announcement','https://miniappscompetition.com/submissions/cycle1/Harlski','https://github.com/Harlski/nspace','https://nimiqminiapps.com/apps/nimiq-space','https://github.com/Harlski/nspace/commit/9c1c75ef0d4d']
))

projects.append(main_proj(
 'nimiq:mini-apps-competition:2026:cycle1:nimjump','NimJump',C1,c1name,
 '2nd Place — $5,000','Overall',
 'https://miniappscompetition.com/submissions/cycle1/emrealt34',
 'https://github.com/nimjump/game',True,'https://nimiqminiapps.com/apps/nimjump',
 'Arcade games often trust the client, making leaderboards and rewards easy to cheat.',
 'A Godot arcade game with tap or gyro controls, daily and weekly leaderboards, login streaks, quests, deterministic map generation, server-side replay verification, and signed seed batches for offline anti-cheat.',
 'Server-authoritative replay verification and signed seeds preserve competitive integrity while allowing offline play.',
 ['Godot','GDScript','Nimiq Pay','Nimiq Mini Apps Framework'],
 'none','high','high','none','none','moderate','high',
 'Public Git history: repository created 2026-07-01; earliest commit 09b95d0fd206 at 2026-07-01T11:48:57Z, before the 2026-07-06 start, so a public pre-start commit is verified. Demo/app URL recorded; video and runtime were not independently reviewed. No payout verification.',
 ['https://www.nimiq.com/blog/mini-apps-competition-cycle-1-winner-announcement','https://miniappscompetition.com/submissions/cycle1/emrealt34','https://github.com/nimjump/game','https://nimiqminiapps.com/apps/nimjump','https://github.com/nimjump/game/commit/09b95d0fd206']
))

projects.append(main_proj(
 'nimiq:mini-apps-competition:2026:cycle1:nimquest','NimQuest',C1,c1name,
 '3rd Place — $2,000','Overall',
 'https://miniappscompetition.com/submissions/cycle1/mystiquemide',
 'https://github.com/mystiquemide/nimquest',False,'https://nimiqminiapps.com/apps/nimquest',
 'Learn-to-earn apps often expose answer keys or accept unverified completion.',
 'A learn-and-prove Mini App with sourced lessons, server-graded quizzes, a wallet-bound one-time five-minute signature, and a masked-wallet leaderboard; no NIM moves.',
 'Server-side grading and wallet-bound proof of completion without moving funds.',
 ['JavaScript','Nimiq Pay','Nimiq Mini Apps Framework','Nimiq Wallet'],
 'none','moderate','high','none','none','moderate','high',
 'Public Git history: repository created 2026-07-28, after the 2026-07-06 start; no public pre-start commit is verified. Demo/app URL recorded; video and runtime were not independently reviewed. No payout verification.',
 ['https://www.nimiq.com/blog/mini-apps-competition-cycle-1-winner-announcement','https://miniappscompetition.com/submissions/cycle1/mystiquemide','https://github.com/mystiquemide/nimquest','https://nimiqminiapps.com/apps/nimquest']
))

projects.append(main_proj(
 'nimiq:mini-apps-competition:2026:cycle2:knock','Knock',C2,c2name,
 '1st Place — $7,000','Overall',
 'https://miniappscompetition.com/submissions/cycle2/kaichaosun',
 'https://github.com/kaichaosun/knock-chat',False,None,
 'Chat apps often lack native private payments and allow spam from unknown contacts.',
 'An encrypted chat on Nimiq Pay with paid connection requests for strangers, private messaging, in-chat NIM transfers and gifts, public group chats, emoji reactions, and a creator economy without ads.',
 'Combines encrypted messaging with native NIM payments and spam-pricing, built from the ground up on Nimiq Pay.',
 ['TypeScript','Nimiq Pay','Nimiq Mini Apps Framework','NIM'],
 'none','high','high','none','none','moderate','high',
 'Public Git history: repository created 2026-08-26, after the 2026-08-24 start; no public pre-start commit is verified. The blog lists the repository and a submission link; no separate live app URL was recovered. Video and runtime were not independently reviewed. No payout verification.',
 ['https://www.nimiq.com/blog/mini-apps-competition-cycle-2-winner-announcement','https://miniappscompetition.com/submissions/cycle2/kaichaosun','https://github.com/kaichaosun/knock-chat','https://x.com/nimiq/status/2108197679004078195']
))

projects.append(main_proj(
 'nimiq:mini-apps-competition:2026:cycle2:blacktop','Blacktop',C2,c2name,
 '2nd Place (shared) — $4,000','Overall',
 'https://miniappscompetition.com/submissions/cycle2/Jayobebe',
 'https://github.com/Jayobebe/Blacktop',True,None,
 'Motorcyclists lack a privacy-first ride companion that combines convoy coordination, safety tools and group payments.',
 'A ride companion with convoy communications, live maps, safety tools, a Pay Up wallet, a Blacktank shared fuel pot released only by unanimous vote, and instant QR tips in NIM or USDT.',
 'Combines real-world group riding, safety tools and shared wallet mechanics; reached 200+ riders by word of mouth.',
 ['TypeScript','Nimiq Pay','Nimiq Mini Apps Framework','NIM','USDT'],
 'none','high','high','none','none','moderate','high',
 'Public Git history includes a 2025 template commit and December 2025 commits, before the 2026-08-24 start, so a public pre-start commit is verified and the project is a pre-existing codebase adapted for Cycle 2. The blog lists the repository and submission link; no separate live app URL was recovered. Video and runtime were not independently reviewed. No payout verification.',
 ['https://www.nimiq.com/blog/mini-apps-competition-cycle-2-winner-announcement','https://miniappscompetition.com/submissions/cycle2/Jayobebe','https://github.com/Jayobebe/Blacktop','https://github.com/Jayobebe/Blacktop/commit/bebc3a20293ac91b6825568be9db621972c8695b']
))

projects.append(main_proj(
 'nimiq:mini-apps-competition:2026:cycle2:nimiq-kids','NIMIQ.kids',C2,c2name,
 '2nd Place (shared) — $4,000','Overall',
 'https://miniappscompetition.com/submissions/cycle2/Andjroo111',
 'https://github.com/Andjroo111/nimiq-kids',False,None,
 'Families need a simple way to teach children about earning and spending with real digital money.',
 'Parents price household jobs, children complete them, one approval sends real NIM to the child’s own account, and the child spends it on screen time and treats; five languages.',
 'Turns household chores into a family mini-economy with real NIM, parental approval and child-owned accounts.',
 ['TypeScript','Nimiq Pay','Nimiq Mini Apps Framework','NIM'],
 'none','moderate','high','none','none','moderate','high',
 'Public Git history: repository created 2026-09-15, after the 2026-08-24 start; no public pre-start commit is verified. The blog lists the repository and submission link; no separate live app URL was recovered. Video and runtime were not independently reviewed. No payout verification.',
 ['https://www.nimiq.com/blog/mini-apps-competition-cycle-2-winner-announcement','https://miniappscompetition.com/submissions/cycle2/Andjroo111','https://github.com/Andjroo111/nimiq-kids']
))

projects.append(main_proj(
 'nimiq:mini-apps-competition:2026:cycle2:proof','PROOF',C2,c2name,
 '3rd Place — $2,000','Overall',
 'https://miniappscompetition.com/submissions/cycle2/LegendaryTunzeverywhere',
 'https://github.com/LegendaryTunzeverywhere/PROOF',False,None,
 'Learning platforms often cannot demonstrate that a learner retained and can apply the material.',
 'Upload a document to generate a tailored AI curriculum, quizzes and practical tasks; an AI Tutor clarifies topics, and learners prove knowledge to earn NIM rewards.',
 'AI-generated curriculum plus proof-of-knowledge rewards, built around a real study need.',
 ['JavaScript','Nimiq Pay','Nimiq Mini Apps Framework','AI','NIM'],
 'core','high','high','none','high','moderate','high',
 'Public Git history: repository created 2026-09-12, after the 2026-08-24 start; no public pre-start commit is verified. The blog lists the repository and submission link; no separate live app URL was recovered. Video and runtime were not independently reviewed. No payout verification.',
 ['https://www.nimiq.com/blog/mini-apps-competition-cycle-2-winner-announcement','https://miniappscompetition.com/submissions/cycle2/LegendaryTunzeverywhere','https://github.com/LegendaryTunzeverywhere/PROOF']
))

def special(pid, project, hid, hname, cycle_label, builder, repo, extra_urls=None, note=''):
    urls=[XSPEC]
    if extra_urls: urls+=extra_urls
    if repo: urls.append(repo)
    return P(project_id=pid, project=project, hackathon_id=hid, hackathon_name=hname,
             placement=f'Community Council Special Mention — $100 ({cycle_label})',
             track='Community Council Special Mention', submission_url=None, repo_url=repo,
             commits_before_hackathon_start=False, demo_url=None, team_size=None, solo=None,
             problem=None, solution=None, differentiators=None,
             tech_stack=['Nimiq Pay','Nimiq Mini Apps Framework'],
             deployed_contracts=None, ai_role='unknown', web3_role='core', complexity='unknown',
             frontend_polish='unknown', smart_contract_complexity='unknown', ai_complexity='unknown',
             infrastructure_requirements='unknown', sponsor_technology_use='unknown',
             assessment_confidence='low',
             evidence_notes=f'Community Council special mention of $100 USD in NIM announced 2026-10-16; selected from {cycle_label}. Builder: {builder or "not recovered"}. {note} No project description, submission page, demo or repository was recovered beyond the announcement. No video, product or payout verification.', 
             research_status='reviewed', source_urls=urls, retrieved_at='2026-10-29')

projects += [
 special('nimiq:mini-apps-competition:2026:cycle1:nimiq-bazar','Nimiq Bazar',C1,c1name,'Cycle 1','@vpn4access',None),
 special('nimiq:mini-apps-competition:2026:cycle1:nimble','Nimble',C1,c1name,'Cycle 1',None,'https://github.com/gallareton',['https://github.com/gallareton']),
 special('nimiq:mini-apps-competition:2026:cycle2:savanna-run','Savanna Run',C2,c2name,'Cycle 2','@real_winni3',None),
 special('nimiq:mini-apps-competition:2026:cycle2:nimbooks','NimBooks',C2,c2name,'Cycle 2','@subimpact',None,note='The announcement states the GitHub repository is no longer available.'),
 special('nimiq:mini-apps-competition:2026:cycle2:nimhunt','NimHunt (geofaucet app)',C2,c2name,'Cycle 2','@NIM_Hunt',None),
 special('nimiq:mini-apps-competition:2026:cycle2:nimiq-names','Nimiq Names',C2,c2name,'Cycle 2','@nimiqnames',None),
 special('nimiq:mini-apps-competition:2026:cycle2:nimmultisend','NimMultiSend',C2,c2name,'Cycle 2','@cryptotudemun',None),
 special('nimiq:mini-apps-competition:2026:cycle2:pact','Pact',C2,c2name,'Cycle 2','@makeclipbag',None),
]

# canonical order + checks
def hord(h):
    assert set(h)==set(HKEYS), (set(HKEYS)-set(h), set(h)-set(HKEYS))
    return {k:h[k] for k in HKEYS}
def pord(p):
    assert set(p)==set(PKEYS), (set(PKEYS)-set(p), set(p)-set(PKEYS))
    return {k:p[k] for k in PKEYS}
cycle1=hord(cycle1); cycle2=hord(cycle2); projects=[pord(p) for p in projects]
pby={p['project_id']:p for p in projects}
for h in (cycle1,cycle2):
    assert h['winner_count']==len(h['winner_project_ids'])
    assert all(pid in pby and pby[pid]['hackathon_id']==h['hackathon_id'] for pid in h['winner_project_ids'])
    assert all(pby[pid]['hackathon_name']==h['name'] for pid in h['winner_project_ids'])
assert len({p['project_id'] for p in projects})==15
assert all(p['project_id'] not in {x['project_id'] for x in ps} for p in projects)

hs2=hs+[cycle1,cycle2]; ps2=ps+projects
(root/'hackathons.jsonl').write_text(''.join(json.dumps(h,ensure_ascii=False,separators=(',',':'))+'\n' for h in hs2),encoding='utf-8')
(root/'projects.jsonl').write_text(''.join(json.dumps(p,ensure_ascii=False,separators=(',',':'))+'\n' for p in ps2),encoding='utf-8')

# guide update
g=json.loads((root/'chatbot_export_guide.json').read_text(encoding='utf-8'))
g['exported_at']='2026-10-29'; g['last_research_update']='2026-10-29'
g['scope']=g['scope'].rstrip('.')+'; Nimiq Mini Apps Competition Cycles 1 and 2 added 29 October with complete main rosters plus Community Council special mentions; Cycle 3 remains deferred.'
g['counts'].update({'competitions_or_independently_judged_award_units':len(hs2),'rewarded_submission_records':len(ps2),'data_lines':len(hs2),'guide_lines':1,'total_jsonl_lines':len(hs2)+1,'hackathon_attributes_per_record':49,'project_attributes_per_record':30})
g['nimiq_2026_10_29']={
 'added_award_units':2,
 'added_rewarded_submissions':15,
 'cycle1':{'hackathon_id':C1,'winners':5,'main_winners':3,'special_mentions':2,'advertised_prize_usd':17000,'cash_including_special_mentions_usd':17200,'submissions':62,'results_date':'2026-08-14'},
 'cycle2':{'hackathon_id':C2,'winners':10,'main_winners':4,'special_mentions':6,'advertised_prize_usd':17000,'cash_including_special_mentions_usd':17600,'submissions':142,'results_date':'2026-10-08'},
 'special_mentions_announced':'2026-10-16',
 'cycle3':'Upcoming; build 2026-10-14 to 2026-11-11, winners scheduled 2026-11-27; no results, deferred.',
 'verification':{'videos_viewed':0,'programs_executed':0,'payouts_verified':0,'notion_access':'none'}
}
g['compact_corpus']['output']='hackathon_winners_compact_corpus_2026_10_29.md'
g['source_checkpoint']='2026_Hackathons_Census_2026_10_29.jsonl'
(root/'chatbot_export_guide.json').write_text(json.dumps(g,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

print(json.dumps({'hackathons':len(hs2),'projects':len(ps2),'new_units':2,'new_projects':len(projects),'prestart_true_new':sum(1 for p in projects if p['commits_before_hackathon_start'])},indent=2))
