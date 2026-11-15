import json,re,sys
cat=json.load(open('uliya-skill-kit/data/capability-catalog.json'))
A={}
for cl in cat['clis']:
    for a in cl['actions']:
        A[(cl['name'],a['name'])]={'params':{p['name']:p for p in a['parameters']},'effect':a['effect'],'approval':a['approval'],'agent':cl.get('agent') or cl.get('owner') or cl.get('expert')}
src=sys.argv[1]
t=open(src+'/references/capability-map.md').read()
rows=[l for l in t.splitlines() if l.startswith('| ') and '/' in l and not l.startswith('| CLI') and not l.startswith('| ---')]
cli=None; problems=[]; n=0
for l in rows:
    c=[x.strip() for x in l.strip('|').split('|')]
    if len(c)!=5: continue
    if c[0]:
        m=re.match(r'([\w-]+) → ([\w-]+)',c[0]); 
        if not m: continue
        cli=m.group(1)
    act=c[1].replace('the `cat` action','cat').strip('` ')
    key=(cli,act)
    if key not in A: problems.append(('missing action',key)); continue
    n+=1
    e,ap=[x.strip() for x in c[2].split('/')]
    if e!=A[key]['effect'] or ap!=A[key]['approval']: problems.append(('effect/approval',key,c[2],A[key]['effect'],A[key]['approval']))
    toks=re.findall(r'\b([a-z][a-z0-9]*(?:-[a-z0-9]+)*)\b',c[3])
    for tk in toks:
        if tk in A[key]['params']: continue
        # only flag tokens that look like param names (hyphenated) and aren't values
        if '-' in tk and tk not in ('file-image-recognition','export_request','content-ref'):
            problems.append(('param?',key,tk))
print('actions checked',n)
# SKILL.md delegation param checks for the new params
s=open(src+'/SKILL.md').read()
checks=[('ug-photo','search-screen','page'),('ug-photo','search-screen','page-size'),('ug-photo','search-classify','page'),('ug-photo','search-classify','page-size'),
        ('ug-photo','search-picture','page'),('ug-photo','search-picture','page-size'),('ug-photo','search-picture','ai-object-name'),('ug-photo','search-picture','start-time'),('ug-photo','search-picture','end-time'),
        ('ug-filesystem','find','max-depth'),('ug-filesystem','find','limit'),('ug-filesystem','find','pattern'),('ug-filesystem','find','type'),('ug-filesystem','mkdir','parents'),('ug-filesystem','cpmv','overwrite'),
        ('ug-knowledge','save-text','filename-hint'),('ug-photo','search-screen','category'),('ug-photo','search-classify','category')]
for c,a,p in checks:
    if p not in A[(c,a)]['params']: problems.append(('skill param',c,a,p))
# enum checks
def enum(c,a,p): return A[(c,a)]['params'][p].get('enum')
assert 'scene' in enum('ug-photo','search-screen','category') and 'ocr' in enum('ug-photo','search-screen','category') and 'screen' in enum('ug-photo','search-screen','category')
assert 'file-image-recognition' in enum('ug-photo','search-classify','category')
assert 'documents' in enum('ug-filesystem','find','type')
# every action name mentioned in delegate lines exists somewhere
names={a for (_,a) in A}
used=set()
for line in re.findall(r"`delegate --target [\w-]+ --instruction '(.*?)'`", s+open(src+'/references/capability-map.md').read()+open(src+'/references/incident-paths.md').read(), re.S):
    for w in re.findall(r'\b([a-z][a-z0-9-]+)\b',line):
        if w in names: used.add(w)
print('action words in delegations:',len(used))
print('problems:',problems or 'none')
