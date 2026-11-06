"""Package only curated NEAR data and portable support material, never raw profile/page dumps."""
from pathlib import Path
import json,zipfile,hashlib,csv,io,xml.etree.ElementTree as ET
R=Path(__file__).resolve().parent
names=['README.md','Report.md','hackathons.jsonl','projects.jsonl','awards.jsonl','hackathons.csv','projects.csv','awards.csv','event_inventory.csv','event_inventory.jsonl','pending_awards.jsonl','NEAR_Hackathons_Census_2025_2026.jsonl','NEAR_Hackathons_2025_2026.xlsx','hackathon.schema.json','project.schema.json','field_map.json','upcoming_event_details.json','source_receipts.json','repository_evidence.json','input_software_leads.jsonl','Research_Strategy.md','remove_content.py','summary.json','validation.json','notion_reconciliation.json','main_2026_import_payload.json','fetch_evidence.py','check_repositories.py','build_workbook.mjs','urls.json','urls_more.json','urls_projects.json','urls_final.json','package_near.py']
read=lambda n:[json.loads(l) for l in (R/n).read_text().splitlines() if l.strip()]
h=read('hackathons.jsonl');p=read('projects.jsonl');a=read('awards.jsonl');nested=read('NEAR_Hackathons_Census_2025_2026.jsonl')
assert len(h)==3 and len(p)==41 and len(a)==46
assert [x['hackathon'] for x in nested[1:]]==h
assert {x['project_id']:x for r in nested[1:] for x in r['projects']}=={x['project_id']:x for x in p}
def cell(x):return '' if x is None else ' | '.join(map(str,x)) if isinstance(x,list) else str(x)
for n in ['hackathons','projects','awards']:
 js=read(n+'.jsonl');cs=list(csv.DictReader(open(R/(n+'.csv'))));assert len(js)==len(cs)
 assert all(all(cell(v)==c[k] for k,v in j.items()) for j,c in zip(js,cs))
ns={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
with zipfile.ZipFile(R/'NEAR_Hackathons_2025_2026.xlsx') as z:
 assert [len(ET.fromstring(z.read(f'xl/worksheets/sheet{i}.xml')).findall('m:sheetData/m:row',ns))-1 for i in [2,3,4,5]]==[3,41,46,7]
files={n:(R/n).read_bytes() for n in names};files['SHA256SUMS.txt']=''.join(hashlib.sha256(b).hexdigest()+'  '+n+'\n' for n,b in sorted(files.items())).encode()
out=R.parent/'NEAR_Hackathons_Census_2025_2026.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
 for n,b in files.items():z.writestr(n,b)
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None
 for l in z.read('SHA256SUMS.txt').decode().splitlines():
  digest,name=l.split('  ',1);assert hashlib.sha256(z.read(name)).hexdigest()==digest
print(json.dumps({'path':str(out),'files':len(files),'bytes':out.stat().st_size,'award_units':3,'rewarded_records':41,'award_rows':46,'csv_nested_workbook_hash_validation':'PASS'}))
