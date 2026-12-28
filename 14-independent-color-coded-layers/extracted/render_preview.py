import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from pathlib import Path
H=Path(__file__).parent
N=13
n=np.arange(1,N+1)
p=np.array([k>1 and all(k%d for d in range(2,int(k**.5)+1)) for k in n])
pc=np.cumsum(p)
O=np.where(p,0,np.where(pc%2,-1*-1,-1)); O[0]=0
A=np.where(p,np.where(pc%2,1,-1),0);A[1]=-1
B=np.where(p,np.where(pc%2,-1,1),0)
plt.rcParams.update({'font.family':'DejaVu Sans','axes.facecolor':'#192432','figure.facecolor':'#101722','text.color':'#eaf1fa','axes.labelcolor':'#cbd7e6','xtick.color':'#cbd7e6','ytick.color':'#cbd7e6','axes.edgecolor':'#34455a','font.size':11})
fig,axes=plt.subplots(1,2,figsize=(10,8),sharey=True)
blue=['#bcecff','#327acb','#589fdf','#42c7f4','#e0f6ff']
for ax,x,name,col,cats in zip(axes,[A,B],['Alternative 1 · after each prime','Alternative 2 · before each prime'],['#ffbc51','#cd9bff'],[['#ffe4a7','#bc671c','#df9c40','#ffbd51','#fff3d9'],['#e5d3ff','#9161c8','#b389e1','#cd9bff','#f6eaff']]):
 ax.set_title(name,fontsize=13,pad=12);ax.set_xticks([-1,0,1],['Left','Center','Right']);ax.set_xlim(-1.3,1.3);ax.set_ylim(.5,N+.5);ax.set_yticks(n);ax.grid(axis='y',color='#34455a',alpha=.45)
 for k in [-1,0,1]:ax.axvline(k,c='#435770',lw=.7,ls=':')
 ax.plot(O,n,color='#7dbffa',lw=2,alpha=.85);ax.plot(x,n,color=col,lw=2,alpha=.85)
 for j,m,palette in [(0,O,blue),(1,x,cats)]:
  for i,(l,q) in enumerate(zip(m,n)):
   k=4 if q==1 else 0 if p[i] else 1 if l<0 else 3 if l>0 else 2
   ax.scatter(l,q,s=35 if j==0 else 55,facecolor=palette[k] if j==0 or q!=1 else 'none',edgecolor=palette[k],linewidth=1.3,zorder=4+j)
 for i in range(N-1):
  d0=O[i]-x[i];d1=O[i+1]-x[i+1]
  if d0*d1<0:
   lx=(O[i]+O[i+1])/2;y=n[i]+.5
   ax.scatter(lx,y,s=48,marker='D',facecolor='#101722',edgecolor='#fff8e4',lw=1.5,zorder=10)
   ax.annotate(f'{y:g}',(lx,y),xytext=(9 if lx<=0 else -10,2),textcoords='offset points',ha='left' if lx<=0 else 'right',fontsize=9,color='#fff8e4')
 ax.spines[['top','right']].set_visible(False)
 ax.legend(handles=[Line2D([0],[0],color='#7dbffa',lw=2,label='Original'),Line2D([0],[0],color=col,lw=2,label='Prime-boundary layer'),Line2D([0],[0],marker='D',mfc='#101722',mec='#fff8e4',color='none',label='Exact fractional contact')],loc='upper center',bbox_to_anchor=(.5,-.08),frameon=False,fontsize=10)
axes[0].set_ylabel('Positive integer magnitude')
fig.suptitle('Independent prime-distribution layers · shared plane',fontsize=18,y=.98)
fig.text(.5,.035,'Colored dots = integer anchors  •  lines = linear fraction interpolation  •  diamonds = exact same coordinates',ha='center',fontsize=10,color='#c4d3e3')
fig.tight_layout(rect=[0,.08,1,.94]);fig.savefig(H/'PDC-independent-layer-preview.png',dpi=150)
