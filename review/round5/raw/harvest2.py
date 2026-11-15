import json,urllib.request,urllib.parse,time,sys,os
qs=sys.argv[1].split(';'); pages=int(sys.argv[2])
hits=json.load(open('search_hits.json'))
t0=time.time()
for q in qs:
  for p in range(1,pages+1):
    if time.time()-t0>105: print('timeout at',q,p); json.dump(hits,open('search_hits.json','w')); sys.exit()
    u='https://devpost.com/software/search?'+urllib.parse.urlencode({'query':q,'page':p})
    try: res=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'Accept':'application/json','User-Agent':'Mozilla/5.0'}),timeout=20)).get('software',[])
    except Exception as e: print(q,p,e); time.sleep(5); continue
    n=0
    for s in res:
      if s['slug'] not in hits: hits[s['slug']]=s; n+=1
    print(q,p,len(res),'new',n)
    if not res: break
    time.sleep(2.5)
json.dump(hits,open('search_hits.json','w')); print(len(hits))
