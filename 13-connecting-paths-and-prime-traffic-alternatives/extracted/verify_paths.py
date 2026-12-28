import numpy as np, math,json,csv
from fractions import Fraction
from pathlib import Path
H=Path(__file__).parent
N=250_000
rng=np.random.default_rng(20261228)
prime=np.ones(N+2,bool);prime[:2]=False
for p in range(2,math.isqrt(N)+1):
 if prime[p]:prime[p*p::p]=False
pc=np.cumsum(prime);old=np.where(prime,0,np.where(pc%2==0,-1,1));old[:2]=0
A=np.where(prime,np.where(pc%2==0,-1,1),0);A[2]=-1
B=np.where(prime,np.where(pc%2==0,1,-1),0)
models={'original':old,'alternative_1':A,'alternative_2':B}
def lane(r,m):
 v=np.maximum(r,1/r);n=np.floor(v).astype(int);return m[n]+(v-n)*(m[n+1]-m[n])
def phase(r,m,map,beta):
 th=np.pi-2*np.arctan(r) if map=='angular' else np.pi/(1+r)
 return th+(np.pi/2)*lane(r,m)*(2*r/(1+r*r))**beta
def pair(q,f):
 u=np.exp(1j*f);n=np.hypot(np.abs(q),1);return q*u/n,u/n
def normalize(x):
 a,b=x;d=np.hypot(np.abs(a),np.abs(b));return a/d,b/d
def add(x,y):a,b=x;c,d=y;return a*d+b*c,b*d
def sub(x,y):a,b=x;c,d=y;return a*d-b*c,b*d
def mul(x,y):a,b=x;c,d=y;return a*c,b*d
def rawdiv(x,y):return mul(x,y[::-1])
def inv(x):a,b=x;return np.conj(a)*np.abs(b)**2,np.conj(b)*np.abs(a)**2
def truediv(x,y):return mul(x,inv(y))
def distance(x,y):return np.hypot(np.abs(x[0]-y[0]),np.abs(x[1]-y[1]))
def chi(x):a,b=x;return 2*a*b,np.abs(a)**2-np.abs(b)**2
def sec(x):return 1/np.cosh(x)
errors={};counts={};defcount=0
def check(key,x,y=0,tol=3e-11):
 e=float(np.max(np.abs(x-y)));assert e<tol,(key,e);errors[key]=max(e,errors.get(key,0));counts[key]=counts.get(key,0)+np.size(x)
