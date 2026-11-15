from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
G=(11,93,59); LG=(232,243,237); DK=(30,30,30); GR=(110,110,110); W=(255,255,255)
def f(s,b=False): return ImageFont.truetype(FB if b else F,s)
def card(d,x,y,w,h,fill=W,outline=G,r=24,width=4): d.rounded_rectangle([x,y,x+w,y+h],r,fill=fill,outline=outline,width=width)
def ctext(d,cx,y,t,font,fill=DK):
    w=d.textlength(t,font=font); d.text((cx-w/2,y),t,font=font,fill=fill)
def arrow(d,x1,y,x2,col=G):
    d.line([x1,y,x2-20,y],fill=col,width=8); d.polygon([(x2,y),(x2-30,y-18),(x2-30,y+18)],fill=col)
# thumbnail
im=Image.new('RGB',(1500,1000),LG); d=ImageDraw.Draw(im)
ctext(d,750,55,"Burgled at 1am. Claim pack ready by breakfast.",f(50,True),DK)
ctext(d,750,150,"Home Inventory Claim Pack",f(64,True),G)
ctext(d,750,232,"Prove what you owned, from photos and receipts already on your NAS",f(32),GR)
items=[("Photos","item + serial"),("Receipts","date + price"),("Cameras","incident time")]
for i,(a,b) in enumerate(items):
    y=300+i*200; card(d,90,y,380,150); ctext(d,280,y+30,a,f(46,True),G); ctext(d,280,y+92,b,f(30),GR)
    arrow(d,490,y+75,700)
card(d,720,330,690,500,fill=G,outline=G)
ctext(d,1065,370,"Claim Pack",f(64,True),W)
for j,t in enumerate(["Receipt-linked inventory","Incident timeline","Draft claim letter","SHA-256 integrity record"]):
    d.text((790,480+j*80),"✓  "+t,font=f(38),fill=W)
ctext(d,750,905,"UGREEN AI NAS Skill  ·  private, local, no values invented",f(32),GR)
im.save('img/thumbnail.png')
# gallery 1 draft table
im=Image.new('RGB',(1500,1000),W); d=ImageDraw.Draw(im)
d.text((70,50),"Inventory mode: draft Home Inventory",font=f(54,True),fill=G)
d.text((70,125),"Sample output on synthetic data. Every value comes from a real photo or receipt.",font=f(28),fill=GR)
cols=[("Item",70),("Serial",400),("Last photo",620),("Price",840),("Receipt",1010),("Proof",1285)]
y=200; d.rectangle([60,y,1440,y+60],fill=G)
for c,x in cols: d.text((x,y+14),c,font=f(28,True),fill=W)
rows=[("14-inch laptop","NG4Z…Q6L4","2026-09-14","£2,199","Northgate, 2024","Matched"),
("Mirrorless camera","4718263","2026-08-02","£2,399","Lensbury, 2023","Matched"),
("50mm prime lens","not found","2026-07-21","—","none","No proof"),
("Hybrid bike","RW30…942K","2026-06-30","—","none","No proof"),
("Stick vacuum","not found","2026-05-10","£599.99","Homestead, 2025","Possible"),
("Diver's watch","not found","2026-09-01","£3,950","Ashford & Reed","Matched")]
colr={"Matched":(20,140,70),"Possible":(200,130,0),"No proof":(190,40,40)}
for i,r in enumerate(rows):
    yy=y+60+i*78
    if i%2==0: d.rectangle([60,yy,1440,yy+78],fill=LG)
    for (c,x),v in zip(cols,r): d.text((x,yy+22),v,font=f(28,(c=="Proof")),fill=colr.get(v,DK))
yy=y+60+len(rows)*78+40
d.text((70,yy),"3 of 6 matched  ·  £8,548 matched  ·  1 possible match (£599.99) to confirm",font=f(28,True),fill=DK)
d.text((70,yy+50),"Policy flags: laptop, camera and watch each above the quoted £1,500 single-item limit (cl. 4.2)",font=f(28),fill=(200,130,0))
d.text((70,yy+100),"To-do: save receipts for the 50mm lens and the hybrid bike to the NAS",font=f(28),fill=(190,40,40))
im.save('img/gallery-1-inventory.png')
# gallery 2 claim folder
im=Image.new('RGB',(1500,1000),W); d=ImageDraw.Draw(im)
d.text((70,50),"Incident mode: the Claim Pack",font=f(54,True),fill=G)
d.text((70,125),"\"We were burgled last night.\" One dated folder, copied (never moved) on the NAS.",font=f(28),fill=GR)
tree=["Claims/","  Claim-2026-11-02/","    photos/          4 item photos (copies)","    receipts/        4 receipts and invoices","    incident-timeline.md   6 camera events, 01:12–01:47","    claim-letter.md        draft, blanks for policy no.","    evidence-manifest.md   SHA-256, original and copy"]
card(d,70,200,1360,470,fill=LG)
for i,t in enumerate(tree): d.text((110,230+i*60),t,font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',32),fill=DK)
d.text((70,710),"evidence-manifest.md",font=f(32,True),fill=G)
d.text((70,760),"receipts/r01-northgate-2024.pdf  148 KB  3f9a1c…e27b",font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',28),fill=DK)
d.text((70,805),"photos/IMG_0011.jpg              2.1 MB  a81d44…09c3",font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',28),fill=DK)
d.text((70,880),"An integrity record: anyone can re-check each fingerprint. No people are identified.",font=f(28),fill=GR)
im.save('img/gallery-2-claim-pack.png')
# gallery 3 agents
im=Image.new('RGB',(1500,1000),W); d=ImageDraw.Draw(im)
d.text((70,50),"Five UGREEN AI NAS agents, one workflow",font=f(54,True),fill=G)
ag=[("photo-agent","find, identify, OCR, album"),("file-agent","receipts, tags, copy, SHA-256"),("document-agent","extract, reconcile, policy Q&A, letter"),("security-monitor-agent","cameras, events, evidence (read-only)"),("knowledge-agent","save inventory, timeline, manifest")]
for i,(a,b) in enumerate(ag):
    y=170+i*150; card(d,70,y,820,120); d.text((100,y+18),a,font=f(38,True),fill=G); d.text((100,y+70),b,font=f(28),fill=GR)
card(d,960,300,470,480,fill=G,outline=G)
for j,t in enumerate(["You confirm","every write","","Copy, never move","Never invent values","Local data only"]):
    ctext(d,1195,350+j*68,t,f(36,True) if j<2 else f(32),W)
im.save('img/gallery-3-agents.png')
