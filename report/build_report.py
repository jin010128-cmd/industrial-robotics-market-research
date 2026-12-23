from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from pathlib import Path
import json, html
P=Path(__file__).resolve().parents[1]; data=json.loads((P/'data/research_data.json').read_text()); m=json.loads((P/'data/derived_metrics.json').read_text())
out=P/'report/China_Korea_Industrial_Robotics_Market_Intelligence_V2.pdf'
for n,f in [('D','DejaVuSans.ttf'),('DB','DejaVuSans-Bold.ttf')]:pdfmetrics.registerFont(TTFont(n,'/usr/share/fonts/truetype/dejavu/'+f))
pdfmetrics.registerFontFamily('D',normal='D',bold='DB',italic='D',boldItalic='DB')
c=canvas.Canvas(str(out),pagesize=A4);c.setTitle('China and South Korea Industrial Robotics Market');c.setAuthor('Jin Ting')
W,H=A4;L=43;R=W-43;CW=R-L; ink='#203349'; blue='#23536C'; ochre='#D28B47'; gray='#516477'; light='#EAF1F4'; y=0
def col(s):return HexColor(s)
def text(t,x,y,sz=10,b=False,cl=ink):
    c.setFillColor(col(cl));c.setFont('DB' if b else 'D',sz);c.drawString(x,y,t)
def para(t,sz=10.5,leading=15,cl=ink,x=None,width=None,after=8):
    global y
    x=L if x is None else x;width=CW if width is None else width
    p=Paragraph(t,ParagraphStyle('p',fontName='D',fontSize=sz,leading=leading,textColor=col(cl),spaceAfter=0))
    _,h=p.wrap(width,1000);p.drawOn(c,x,y-h);y-=h+after
def head(n,topic,title,sub):
    global y
    c.setFillColor(col(blue));c.rect(0,H-9,W,9,fill=1,stroke=0)
    text('MARKET RESEARCH  /  INDUSTRIAL AUTOMATION',L,H-35,9,True,blue)
    text('DEC 2026',R-68,H-35,9,True,gray);y=H-64
    para(topic.upper(),9,12,ochre,after=6);para('<b>'+title+'</b>',23,28,blue,after=8);para(sub,11,15,gray,after=18)
def section(t):
    global y
    text(t,L,y-11,11.4,True,blue);y-=22
def note(t):para(t,8.6,12,gray,after=10)
def chart(name,h):
    global y
    c.drawImage(str(P/'charts'/name),L,y-h,width=CW,height=h,preserveAspectRatio=True,anchor='c',mask='auto');y-=h+6
def boxes(items):
    global y
    w=(CW-20)/(len(items));h=90
    for i,(v,lab,detail) in enumerate(items):
        x=L+i*(w+10);c.setFillColor(col(light));c.roundRect(x,y-h,w,h,6,fill=1,stroke=0)
        yy=y;text(v,x+11,yy-30,25,True,blue)
        p=Paragraph(lab,ParagraphStyle('l',fontName='DB',fontSize=9.2,leading=12,textColor=col(ink)));_,ph=p.wrap(w-22,70);p.drawOn(c,x+11,yy-41-ph)
        p=Paragraph(detail,ParagraphStyle('l',fontName='D',fontSize=8,leading=10,textColor=col(gray)));_,ph2=p.wrap(w-22,70);p.drawOn(c,x+11,yy-42-ph-ph2)
    y-=h+17
def table(headers,rows,widths,fs=9,hpad=7):
    global y
    for ri,row in enumerate([headers]+rows):
        pp=[]
        for i,t in enumerate(row):
            p=Paragraph(html.escape(str(t)),ParagraphStyle('t',fontName='DB' if ri==0 else 'D',fontSize=fs,leading=fs+3,textColor=col('#ffffff' if ri==0 else ink)))
            _,h=p.wrap(widths[i]-2*hpad,1000);pp.append((p,h))
        rh=max(h for p,h in pp)+11
        c.setFillColor(col(blue if ri==0 else ('#F2F6F8' if ri%2 else '#FFFFFF')));c.rect(L,y-rh,CW,rh,fill=1,stroke=0)
        xx=L
        for i,(p,h) in enumerate(pp):p.drawOn(c,xx+hpad,y-5-h);xx+=widths[i]
        y-=rh
    y-=10
def end(n):
    assert y>57,(n,y)
    c.setStrokeColor(col('#C8D6DD'));c.line(L,42,R,42);text('Jin Ting  |  China & South Korea Industrial Robotics  |  24 Dec 2026',L,27,7.8,False,gray)
    c.setFont('DB',9);c.drawRightString(R,27,f'{n} / 10');c.showPage()
