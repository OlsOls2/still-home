from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm
from xml.sax.saxutils import escape
exec(open('answers.py').read())
ss=getSampleStyleSheet()
T=ParagraphStyle('t',parent=ss['Title'],fontSize=17,spaceAfter=2,textColor=colors.HexColor('#0b5d3b'))
S=ParagraphStyle('s',parent=ss['Normal'],fontSize=9,textColor=colors.HexColor('#555555'),alignment=1,spaceAfter=6)
H=ParagraphStyle('h',parent=ss['Heading4'],fontSize=11.5,spaceBefore=9,spaceAfter=2,textColor=colors.HexColor('#0b5d3b'))
B=ParagraphStyle('b',parent=ss['Normal'],fontSize=10.5,leading=14)
F=ParagraphStyle('f',parent=B,fontSize=9,leading=11.5,textColor=colors.HexColor('#333333'))
wc=sum(len(a.split()) for q,a in QA)
st=[Paragraph("Home Inventory Claim Pack",T),Paragraph("Prove what you owned, from the photos and receipts already on your NAS.",S),
Paragraph("UGREEN Hackathon 2026 on AI NAS &middot; Round 1 Proposal &middot; Track: Automate Your Workflow &middot; Skill: home-inventory-claim-pack",S),
HRFlowable(width='100%',color=colors.HexColor('#0b5d3b'),thickness=0.8)]
for q,a in QA:
    st+=[Paragraph(escape(q),H),Paragraph(escape(a),B)]
st+=[Spacer(1,6),HRFlowable(width='100%',color=colors.grey,thickness=0.4),
Paragraph(f"<b>Word count of the ten substantive responses:</b> {wc} (limit 500). Items below are excluded from the limit.",F),
Paragraph("<b>Entrant:</b> Olly McBride (individual entrant, United Kingdom).",F),
Paragraph("<b>Third-party components and licences:</b> None. The package contains only original Markdown (SKILL.md and references/). It was checked with the official UGOS Skill Creation Tool (uliya-skill-kit 0.7.3), used under UGREEN's Skill Developer Package terms.",F),
Paragraph("<b>External services and data flows:</b> None. All processing is delegated to UGREEN AI NAS expert agents, using the on-device AI model where available. The Skill sends no data outside the NAS. Testing will use synthetic receipts and photos only.",F),
Paragraph("<b>AI tools disclosure:</b> Hark (an AI assistant, running various large language models) was used to research the rules and capability catalog, and to draft and check SKILL.md, the references and this proposal, to run simulated judge reviews, and to generate synthetic test images, all under the entrant&rsquo;s direction. The entrant reviewed and approved all submitted materials.",F),
Paragraph("<b>Declaration:</b> I confirm this Skill and its core workflow were newly developed during the Hackathon Period and I agree to the Official Rules. &nbsp; Signed: Olly McBride &nbsp; Date: 27 October 2026 (revised)",F)]
SimpleDocTemplate('out/home-inventory-claim-pack-proposal.pdf',pagesize=A4,leftMargin=20*mm,rightMargin=20*mm,topMargin=16*mm,bottomMargin=16*mm,title="Home Inventory Claim Pack - Round 1 Proposal",author="Olly McBride").build(st)
