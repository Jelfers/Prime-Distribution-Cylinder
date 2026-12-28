import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
import json,numpy as np
H=Path(__file__).parent
data=json.loads((H/'example-paths.json').read_text())
plt.rcParams.update({'font.family':'DejaVu Sans','axes.facecolor':'#192432','figure.facecolor':'#101722','text.color':'#eaf1fa','axes.labelcolor':'#cbd7e6','xtick.color':'#cbd7e6','ytick.color':'#cbd7e6','axes.edgecolor':'#34455a','font.size':11})
fig,axes=plt.subplots(1,2,figsize=(11,5.6),sharey=False)
colors=['#7dbffa','#ffbd51','#cd9bff'];labels=['Original','Alternative 1','Alternative 2']
for ax,d,title,show in [(axes[0],data[0],'Two layers meet · 7 × 4',[0,1]),(axes[1],data[1],'Three layers meet · 7 × 5',[0,1,2])]:
 t=np.array([x['t'] for x in d['points']]);ph=np.array([x['phase'] for x in d['points']]);r=next(x for x in d['points'] if x['t']==d['t']);y=r['phase'][0]
 for j in show:ax.plot(t*100,ph[:,j],lw=2.5,label=labels[j],color=colors[j])
 ax.axvline(d['t']*100,color='#eaf1fa',ls=':',lw=1.1)
 ax.scatter(d['t']*100,y,s=78,marker='D',facecolor='#101722',edgecolor='#fff8e4',lw=1.9,zorder=10)
 ax.annotate(f"{d['t']*100:.1f}%\nq = {r['q'][0]:.4f}",(d['t']*100,y),xytext=(-10,28),textcoords='offset points',ha='right',color='#fff8e4',fontsize=11,arrowprops={'arrowstyle':'-','color':'#fff8e4','lw':.8})
 ax.set_title(title,fontsize=14,pad=11);ax.set_xlabel('Operation progress (%)');ax.set_xlim(0,100);ax.grid(color='#34455a',alpha=.65);ax.spines[['top','right']].set_visible(False);ax.legend(loc='lower right',frameon=False,fontsize=10)
 axes[0].set_ylabel('Denominator orientation (degrees)')
fig.suptitle('Independent PDC arithmetic · exact reunions',fontsize=18,y=.98)
fig.text(.5,.025,'Damped coupling β = 1   •   shared quotient throughout each multiplication   •   exact full-state meetings marked with diamonds',ha='center',fontsize=10,color='#c4d3e3')
fig.tight_layout(rect=[0,.08,1,.91]);fig.savefig(H/'PDC-arithmetic-reunion-preview.png',dpi=150)
