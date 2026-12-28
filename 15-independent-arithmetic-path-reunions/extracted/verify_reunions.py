from fractions import Fraction as F
from collections import Counter
from itertools import product, combinations
import csv,json, math
from pathlib import Path
H=Path(__file__).parent
M=('O','A','B')
# Inherit the three integer rules exactly; no reclassification of the unit.
N=200
prime=[n>=2 and all(n%d for d in range(2,math.isqrt(n)+1)) for n in range(N+2)]
L={m:[0]*(N+2) for m in M};pc=0
for n in range(2,N+2):
 if prime[n]:
  pc+=1;L['A'][n]=-1 if n==2 or pc%2==0 else 1;L['B'][n]=-1 if pc%2 else 1
 else:L['O'][n]=1 if pc%2 else -1
def lane(r,m):
 r=max(r,1/r);n=int(r);w=r-n
 return L[m][n]*(1-w)+L[m][n+1]*w
def weight(r):return 2*r/(1+r*r)
def shift(r,m,beta):return lane(r,m)*weight(r)**beta/4 # turns (not radians)
def turn(x,m):
 if x>0:return 0
 r=abs(x);l=lane(r,m)
 # inherited theta auto: negative factor returns -pi iff lane sign * sign(r-1)>0
 return -F(1,2) if l*(r-1)>0 else F(1,2)
# All phase differences are exact in turns. q equality on a segment is either
# everywhere (identical quotient route), or only at segment boundaries (different
# 180-degree choices for the same nonzero negative operand).
# Segment format: (absolute t0, t1, relative phase at t0, at t1, identical q throughout?)
Z=F(0);H2=F(1,2);ONE=F(1)
def segments(op,d,e,k):
 sameq=k==0
 if op in ('add','subtract'):return ((Z,ONE,d,d+e,True),)
 if op=='multiply':return ((Z,ONE,d,d+e,sameq),)
 if op=='raw_divide':return ((Z,ONE,d,d+e+k,sameq),)
 if op=='true_divide':return ((Z,ONE,d,d-e,sameq),)
 if op=='loop':return ((Z,H2,d,d+e+k,sameq),(H2,ONE,d+e+k,d+2*e+k,sameq))
 if op=='true_loop':return ((Z,H2,d,d-e,sameq),(H2,ONE,d-e,d,sameq))
 raise ValueError(op)
def integral(x):return x.denominator==1
def contacts(segs):
 pts=set();intervals=[]
 for t0,t1,a,b,qsame in segs:
  if integral(a):pts.add(t0)
  if integral(b):pts.add(t1)
  if not qsame:continue
  if a==b:
   if integral(a):intervals.append((t0,t1))
  else:
   lo=min(a,b);hi=max(a,b)
   for k in range(math.ceil(lo),math.floor(hi)+1):
    t=t0+(t1-t0)*(k-a)/(b-a)
    assert t0<=t<=t1;pts.add(t)
 # merge contiguous equal intervals; remove covered points.
 merged=[]
 for a,b in intervals:
  if merged and merged[-1][1]==a:merged[-1]=(merged[-1][0],b)
  else:merged.append((a,b))
 pts={t for t in pts if not any(a<=t<=b for a,b in merged)}
 def hit(t):return t in pts or any(a<=t<=b for a,b in merged)
 full=merged==[(Z,ONE)]
 interior=any(Z<t<ONE for t in pts)
 category='identical' if full else 'shared_interval' if merged else 'interior_point' if interior else 'endpoint_only' if pts else 'never'
 return category,hit(Z),hit(ONE),interior,pts,merged
def phase_at(segs,t):
 for t0,t1,a,b,same in segs:
  if t0<=t<=t1:return a+(b-a)*(t-t0)/(t1-t0)
def q_match_at(segs,t):
 return any(t0<=t<=t1 and (qsame or t==t0 or t==t1) for t0,t1,a,b,qsame in segs)
# Four distinct samples: integers above unit, their reciprocal points, both
# original/inverse contact families through 19, and unrelated rational controls.
base={F(i) for i in range(1,41)}
recip={1/F(i) for i in range(2,17)}
contact_sample={v for p in [3,5,7,11,13,17,19] for e in [-1,1] for v in [F(2*p+e,2),F(2,2*p+e)]}
control={F(a,b) for a,b in [(2,3),(3,5),(5,7),(7,11),(13,17),(4,3),(7,4),(9,5),(8,3),(13,4)]}
positive=sorted(base|recip|contact_sample|control)
sample=sorted({s*r for r in positive for s in [-1,1]})
ops=('add','subtract','multiply','raw_divide','true_divide','loop','true_loop')
census=[];examples=[];zeros=[];examples_seen=set();spotchecks=[];special={}
def save_example(pair,beta,op,a,b,k,d,e,cat,start,end,inter,pts,intervals,zero):
 return {'pair':pair,'beta':beta,'operation':op,'a':str(a),'b':str(b),'turn_difference_turns':str(k),'d_a_turns':str(d),'d_b_turns':str(e),'category':cat,'same_start':start,'same_end':end,'contact_times':';'.join(map(str,sorted(pts))),'shared_intervals':';'.join(str(x)+':'+str(y) for x,y in intervals),'zero_time':str(zero) if zero is not None else ''}
