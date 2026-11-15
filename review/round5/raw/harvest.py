import json,urllib.request,urllib.parse,concurrent.futures as cf
qs="""ugreen;ugreen nas;ai nas;uliya;ugos;uliya skill;nas skill;ugreen skill;skill;nas;inventory;home inventory;insurance;insurance claim;claim;claim pack;receipt;receipts;warranty;proof;evidence;burglary;theft;flood;fire;possessions;belongings;contents insurance;renters insurance;homeowners;sha-256;manifest;surveillance;camera;household;home;paperwork;invoice;serial number;valuables;appraisal;loss;disaster;adjuster;proof of ownership;ugreen ai nas;ug-photo;ug-document;ug-knowledge;skill hub;dxp;nasync;automate your workflow;understand your life;bring memories to life;family photos;photos nas;documents nas;local ai;private ai;on-device;privacy;estate;moving;deposit;tenant;landlord;bill;budget;ledger;expense;tax;contract;manual;appliance;maintenance;recall;asset;assets;item;items;room;rooms;photo;album;video;voice memo;transcript;backup;archive;organize;digest;agent skill;markdown skill;claude skill;agent-skills;local-first;self-hosted;homelab;smart home;security;cctv;incident;timeline;report;pdf;checklist;audit;compliance;forensic;chain of custody;tamper;hash;integrity;vault;keeper;steward;guardian;shield;ready;pack;finder;rescue;tracker;assistant;copilot;memory;family;recipe;pet;kids;school;health;medical;finance;travel;wedding;photographer;creator;youtube;music;podcast;knowledge base;rag;search;dedupe;duplicate;cleanup""".split(';')
def get(q,p):
    u='https://devpost.com/software/search?'+urllib.parse.urlencode({'query':q,'page':p})
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={'Accept':'application/json','User-Agent':'Mozilla/5.0'}),timeout=30)
        return json.load(r).get('software',[])
    except Exception as e: return []
hits={}
jobs=[(q,p) for q in qs for p in (1,2,3)]
with cf.ThreadPoolExecutor(12) as ex:
    for (q,p),res in zip(jobs,ex.map(lambda a:get(*a),jobs)):
        for s in res: hits.setdefault(s['slug'],s)
json.dump(hits,open('search_hits.json','w'))
print(len(hits))
