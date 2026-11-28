"""Match each shortlisted project to non-shortlisted entrants with a similar idea, using the opening of each README."""
import json,re,os,sys,collections
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
N=sys.argv[1]
OUT=json.load(open(f'{N}/field_repos.json'));FR=json.load(open(f'{N}/finalist_repos.json'));FM=json.load(open(f'{N}/finalist_metrics.json'))
field=[o for o in OUT if o['class'] in('explicit','probable','directory_name_match') and not o['is_finalist_repo']]
def summary(t,desc=''):
    t=re.sub(r'```.*?```','',t,flags=re.S);t=re.sub(r'<[^>]+>|!\[[^\]]*\]\([^)]*\)','',t);t=re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',t)
    lines=[l.strip() for l in t.splitlines() if l.strip() and not re.match(r'^(\||---|>?\s*\*\*?(sister|note|judges?)|\[!\[)',l.strip(),re.I)]
    body=' '.join(lines)
    body=re.sub(r'\s+',' ',re.sub(r'[#*_`>|]',' ',body))
    return ((desc or '')+' '+body[:700]).strip()
STOP_NEAR=['near','intents','agent','agents','ai','onchain','chain','contract','hackathon','protocol','testnet','mainnet','usdc','tee']
fin=list(FR.items())
ft=[v['pitch']+' '+summary(FM.get(k,{}).get('readme_at_deadline',''))[:500] for k,v in fin]
fp=[v['pitch'] for k,v in fin]
ct=[summary(open(f'{N}/readmes/{o["repo"].replace("/","__")}.md',encoding='utf-8',errors='ignore').read() if os.path.exists(f'{N}/readmes/{o["repo"].replace("/","__")}.md') else '',o.get('description')) for o in field]
vec=TfidfVectorizer(stop_words=list(__import__('sklearn.feature_extraction.text',fromlist=['ENGLISH_STOP_WORDS']).ENGLISH_STOP_WORDS)+STOP_NEAR,ngram_range=(1,2),min_df=2,max_df=0.3,sublinear_tf=True)
vec.fit(ft+ct);C=vec.transform(ct)
S1=cosine_similarity(vec.transform(ft),C);S2=cosine_similarity(vec.transform(fp),C)
TR={'AI Agents':'agents','Agent Swarms':'swarms','Security':'security','Business':'business','DeFi':'defi','Privacy':'privacy','Real World':'realworld','Social':'social','NFTs':'nft','Games':'games','Memecoins':'memecoins','Investment Thesis':'thesis','Open Innovation':'open'}
look={}
for i,(k,v) in enumerate(fin):
    row=[]
    for j,o in enumerate(field):
        s=0.5*S1[i,j]+0.5*S2[i,j]
        tr=[t for d in o['directory_matches'] for t in d['tracks']]
        same=(TR.get(v['track']) in tr) if tr else None
        if same is False: s*=0.8
        row.append((float(s),float(S1[i,j]),float(S2[i,j]),same,j))
    row.sort(key=lambda x:-x[0])
    look[k]=[{'repo':field[j]['repo'],'score':round(s,3),'summary_sim':round(a,3),'pitch_sim':round(b,3),'same_track':same,'class':field[j]['class'],'title':field[j]['title'],'summary':ct[j][:300],'directory':field[j]['directory_matches'][:1]} for s,a,b,same,j in row[:10]]
json.dump(look,open(f'{N}/lookalikes.json','w'),ensure_ascii=False,indent=1)
print('done',len(field))
