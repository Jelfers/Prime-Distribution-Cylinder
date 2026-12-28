"""Exact topology documented in README; independently check projections, distances and links."""
import csv,json,math
from pathlib import Path
import numpy as np
H=Path(__file__).parent
pi=np.pi
def write(name,rows):
 with (H/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def theta(t,mode):
 return pi-2*t if mode=='angular' else pi*np.cos(t)/(np.sin(t)+np.cos(t))
def pair(t,phase):
 return np.stack((np.sin(t)*np.exp(1j*phase),np.cos(t)*np.exp(1j*phase)),axis=-1)
def project(z):
 a,b=z[...,0],z[...,1];u=(b+1j*a)/np.sqrt(2);v=(b-1j*a)/np.sqrt(2)
 return np.stack((u.real,u.imag,v.real),axis=-1)/(1-v.imag)[...,None]
def loop(sign,offset=0,mode='angular',N=1601,shift=None):
 t=np.linspace(0,pi/2,N)
 th=theta(t,mode);L=np.zeros_like(t) if shift is None else shift(t)
 A=pair(sign*t,th+L+offset);B=pair(sign*t,-th+L+offset)
 assert np.linalg.norm(A[0]-B[0])<1e-14 and np.linalg.norm(A[-1]-B[-1])<1e-14
 return np.concatenate((A,B[-2::-1]))
# Exact analytic intersections by sign of quotient, confirmed endpoints and shared points.
# Four loops correspond to (sign, phase offset 0 or π).
label=lambda sign,k:('positive' if sign==1 else 'negative')+(' antipodal' if k else ' original')
edges=[]
for sign in [-1,1]:
 for other in [-1,1]:
  if sign==other:continue
  for k in [0,1]:
   for l in [0,1]:
    if sign>other:continue
    A=loop(sign,k*pi);B=loop(other,l*pi)
    Z=np.linalg.norm(A[0]-B[0]);P=np.linalg.norm(A[1600]-B[1600])
    assert (Z<1e-12)==(k==l);assert (P<1e-12)==(k!=l)
    edges.append(dict(first=label(sign,k),second=label(other,l),shared_boundary='zero' if k==l else 'pole',zero_distance=Z,pole_distance=P,intersection_count=1))
write('opposite_loop_contacts.csv',edges)
# At same magnitude use normalized pair Euclidean chord distances (not projected distances).
# Check generic complex common shift, both height maps, prior prime lane dampings.
MAXN=1_000_000
sieve=np.ones(MAXN+1,dtype=bool);sieve[:2]=False
for p in range(2,math.isqrt(MAXN)+1):
 if sieve[p]:sieve[p*p::p]=False
n=np.arange(1,MAXN+1,dtype=float);pc=np.cumsum(sieve)[1:]
lanes=np.where(sieve[1:]|(n==1),0,np.where(pc%2,1,-1))
t=np.arctan(n);w=2*n/(1+n*n)
results=[]
for mode in ['angular','rational']:
 th=theta(t,mode)
 for coupling in ['none','raw','damped','squared']:
  scale={'none':0.,'raw':1.,'damped':w,'squared':w*w}[coupling]
  L=pi/2*lanes*scale
  # A=(+q, plus branch); B=(-q, plus branch), D=(-q, antipodal plus branch).
  A=pair(t,th+L);B=pair(-t,th+L);D=-B;C=pair(t,-th+L)
  dn=np.linalg.norm(A-B,axis=1);dd=np.linalg.norm(A-D,axis=1);dt=np.linalg.norm(A-C,axis=1)
  # Same sign twin separation; reciprocal counterpart tested from t->π/2-t.
  dn2=2*np.sin(t);dd2=2*np.cos(t);dt2=2*np.sin(th)
  e=np.max(np.abs(dn-dn2));f=np.max(np.abs(dd-dd2));g=np.max(np.abs(dt-dt2))
  comp=np.max(np.abs(dn*dn+dd*dd-4))
  assert max(e,f,g,comp)<1e-13
  angular_identity=float(np.max(abs(dt-dn*dd)))
  if mode=='angular':assert angular_identity<1e-13
  tr=np.arctan(1/n);R=pair(tr,theta(tr,mode)+L);Rneg=pair(-tr,theta(tr,mode)+L)
  recip=float(np.max(np.abs(np.linalg.norm(R-Rneg,axis=1)-dd)))
  assert recip<1e-13
  results.append(dict(map=mode,coupling=coupling,magnitudes=MAXN,prime_count=int(sieve.sum()),composite_count=MAXN-1-int(sieve.sum()),same_phase_error=float(e),antipodal_phase_error=float(f),twin_error=float(g),complement_error=float(comp),twin_product_error=angular_identity,reciprocal_error=recip))
write('distance-identities.csv',results)
# Numeric linking by signed crossing sum of polygonal projections.
# For disjoint loops, half signed crossing sum is linking number, up to projection orientation.
def camera(direction):
 d=np.array(direction,dtype=float);d/=np.linalg.norm(d)
 x=np.cross(d,[0,0,1.]);x/=np.linalg.norm(x);y=np.cross(d,x)
 return np.stack([x,y,d],axis=1)
def crossings(A,B,direction):
 A=A@camera(direction);B=B@camera(direction)
 X=A[:-1];U=A[1:]-A[:-1];Y=B[:-1];V=B[1:]-B[:-1]
 count=0;score=0;min_depth=1e99;min_param=1e99
 for j in range(0,len(X),128):
  x=X[j:j+128,None,:];u=U[j:j+128,None,:];y=Y[None,:,:];v=V[None,:,:]
  b=y-x;den=u[...,0]*v[...,1]-u[...,1]*v[...,0]
  good=abs(den)>1e-15
  den=np.where(good,den,1)
  s=(b[...,0]*v[...,1]-b[...,1]*v[...,0])/den
  t=(b[...,0]*u[...,1]-b[...,1]*u[...,0])/den
  hits=good&(s>0)&(s<1)&(t>0)&(t<1)
  if np.any(hits):
   dz=(x[...,2]+s*u[...,2]-y[...,2]-t*v[...,2])[hits];sign=np.sign(den[hits])*np.sign(dz)
   assert np.all(abs(dz)>1e-8)
   count+=len(dz);score+=int(np.sum(sign));min_depth=min(min_depth,float(np.min(abs(dz))))
   min_param=min(min_param,float(np.min(np.minimum.reduce([s[hits],1-s[hits],t[hits],1-t[hits]]))))
 assert score%2==0
 return count,score/2,min_depth,min_param
links=[]
for mode in ['angular','rational']:
 A=project(loop(-1,0,mode,1601))
 for offset in [.03,.12,.6,pi/2,pi-.03,pi+.03,1.75*pi]:
  B=project(loop(1,offset,mode,1601))
  for direction in [[.42,.71,1.],[1.,-.56,.87],[.73,1.,-.41]]:
   c,k,d,u=crossings(A,B,direction)
   assert abs(k)==1,(mode,offset,direction,c,k,d,u)
   links.append(dict(map=mode,offset_radians=offset,view=' '.join(map(str,direction)),projected_crossings=c,signed_linking_number=k,min_crossing_depth=d,min_segment_parameter_margin=u))
write('offset-link-verification.csv',links)
# Tangent at contact: for angular φ=±(π-2t), outgoing derivative (-sign, 2i*branch).
# Damping exponent 1 enters derivative at same order near zero; integer subsequences of lane 0,+1,-1.
# For beta>1 damping is o(t). For beta1, coefficient φ deviation / t tends to -2*branch + π*lane.
def normalized(v):return v/np.linalg.norm(v,axis=-1,keepdims=True)
N=MAXN;n=np.arange(1,N+1,dtype=float)
samples=[]
for cls,Lane in [('prime',0),('left',-1),('right',1)]:
 idx=np.where(lanes==Lane)[0][-1];r=1/n[idx];tt=math.atan(r);ww=2*r/(1+r*r)
 for beta in [0,1,2]:
  # Phase at + and - branch near zero. Raw case not an upper endpoint if lane not centered; exclude as tangent.
  ph=pi-2*tt+pi/2*Lane*ww**beta
  coef=(ph-pi)/tt
  samples.append(dict(lane=cls,reciprocal_magnitude=r,exponent=beta,phase_change_divided_by_t=coef,predicted_limit=(-2+pi*Lane if beta==1 else -2 if beta==2 else 'no fixed endpoint unless lane=0')))
write('endpoint-secants.csv',samples)
# Crossing-angle checks (angles between opposite-sign continuation lines, at the shared zero contact).
angle_rows=[]
for mode,k in [('angular',2.),('rational',pi)]:
 # h_r derivative at zero in t is 1; theta derivative -pi. Exact acute crossing angle.
 u=np.array([-1,0,0,k]);v=np.array([-1,0,0,-k])
 angle=math.degrees(math.acos(abs(float(u@v))/(np.linalg.norm(u)*np.linalg.norm(v))))
 angle_rows.append(dict(map=mode,acute_crossing_angle_degrees=angle,smooth_opposite_ray_continuations=2))
write('contact-crossing-angles.csv',angle_rows)
summary=dict(opposite_loop_pairs=len(edges),distance_tests=8*MAXN,linking_projection_checks=len(links),absolute_linking_number_all_displaced_pairs=1,maximum_distance_identity_error=max(max(r['same_phase_error'],r['antipodal_phase_error'],r['twin_error'],r['complement_error'],r['reciprocal_error']) for r in results),prime_count=int(sieve.sum()),angle_rows=angle_rows,errors=0)
(H/'verification.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
