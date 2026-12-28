"""Independent continuation of PDC zero-orientation research; no old files written."""
import csv, json, math, itertools
import numpy as np
from pathlib import Path
from fractions import Fraction
from collections import Counter
HERE=Path(__file__).parent
def rd(a,b):
 g=math.gcd(a,b); return (a//g,b//g) if g else (0,0)
def add(x,y): a,b=x;c,d=y;return rd(a*d+b*c,b*d)
def mul(x,y): a,b=x;c,d=y;return rd(a*c,b*d)
def neg(x):return -x[0],x[1]
def swap(x):return x[::-1]
def div(x,y):return mul(x,swap(y))
def flip(x):return -x[0],-x[1]
def sign(x):return (x>0)-(x<0)
def sector(x):
 a,b=x
 return ('zero' if a==0 else 'positive' if a*b>0 else 'negative')+' quotient / '+('positive' if b>0 else 'negative')+' denominator'
N=12
R=sorted({rd(a,b) for a in range(-N,N+1) for b in range(-N,N+1) if b})
P=np.array(R,dtype=np.int64)
c=P[:,0,None];d=P[:,1,None];e=P[None,:,0];f=P[None,:,1]
D=d*f;S=c*f+d*e
by_sector=Counter(); mismatches=Counter(); real_total=0
for a,b in R:
 # Apply the inherited raw cross-add and multiply formula, then compare projectively and orientationally.
 ln=a*S;ld=b*D
 rn=(a*c)*(b*f)+(a*e)*(b*d);rden=b*b*D
 assert np.all(ln*rden==rn*ld)
 same=ld*rden>0
 assert np.all(same==(b>0))
 k=sector((a,b)); by_sector[k]+=len(R)**2;mismatches[k]+=int(np.count_nonzero(~same))
 real_total+=len(R)**2
 # A single zero has two oriented representatives.
 assert add((a,b),(0,1))==(a,b)
 assert add((a,b),(0,-1))==flip((a,b))
 assert add((a,b),neg((a,b)))==(0,1)
 assert add((a,b),(a,-b))==(0,-1)
 assert mul((a,b),(0,1))==(0,sign(b))
 assert mul((a,b),(0,-1))==(0,-sign(b))
 if a:
  # Actual multiplicative inverse differs from raw reciprocal for negative values.
  inv=rd(b*sign(a*b),a*sign(a*b))
  assert mul((a,b),inv)==(1,1)
  assert mul((a,b),swap((a,b)))==(sign(a*b),sign(a*b))
  assert sign(swap((a,b))[1])==sign(b)*sign(a*b)
# Binary operations and numerator/denominator sign propagation, exact rational reference
binary=0
for x,y in itertools.product(R,repeat=2):
 a,b=x;c,d=y
 for fn,exp in [(add,Fraction(a,b)+Fraction(c,d)),(mul,Fraction(a,b)*Fraction(c,d)),(lambda x,y:add(x,neg(y)),Fraction(a,b)-Fraction(c,d))]:
  z=fn(x,y);assert Fraction(*z)==exp;assert sign(z[1])==sign(b)*sign(d);binary+=1
 if c:
  z=div(x,y);assert Fraction(*z)==Fraction(a,b)/Fraction(c,d)
  assert sign(z[1])==sign(b)*sign(d)*sign(c*d);binary+=1
# Each negative arc has only one of the proposed endpoints on the previous compactified ridge.
arcs=[dict(numerator='+',denominator='+',quotient='+',zero='0/1',pole='1/0'),dict(numerator='-',denominator='+',quotient='-',zero='0/1',pole='-1/0'),dict(numerator='-',denominator='-',quotient='+',zero='0/-1',pole='-1/0'),dict(numerator='+',denominator='-',quotient='-',zero='0/-1',pole='1/0')]
assert not any(r['quotient']=='-' and r['zero']=='0/-1' and r['pole']=='-1/0' for r in arcs)
# Complex homogeneous pair experiment, independent optional model. Raw Gaussian integers
# (integer real and imaginary parts) give exact arithmetic for these bounded tests.
G=[complex(a,b) for a in range(-1,2) for b in range(-1,2)]
C=[(a,b) for a,b in itertools.product(G,G) if b]
P=np.array(C,dtype=np.complex128)
c=P[:,0,None];d=P[:,1,None];e=P[None,:,0];f=P[None,:,1]
D=d*f;S=c*f+d*e
complex_total=complex_mismatch=0
phase_rows=[]
def same_ray(p,q):
 # Positive REAL scaling only. Match via nonzero coordinate (b for finite, a for pole).
 a,b=p;c,d=q
 if a*d!=b*c:return False
 r=d*b.conjugate() if b else c*a.conjugate()
 return r.imag==0 and r.real>0
def cadd(p,q):
 a,b=p;c,d=q;return a*d+b*c,b*d
def cmul(p,q):
 a,b=p;c,d=q;return a*c,b*d
complex_zero_checks=0
for a,b in C:
 ln=a*S;ld=b*D
 rn=(a*c)*(b*f)+(a*e)*(b*d);rden=b*b*D
 assert np.all(ln*rden==rn*ld)
 ratio=rden*np.conjugate(ld)
 same=(ratio.imag==0)&(ratio.real>0)
 assert np.all(same==(b.imag==0 and b.real>0))
 complex_total+=same.size;complex_mismatch+=int(np.count_nonzero(~same))
 for u in [1,1j,-1,-1j]:
  # Adding phased zero rotates both coordinates by its unit phase, leaving quotient unchanged.
  z=cadd((a,b),(0,u))
  assert z==(a*u,b*u)
  assert z[0]*b==a*z[1]
  assert cadd(z,(0,u.conjugate()))==(a,b)
  # Multiplying by i (or other unit phase) rotates numerator and changes quotient.
  assert cmul((a,b),(u,1))==(u*a,b)
  if a==0:assert cmul((a,b),(u,1))==(a,b)
  # Cancellation can select ANY of these four output phases using an oriented opposite.
  v=u*b.conjugate()**2
  q=(-a*v,b*v)
  assert same_ray(cadd((a,b),q),(0,u))
  complex_zero_checks+=4
 if a:
  assert (b,a)[::-1]==(a,b)
for u in [1,1j,-1,-1j]:
 Z=(0,u);P0=(u,0)
 assert Z[::-1]==P0
 assert cmul(Z,(1j,1))==Z
 for v in [1,1j,-1,-1j]:
  assert cadd(Z,(0,v))==(0,u*v)
 phase_rows.append(dict(phase=str(u),zero=f'0/({u})',pole=f'({u})/0',quarter_numerator_rotation_fixes_zero=True))
# A candidate bridge to compactified negative PDC ridge. Let h be one of the inherited
# height maps, phi(r)=pi(1-h(r)). Negative real q=-r always, even if pairs are complex.
# Two conjugate lifts meet only at boundary zero and pole; reciprocal swaps the lifts.
r=np.logspace(-12,12,10001)
bridge_checks=[]
for name,h in [('rational',lambda x:x/(1+x)),('arctan',lambda x:2*np.arctan(x)/np.pi)]:
 def lift(r,sgn):
  phase=np.exp(sgn*1j*np.pi*(1-h(r)))
  return np.column_stack((-r*phase,phase))/np.sqrt(1+r*r)[:,None]
 pos=lift(r,1);neg=lift(r,-1)
 for branch in [pos,neg]:
  assert np.allclose(branch[:,0],-r*branch[:,1])
  assert np.allclose(np.linalg.norm(branch,axis=1),1)
 assert np.allclose(pos[:,::-1],lift(1/r,-1),rtol=1e-12,atol=2e-15)
 assert np.allclose(neg[:,::-1],lift(1/r,1),rtol=1e-12,atol=2e-15)
 mid=lift(np.array([1.]),1)[0];other=lift(np.array([1.]),-1)[0]
 assert np.allclose(mid,-other,atol=1e-15)
 assert np.linalg.norm(pos[0]-np.array([0,-1]))<1e-10
 assert np.linalg.norm(pos[-1]-np.array([-1,0]))<1e-10
 bridge_checks.append(dict(height=name,magnitudes=len(r),start_error=float(np.linalg.norm(pos[0]-[0,-1])),end_error=float(np.linalg.norm(pos[-1]-[-1,0])),max_swap_error=float(np.max(np.abs(pos[:,::-1]-lift(1/r,-1))))))
# No continuous reciprocal swap extension on the real-denominator 2-sheet complex model:
# at positive real quotient, s is preserved; at negative real quotient, s flips.
# Nonzero complex values are connected by exp(i theta), so a discrete sign along the path cannot change continuously.
def write(name,rows):
 with (HERE/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
rows=[dict(sector=k,multipliers=by_sector[k]//len(R)**2,triples=by_sector[k],orientation_mismatches=mismatches[k],rate=mismatches[k]/by_sector[k]) for k in sorted(by_sector)]
write('real-distributivity-by-region.csv',rows)
write('real-quadrant-boundaries.csv',arcs)
write('complex-zero-phase-examples.csv',phase_rows)
write('candidate-phase-bridge.csv',bridge_checks)
summary=dict(real_bound=N,real_oriented_rays=len(R),real_binary_checks=binary,real_distributivity_triples=real_total,real_orientation_mismatches=sum(mismatches.values()),real_numeric_mismatches=0,real_regions=rows,complex_gaussian_component_bound=1,complex_raw_finite_pairs=len(C),complex_distributivity_triples=complex_total,complex_orientation_mismatches=complex_mismatch,complex_numeric_mismatches=0,complex_zero_checks=complex_zero_checks,bridge_checks=bridge_checks,imaginary_extension='complex numerator and denominator; positive real scaling',failed_assertions=0)
(HERE/'verification.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
