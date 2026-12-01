import csv
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import textwrap
B=Path(__file__).resolve().parents[1]
O=B/'images';O.mkdir(exist_ok=True)
rows=list(csv.DictReader((B/'data/province-territory-scope-weights.csv').open(encoding='utf-8-sig')))
locs=list(dict.fromkeys(r['Province or territory'] for r in rows))
roots=[r['Group'] for r in rows if r['Province or territory']==locs[0] and r['Parent group']=='All scopes']
leaves=[r['Group'] for r in rows if r['Province or territory']==locs[0] and r['Final allocation row']=='Yes']
lookup={(r['Province or territory'],r['Group']):r for r in rows}
def weight(l,g):return float(lookup[l,g]['Weight in location inventory'])*100
colors=['#176b85','#7b59a4','#ad5925','#31745e']
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False})
def finish(fig,title,subtitle,name):
 fig.suptitle(title,x=.03,y=.98,ha='left',fontsize=23,fontweight='bold',color='#172f40')
 fig.text(.03,.935,subtitle,fontsize=11,color='#425968')
 fig.text(.03,.025,'Source: Statistics Canada, 2021 Census. Normalized planning weights, not population percentages.\nGroups overlap; selected subgroups may not exhaust their parent. Each location is normalized separately. No inventory analysis.',fontsize=9,color='#425968')
 fig.savefig(O/name,dpi=180,facecolor='white');plt.close(fig)
fig,ax=plt.subplots(figsize=(15,10));fig.subplots_adjust(left=.22,right=.97,top=.80,bottom=.13)
left=np.zeros(len(locs))
for g,c in zip(roots,colors):
 vals=np.array([weight(l,g) for l in locs]);ax.barh(locs,vals,left=left,color=c,label=g,height=.66)
 for i,v in enumerate(vals):
  if v>=5:ax.text(left[i]+v/2,i,f'{v:.1f}%',ha='center',va='center',color='white',fontsize=10)
 left+=vals
ax.invert_yaxis();ax.set_xlim(0,100);ax.set_xlabel('Share of the full location allocation (%)');ax.tick_params(axis='y',length=0);ax.legend(loc='lower left',bbox_to_anchor=(-.23,1.03),ncol=2,frameon=False)
finish(fig,'Broad scopes across Canada','Each bar totals 100%. Small segments are retained but not labeled.','01-broad-scope-comparison.png')
vals=np.array([[weight(l,g) for l in locs] for g in leaves])
fig,ax=plt.subplots(figsize=(18,12));fig.subplots_adjust(left=.30,right=.94,top=.86,bottom=.13)
im=ax.imshow(vals,cmap='Blues',vmin=0,vmax=100,aspect='auto')
ax.set_xticks(range(13),['NL','PE','NS','NB','QC','ON','MB','SK','AB','BC','YT','NT','NU']);ax.xaxis.tick_top()
ax.set_yticks(range(len(leaves)),['\n'.join(textwrap.wrap(g,37)) for g in leaves]);ax.tick_params(length=0)
for i in range(len(leaves)):
 for j in range(13):ax.text(j,i,f'{vals[i,j]:.1f}%',ha='center',va='center',fontsize=9,color='white' if vals[i,j]>55 else '#172f40')
fig.colorbar(im,ax=ax,fraction=.025,pad=.02,label='Full location allocation (%)')
finish(fig,'Final allocation groups by location','Common 0–100% color scale. Rounded 0.0% can represent a small positive value.','02-group-heatmap.png')
for l in locs:
 fig,ax=plt.subplots(figsize=(14,11));fig.subplots_adjust(left=.38,right=.95,top=.86,bottom=.13)
 vs=[weight(l,g) for g in leaves];ax.barh(range(len(leaves)),vs,color='#176b85',height=.65)
 ax.set_yticks(range(len(leaves)),['\n'.join(textwrap.wrap(g,40)) for g in leaves]);ax.invert_yaxis();ax.set_xlim(0,100);ax.set_xlabel('Share of the full location allocation (%)');ax.tick_params(axis='y',length=0)
 for i,v in enumerate(vs):ax.text(min(v+1,95),i,f'{v:.2f}%',va='center',fontsize=10)
 finish(fig,l+' · allocation breakdown','Final allocation groups only; weights total 100% before display rounding.','03-'+l.lower().replace(' ','-')+'.png')
print('Exported',len(list(O.glob('*.png'))),'PNG images')
