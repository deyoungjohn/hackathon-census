"""Apply user scope correction: software submissions only in the NEAR package."""
from pathlib import Path
import json,csv,re
R=Path(__file__).resolve().parent
read=lambda n:[json.loads(l) for l in (R/n).read_text().splitlines() if l.strip()]
def dump(n,rows):(R/n).write_text(''.join(json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n' for x in rows))
hs=[x for x in read('hackathons.jsonl') if not x['hackathon_id'].startswith('near:firehose:')];ids={x['hackathon_id'] for x in hs}
ps=[x for x in read('projects.jsonl') if x['hackathon_id'] in ids];aw=[x for x in read('awards.jsonl') if x['hackathon_id'] in ids]
inventory=[x for x in read('event_inventory.jsonl') if 'firehose' not in x['candidate'].lower()]
for n,rows in [('hackathons',hs),('projects',ps),('awards',aw),('event_inventory',inventory)]:
 dump(n+'.jsonl',rows)
 keys=list(dict.fromkeys(k for x in rows for k in x))
 with open(R/(n+'.csv'),'w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=keys);w.writeheader()
  for x in rows:w.writerow({k:' | '.join(map(str,v)) if isinstance(v,list) else v for k,v in x.items()})
meta=read('NEAR_Hackathons_Census_2025_2026.jsonl')[0];meta['counts'].update(complete_award_units=3,rewarded_submission_records=41,software_rewarded_submissions=41,content_rewarded_submissions=0,inventory_candidates=7)
meta['scope']='Software hackathons only. Content contests and rewarded content submissions are excluded by user instruction2026-10-20. Completed verified allocations are canonical; future and unresolved events live in inventory/pending ledgers. Only qualifying2026allocations also appear in main.'
dump('NEAR_Hackathons_Census_2025_2026.jsonl',[meta]+[dict(record_type='competition_with_projects',hackathon=h,projects=[p for p in ps if p['hackathon_id']==h['hackathon_id']]) for h in hs]);(R/'summary.json').write_text(json.dumps(meta,indent=2)+'\n')
v=json.load(open(R/'validation.json'));v.update(award_units=3,rewarded_submission_records=41,software_records=41,content_records=0,award_rows=46,content_removal='30content submissions,30awards and2content-only units removed; main unchanged78/432');(R/'validation.json').write_text(json.dumps(v,indent=2)+'\n')
for name in ['urls.json','urls_more.json','urls_projects.json','urls_final.json']:
 d=json.load(open(R/name));d={k:v for k,v in d.items() if 'firehose' not in (k+' '+v).lower()};(R/name).write_text(json.dumps(d,indent=2)+'\n')
d=json.load(open(R/'source_receipts.json'));d=[x for x in d if 'firehose' not in (x.get('key','')+' '+x.get('url','')).lower()];(R/'source_receipts.json').write_text(json.dumps(d,indent=2)+'\n')
# Retain original source unchanged outside the released package. Export only in-scope leads.
dump('input_software_leads.jsonl',[x for x in read('input_leads_original.jsonl') if 'firehose' not in x['event_name'].lower()])
s=(R/'Report.md').read_text();start=s.index('## Separate NEAR archive');end=s.index('## Unresolved and corrected leads')
old=s[start:end];old=old[:old.index('Firehose:')];old=old.replace('Five verified allocations contain71rewarded submission records:41software and30content. They are NEARCON2026(13), One Trillion Agents2025(25), Useful Agents SF2025main podium(3), Firehose Intents2025(15), and Firehose Ecosystem2025(15). The archive retains all7supplied event leads plus the related NEARCON Agent Wars2026lead. Only the13NEARCON2026projects overlap with main; all2025records remain separate.','Three verified software allocations contain41rewarded submissions: NEARCON2026(13), One Trillion Agents2025(25), and Useful Agents SF2025main podium(3). Content submissions and content-only units were removed by user instruction. Six in-scope supplied event leads plus Agent Wars remain tracked. Only the13NEARCON2026projects overlap with main; all2025records remain separate.')
s=s[:start]+old+s[end:];s=s.replace('a normalized76-rowaward ledger','a normalized46-rowaward ledger').replace('original unmodified7-rowhandoff','filtered six-rowsoftware lead handoff').replace('All77prior events and419prior projects were preserved exactly.','All77prior events and419prior projects were preserved exactly. This software-only correction does not change the main census.')
(R/'Report.md').write_text(s)
s=(R/'README.md').read_text().replace('71rewarded submissions comprise41software records and30content records.','41rewarded software submissions are retained across3verified allocations. All30content submissions,30content awards and2content-only units have been removed.').replace('input_leads_original.jsonl contains unverified input claims, preserved unchanged.','input_software_leads.jsonl contains the six in-scope unverified source leads. The original attachment is preserved outside this released package.').replace('all supplied events and the related Agent Wars lead','all six software-event leads and the related Agent Wars lead')
(R/'README.md').write_text(s)
(R/'Research_Strategy.md').write_text('# NEAR package scope\n\nAs of2026-10-20the NEAR archive contains software hackathons and rewarded software submissions only. Content contests, creator submissions, their award rows and their source-lead rows MUST NOT be included in released canonical JSONL, CSV, workbook, nested export or package. The unmodified original attachment may remain outside the release for audit.\n\nRetain2025and2026software allocations in the separate NEAR package. Only fully qualified2026allocations overlap the main census. Preserve all stable IDs and reciprocal event/project relations. Keep unannounced and incomplete events in discovery/pending ledgers; never invent winners or prize splits. Multiple awards to a project occupy separate award-ledger rows but one project record per event.\n\nAfter each scope correction, filter all derived exports, regenerate the workbook and nested export, validate counts/relations/CSV values and ZIP hashes, and remove obsolete statements from active package documentation. Current3allocations/41projects/46awards;7software-event discovery leads. Main unchanged78/432.\n')
p=R/'package_near.py';s=p.read_text().replace("'input_leads_original.jsonl'","'input_software_leads.jsonl','Research_Strategy.md','remove_content.py'").replace('len(h)==5 and len(p)==71 and len(a)==76','len(h)==3 and len(p)==41 and len(a)==46').replace('==[5,71,76,8]','==[3,41,46,7]').replace("'award_units':5,'rewarded_records':71,'award_rows':76","'award_units':3,'rewarded_records':41,'award_rows':46")
p.write_text(s)
p=R/'build_workbook.mjs';s=p.read_text().replace("['2025 content verticals',2,30],",'').replace("['Archive total',5,71]","['Archive total',3,41]").replace("A4:C10","A4:C9").replace('Historical content submissions are not software projects.','Software submissions only. Content entries removed.');p.write_text(s)
assert len(hs)==3 and len(ps)==41 and len(aw)==46 and len(inventory)==7
print(json.dumps(dict(award_units=3,projects=41,awards=46,discovery_leads=7,main_unchanged=True)))
