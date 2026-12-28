import numpy as np, math, csv,json
from fractions import Fraction as F
from pathlib import Path
H=Path(__file__).parent
# Exact lane-sign sieve: integer and continuous linear interpolation contacts.
N=10_000_000
prime=np.ones(N+2,bool);prime[:2]=False
for p in range(2,math.isqrt(N)+1):
 if prime[p]:prime[p*p::p]=False
pc=np.cumsum(prime,dtype=np.int32)
O=np.where(prime,0,np.where(pc%2==0,-1,1)).astype(np.int8);O[:2]=0
A=np.where(prime,np.where(pc%2==0,-1,1),0).astype(np.int8);A[2]=-1
B=np.where(prime,np.where(pc%2==0,1,-1),0).astype(np.int8);del pc
models={'O':O,'A':A,'B':B}
# Every interval [n,n+1], n=1..N-1. Exact linear crossing iff sign difference changes.
d1=O[1:N+1]-A[1:N+1];d2=O[1:N+1]-B[1:N+1]
assert np.all(np.abs(d1[1:])==1) and np.all(np.abs(d2[1:])==1)
a= (d1[:-1]*d1[1:]<0);b=(d2[:-1]*d2[1:]<0)
after=prime[1:N].copy();after[:2]=False
before=prime[2:N+1].copy();before[0]=False
assert np.array_equal(a,after) and np.array_equal(b,before)
pvals=np.flatnonzero(prime[3:N])+3
assert np.array_equal(np.flatnonzero(a)+1,pvals)
assert np.array_equal(np.flatnonzero(b)+2,pvals)
# At p3 B has center crossing x=0; others share half lane with adjacent composite.
assert O[2]+O[3]==B[2]+B[3]==0
assert np.all(O[pvals]+O[pvals+1]==A[pvals]+A[pvals+1])
assert np.all(O[pvals-1]+O[pvals]==B[pvals-1]+B[pvals])
# Since primes after 2 are odd, half-integer sets differ (no triple sharing except unit).
assert not np.any(a&b)
ab=A[1:N+1]-B[1:N+1]
corridor=(ab[:-1]==0)&(ab[1:]==0)
assert np.all((ab[:-1]*ab[1:])>=0)
pointcontacts=int(np.count_nonzero(ab==0))
# Cross-sign cylinder overlay of A/B: antipodal boundary tracks at displaced primes >=3.
crosssign=prime[3:N+1];assert np.all(A[3:N+1][crosssign]==-B[3:N+1][crosssign])
contact_examples=[]
for p in pvals[:40]:
 for model,num,left,hi in [('A',2*int(p)+1,p,p+1),('B',2*int(p)-1,p-1,p)]:
  v=F(num,2);l=F(int(O[left])+int(O[hi]),2)
  assert l==F(int(models[model][left])+int(models[model][hi]),2)
  contact_examples.append({'prime':int(p),'pair':'O-'+model,'magnitude':str(v),'reciprocal_common_lane':str(1/v),'shared_lane':str(l),'independent_negative_counterpart':str(-v)})
# Fraction and full phase contact census. All reduced a/b>=1 with a,b<=192 plus reciprocal relation.
# Integer/fraction model comparison uses common reciprocal lane, not replacement of old 37 subunit layouts.
def lane(r,m):
 r=max(r,1/r);n=r.numerator//r.denominator;k=r-n
 return F(int(m[n]))*(1-k)+F(int(m[n+1]))*k
def shift(q,m,beta):
 r=abs(q);return lane(r,m)*F(1,4)*(2*r/(1+r*r))**beta
def circlebranches(r,m,beta):
 c=shift(r,m,beta);t=F(1,2)/(1+r)
 return {(c+t)%1,(c-t)%1,(c+t+F(1,2))%1,(c-t+F(1,2))%1}
mags=[F(a,b) for a in range(1,193) for b in range(1,a+1) if math.gcd(a,b)==1]
phase_rows=[];special=[]
for m1,m2 in [('O','A'),('O','B'),('A','B')]:
 for beta in (0,1,2):
  n_same=n_any=n_additional=n_all=n_ang_same=n_ang_antipodal=0
  for r in mags:
   l1,l2=lane(r,models[m1]),lane(r,models[m2])
   same=l1==l2;n_same+=same
   c1,c2=circlebranches(r,models[m1],beta),circlebranches(r,models[m2],beta)
   both=c1&c2
   if same:assert c1==c2
   n_any+=bool(both);n_all+=c1==c2
   n_additional+=bool(both) and not same
   # angular map's nonunit rational cross-branch contact impossible (inherited rational atan theorem)
   # same branch or its antipode can meet iff shift difference in half-integer turns.
   ang=(shift(r,models[m1],beta)-shift(r,models[m2],beta))*2
   n_ang_same+=same;n_ang_antipodal+=ang.denominator==1 and not same
   if both and not same and len(special)<160:
    special.append({'pair':m1+'-'+m2,'beta':beta,'r':str(r),'lane_1':str(l1),'lane_2':str(l2),'matched_phases':len(both),'all_match':c1==c2,'kind':'antipodal' if ang.denominator==1 else 'opposite_branch'})
  phase_rows.append({'pair':m1+'-'+m2,'beta':beta,'upper_rational_cases':len(mags),'base_same_lane':n_same,'rational_any_phase_contact':n_any,'rational_extra_contacts_different_lane':n_additional,'rational_full_branch_sets_equal':n_all,'angular_same_lane':n_ang_same,'angular_antipodal_contacts_different_lane':n_ang_antipodal})