head(1,'Executive brief | 24 December 2026','China & South Korea: two different automation markets','Industrial robotics market intelligence | 2021-25 actuals, 2026-29 scenarios | Prepared by Jin Ting')
boxes([('354k','China installations','2025; 59% of world total'),('30k','Korea installations','2025; fourth worldwide'),('5.5x','Korea / China density','2025; same IFR release')])
section('Decision in brief')
para('<b>China: pursue incremental volume.</b> Electronics is the largest customer industry; automotive and metal/machinery contributed most of the additional units in 2025. Begin with metalworking and electronics workcells, then validate order pipelines and installed-cell economics. [S05, S07]')
para('<b>Korea: pursue upgrade and process-specific demand.</b> National demand has plateaued, but semiconductor cleanroom applications and replacement/service offer distinct research opportunities. KIET reports that the current installed-stock cycle may peak in 2026 under a 12-year retirement assumption. [S19]')
para('<b>Competitive strategy: do not equate localization with market share gains every year.</b> Domestic Chinese brands grew in units in 2025, yet their share eased. An application-level product and service comparison is more useful than brand nationality alone. [S05, S07]')
section('Research decisions and deliverables')
table(['Priority','Next evidence','Decision supported'],[['China metal/assembly','Qualified integrator pipeline; plant-level retrofit and greenfield split','Prioritize applications to pilot'],['Korea upgrade/cleanroom','Robot age, qualification requirements, service willingness to pay','Test replacement-led offer'],['Both markets','Total installed quote, recurring costs, utilization and verified savings','Set pilot economics hurdle']],[120,205,CW-325],9.3)
note('Perspective: a robot OEM or system integrator assessing both markets. Built from public sources (IFR, KIET, NBS, KOTRA, vendor documentation); the primary research program to validate it is set out on page 9.')
end(1)

head(2,'Market sizing','New demand and installed intensity tell different stories','Annual installations = flow; robot density = operational stock per 10,000 manufacturing employees.')
chart('installations.png',205);note('IFR releases S01-S05. Mixed publication vintages, China 2022 revised by S03; 2024/25 rounded. 2021-25 CAGR is approximately +7.2% China and -0.9% Korea.')
chart('density.png',165);note('IFR Nov 2026 release S08, same reporting vintage: China 193, Korea 1,066. China\'s denominator now uses National Economic Census employment, so earlier published China densities are not comparable.')
para('China new units rose about 59k in 2025. Korea annual demand held near 30k (IFR: -1% YoY). The two countries differ in industrial structure and deployment history; neither flow nor density alone measures unmet demand.')
end(2)

head(3,'China customer industries','Scale and incremental demand are concentrated','Three industries represented 72% of 2025 units and approximately all net growth against 2024.')
chart('sectors.png',205);note('Sources S07, S11 and S18; rounded volume estimates, not revenue.')
table(['Customer industry','2025 units','Share','Increment','Reported YoY'],[['Electronics','96.4k','27.2%','+13.4k','+16%'],['Automotive','78.9k','22.3%','+21.7k','+38%'],['Metal & machinery','78.7k','22.2%','+24.1k','+44%'],['Top three','254.0k','71.8%','+59.2k','-'],['All industries','354.0k','100%','+59.0k','+20%']],[160,88,76,92,CW-416],9)
para('The three-industry increment slightly exceeds the market increment; the 0.2k residual is rounding-sensitive and not a precise measure of decline elsewhere. A broad "general industry boom" narrative is risky: IFR reports sharp reversals in food/beverage and textiles in 2025. [S07]')
section('Implication for research')
para('Separate electronics assembly throughput and yield from metalworking welding quality and labor availability; auto projects require a distinct OEM launch calendar. Collect commissioned units and orders separately to avoid treating quotations as demand.')
end(3)

head(4,'Korea demand & supply','From broad expansion to targeted upgrades','Korean industry evidence adds a process-level perspective that national deployment totals cannot provide.')
chart('korea_shift.png',165);note('KIET Dec 2026 (S19), based on IFR data. Cleanroom is an application category, not an additive industry segment. Sales terminology follows KIET; the bars are not additive.')
table(['Evidence','Interpretation','What remains unknown'],[['Electronics: 29,282 (2016) → 11,699 (2025)','Long-run decline in the broad electronics customer category','Plant location, specific process and project mix'],['Cleanroom robots: 4,273 (2025); +15.1% CAGR since 2020','Semiconductor process demand can diverge from broad electronics','Qualification rules and vendor approvals'],['12-year life model: stock 407k in 2026E; 382k in 2029E','Potential retirement cycle; not a forecast of new units','Actual retirement, refurbishment and paid service rates'],['Imports 43.2% of domestic sales (2025)','Foreign suppliers retain a meaningful role','Application-level share and reasons for vendor choice']],[165,174,CW-339],9)
para('KIET also reports 2025 Korean production of 24,406 robots and exports of 7,234; these are different measures from domestic sales. No residual is interpreted as precise domestic-brand share. The evidence supports investigation of high-value applications and installed-base upgrades, not a conclusion that all demand is replacement. [S19]')
end(4)

