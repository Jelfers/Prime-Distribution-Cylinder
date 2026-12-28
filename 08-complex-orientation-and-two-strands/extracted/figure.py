import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from pathlib import Path
HERE=Path(__file__).parent
def proj(t,phi):
 a=np.sin(t)*np.exp(1j*phi);b=np.cos(t)*np.exp(1j*phi)
 u=(b+1j*a)/np.sqrt(2);v=(b-1j*a)/np.sqrt(2)
 return np.array([u.real,u.imag,v.real])/(1-v.imag)
x=np.linspace(0,2*np.pi,73);y=np.linspace(0,2*np.pi,73)
X,Y=np.meshgrid(x,y)
R=1/(np.sqrt(2)-np.sin(Y))
fig=plt.figure(figsize=(12,6.6),facecolor='#f9fafb')
blue='#1556a9';orange='#be6415';green='#19834e';purple='#7d44b7'
t=np.linspace(0,np.pi/2,601);phi=np.pi-2*t;phase=np.linspace(0,2*np.pi,601)
for i,title in enumerate(['Two negative strands','Closure under reciprocal and negation'],1):
 ax=fig.add_subplot(1,2,i,projection='3d',facecolor='#f9fafb')
 ax.plot_wireframe(R*np.cos(X),R*np.sin(X),R*np.cos(Y),rstride=6,cstride=6,color='#adb9c8',linewidth=.5,alpha=.36)
 ax.plot(*proj(0,phase),color=green,lw=2.7)
 ax.plot(*proj(np.pi/2,phase),color=purple,lw=2.7)
 for s in ([-1] if i==1 else [-1,1]):
  for b in [-1,1]:
   for anti in ([0] if i==1 else [0,np.pi]):
    ax.plot(*proj(s*t,b*phi+anti),color=blue if s==-1 else orange,lw=2.4 if anti==0 else 1.7,alpha=1 if anti==0 else .75)
 for t0,p0 in [(0,0),(0,np.pi),(np.pi/2,0),(np.pi/2,np.pi)]:
  ax.scatter(*proj(t0,p0),color='#111827',s=27,depthshade=False)
 ax.set_title(title,fontsize=15,fontweight='medium',pad=12)
 ax.set_xlim(-2.5,2.5);ax.set_ylim(-2.5,2.5);ax.set_zlim(-1.25,1.25);ax.set_box_aspect((1,1,.58));ax.view_init(29,34);ax.set_axis_off()
fig.suptitle('PDC complex orientation: the real-quotient torus',fontsize=20,fontweight='medium',y=.98)
fig.legend(handles=[Line2D([0],[0],color=blue,lw=3,label='Negative orientation paths'),Line2D([0],[0],color=orange,lw=3,label='Positive orientation paths'),Line2D([0],[0],color=green,lw=3,label='Zero orientations'),Line2D([0],[0],color=purple,lw=3,label='Formal pole orientations')],loc='lower center',ncol=2,frameon=False,fontsize=12,bbox_to_anchor=(.5,.02))
fig.subplots_adjust(left=.02,right=.98,bottom=.12,top=.88,wspace=.02)
fig.savefig(HERE/'orientation-torus-figure.png',dpi=160,bbox_inches='tight',facecolor=fig.get_facecolor())
