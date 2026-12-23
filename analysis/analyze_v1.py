"""Rebuild charts and derived tables from manually transcribed public observations."""
from pathlib import Path
import json
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
DATA=json.loads((ROOT/'data/research_data.json').read_text(encoding='utf-8'))
df=pd.DataFrame(DATA['rows'],columns=['metric','year','geography','segment','value','unit','source_id','note'])
assert not df.duplicated(['metric','year','geography','segment']).any()
assert set(df.source_id)<=set(s[0] for s in DATA['sources'])
df.to_csv(ROOT/'data/market_data.csv',index=False)
pd.DataFrame(DATA['sources'],columns=['source_id','publisher','title','publication','language','url','coverage']).to_csv(ROOT/'data/source_register.csv',index=False)
pd.DataFrame(DATA['comp'],columns=['vendor','base_country','positioning','application','source_id','research_question']).to_csv(ROOT/'data/vendor_benchmark.csv',index=False)
inst=df.query("metric=='install'").pivot(index='year',columns='geography',values='value')
sector=df.query("metric=='sector_install'").pivot(index='segment',columns='year',values='value').reindex(['Electronics','Automotive','Metal & machinery'])
assert inst.notna().all().all() and sector.notna().all().all()
growth=inst.pct_change()
sector['change']=sector[2025]-sector[2024]
sector['growth']=sector[2025]/sector[2024]-1
sector['share_2025']=sector[2025]/inst.loc[2025,'China']
net=inst.loc[2025,'China']-inst.loc[2024,'China']
sector['share_of_net_change']=sector['change']/net
assert sector[2025].sum()<=inst.loc[2025,'China']
inst.to_csv(ROOT/'data/installations.csv')
sector.to_csv(ROOT/'data/sector_calculations.csv')
def val(m,y,g,s='All'):
    a=df.query("metric==@m and year==@y and geography==@g and segment==@s")
    assert len(a)==1,(m,y,g,s)
    return float(a.iloc[0].value)
local24=inst.loc[2024,'China']*val('local_share',2024,'China')/100
local25=val('local_install',2025,'China')
foreign24=inst.loc[2024,'China']-local24
foreign25=inst.loc[2025,'China']-local25
metrics={'2025_volume_ratio':inst.loc[2025,'China']/inst.loc[2025,'South Korea'],'china_2021_25_cagr':(inst.loc[2025,'China']/inst.loc[2021,'China'])**.25-1,'korea_2021_25_cagr':(inst.loc[2025,'South Korea']/inst.loc[2021,'South Korea'])**.25-1,'china_2025_yoy_from_rounded':float(growth.loc[2025,'China']),'korea_2025_yoy_from_rounded':float(growth.loc[2025,'South Korea']),'density_ratio':val('density',2025,'South Korea')/val('density',2025,'China'),'top3_share':float(sector.share_2025.sum()),'top3_increment':int(sector.change.sum()),'total_increment':int(net),'other_increment':int(net-sector.change.sum()),'local24_est':float(local24),'local25':local25,'foreign24_est':float(foreign24),'foreign25_est':float(foreign25),'scenario_2029_5pct':float(inst.loc[2025,'China']*1.05**4),'scenario_2029_10pct':float(inst.loc[2025,'China']*1.10**4)}
(ROOT/'data/derived_metrics.json').write_text(json.dumps(metrics,indent=2),encoding='utf-8')
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False,'axes.labelcolor':'#46566a','xtick.color':'#46566a','ytick.color':'#46566a','figure.facecolor':'white','axes.facecolor':'white','axes.titleweight':'bold'})
B='#23536c'; K='#d28b47'; G='#a6b8c4'
def save(fig,name):
    fig.savefig(ROOT/'charts'/name,dpi=190,bbox_inches='tight',pad_inches=.12); plt.close(fig)
fig,ax=plt.subplots(figsize=(7.5,3.15))
for country,c in [('China',B),('South Korea',K)]:
    ax.plot(inst.index,inst[country]/1000,marker='o',lw=2.5,color=c,label=country)
    for x,y in zip(inst.index,inst[country]/1000): ax.annotate(f'{y:.1f}' if country=='South Korea' else f'{y:.0f}',(x,y),xytext=(0,8),textcoords='offset points',ha='center',color=c,fontsize=9)
ax.set_ylim(0,400); ax.set_xticks(inst.index); ax.set_ylabel('New installations (thousand)');ax.grid(axis='y',alpha=.18);ax.legend(frameon=False,loc='center right');save(fig,'installations.png')
fig,ax=plt.subplots(figsize=(7.5,2.4))
labels=['South Korea','China','World']; vv=[val('density',2025,g) for g in labels]
bars=ax.barh(labels[::-1],vv[::-1],color=[G,B,K],height=.52);ax.bar_label(bars,fmt='%d',padding=5);ax.set_xlim(0,1220);ax.set_xlabel('Operational robots per 10,000 manufacturing employees');ax.grid(axis='x',alpha=.15);save(fig,'density.png')
fig,ax=plt.subplots(figsize=(7.5,3.25))
xx=np.arange(len(sector)); w=.34
a=ax.bar(xx-w/2,sector[2024]/1000,w,label='2024',color=G);b=ax.bar(xx+w/2,sector[2025]/1000,w,label='2025',color=B)
ax.bar_label(a,fmt='%.1f',padding=3,fontsize=9);ax.bar_label(b,fmt='%.1f',padding=3,fontsize=9);ax.set_xticks(xx,sector.index);ax.set_ylim(0,123);ax.set_ylabel('Installations (thousand)');ax.legend(frameon=False,loc='upper left');ax.grid(axis='y',alpha=.15);save(fig,'sectors.png')
fig,ax=plt.subplots(figsize=(7.5,2.9))
x=np.arange(2); a=ax.bar(x,[local24/1000,local25/1000],.52,color=B,label='Chinese suppliers');b=ax.bar(x,[foreign24/1000,foreign25/1000],.52,bottom=[local24/1000,local25/1000],color=K,label='Foreign suppliers')
ax.bar_label(a,fmt='%.0f',label_type='center',color='white');ax.bar_label(b,fmt='%.0f',label_type='center',color='#273746');ax.set_xticks(x,['2024 (estimate)','2025']);ax.set_ylabel('Installations (thousand)');ax.set_ylim(0,430);ax.legend(frameon=False,loc='upper left',ncol=2);ax.grid(axis='y',alpha=.15);save(fig,'suppliers.png')
fig,ax=plt.subplots(figsize=(7.5,2.7))
years=np.arange(2025,2030); base=inst.loc[2025,'China']/1000; l=base*1.05**(years-2025);h=base*1.10**(years-2025);ax.fill_between(years,l,h,alpha=.18,color=B);ax.plot(years,l,ls='--',color=B,label='5% p.a.');ax.plot(years,h,ls='--',color=K,label='10% p.a.');ax.scatter([2025],[base],color=B);ax.annotate(f'{base:.0f}',(2025,base),xytext=(-4,8),textcoords='offset points');ax.annotate(f'{l[-1]:.0f}',(2029,l[-1]),xytext=(4,-8),textcoords='offset points');ax.annotate(f'{h[-1]:.0f}',(2029,h[-1]),xytext=(4,4),textcoords='offset points');ax.set_ylim(300,570);ax.set_xticks(years);ax.set_ylabel('Installations (thousand)');ax.legend(frameon=False,loc='upper left');ax.grid(axis='y',alpha=.15);save(fig,'scenario.png')
print(json.dumps(metrics,indent=2))