head(5,'Supply landscape','Domestic brands gained scale, but competition remains open','Representative product benchmark: compare application fit, not a synthetic vendor leaderboard.')
chart('suppliers.png',174);note('IFR S04-S07. 2024 split reconstructed from rounded 57% share; 2025 domestic 195k, foreign residual 159k. Publisher reports +15% domestic and +27% foreign unit growth.')
table(['Vendor / origin','Documented positioning','Application due diligence'],[['ESTUN / China','ER portfolio: 3-500 kg payload range (catalog); welding, handling [S20]','Cell integration, local service, weld quality'],['Inovance / China','IR-S50 SCARA: 50 kg, 1,200 mm reach [S14]','Cycle time under actual load, precision and interfaces'],['Doosan / Korea','Collaborative welding application solutions [S15]','Risk assessment, operator workflow, high-mix changeover'],['HD Hyundai / Korea','HDR220-26A, 220 kg payload; spot welding [S21]','High-volume uptime, weld process fit, support']],[116,204,CW-320],9.2)
para('Different categories are not direct substitutes. A SCARA specification cannot establish that it outperforms an articulated welding arm or cobot. Use task-level RFQs, validated cycle tests, safety constraints, service lead times and installed cell quotations. No market share, pricing or performance ranking is inferred from vendor marketing materials.')
end(5)

head(6,'Demand outlook','Scenario ranges separate market uncertainty from assumptions','Annual installation units, not revenue. 2025 rounded actuals are held constant as each case baseline.')
chart('dual_scenario.png',210)
note('China: analyst stress 2%, base 7.5% (midpoint), upside 10%; IFR publishes a 5-10% average annual range to 2029. Korea: stress -2%, base calibrated to KIET-cited 32k terminal sales, upside +5% analyst case. The Korea base is a smooth proxy, not IFR annual path. Separate y-axis scales.')
import csv
with (P/'data/scenario_build.csv').open() as f: rr=list(csv.DictReader(f))
def v(ca,co,yr):return next(float(x['annual_installations']) for x in rr if x['country']==co and x['case']==ca and int(x['year'])==yr)
table(['Market / case','Growth driver','2027E','2029E'],[[co+' / '+ca,('IFR-range midpoint' if co=='China' and ca=='Base' else 'KIET terminal calibration' if co=='South Korea' and ca=='Base' else 'Scenario assumption' if ca=='Stress' or co=='South Korea' else 'IFR range upper bound'),f'{v(ca,co,2027)/1000:.1f}k',f'{v(ca,co,2029)/1000:.1f}k'] for co in ['China','South Korea'] for ca in ['Stress','Base','Upside']],[152,187,84,CW-423],9.1)
para('Update quarterly: China order/backlog and electronics/auto capex; Korea semiconductor equipment investment, auto commissioning dates and actual replacement orders. If orders and project approvals diverge from the case path for two consecutive reviews, re-base the growth assumption.')
end(6)

head(7,'Opportunity prioritization','Start with metalworking and electronics; test robustness','A transparent heuristic screen ranks research priorities, not investment returns or supplier market shares.')
chart('opportunity.png',200)
note('Analyst estimates: scale 35%, momentum 30%, solution fit 20%, evidence quality 15%. Each 1-5 score is judgmental (1=weak/limited, 3=mixed, 5=strong); not survey measurements. Cross-market scores are directional, not calibrated TAM.')
table(['Priority','Research focus','Decision gate'],[['China metalworking','Welding/handling cells; large 2025 incremental demand','Validate commissioned-cell backlog and repeatable process economics'],['China electronics','Assembly/handling; largest customer industry','Evidence on takt time, precision, interface, defect reduction'],['Korea upgrade/service','Mature base; renewal hypotheses','Verified installed age and funded upgrade willingness'],['Korea cleanroom','Specialized demand and qualification','Approved-vendor process and commercially addressable unit estimates']],[134,174,CW-308],9.1)
para('<b>Sensitivity:</b> Increasing fit/evidence weights to 35%/25% and reducing scale/momentum to 20%/20% swaps China electronics (4.20) ahead of metalworking (4.15). The top two remain the same; conduct parallel initial research instead of treating the small ranking gap as decisive. See opportunity_screen.csv for all six rows.')
end(7)