# All models and height maps; signed/imaginary quotient input chosen through balanced J.
count=100_000
r=rng.integers(1,129,count)/rng.integers(1,129,count)
s=rng.integers(1,129,count)/rng.integers(1,129,count)
k=rng.integers(0,4,count);j=rng.integers(0,4,count)
q=r*np.array([1,-1j,-1,1j])[k];p=s*np.array([1,-1j,-1,1j])[j]
t=rng.uniform(0,1,count)
for name,m in models.items():
 for map in ['angular','rational']:
  for beta in [0,1,2]:
   f=phase(r,m,map,beta)+k*np.pi/4;g=phase(s,m,map,beta)+j*np.pi/4
   # For negative real factor, the previous reciprocal-symmetric routing policy selects angle sign.
   tau=np.sign(lane(s,m))*np.sign(s-1)
   theta=np.where(j==2,np.where(tau==0,np.pi,-tau*np.pi),np.angle(p))
   # preserve log lift for p through full interval
   L=np.log(s)+1j*theta;h=theta+2*g
   x=pair(q,f);y=pair(p,g)
   for op,sign,kind in [(add,1,'add'),(sub,-1,'subtract')]:
    got=pair(q+sign*t*p,f+t*g);want=normalize(op(x,pair(t*p,t*g)))
    check(kind+'_interpolated_operand',distance(got,want))
    check(kind+'_endpoint',distance(pair(q+sign*p,f+g),normalize(op(x,y))))
   for op,sign,phase_inc,tag in [(mul,1,g,'multiply'),(rawdiv,-1,g+theta,'raw_divide'),(truediv,-1,-g,'true_divide')]:
    qt=q*np.exp(sign*t*L);ft=f+t*phase_inc
    got=pair(qt,ft);want=normalize(op(x,pair(np.exp(t*L),t*g)))
    check(tag+'_interpolated_operand',distance(got,want))
    check(tag+'_endpoint',distance(pair(q*np.exp(sign*L),f+phase_inc),normalize(op(x,y))))
    C,Z=chi(got);C0,Z0=chi(x)
    dx=np.log(r)+sign*t*np.log(s)
    phase_inc_chi=h if tag!='true_divide' else -h
    check(tag+'_sphere_mercator_phase',C,sec(dx)*(C0/np.abs(C0))*np.exp(1j*t*phase_inc_chi))
    check(tag+'_sphere_mercator_z',Z,np.tanh(dx))
   # Raw divide then multiply: compare corresponding quotient locations on outgoing and return edges.
   qmid=q*np.exp(-t*L)
   out=pair(qmid,f+t*(g+theta))
   back=pair(qmid,f+g+theta+(1-t)*g)
   check('raw_loop_matched_location_gap',distance(out,back),2*np.abs(np.sin((1-t)*h/2)))
   trueout=pair(qmid,f-t*g);trueback=pair(qmid,f-g+(1-t)*g)
   check('true_loop_retraces',distance(trueout,trueback))
   # Zero correction and cancellation: same q, common-phase rotation.
   check('zero_phase_path',distance(pair(q,f+t*g),normalize(add(x,pair(np.zeros_like(q),t*g)))))
   tt=r/s
   active=tt<1
   # opposite signed REAL factors for additive interior zeros
   ar=pair(r,f);br=pair(-s,g)
   zp=pair(np.zeros_like(r),f+tt*g)
   check('additive_zero_interior',distance(zp,normalize(add(ar,pair(-tt*s,tt*g))))[active])
   # Alternative unwrapped denominator phase g+2pi reaches same formal endpoints, different interior zero.
   zp2=pair(np.zeros_like(r),f+tt*(g+2*np.pi))
   check('alternative_winding_zero_gap',distance(zp,zp2)[active],2*np.abs(np.sin(np.pi*tt))[active])
   # Zero factor path ending at 0 with orientation, and finite-to-pole limit via raw divide.
   zfactor=pair(np.zeros_like(q),g)
   check('multiply_zero_endpoint',distance(pair(np.zeros_like(q),f+g),normalize(mul(x,zfactor))))
   # t close to 1 limit: normalized raw division by B_t (r_B=1-t) has pole direction.
   tiny=1e-8
   pole=(q/np.abs(q)*np.exp(1j*(f+g)),np.zeros_like(q))
   approx=pair(q/tiny,f+(1-tiny)*g)
   bound=2*tiny/r+tiny*np.abs(g)
   assert np.all(distance(pole,approx)<=bound+1e-14)
   aa,bb=approx
   norm_a=np.abs(aa);expected=np.sqrt((1-norm_a)**2+np.abs(bb)**2+4*norm_a*np.sin(tiny*g/2)**2)
   check('zero_divisor_boundary_limit_distance',distance(pole,approx),expected)
   defcount+=count
# Exact counting of distinct interior oriented zero phases, positive n plus negative m, 1<=n<m<=192.
# Use rational height, balanced negative counterpart, positive branch, explicit phase-angle lifts.
M=192;rows=[];examples=[]
for name,model in models.items():
 for beta in (0,1,2):
  phi={n:Fraction(1,2*(n+1))+Fraction(int(model[n]),4)*Fraction(2*n,n*n+1)**beta for n in range(1,M+1)}
  Z=set();Z2=set();different=0;antipodal=0
  for m in range(2,M+1):
   for n in range(1,m):
    t=Fraction(n,m);a=(phi[n]+t*(phi[m]+Fraction(1,4)))%1;b=(a+t)%1
    Z.add(a);Z2.add(b);different+=a!=b;antipodal+=(b-a)%1==Fraction(1,2)
    if n==2 and m==4:examples.append({'model':name,'beta':beta,'n':n,'negative_operand':-m,'zero_t':str(t),'phase_turn':str(a),'wound_phase_turn':str(b),'gap':'2'})
  assert different==M*(M-1)//2;assert antipodal==M//2
  rows.append({'model':name,'beta':beta,'upper_integer':M,'interior_crossings':different,'distinct_zero_phases':len(Z),'distinct_zero_phases_alternate_lift':len(Z2),'antipodal_at_halfway':antipodal})
def write(n,rows):
 with (H/n).open('w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
write('zero-crossing-census.csv',rows);write('zero-crossing-examples.csv',examples)
out={'labeled_complex_operand_pairs':defcount,'models':len(models),'height_maps':2,'coupling_modes':3,'path_identity_checks':sum(counts.values()),'checks_by_identity':counts,'max_residuals':errors,'exact_interior_zero_crossing_pairs':sum(x['interior_crossings'] for x in rows),'zero_crossing_max_integer':M,'errors':0}
(H/'path-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
