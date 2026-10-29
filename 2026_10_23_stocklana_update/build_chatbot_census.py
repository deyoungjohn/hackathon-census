"""Export all canonical fields and linked projects into one self-contained JSONL."""
from pathlib import Path
import json,hashlib
r=Path(__file__).resolve().parent
hs=[json.loads(l) for l in (r/'hackathons.jsonl').read_text().splitlines() if l.strip()]
ps=[json.loads(l) for l in (r/'projects.jsonl').read_text().splitlines() if l.strip()]
meta=json.loads((r/'chatbot_export_guide.json').read_text());by={p['project_id']:p for p in ps}
assert len(by)==len(ps) and len({h['hackathon_id'] for h in hs})==len(hs)
meta['counts'].update(competitions_or_independently_judged_award_units=len(hs),rewarded_submission_records=len(ps),data_lines=len(hs),total_jsonl_lines=len(hs)+1)
meta['canonical_source_sha256']={n:hashlib.sha256((r/n).read_bytes()).hexdigest() for n in ['hackathons.jsonl','projects.jsonl']}
records=[meta]+[{'record_type':'competition_with_projects','hackathon':h,'projects':[by[k] for k in h['winner_project_ids']]} for h in hs]
for row in records[1:]:
 h=row['hackathon'];assert len(row['projects'])==h['winner_count'];assert all(p['hackathon_id']==h['hackathon_id'] for p in row['projects'])
text=''.join(json.dumps(v,ensure_ascii=False,separators=(',',':'))+'\n' for v in records)
for out in [r/'2026_Hackathons_Census.jsonl',r.parent/'2026_Hackathons_Census.jsonl']:
 out.write_text(text)
 check=[json.loads(l) for l in out.read_text().splitlines()];assert [v['hackathon'] for v in check[1:]]==hs
 flat=[p for v in check[1:] for p in v['projects']];assert len(flat)==len(ps) and {p['project_id']:p for p in flat}==by
print(json.dumps({'competitions':len(hs),'projects':len(ps),'lines':len(records),'bytes':len(text.encode()),'canonical_values_preserved':True}))