head(8,'Commercial feasibility','Use installed-cell economics, not hardware price alone','Illustrative customer payback model for a Chinese workcell; all inputs are scenario assumptions.')
table(['Assumption','Stress','Base','Upside'],[['Avoidable labor hours/year','1,800','3,200','4,200'],['Loaded labor cost (CNY/hour)','45','55','65'],['Realization of gross saving','65%','80%','90%'],['Annual scrap saving (CNY)','8,000','20,000','35,000'],['Annual recurring cost (CNY)','24,000','20,000','18,000'],['Installed capital cost (CNY)','360,000','300,000','280,000'],['Net annual benefit (CNY)','36,650','140,800','262,700'],['Simple payback (years)','9.82','2.13','1.07']],[218,98,98,CW-414],9.4)
section('Calculation and sensitivity')
para('Net annual benefit = avoidable hours × loaded hourly cost × realization + scrap savings - recurring costs. Simple payback = installed capital cost ÷ positive annual net benefit. Base case: 3,200 × 55 × 80% + 20,000 - 20,000 = CNY 140,800; payback 2.13 years. At a hypothetical three-year gate, break-even required realized labor value is CNY 100,000/year; with other net items zero, realization must be about 56.8%.')
para('All input values and the gate are scenario assumptions; not evidence of typical wages, automation pricing or actual payback. Excludes financing, tax, time value, ramp-up, downtime and residual value; avoid double-counting labor and throughput. Verify the operating profile with a process engineer, supplier quote and finance owner before using it.',cl=gray)
section('Pilot metrics')
para('Measure baseline cycle time, defect rate, operator hours and uptime; compare matched product mix before/after deployment. Record total integration and training costs, maintenance, and actual labor redeployment. Continue only if observed savings and safety compliance meet the agreed hurdle.')
end(8)

head(9,'Primary research plan','Translate desk research into a testable interview program','Proposed three-week interview program for a robot supplier or integrator.')
table(['Respondent','Target','Core questions / evidence'],[['China integrator / OEM','4-6','Orders vs commissioned units; process backlog; installed quote and cancellation drivers'],['China plant operations','3-4','Task economics, takt time, quality, integration and labor redeployment'],['Korea plant / integrator','4-6','Installed age, retrofit vs replace, approved suppliers and qualification timeline'],['Channel / service partner','2-3','Service attach, spare parts, response time, warranty and renewal']],[150,73,CW-223],9.2)
section('Interview guide (selected prompts)')
para('1. Which process types have received funded automation projects in the past 12 months? How many are operational versus planned?<br/>2. What triggers a purchase, replacement or retrofit? What would delay commissioning?<br/>3. Which performance, integration and safety requirements determine vendor qualification?<br/>4. What costs are included in the installed quote? How is payback evaluated internally?<br/>5. What observable indicator would support or falsify the demand hypothesis?')
section('Workflow and QA')
para('Week 1: confirm definitions, account list and screening. Week 2: obtain consent, conduct semi-structured interviews, record anonymous respondent role/date and evidence status. Week 3: reconcile contradictory responses with shipment/installation evidence; update scenarios and opportunity screen. Label interview claims separately from verified facts. Small purposive sample cannot estimate market shares or statistically represent buyers.')
note('Sampling counts are proposed targets only. Full guide and structured capture template accompany the package.')
end(9)

head(10,'Methods & audit trail','Trace every conclusion to its definition and source','As of 24 Dec 2026 | 21 source records; original observations plus separately labeled Korea evidence and model assumptions.')
table(['Metric','Use / control'],[['IFR installations','Annual deployment flow; report vintages preserved. No revenue conversion.'],['Density','Operational robots per 10,000 manufacturing employees; same publication vintage only.'],['NBS production','Factory output, not national installation demand. Excluded from comparative market scale.'],['KIET Korea data','IFR-derived sector and application evidence; stock projections conditional on lifespan. Revenue/production not mixed with deployments.'],['Scenarios / scores','Analyst assumptions, explicit weights and sensitivity; no probability, causal inference or achieved business effect.']],[123,CW-123],9)
section('Selected source register (click links)')
sources=[]
with (P/'data/source_register.csv').open(encoding='utf-8') as f:sources=list(csv.DictReader(f))
cols=[sources[:11],sources[11:]];start=y
for j,ss in enumerate(cols):
 yy=start;xx=L+j*(CW/2+5);ww=CW/2-8
 for s in ss:
  st=f'<b>{s["source_id"]}</b> {html.escape(s["publisher"])}: <link href="{html.escape(s["url"],quote=True)}" color="#23536C">{html.escape(s["title"])}</link> ({s["language"]})'
  p=Paragraph(st,ParagraphStyle('ref',fontName='D',fontSize=7.9,leading=10.0,textColor=col(ink)));_,hh=p.wrap(ww,1000);p.drawOn(c,xx,yy-hh);yy-=hh+4
 y=min(y,yy)
y-=6
note('Source records include prior-vintage material; core 2025 totals, density, China industry release and KIET evidence were rechecked for v2. Vendor statements are not independent tests. The analysis uses published unit series only; company revenue and full segment time series are outside its scope.')
end(10);c.save();print(out)
