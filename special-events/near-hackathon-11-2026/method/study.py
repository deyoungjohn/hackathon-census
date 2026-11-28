import json,os,re,sys,collections,statistics
sys.path.insert(0,os.path.dirname(__file__));from signals import signals
N=sys.argv[1];MIN=float(sys.argv[2]) if len(sys.argv)>2 else 0.09;OUT=sys.argv[3] if len(sys.argv)>3 else 'study_summary.json'
EXC={(x['finalist'],x['lookalike_repo'][19:]) for x in json.load(open(f'{N}/lk_tagged.json')) if x['exclude']}
FR=json.load(open(f'{N}/finalist_repos.json'));FM=json.load(open(f'{N}/finalist_metrics.json'));L=json.load(open(f'{N}/lookalikes.json'))
F=json.load(open(f'{N}/field_repos.json'));FIELD=[o for o in F if o['class'] in('explicit','probable','directory_name_match') and not o['is_finalist_repo']]
rd=lambda r:(open(f'{N}/readmes/{r.replace("/","__")}.md',encoding='utf-8',errors='ignore').read() if os.path.exists(f'{N}/readmes/{r.replace("/","__")}.md') else '')
fin={k:signals(FM[k]['readme_at_deadline']) for k in FR if FM.get(k,{}).get('readme_at_deadline')}
LOOK={};pairs={}
for k,v in L.items():
    keep=[x for x in v if x['score']>=MIN and x['same_track'] is not False and (k,x['repo']) not in EXC][:8]
    pairs[k]=keep
    for x in keep: LOOK.setdefault(x['repo'].split('github.com/')[-1] if 'github.com' in x['repo'] else x['repo'],[]).append(k)
look={r:signals(rd(r)) for r in LOOK}
allf={o['repo']:signals(rd(o['repo'])) for o in FIELD}
def rate(D,k): return round(100*sum(1 for s in D.values() if s[k])/len(D)) if D else None
keys=[k for k in next(iter(fin.values())) if k!='readme_words']
table=[{'signal':k,'finalists':rate(fin,k),'lookalikes':rate(look,k),'all_field':rate(allf,k)} for k in keys]
table.sort(key=lambda r:-(r['finalists']-r['lookalikes']))
med=lambda D:statistics.median(s['readme_words'] for s in D.values())
# paired: within each finalist's look-alike group
pair_diff=collections.Counter();pair_n=0
for k,v in pairs.items():
    if k not in fin or not v: continue
    pair_n+=1
    for s in keys:
        lr=sum(1 for x in v if look[x['repo']][s])/len(v)
        pair_diff[s]+= (1 if fin[k][s] else 0)-lr
paired={s:round(100*pair_diff[s]/pair_n) for s in keys}
FMc=[m for m in FM.values() if m.get('deadline_commit')]
code={'finalists_with_code':len(FMc),'median_commits_by_deadline':statistics.median(m['commits_by_deadline'] for m in FMc),'median_source_kb':statistics.median(m['source_kb'] for m in FMc),
 'with_near_sdk_rust_contract':sum(1 for m in FMc if m.get('rust_contract')),'with_tests':sum(1 for m in FMc if m.get('test_files',0)>0),'median_test_files':statistics.median(m['test_files'] for m in FMc),
 'with_judge_doc':sum(1 for m in FMc if m.get('judge_docs')),'with_license':sum(1 for m in FMc if m.get('has_license')),'with_ci':sum(1 for m in FMc if m.get('ci')),
 'with_prestart_commits':sum(1 for m in FMc if m.get('commits_before_start')),'solo_author':sum(1 for m in FMc if m.get('authors_by_deadline')==1),'with_ai_coauthor_trailers':sum(1 for m in FMc if m.get('ai_coauthored_by_deadline'))}
S={'counts':{'directory_projects':2454,'finalists':len(FR),'finalists_with_repo':sum(1 for v in FR.values() if v['repo']),'field_repos':len(FIELD),'field_linked_to_directory':sum(1 for o in FIELD if o['directory_matches']),'lookalike_repos':len(look),'finalists_with_lookalikes':sum(1 for v in pairs.values() if v)},
   'readme_median_words':{'finalists':med(fin),'lookalikes':med(look),'all_field':med(allf)},'table':table,'paired_gap_points':paired,'finalist_code':code}
S['min_score']=MIN;S['excluded_pairs']=sorted(map(list,EXC));json.dump(S,open(f'{N}/{OUT}','w'),indent=1)
if OUT=='study_summary.json': json.dump(pairs,open(f'{N}/pairs.json','w'),ensure_ascii=False,indent=1)
print(json.dumps(S['counts']));print(S['readme_median_words']);print(json.dumps(code))
for r in table: print(f"{r['signal']:24} {r['finalists']:>4} {r['lookalikes']:>4} {r['all_field']:>4}  paired {paired[r['signal']]:>4}")