# Distinguish physical base coincidence from full oriented phase contact at identical quotient.
# A same-branch cross-layer gap at integers for O vs A/B: base chord sqrt2 except unit; lift gap 2 sin(c/2).
rg=np.arange(2,1_000_001,dtype=float);w=2*rg/(1+rg*rg)
pair_res={}
for m2 in ('A','B'):
 for beta in (0,1,2):
  phi1=np.pi/(1+rg)+np.pi/2*O[2:1_000_001]*w**beta
  phi2=np.pi/(1+rg)+np.pi/2*models[m2][2:1_000_001]*w**beta
  e=abs(np.exp(1j*phi1)-np.exp(1j*phi2))
  target=2*np.sin(np.pi/4*w**beta)
  err=float(np.max(np.abs(e-target)));assert err<2e-14
  pair_res[m2+' beta '+str(beta)]=err
# Exact cross-layer commutation square for integer operands and rational height.
# Delta(q) is canonical phase shift (turns) from layer 1 to layer 2. For finite +,-,*,raw / shift add; true / subtract.
# At q=0, use common phase reference 0 (not a selected physical zero location).
K=96;commute=[]
for x,y in [('O','A'),('O','B'),('A','B')]:
 for beta in (0,1,2):
  cache={}
  def delta(q):
   r=abs(q)
   if not r:return F(0)
   if r not in cache:cache[r]=shift(r,models[y],beta)-shift(r,models[x],beta)
   return cache[r]
  stats={op:[0,0,0,0] for op in ['add','subtract','multiply','raw_divide','true_divide']}
  examples=[]
  for n in range(1,K+1):
   for m in range(1,K+1):
    d,e=delta(F(n)),delta(F(m))
    for op,q,out in [('add',F(n+m),d+e),('subtract',F(n-m),d+e),('multiply',F(n*m),d+e),('raw_divide',F(n,m),d+e),('true_divide',F(n,m),d-e)]:
     c=stats[op];target=delta(q);res=(out-target)%1
     c[0]+=1;c[1]+=not res;c[2]+=not q;c[3]+=bool(q) and not res
     # Since residues are exactly in turns, zero-phase correction restores commutation.
     assert (out-res-target)%1==0
  for op,(total,match,z,nonzero) in stats.items():
   commute.append({'pair':x+'-'+y,'beta':beta,'operation':op,'cases':total,'commuted_including_zero_reference':match,'zero_cases':z,'nonzero_commuted':nonzero,'nonzero_cases':total-z})
# Shared positive values closed under ordinary multiplication/division only via identity/reciprocal cancellation.
# Test finite contact sample including signs; use larger theorem membership test for outputs.
def is_contact(q,key):
 r=abs(q)
 if not r:return False
 if r==1:return True
 r=max(r,1/r)
 if r.denominator!=2:return False
 p=(r.numerator-(1 if key=='A' else -1))//2
 return p>=3 and p<=N and bool(prime[p])
arith=[]
for key in ('A','B'):
 C={F(1)}
 for p in pvals[:64]:
  r=F(2*int(p)+(1 if key=='A' else -1),2);C.update([r,1/r])
 C={s*r for r in C for s in [-1,1]}
 stats={op:[0,0,0,0] for op in ['add','subtract','multiply','divide']}
 for x in C:
  for y in C:
   for op,q in [('add',x+y),('subtract',x-y),('multiply',x*y),('divide',x/y)]:
    if op in ('add','subtract'):assert not is_contact(q,key)
    else:
     if is_contact(q,key):assert abs(x)==1 or abs(y)==1 or abs(q)==1
    c=stats[op];c[0]+=1;c[1]+=is_contact(q,key);c[2]+=q==0;c[3]+=abs(q)==1
 for op,c in stats.items():arith.append({'pair':'O-'+key,'signed_contact_inputs':len(C),'operation':op,'ordered_cases':c[0],'result_on_nonzero_shared_set':c[1],'numeric_zero_outputs':c[2],'unit_magnitude_outputs':c[3]})
def write(name,rows):
 with (H/name).open('w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
write('contact-examples.csv',contact_examples)
write('orientation-contact-census.csv',phase_rows)
write('extra-orientation-contact-examples.csv',special)
write('cross-layer-arithmetic-commutation.csv',commute)
write('shared-point-arithmetic.csv',arith)
out={'integer_limit':N,'prime_count':int(prime[1:N+1].sum()),'OA_contacts_above_unit':int(a.sum()),'OB_contacts_above_unit':int(b.sum()),'triple_half_integer_contacts':int((a&b).sum()),'AB_equal_integer_positions_same_sign':pointcontacts,'AB_equal_whole_unit_intervals':int(corridor.sum()),'AB_opposite_signed_integer_cylinder_contacts_at_primes_after_2':int(crosssign.sum()),'integer_lane_difference_checks':2*(N-1),'exact_interval_comparison_checks':2*(N-1),'rational_orientation_cases':sum(r['upper_rational_cases'] for r in phase_rows),'phase_gap_max_residual_by_setting':pair_res,'commutation_checks':sum(r['cases'] for r in commute),'shared_contact_arithmetic_checks':sum(r['ordered_cases'] for r in arith),'errors':0}
(H/'overlay-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
