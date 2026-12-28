import numpy as np,csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
H=Path(__file__).parent
N=80
p=np.ones(N+2,dtype=bool);p[:2]=False
for i in range(2,N+1):
 if p[i]:p[i*i::i]=False
n=np.arange(1,N+1);pc=np.cumsum(p)[n]
s=np.where(p[n]|(n==1),0,np.where(pc%2,1,-1))
r=np.linspace(1,N,2400);lane=np.interp(r,n,s);w=2*r/(1+r*r)
fig,axs=plt.subplots(2,1,figsize=(10.6,7.6),gridspec_kw={'height_ratios':[1.1,1]},layout='constrained')
ax=axs[0]
ax.plot(r,90*lane,color='#b45309',label='Direct lane coupling',lw=1.7)
ax.plot(r,90*lane*w,color='#2563eb',label='Damped',lw=2)
ax.plot(r,90*lane*w*w,color='#15803d',label='Strongly damped',lw=1.8)
ax.scatter(n[p[n]],np.zeros(p[n].sum()),s=12,color='#222222',zorder=4,label='Prime gates')
ax.set(xlabel='Magnitude',ylabel='Added phase (degrees)',title='Actual PDC prime-lane modulation, 1–80')
ax.axhline(0,color='#a0a0a0',lw=.6);ax.legend(ncol=2,loc='lower right',fontsize=9,frameon=False);ax.grid(alpha=.15)
rows=list(csv.DictReader((H/'rotation-by-cutoff.csv').open()))
N=np.array([int(r['N']) for r in rows])
a=np.array([float(r['amplitude_completed_gap_variation_over_pi']) for r in rows])
b=np.array([float(r['squared_completed_gap_variation_over_pi']) for r in rows])
ax=axs[1];ax.plot(N,a,'o-',color='#2563eb',label='Damped (weight)',lw=2);ax.plot(N,b,'s-',color='#15803d',label='Strongly damped (weight²)',lw=2)
ax.set_xscale('log');ax.set(xlabel='Integer cutoff (log scale)',ylabel='Accumulated lane rotation / π',title='Completed prime-gap turning through 100 million')
ax.grid(alpha=.15);ax.legend(frameon=False,loc='center right')
fig.savefig(H/'prime-phase-coupling-figure.png',dpi=160)
