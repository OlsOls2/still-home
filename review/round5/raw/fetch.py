import json,urllib.request,concurrent.futures as cf,os,sys
hits=json.load(open(sys.argv[1]))
def f(slug):
    p=f'pages/{slug}.html'
    if os.path.exists(p) and os.path.getsize(p)>1000: return slug,open(p).read()
    try:
        import subprocess; h=subprocess.run(['curl','-s','-A','Mozilla/5.0','--max-time','30','https://devpost.com/software/'+slug],capture_output=True).stdout.decode('utf8','ignore')
        open(p,'w').write(h); return slug,h
    except Exception as e: return slug,''
ug=[]
with cf.ThreadPoolExecutor(16) as ex:
    for slug,h in ex.map(f,list(hits)):
        if 'ugreenhackathon' in h: ug.append(slug)
json.dump(sorted(ug),open('ugreen_slugs.json','w'));print(len(ug))
