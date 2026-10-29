from pathlib import Path
import json,urllib.request,urllib.error,concurrent.futures
R=Path(__file__).resolve().parent;E=R/'evidence'
ids=[1112,1139,1121,1145,1133,1092,1094,1102,1117,943,998,932,1175]
def get(u):
 r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'HackathonCensusResearch','Accept':'application/vnd.github+json'}),timeout=20);return json.load(r)
def check(i):
 try:
  f=E/f'api_project_{i}.html';d=json.load(open(f))['data'] if f.exists() else next(x for x in json.load(open(E/'api_event_projects.html'))['data']['items'] if x['id']==i)
  u=d['project_url'];ownerrepo=u.split('github.com/')[1].strip('/').split('/')[:2];base='https://api.github.com/repos/'+'/'.join(ownerrepo);url=base+'/commits?until=2026-01-26T16:59:59Z&per_page=1';commits=get(url);c=commits[0] if isinstance(commits,list) and commits else None
  return dict(devspot_project_id=i,repo_url=u,checked_on='2026-10-20',source_url=url,start_boundary='2026-01-26T17:00:00Z',commits_before_hackathon_start=bool(c),commit_sha=c['sha'] if c else None,commit_date=c['commit']['committer']['date'] if c else None,commit_url=c['html_url'] if c else None,limitation='Bounded default-branch query; inherited history and entrant-specific development unclassified. No returned pre-start commit does not prove fresh work.')
 except Exception as e:return dict(devspot_project_id=i,commits_before_hackathon_start=False,checked_on='2026-10-20',error=str(e),limitation='Unchecked means not verified yes; history check unresolved.')
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:rows=list(ex.map(check,ids))
(R/'repository_evidence.json').write_text(json.dumps(rows,indent=2));print(json.dumps(rows))
