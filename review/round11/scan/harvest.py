import json,urllib.request,urllib.parse,concurrent.futures as cf
qs="""ugreen;uliya;ugos;nas skill;ai nas;ugreen nas;uliya skill;skill ugos;home inventory;insurance claim;claim pack;warranty;receipt;inventory nas;photos album;family photos;memories;documents nas;invoice;tax;contract;knowledge base;meeting notes;transcription;video;photographer;media library;tagging;duplicate;backup;storage cleanup;digest;research;study;recipe;medical records;pet;garden;estate;moving;tenant;landlord;deposit;legal;accounting;bookkeeping;small business;freelancer;expense;travel photos;timeline;evidence;audit;compliance;resume;job;education;homework;teacher;student notes;podcast;music;movie;security camera;surveillance;privacy;local ai;on-device;sha-256;reconcile;ocr;summary;workflow automation;open innovation;bring memories to life;unleash your creativity;automate your workflow;photo search;face;elderly;grandparents;kids;baby;wedding;archive;scanner;paper;mail;email;subscriptions;bills;home;house;car;vehicle;maintenance;manual;appliance;repair;handover;onboarding;farm;health;fitness;journal;diary;story;comic;design;brand;portfolio;youtube;creator;b-roll;clip;subtitle;translate;language;accessibility;disaster;fire;flood;emergency;burglary;theft""".split(";")
seen={}
def get(q,p):
    u="https://devpost.com/software/search?"+urllib.parse.urlencode({"query":q,"page":p})
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={"Accept":"application/json","User-Agent":"Mozilla/5.0"}),timeout=20)
        return json.load(r).get("software",[])
    except Exception as e: return []
jobs=[(q,p) for q in qs for p in (1,2,3)]
with cf.ThreadPoolExecutor(16) as ex:
    for res in ex.map(lambda a:get(*a),jobs):
        for s in res: seen[s["slug"]]=s
json.dump(seen,open("cands.json","w"))
print(len(seen))
