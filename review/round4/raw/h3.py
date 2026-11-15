import json,urllib.request,urllib.parse,time,sys
q=sys.argv[1]; p=int(sys.argv[2]); end=int(sys.argv[3])
hits=json.load(open('search_hits.json')); t0=time.time()
while p<=end and time.time()-t0<100:
    u='https://devpost.com/software/search?'+urllib.parse.urlencode({'query':q,'page':p})
    try: res=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'Accept':'application/json','User-Agent':'Mozilla/5.0'}),timeout=20)).get('software',[])
    except Exception as e: time.sleep(6); continue
    n=sum(1 for s in res if s['slug'] not in hits)
    for s in res: hits.setdefault(s['slug'],s)
    print(q,p,len(res),n,flush=True); p+=1
    json.dump(hits,open('sh.tmp','w')); import os; os.replace('sh.tmp','search_hits.json')
    if not res: break
    time.sleep(3)
print('next',p)