for X,Y in combinations(M,2):
 pair=X+'-'+Y
 for beta in (0,1,2):
  D={r:shift(abs(r),Y,beta)-shift(abs(r),X,beta) for r in sample}
  K={r:turn(r,Y)-turn(r,X) for r in sample}
  stats={op:Counter() for op in ops};zstats={op:Counter() for op in ('add','subtract')}
  for a,b in product(sample, repeat=2):
   d,e,k=D[a],D[b],K[b]
   for op in ops:
    seg=segments(op,d,e,k)
    cat,start,end,inter,pts,intervals=contacts(seg)
    s=stats[op];s['cases']+=1;s[cat]+=1;s['same_start']+=start;s['same_end']+=end;s['quotient_route_differs']+=op not in ('add','subtract') and k!=0
    s['interior_despite_distinct_endpoints']+=inter and not start and not end
    s['isolated_interior_points']+=sum(Z<t<ONE for t in pts)
    s['nonidentical_same_endpoint']+=end and cat!='identical'
    z=None
    if op in ('add','subtract'):
     z=(-a/b if op=='add' else a/b)
     if Z<=z<=ONE:
      zs=zstats[op];zs['numerical_zero_crossings']+=1
      eq=integral(phase_at(seg,z));zs['same_oriented_zero']+=eq
      zs['different_oriented_zero']+=not eq
      zs['endpoint_zero_crossings']+=z==ONE
      zs['endpoint_zero_same_orientation']+=z==ONE and eq
      if abs(a)==abs(b) and abs(a) in (F(2),F(3),F(4),F(7),F(7,2)):
       row=save_example(pair,beta,op,a,b,k,d,e,cat,start,end,inter,pts,intervals,z);row['zero_phase_difference_turns']=str(phase_at(seg,z));row['zero_orientation_matches']=eq;zeros.append(row)
     else:z=None
    # A small stratified audit set for independent JS numerical tests.
    key=(pair,beta,op,cat,bool(k),bool(inter and not start and not end))
    if key not in examples_seen:
     examples_seen.add(key);examples.append(save_example(pair,beta,op,a,b,k,d,e,cat,start,end,inter,pts,intervals,z))
     times={Z,F(1,7),H2,F(4,5),ONE}|pts
     for l,r in intervals:times.add((l+r)/2)
     if z is not None:times.add(z)
     for t in sorted(times):
      spotchecks.append({'pair':pair,'beta':beta,'op':op,'a':str(a),'b':str(b),'t':str(t),'q_same':q_match_at(seg,t),'phase_equal':integral(phase_at(seg,t)),'phase_difference_turns':str(phase_at(seg,t))})
    if (a,b) in [(F(7),F(4)),(F(7),F(3)),(F(3),F(-4)),(F(7,2),F(11,2)),(F(7),F(-7)),(F(7,2),F(2,7))]:
     key2=f'{pair}|{beta}|{op}|{a}|{b}'
     special[key2]=save_example(pair,beta,op,a,b,k,d,e,cat,start,end,inter,pts,intervals,z)
  for op,s in stats.items():
   assert s['cases']==sum(s[k] for k in ('identical','shared_interval','interior_point','endpoint_only','never'))
   census.append({'pair':pair,'beta':beta,'operation':op,**{k:s[k] for k in ['cases','identical','shared_interval','interior_point','endpoint_only','never','same_start','same_end','nonidentical_same_endpoint','interior_despite_distinct_endpoints','isolated_interior_points','quotient_route_differs']}})
  for op,s in zstats.items():
   zeros_row={'pair':pair,'beta':beta,'operation':op,**{k:s[k] for k in ['numerical_zero_crossings','same_oriented_zero','different_oriented_zero','endpoint_zero_crossings','endpoint_zero_same_orientation']}}
   assert s['numerical_zero_crossings']==s['same_oriented_zero']+s['different_oriented_zero']
   zeros_row['scope']='all signed real operands';census[-1] # keep separate
   if 'zero_census' not in locals():zero_census=[]
   zero_census.append(zeros_row)
  print(pair,beta,'finished',flush=True)
def out_csv(name,rows):
 with (H/name).open('w') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
out_csv('exact-path-reunion-census.csv',census)
out_csv('zero-reunion-census.csv',zero_census)
out_csv('path-examples.csv',examples)
out_csv('zero-orientation-examples.csv',zeros)
out_csv('selected-expressions.csv',list(special.values()))
(H/'js-spotchecks.json').write_text(json.dumps(spotchecks))
summary={'signed_operands':len(sample),'positive_magnitudes':len(positive),'sample':list(map(str,sample)),'operations':list(ops),'layer_pairs':3,'beta_values':[0,1,2],'expression_layer_operation_settings':sum(r['cases'] for r in census),'identical':sum(r['identical'] for r in census),'shared_interval_only':sum(r['shared_interval'] for r in census),'isolated_interior':sum(r['interior_point'] for r in census),'endpoint_only':sum(r['endpoint_only'] for r in census),'never':sum(r['never'] for r in census),'different_trajectories_same_endpoint':sum(r['nonidentical_same_endpoint'] for r in census),'interior_despite_distinct_endpoints':sum(r['interior_despite_distinct_endpoints'] for r in census),'different_quotient_routes':sum(r['quotient_route_differs'] for r in census),'numerical_zero_crossings':sum(r['numerical_zero_crossings'] for r in zero_census),'different_oriented_zero':sum(r['different_oriented_zero'] for r in zero_census),'js_spotchecks':len(spotchecks)}
(H/'verification.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps({k:v for k,v in summary.items() if k!='sample'},indent=2))
