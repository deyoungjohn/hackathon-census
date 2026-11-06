from pathlib import Path
import urllib.request,json,re,concurrent.futures,hashlib,sys
from lxml import html
R=Path(__file__).resolve().parent; E=R/'evidence';E.mkdir(exist_ok=True)
def fetch(k,u):
 try:
  r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=25); raw=r.read();s=raw.decode();(E/(k+'.html')).write_text(s);tree=html.fromstring(s)
  for e in tree.xpath('//script|//style'):e.drop_tree()
  text='\n'.join(x.strip() for x in tree.xpath('//text()') if x.strip());(E/(k+'.txt')).write_text(text)
  m=re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>',s,re.S)
  if m:(E/(k+'.next.json')).write_text(m[1])
  return dict(key=k,url=u,final_url=r.url,status=r.status,retrieved_at='2026-10-20',sha256=hashlib.sha256(raw).hexdigest(),bytes=len(raw))
 except Exception as e:return dict(key=k,url=u,retrieved_at='2026-10-20',error=str(e))
if __name__=='__main__':
 urls=json.load(open(sys.argv[1]));old=json.load(open(R/'source_receipts.json')) if (R/'source_receipts.json').exists() else []
 with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
  rows=list(ex.map(lambda x:fetch(*x),urls.items()))
 (R/'source_receipts.json').write_text(json.dumps(old+rows,indent=2));print(json.dumps([{k:v for k,v in r.items() if k in ['key','status','bytes','error']} for r in rows]))
