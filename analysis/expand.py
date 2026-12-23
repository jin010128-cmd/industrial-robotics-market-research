"""Generate v2 calculated tables and charts from public observations and explicit assumptions."""
from pathlib import Path
import csv, math, json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
P=Path(__file__).resolve().parents[1]
D=P/'data'; C=P/'charts'
def read(name):
 with (D/name).open(encoding='utf-8') as f:return list(csv.DictReader(f))
def write(name, headers, rows):
 with (D/name).open('w',encoding='utf-8',newline='') as f:
  w=csv.writer(f);w.writerow(headers);w.writerows(rows)
actual=read('installations.csv')
base={k:int(actual[-1][k]) for k in ['China','South Korea']}
# China is anchored to IFR's 5-10% average outlook; stress is analyst assumption.
# Korea base is terminal calibration to KIET's rounded 32,000 expectation for 2029.
rates={'China':{'Stress':.02,'Base':.075,'Upside':.10},'South Korea':{'Stress':-.02,'Base':(32000/30000)**.25-1,'Upside':.05}}
rows=[]
for country,scens in rates.items():
 for case,g in scens.items():
  for year in range(2025,2030):rows.append([country,case,year,base[country]*(1+g)**(year-2025),g,'Actual rounded base' if year==2025 else 'Illustrative scenario'])
write('scenario_build.csv',['country','case','year','annual_installations','constant_growth_assumption','status'],rows)
# Separate public Korean evidence; never merge revenue or operational stock into annual flow.
kr=[('Electronics installations/sales',2025,11699,'units','S19','KIET IFR-derived sector sales; not full sector breakdown'),('Electronics installations/sales',2016,29282,'units','S19','Same sector; historical published comparison'),('Semiconductor cleanroom robot sales',2025,4273,'units','S19','Application subset; do not sum with electronics'),('Cleanroom sales CAGR since 2020',2025,15.1,'percent','S19','Reported'),('Metal industry sales YoY',2025,22,'percent','S19','Reported'),('Projected operational stock',2026,407000,'units','S19','KIET cites IFR; 12-year assumed service life'),('Projected operational stock',2029,382000,'units','S19','Not actual; stock, not annual sales'),('Projected annual sales',2029,32000,'units','S19','Rounded IFR projection cited by KIET'),('Robot production',2025,24406,'units','S19','Production, not installations'),('Robot exports',2025,7234,'units','S19','Trade flow'),('Import share of domestic sales',2025,43.2,'percent','S19','KIET IFR-derived'),('Robot density excl. auto',2025,882,'per 10000 employees','S19','Separate denominator; do not compare with national totals'),('Auto robot density',2025,2812,'per 10000 employees','S19','Sector density')]
write('korea_evidence.csv',['metric','year','value','unit','source_id','note'],kr)
# Evidence-led hypotheses. Scores not measured attractiveness: subjective transparent screening.
pool=[('China','Metalworking/welding',5,5,4,3,'S07;S13;S16','Fast growth + modular cell opportunity','Integrator backlog, realized installation timing, pilot economics'),('China','Electronics assembly',5,4,4,4,'S07;S14','Largest customer sector; precise handling','Process-level demand, equipment interface, yield'),('China','Automotive body shop',5,4,3,4,'S07;S16','Large installed volume; project-dependent','OEM launch pipeline, RFQ and SOP dates'),('South Korea','Installed-base upgrade/service',4,4,4,3,'S08;S19','Mature stock; 12-year model suggests retirement pressure','Actual age distribution, paid service attach, replacement intent'),('South Korea','Semiconductor cleanroom',3,5,3,4,'S19','4,273 units; reported 15.1% CAGR','Cleanroom qualification, OEM-approved vendors, process demand'),('South Korea','Automotive expansion',3,3,3,3,'S05;S19','New investments may lift demand in 2027-28','Capex approvals, project timing, supplier nomination')]
weights=[.35,.30,.20,.15]
opp=[]
for country,seg,scale,growth,fit,evid,src,why,test in pool:
 score=sum(a*b for a,b in zip([scale,growth,fit,evid],weights));opp.append([country,seg,scale,growth,fit,evid,round(score,2),round(.2*scale+.2*growth+.35*fit+.25*evid,2),src,why,test])
