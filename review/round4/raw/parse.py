import json,os,re,csv
from bs4 import BeautifulSoup
out={}
for fn in os.listdir('pages'):
    h=open('pages/'+fn,errors='ignore').read()
    if 'ugreenhackathon' not in h: continue
    s=BeautifulSoup(h,'html.parser'); slug=fn[:-5]
    d={'slug':slug,'url':'https://devpost.com/software/'+slug}
    t=s.find(id='app-title'); d['name']=t.get_text(strip=True) if t else slug
    tg=s.select_one('#software-header p.large'); d['tagline']=tg.get_text(' ',strip=True) if tg else ''
    m=re.search(r'software_id%5D=(\d+)',h); d['id']=int(m.group(1)) if m else 0
    d['times']=[x['datetime'] for x in s.select('time')][:3]
    d['gallery']=len(s.select('#gallery li'))
    d['video']=bool(s.select('iframe.video-embed, iframe[src*=youtube], iframe[src*=vimeo]'))
    d['images']=[i.get('src') for i in s.select('#gallery img')]
    det=s.find(id='app-details-left')
    txt=''
    if det:
        for g in det.select('#gallery'): g.extract()
        txt=det.get_text('\n',strip=True)
    d['text']=txt; d['words']=len(txt.split())
    d['built_with']=[x.get_text(strip=True) for x in s.select('#built-with li')]
    d['links']=[a['href'] for a in s.select('[data-role=software-urls] a, .app-links a') if a.get('href')]
    d['members']=[a.get_text(strip=True) for a in s.select('#app-team .user-profile-link') if a.get_text(strip=True)]
    d['likes']=(s.select_one('.software-likes .side-count') or s.new_tag('x')).get_text(strip=True)
    out[slug]=d
json.dump(out,open('pages.json','w'),indent=1)
print(len(out))
