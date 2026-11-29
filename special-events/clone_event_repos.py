#!/usr/bin/env python3
"""Re-clone the winner/finalist repositories of the three field studies at their deadline commits.
Usage: python3 clone_event_repos.py {monad|solana-mobile|near} [target_dir]
Needs git and network access to github.com. Nothing is run from the cloned code."""
import csv,json,os,subprocess,sys
E={'monad':('monad-metropolis-10-2026','participants_index.csv',{'main','bounty','credits'},'2026-10-14T03:59:00Z','repo'),
   'solana-mobile':('solana-mobile-clock-in-10-2026','participants_index.csv',{'main','skr'},'2026-10-13T00:00:00Z','repo'),
   'near':('near-hackathon-11-2026','finalists.csv',None,'2026-11-15T00:00:00Z','repo')}
k=sys.argv[1];d,f,groups,cut,col=E[k];out=sys.argv[2] if len(sys.argv)>2 else f'clones-{k}'
here=os.path.dirname(os.path.abspath(__file__));rows=list(csv.DictReader(open(f'{here}/{d}/{f}',encoding='utf-8')))
repos=[r[col] for r in rows if r.get(col) and (groups is None or r['group'] in groups)]
repos=[x if x.startswith('http') else 'https://github.com/'+x for x in repos]
os.makedirs(out,exist_ok=True)
for u in repos:
    p=f"{out}/{u.split('github.com/')[1].replace('/','__')}"
    if not os.path.isdir(p) and subprocess.run(['git','clone','-q',u,p]).returncode: print('FAILED',u);continue
    c=subprocess.run(['git','-C',p,'rev-list','-1',f'--before={cut}','HEAD'],capture_output=True,text=True).stdout.strip()
    if c: subprocess.run(['git','-C',p,'checkout','-q',c]);print('ok',u,c[:10])
    else: print('no commit before deadline',u)
