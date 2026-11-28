"""Classify harvested repos as NEAR HACKATHON entrants; link to the official directory by name; compute idea similarity to finalists."""
import json,glob,re,os,sys,collections
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
N=sys.argv[1]
H=[json.loads(l) for f in glob.glob(f'{N}/hits*.jsonl') for l in open(f)]
meta={}
for h in H:
    if h['via']=='repo' or h['repo'] not in meta: meta.setdefault(h['repo'],{}).update({k:v for k,v in h.items() if k not in('via','q','path') and v is not None})
FR=json.load(open(f'{N}/finalist_repos.json'));FM=json.load(open(f'{N}/finalist_metrics.json'))
finalist_repos={v['repo'].split('github.com/')[1].lower() for v in FR.values() if v['repo']}
D=json.load(open(f'{N}/directory.json'))
nm=lambda s:re.sub(r'[^a-z0-9]','',(s or '').lower())
dkey=collections.defaultdict(list)
for d in D: dkey[nm(re.split(r'[:—–|(]| - ',d['project_name'])[0])].append(d)
EXPL=re.compile(r'near hackathon|nearhackathon|#nearhackathon|built (at|for) near\b',re.I)
NEARTECH=re.compile(r'near intents|chain signatures|near-sdk|near ai cloud|\.near\b|nearblocks|near protocol|testnet\.near|shade agent|outlayer|near-api-js|@near-js|near ai',re.I)
OUT=[]
for r,m in meta.items():
    fn=f'{N}/readmes/{r.replace("/","__")}.md';t=open(fn,encoding='utf-8',errors='ignore').read() if os.path.exists(fn) else ''
    cr=m.get('created_at') or ''
    h1=re.search(r'(?m)^#\s+(.+)$',t);title=(h1.group(1).strip() if h1 else r.split('/')[1])[:100]
    cands=dkey.get(nm(re.split(r'[:—–|(]| - ',title)[0]))or dkey.get(nm(r.split('/')[1])) or []
    if EXPL.search(t) and '2026-09-01'<=cr<='2026-11-15T23:59': cls='explicit'
    elif NEARTECH.search(t) and '2026-10-25'<=cr<='2026-11-15T23:59': cls='probable'
    else: cls='unrelated'
    if cands and cls=='unrelated' and NEARTECH.search(t) and cr>='2026-09-01': cls='directory_name_match'
    if m.get('fork') or re.search(r'(?i)awesome|template|starter|boilerplate|prompt-examples',r): cls='unrelated'
    OUT.append({'repo':r,'class':cls,'is_finalist_repo':r.lower() in finalist_repos,'created_at':cr,'pushed_at':m.get('pushed_at'),'stars':m.get('stars'),'language':m.get('language'),'description':m.get('description'),'title':title,'readme_bytes':len(t.encode()),'directory_matches':[{'id':d['id'],'name':d['project_name'],'tracks':d['tracks']} for d in cands][:3]})
field=[o for o in OUT if o['class'] in('explicit','probable','directory_name_match') and not o['is_finalist_repo']]
print(collections.Counter(o['class'] for o in OUT),'field',len(field),'with directory match',sum(1 for o in field if o['directory_matches']))
def text(fn):
    t=open(fn,encoding='utf-8',errors='ignore').read() if os.path.exists(fn) else ''
    t=re.sub(r'```.*?```','',t,flags=re.S);t=re.sub(r'<[^>]+>|!\[[^\]]*\]\([^)]*\)|\[([^\]]*)\]\([^)]*\)',r'\1',t)
    return re.sub(r'\s+',' ',t)[:3000]
fin=[(k,v) for k,v in FR.items()]
ftxt=[v['pitch']+' '+v['pitch']+' '+(re.sub(r'\s+',' ',FM[k].get('readme_at_deadline',''))[:3000] if FM.get(k) else '') for k,v in fin]
ctxt=[text(f'{N}/readmes/{o["repo"].replace("/","__")}.md') for o in field]
vec=TfidfVectorizer(stop_words='english',ngram_range=(1,2),min_df=2,max_df=0.4,sublinear_tf=True)
X=vec.fit_transform(ftxt+ctxt);S=cosine_similarity(X[:len(fin)],X[len(fin):])
pitchonly=vec.transform([v['pitch'] for k,v in fin]);SP=cosine_similarity(pitchonly,X[len(fin):])
TR={'AI Agents':'agents','Agent Swarms':'swarms','Security':'security','Business':'business','DeFi':'defi','Privacy':'privacy','Real World':'realworld','Social':'social','NFTs':'nft','Games':'games','Memecoins':'memecoins','Investment Thesis':'thesis','Open Innovation':'open'}
look={}
for i,(k,v) in enumerate(fin):
    row=[]
    for j,o in enumerate(field):
        s=float(S[i,j]);sp=float(SP[i,j])
        tr=[t for d in o['directory_matches'] for t in d['tracks']]
        same=TR.get(v['track']) in tr if tr else None
        row.append((s,sp,same,j))
    row.sort(key=lambda x:-x[0])
    keep=row[:12]
    look[k]=[{'repo':field[j]['repo'],'similarity':round(s,3),'pitch_similarity':round(sp,3),'same_track':same,'class':field[j]['class'],'title':field[j]['title'],'directory':field[j]['directory_matches'][:1]} for s,sp,same,j in keep]
json.dump(OUT,open(f'{N}/field_repos.json','w'),ensure_ascii=False,indent=0)
json.dump(look,open(f'{N}/lookalikes.json','w'),ensure_ascii=False,indent=1)
u={x['repo'] for v in look.values() for x in v}
print('finalists with ≥1 look-alike',sum(1 for v in look.values() if v),'unique look-alike repos',len(u))
