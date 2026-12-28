"""Independent PDC complex-orientation successor; exact phase-channel and graph tests."""
import csv,json,math,itertools
from pathlib import Path
from fractions import Fraction
from collections import Counter
import numpy as np
HERE=Path(__file__).parent
def write(name,rows):
 with (HERE/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def canon(u,v):
 if v==0:
  assert u!=0
  return (1,0)
 g=math.gcd(u,v);u//=g;v//=g
 return (-u,-v) if v<0 else (u,v)
def phase(u,v):return (v*v-u*u,2*u*v)
def kmul(k,l):
 u,v=k;s,t=l;return canon(u*t+v*s,v*t-u*s)
def phset(a,b):
 return sorted({(0,1),(1,0),canon(a,b),canon(-a,b),canon(b,a),canon(-b,a)}) if a else [(0,1),(1,0)]
# Independent exact channel comparison: phase of b as Cayley coordinate u/v.
N=32
K=sorted({canon(u,v) for u in range(-N,N+1) for v in range(1,N+1)}|{(1,0)})
Knp=np.array(K,dtype=np.int64);U,V=Knp[:,0],Knp[:,1]
pr,pi=phase(U,V)
phase_checks=0
for u,v in K:
 x,y=phase(u,v);s=u*V+v*U;t=v*V-u*U
 X,Y=phase(s,t)
 assert np.all(X==x*pr-y*pi)
 assert np.all(Y==x*pi+y*pr)
 assert np.all((s!=0)|(t!=0))
 phase_checks+=len(K)
# All real quotient states in the symmetry-closed angular bridge plus inherited real sheets.
Q=sorted({canon(a,b) for a in range(-N,N+1) for b in range(1,N+1)},key=lambda x:x[0]/x[1])
states=[(a,b,u,v) for a,b in Q for u,v in phset(a,b)]
P=np.array(states,dtype=np.int64);c,d,s,t=P.T
quotient_kinds=np.array([('zero' if x[0]==0 else 'unit' if abs(x[0])==x[1] else 'other') for x in states])
reports={op:Counter() for op in ('add','subtract','multiply','divide')}
for a,b,u,v in states:
 baseU=u*t+v*s;baseV=v*t-u*s
 # Projective output belongs to old real phase(s) or ±q, ±1/q angular-orbit phases.
 for op in reports:
  if op=='add': m=a*d+b*c;n=b*d;Uo,Vo=baseU,baseV
  elif op=='subtract':m=a*d-b*c;n=b*d;Uo,Vo=baseU,baseV
  elif op=='multiply':m=a*c;n=b*d;Uo,Vo=baseU,baseV
  else:
   m=a*d;n=b*c
   # Raw geometric reciprocal swaps numerator and denominator and adds π to phase for negative divisor.
   Uo=np.where(c<0,-baseV,baseU);Vo=np.where(c<0,baseU,baseV)
  valid=n!=0
  match=(Uo==0)|(Vo==0)|(np.abs(Uo*n)==np.abs(Vo*m))|(np.abs(Uo*m)==np.abs(Vo*n))
  assert np.all((Uo!=0)|(Vo!=0))
  # Bin exact phase closure. Zero arithmetic is kept, not silently dropped.
  r=reports[op];r['tests']+=int(np.count_nonzero(valid));r['on_strands']+=int(np.count_nonzero(match&valid));r['off_strands']+=int(np.count_nonzero(~match&valid))
  r['zero_outputs']+=int(np.count_nonzero((m==0)&valid));r['zero_outputs_off_strands']+=int(np.count_nonzero((m==0)&valid&~match))
arithmetic_rows=[dict(operation=op,**r,on_rate=r['on_strands']/r['tests']) for op,r in reports.items()]
write('arithmetic-closure.csv',arithmetic_rows)
# Concrete counterexample: q=2,3 on k=q strands; both sum and product have k=-1.
k=kmul((2,1),(3,1));assert k==(-1,1)
assert k not in phset(5,1) and k not in phset(6,1)
# Real quotient torus: normalized a,b, unitary coordinates u=(b+i*a)/√2, v=(b-i*a)/√2.
tbase=np.linspace(-np.pi/2,np.pi/2,401)[:,None]
phi=np.linspace(-np.pi,np.pi,402)[None,:]
A=np.sin(tbase)*np.exp(1j*phi);B=np.cos(tbase)*np.exp(1j*phi)
u=(B+1j*A)/np.sqrt(2);v=(B-1j*A)/np.sqrt(2)
assert np.allclose(np.abs(u),1/np.sqrt(2),atol=3e-15)
assert np.allclose(np.abs(v),1/np.sqrt(2),atol=3e-15)
rho=np.abs(u)/(1-v.imag);z=v.real/(1-v.imag)
torus_error=float(np.max(np.abs((rho-np.sqrt(2))**2+z*z-1)))
assert torus_error<1e-13
# Verify the two sign-changing operations in unitary coordinates.
su=(A+1j*B)/np.sqrt(2);sv=(A-1j*B)/np.sqrt(2)
assert np.allclose(su,1j*v) and np.allclose(sv,-1j*u)
nu=(B-1j*A)/np.sqrt(2);nv=(B+1j*A)/np.sqrt(2)
assert np.allclose(nu,v) and np.allclose(nv,u)
# Imaginary quotient signs: positive Im(q) -> |v|>|u|, negative -> opposite.
re=np.linspace(-4,4,161)[:,None];im=np.linspace(-4,4,161)[None,:]
q=re+1j*im;A=q/np.sqrt(1+abs(q)**2);B=1/np.sqrt(1+abs(q)**2)
u=(B+1j*A)/np.sqrt(2);v=(B-1j*A)/np.sqrt(2)
assert np.allclose(abs(v)**2-abs(u)**2,2*im/(1+abs(q)**2))
assert np.allclose(abs(u[q==1j]),0) and np.allclose(abs(v[q==-1j]),0)
# Twin paths with inherited h(r). Traverse first from 0 to pole and other backward.
# t is atan r, so r infinite endpoint represented exactly at t=π/2.
tt=np.linspace(0,np.pi/2,200001)
max_swap=0;bridge_rows=[]
for name,h in [('rational',np.sin(tt)/(np.sin(tt)+np.cos(tt))),('angular',2*tt/np.pi)]:
 theta=np.pi*(1-h)
 a=-np.sin(tt);b=np.cos(tt)
 plus=np.stack((a*np.exp(1j*theta),b*np.exp(1j*theta)),axis=-1)
 minus=plus.conjugate()
 assert np.max(abs(plus[:,::-1]-minus[::-1]))<3e-15
 assert np.allclose(plus[0],minus[0]) and np.allclose(plus[-1],minus[-1])
 assert np.all(np.linalg.norm(plus[1:-1]-minus[1:-1],axis=1)>0)
 max_swap=max(max_swap,float(np.max(abs(plus[:,::-1]-minus[::-1]))))
 loop=np.concatenate((plus,minus[-2::-1]),axis=0)
 u=(loop[:,1]+1j*loop[:,0])/np.sqrt(2);v=(loop[:,1]-1j*loop[:,0])/np.sqrt(2)
 winding=[int(round((p[-1]-p[0])/(2*np.pi))) for p in map(lambda z:np.unwrap(np.angle(z)),[u,v])]
 assert winding==[-1,-1]
 dh=np.pi/(np.sin(tt)+np.cos(tt))**2 if name=='rational' else np.full_like(tt,2.)
 length=float(np.trapz(np.sqrt(1+dh**2),tt))
 bridge_rows.append(dict(map=name,points_per_strand=len(tt),u_winding=winding[0],v_winding=winding[1],one_strand_length=length,loop_length=2*length,negative_class_lower_bound=np.pi*np.sqrt(5)/2))
assert bridge_rows[0]['one_strand_length']>bridge_rows[1]['one_strand_length']
write('bridge-winding-length.csv',bridge_rows)
# Minimal orbit under the two inherited operators N(a,b)=(-a,b), S(a,b)=(b,a).
# Start from two negative lifts. Signed state (q,phase). Exact angular phase via k.
def Nstate(p):q,k=p;return -q,k
def Sstate(p):
 q,k=p
 return 1/q,canon(-k[1],k[0]) if q<0 else k
def orbit(seeds):
 seen=set(seeds);todo=list(seen)
 while todo:
  p=todo.pop()
  for f in [Nstate,Sstate]:
   z=f(p)
   if z not in seen:seen.add(z);todo.append(z)
 return seen
for a,b in Q:
 if a<=0: continue
 q=Fraction(a,b)
 seed={(-q,canon(b,a)),(-q,canon(-b,a))}
 O=orbit(seed)
 # two seed magnitudes q and 1/q generated; each magnitude/sign has 4 twisted states, except 1.
 assert len(O)==(4 if q==1 else 16)
 for x in {q,-q,1/q,-1/q}:
  actual={k for qq,k in O if qq==x}
  expect=set(phset(x.numerator,x.denominator))-{(0,1),(1,0)}
  assert actual==expect
# Graph endpoint incidence: eight continuous branches (q sign, theta sign, antipodal shift).
# At h=.5 the phase ±i merges pairwise. Each branch has two edges.
edges=set();branch_rows=[]
for sign,ss,shift in itertools.product([1,-1],repeat=3):
 # shift=1 means no antipodal factor, -1 means add π.
 # start b phase=-shift; at end a phase=sign*shift.
 Z='Z+' if -shift==1 else 'Z-'
 P='P+' if sign*shift==1 else 'P-'
 M=('q+1' if sign==1 else 'q-1')+(' phase+i' if ss*shift==1 else ' phase-i')
 edges.add(tuple(sorted([Z,M])));edges.add(tuple(sorted([M,P])))
 branch_rows.append(dict(quotient_sign=sign,phase_sign=ss,antipodal_factor=shift,zero=Z,unit=M,pole=P))
nodes={x for edge in edges for x in edge};boundary={'Z+','Z-','P+','P-'};mid=nodes-boundary
assert len(nodes)==8 and len(edges)==16 and len(mid)==4
assert edges=={tuple(sorted([x,y])) for x in boundary for y in mid}
write('symmetry-closed-branches.csv',branch_rows)
# Prime and composite control: selected orientation depends on magnitude alone.
# Evaluate both on a large integer window and reciprocals, not only primes.
MAX=1_000_000
sieve=np.ones(MAX+1,dtype=bool);sieve[:2]=False
for p in range(2,math.isqrt(MAX)+1):
 if sieve[p]:sieve[p*p::p]=False
r=np.arange(1,MAX+1,dtype=float);th=np.pi-2*np.arctan(r)
# Stable direct complex formula equals angular phase; reciprocal relation is exact analytically.
e=(r*r-1+2j*r)/(1+r*r)
assert np.allclose(e,np.exp(1j*th),atol=1e-15)
assert np.allclose((1/r**2-1+2j/r)/(1+1/r**2),-e.conjugate(),atol=1e-15)
summary=dict(exact_projective_phase_pair_tests=phase_checks,phase_coordinates=len(K),distinct_value_samples=len(Q),oriented_value_samples=len(states),arithmetic_rows=arithmetic_rows,torus_grid_points=401*402,torus_max_surface_equation_error=torus_error,complex_sign_grid=161*161,bridge_rows=bridge_rows,bridge_max_reciprocal_error=max_swap,symmetry_graph=dict(vertices=len(nodes),edges=len(edges),cycle_rank=len(edges)-len(nodes)+1,description='complete bipartite graph K4,4; four boundary vertices and four oriented unit vertices'),integer_magnitude_controls=MAX,primes=int(sieve.sum()),composites=MAX-1-int(sieve.sum()),failed_assertions=0)
(HERE/'verification.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