opp.sort(key=lambda x:-x[6])
write('opportunity_screen.csv',['market','application','scale_1to5','momentum_1to5','solution_fit_1to5','evidence_1to5','weighted_score','fit_weighted_sensitivity','source_ids','rationale','validation'],opp)
# Illustrative cell economics; all numbers invented assumptions, not observed quote.
# Benefit = labor hours avoided*loaded rate*realization + scrap avoided - annual recurring cost
econ=[]
for case,h,r,real,scrap,opex,cap in [('Stress',1800,45,.65,8000,24000,360000),('Base',3200,55,.8,20000,20000,300000),('Upside',4200,65,.9,35000,18000,280000)]:
 benefit=h*r*real+scrap-opex
 econ.append([case,h,r,real,scrap,opex,cap,benefit,cap/benefit if benefit>0 else None])
write('cell_economics.csv',['case','gross_avoidable_hours_per_year','loaded_cost_CNY_per_hour','realization_fraction','scrap_savings_CNY_year','recurring_cost_CNY_year','installed_capex_CNY','net_annual_benefit_CNY','simple_payback_years'],econ)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#334b60','text.color':'#203349','axes.edgecolor':'#b3c4cd','xtick.color':'#516477','ytick.color':'#516477'})
colors={'Stress':'#9b7a67','Base':'#23536c','Upside':'#2b927e'}
fig,axs=plt.subplots(1,2,figsize=(10,3.2),layout='constrained')
for ax,country in zip(axs,rates):
 for case,g in rates[country].items():
  yr=np.arange(2025,2030); z=base[country]*(1+g)**(yr-2025)/1000
  ax.plot(yr,z,marker='o',color=colors[case],label=case);ax.annotate(f'{z[-1]:.0f}',(yr[-1],z[-1]),xytext=(6,0),textcoords='offset points',va='center',color=colors[case],fontsize=9)
 ax.set_title(country,loc='left',weight='bold');ax.set_xlim(2024.9,2029.7);ax.set_xticks(range(2025,2030),['25A','26E','27E','28E','29E']);ax.set_ylabel('Annual units (thousands)');ax.grid(axis='y',alpha=.18)
axs[0].legend(frameon=False,loc='upper left');fig.savefig(C/'dual_scenario.png',dpi=200,bbox_inches='tight');plt.close(fig)
fig,ax=plt.subplots(figsize=(9,3.3),layout='constrained')
labs=[r[0]+' | '+r[1] for r in opp][::-1]; scores=[r[6] for r in opp][::-1]
ax.barh(labs,scores,color=['#2d8c85' if s.startswith('South') else '#23536c' for s in labs]);ax.set_xlim(0,5.2);ax.set_xlabel('Heuristic priority score (1–5)')
for i,v in enumerate(scores):ax.text(v+.05,i,f'{v:.2f}',va='center',fontsize=10)
ax.grid(axis='x',alpha=.15);fig.savefig(C/'opportunity.png',dpi=200,bbox_inches='tight');plt.close(fig)
fig,ax=plt.subplots(figsize=(9,2.6),layout='constrained')
lab=['Electronics 2016','Electronics 2025','Cleanroom 2025'];v=[29.282,11.699,4.273]
ax.barh(lab[::-1],v[::-1],color=['#2d8c85','#23536c','#7895a2']);ax.set_xlim(0,33);ax.set_xlabel('Robot sales (thousand units)')
for i,z in enumerate(v[::-1]):ax.text(z+.4,i,f'{z:.1f}',va='center')
fig.savefig(C/'korea_shift.png',dpi=200,bbox_inches='tight');plt.close(fig)
assert round(rows[29][3],-1)==round(30000*(1.05)**4,-1) if rows[29][1]=='Upside' else True
assert abs(next(r[3] for r in rows if r[:3]==['South Korea','Base',2029])-32000)<1e-6
assert all(1<=r[6]<=5 for r in opp)
print('Scenarios, Korea evidence, application screen and cell economics generated.')
