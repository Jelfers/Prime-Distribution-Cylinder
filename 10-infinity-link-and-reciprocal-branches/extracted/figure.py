import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from pathlib import Path
H=Path(__file__).parent
def project(t,ph):
 a=np.sin(t)*np.exp(1j*ph);b=np.cos(t)*np.exp(1j*ph)
 u=(b+1j*a)/np.sqrt(2);v=(b-1j*a)/np.sqrt(2)
 return np.array([u.real,u.imag,v.real])/(1-v.imag)
t=np.linspace(0,np.pi/2,2001);th=np.pi-2*t
fig=plt.figure(figsize=(12,6),facecolor='#f9fafb')
for j,delta in enumerate([0,np.pi/5,np.pi],1):
 ax=fig.add_subplot(1,3,j,projection='3d',facecolor='#f9fafb')
 for s,offset,col in [(-1,0,'#1556a9'),(1,delta,'#b45309')]:
  for b in [-1,1]: ax.plot(*project(s*t,b*th+offset),color=col,lw=2.6)
  ax.scatter(*project(0,np.pi+offset),color=col,s=25,depthshade=False)
  ax.scatter(*project(s*np.pi/2,offset),color=col,s=25,depthshade=False)
 ax.view_init(29,35);ax.set_xlim(-2.5,2.5);ax.set_ylim(-2.5,2.5);ax.set_zlim(-1.2,1.2);ax.set_box_aspect((1,1,.65));ax.set_axis_off()
 ax.set_title(['Shared zero','Separated link · 36°','Shared pole · 180°'][j-1],fontsize=13,pad=6)
fig.suptitle('Actual projected loops from the inherited angular pair geometry',fontsize=17,y=.95,fontweight='medium')
fig.legend(handles=[Line2D([0],[0],color='#1556a9',lw=3,label='Negative loop'),Line2D([0],[0],color='#b45309',lw=3,label='Positive counterpart')],loc='lower center',frameon=False,ncol=2,bbox_to_anchor=(.5,.07),fontsize=12)
fig.subplots_adjust(left=.01,right=.99,bottom=.14,top=.89,wspace=.01)
fig.savefig(H/'infinity-link-projection.png',dpi=180,bbox_inches='tight')
