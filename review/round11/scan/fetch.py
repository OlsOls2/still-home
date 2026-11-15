import json,urllib.request,re,concurrent.futures as cf,html
c=json.load(open("cands.json"))
def f(slug):
    try:
        import subprocess; h=subprocess.run(["curl","-s","-m","25","-A","Mozilla/5.0","https://devpost.com/software/"+slug],capture_output=True).stdout.decode("utf8","ignore")
    except Exception: return None
    if "ugreenhackathon.devpost.com" not in h: return None
    m=re.search(r'<div id="app-details-left">(.*?)<div id="built-with"',h,re.S)
    body=re.sub(r"<[^>]+>"," ",m.group(1)) if m else ""
    body=html.unescape(re.sub(r"\s+"," ",body))
    imgs=len(re.findall(r'software-photos|gallery-item',h))
    vid="youtube.com/embed" in h or "player.vimeo" in h
    return dict(slug=slug,name=c[slug]["name"],tagline=c[slug]["tagline"],words=len(body.split()),imgs=imgs,video=vid,likes=c[slug]["like_count"],body=body)
out=[]
with cf.ThreadPoolExecutor(12) as ex:
    for r in ex.map(f,list(c)):
        if r: out.append(r)
json.dump(out,open("ugreen.json","w"))
print(len(out))
