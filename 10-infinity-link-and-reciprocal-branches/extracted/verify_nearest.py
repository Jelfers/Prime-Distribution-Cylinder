"""Global-nearest distance sampled over opposite sign loop, not forced equal magnitude."""
import csv,json
from pathlib import Path
import numpy as np
H=Path(__file__).parent
N=3001;T=np.linspace(0,np.pi/2,N)
def th(t,mode):return np.pi-2*t if mode=='angular' else np.pi*np.cos(t)/(np.sin(t)+np.cos(t))
rows=[];overall=[]
for mode in ['angular','rational']:
 for offset in [0.,.12,np.pi/2,np.pi]:
  # positive plus strand, compare every negative point on both branches.
  # offset rotates the positive counterpart globally; negative stays fixed.
  a=T[:,None];b=T[None,:];base=np.cos(a+b);phi=th(T,mode)
  d=[]
  for j in range(0,N,128):
   ff=base[j:j+128];v=phi[j:j+128,None]+offset
   f1=ff*np.cos(v-phi[None,:]);f2=ff*np.cos(v+phi[None,:])
   m=np.maximum(f1.max(axis=1),f2.max(axis=1));d.extend(np.sqrt(np.maximum(0,2-2*m)).tolist())
  d=np.array(d)
  # strict local extrema with noise tolerance; grid result only.
  extrema=[]
  for i in range(1,N-1):
   if d[i]>d[i-1] and d[i]>d[i+1] and max(d[i]-d[i-1],d[i]-d[i+1])>1e-9:extrema.append(('max',i))
   if d[i]<d[i-1] and d[i]<d[i+1] and max(d[i-1]-d[i],d[i+1]-d[i])>1e-9:extrema.append(('min',i))
  for i in range(0,N,30):rows.append(dict(map=mode,offset=offset,t=float(T[i]),r=float(np.tan(T[i])) if i<N-1 else 'pole',nearest_chord_distance=float(d[i])))
  overall.append(dict(map=mode,offset=offset,grid_points_per_branch=N,start=float(d[0]),end=float(d[-1]),max_distance=float(np.max(d)),max_t=float(T[np.argmax(d)]),min_distance=float(np.min(d)),min_t=float(T[np.argmin(d)]),interior_extrema=[dict(type=k,t=float(T[i]),r=float(np.tan(T[i])),distance=float(d[i])) for k,i in extrema]))
with (H/'nearest-opposite-loop.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
(H/'nearest-loop-summary.json').write_text(json.dumps(overall,indent=2)+'\n')
print(json.dumps(overall,indent=2))
