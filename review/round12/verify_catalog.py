"""Round 12 catalog check (copied from round 8; skill now under repo/skill): capability-map rows + every delegate line in SKILL.md and ALL references.
Usage: python3 review/round12/verify_catalog.py <skill-dir>"""
import json,re,sys,glob,os
cat=json.load(open('uliya-skill-kit/data/capability-catalog.json'))
A={}; AG={}; CLI_AGENT={}
for cl in cat['clis']:
    CLI_AGENT[cl['name']]=cl['agent']
    for a in cl['actions']:
        A[(cl['name'],a['name'])]={'params':{p['name']:p for p in a['parameters']},'effect':a['effect'],'approval':a['approval']}
        AG.setdefault(cl['agent'],{}).setdefault(a['name'],set()).update(p['name'] for p in a['parameters'])
names={a for (_,a) in A}; allparams={p for v in A.values() for p in v['params']}
src=sys.argv[1]; problems=[]; info=[]
# 1. capability-map rows (as round5)
t=open(src+'/references/capability-map.md').read(); cli=None; n=0
for l in t.splitlines():
    if not l.startswith('| ') or '/' not in l or l.startswith('| CLI') or l.startswith('| ---'): continue
    c=[x.strip() for x in l.strip('|').split('|')]
    if len(c)!=5: continue
    if c[0]:
        m=re.match(r'([\w-]+) → ([\w-]+)',c[0])
        if not m: continue
        cli=m.group(1)
        if CLI_AGENT.get(cli)!=m.group(2): problems.append(('cli/agent',cli,m.group(2)))
    key=(cli,c[1].replace('the `cat` action','cat').strip('` '))
    if key not in A: problems.append(('missing action',key)); continue
    n+=1
    e,ap=[x.strip() for x in c[2].split('/')]
    if (e,ap)!=(A[key]['effect'],A[key]['approval']): problems.append(('effect/approval',key,c[2]))
    for tk in re.findall(r'\b([a-z][a-z0-9]*(?:-[a-z0-9]+)+)\b',c[3]):
        if tk not in A[key]['params'] and tk not in ('file-image-recognition','content-ref'): problems.append(('param?',key,tk))
print('capability-map actions checked:',n)
# 2. every delegate line in every file
files=[src+'/SKILL.md']+sorted(glob.glob(src+'/references/*.md'))
nd=0; used=set()
for f in files:
    s=open(f).read()
    for tgt,ins in re.findall(r"delegate --target ([\w-]+) --instruction '(.*?)'`",s,re.S):
        nd+=1; fn=os.path.relpath(f,src)
        if tgt not in AG: problems.append(('unknown agent',fn,tgt)); continue
        mine=AG[tgt]; myparams=set().union(*mine.values())
        for w in re.findall(r'\b([a-z][a-z0-9]*(?:-[a-z0-9]+)+)\b',ins):
            if w in mine: used.add((tgt,w)); continue
            if w in names: problems.append(('action of another agent',fn,tgt,w)); continue
            if w in allparams and w not in myparams: problems.append(('param not on target agent',fn,tgt,w))
        for w in re.findall(r'\b([a-z]{2,})\b',ins):   # single-word actions: informational only
            if w in names and w not in mine and w not in ('search','list','find','health','info','ls','stat','tag','export','detail','play','query','get','set','move','copy','delete','rename','open','status'):
                info.append((fn,tgt,w))
    # inline `ug-x action` mentions
    for c_,a_ in re.findall(r'\b(ug-[a-z]+|file-workflow) ([a-z][a-z0-9-]+)\b',s):
        if (c_,a_) not in A and a_ in names: problems.append(('inline cli/action',os.path.relpath(f,src),c_,a_))
print('files scanned:',len(files),'delegate lines:',nd,'distinct agent/action pairs used:',len(used))
print('info (single-word, review by eye):',sorted(set(info)) or 'none')
print('problems:',problems or 'none')
sys.exit(1 if problems else 0)
