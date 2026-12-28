from fractions import Fraction as F
from pathlib import Path
import math, csv,json
H=Path(__file__).parent
N=64;M=N*N+2
prime=[True]*(M+1);prime[:2]=[False,False]
for p in range(2,math.isqrt(M)+1):
 if prime[p]:
  for j in range(p*p,M+1,p):prime[j]=False
old=[0]*(M+1);a=old.copy();b=old.copy();m=0
for n in range(2,M+1):
 if prime[n]:
  m+=1;a[n]=-1 if n==2 else (1 if m%2 else -1);b[n]=-1 if m%2 else 1
 else:old[n]=1 if m%2 else -1
rows=[]
examples=[]
for name,lanes in [('original',old),('alternative_1',a),('alternative_2',b)]:
 for beta in (0,1,2):
  def shift(r):
   m=max(r,1/r);n=m.numerator//m.denominator;t=m-n
   return (F(lanes[n])*(1-t)+F(lanes[n+1])*t)*F(1,4)*(2*r/(1+r*r))**beta
  def target(q):
   r=abs(q);t=F(1,2)/(1+r);s=shift(r)+(F(1,4) if q<0 else 0)
   return [(s+d*t+k)%1 for d in (1,-1) for k in (0,F(1,2))]
  alpha={n:target(F(n))[0] for n in range(1,N+1)}
  cache={}
  counts={op:{'nonzero':0,'on_selected_four_branches':0,'on_one_of_two_unshifted_branches':0,'zero':0,'zero_distinct':set()} for op in ('addition','subtraction','multiplication','raw_division','true_division')}
  for a0 in range(1,N+1):
   for b0 in range(1,N+1):
    pa,pb=alpha[a0],alpha[b0]
    for op,q,phi in [('addition',F(a0+b0),pa+pb),('subtraction',F(a0-b0),pa+pb),('multiplication',F(a0*b0),pa+pb),('raw_division',F(a0,b0),pa+pb),('true_division',F(a0,b0),pa-pb)]:
     c=counts[op];phi%=1
     if not q:c['zero']+=1;c['zero_distinct'].add(phi);continue
     if q not in cache:cache[q]=target(q)
     t=cache[q];c['nonzero']+=1;c['on_selected_four_branches']+=phi in t;c['on_one_of_two_unshifted_branches']+=phi in (t[0],t[2])
     if a0==2 and b0==3:
      # Exact smallest absolute angular common-phase correction to one chosen target.
      corrections=[(x-phi+F(1,2))%1-F(1,2) for x in t];corr=min(corrections,key=abs)
      assert (phi+corr)%1 in t
      examples.append({'model':name,'beta':beta,'operation':op,'value':str(q),'endpoint_phase_turn':str(phi),'nearest_selected_phase_correction_turn':str(corr)})
  for op,c in counts.items():
   rows.append({'model':name,'beta':beta,'operation':op,'nonzero_cases':c['nonzero'],'on_selected_four_branches':c['on_selected_four_branches'],'on_two_nonantipodal_branches':c['on_one_of_two_unshifted_branches'],'zero_cases':c['zero'],'distinct_zero_phases':len(c['zero_distinct'])})
def write(name,rows):
 with (H/name).open('w') as f:
  w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
write('canonical-arithmetic-closure.csv',rows);write('canonical-zero-corrections.csv',examples)
out={'integer_operand_max':N,'exact_cases':sum(r['nonzero_cases']+r['zero_cases'] for r in rows),'rational_height_only':True,'errors':0}
(H/'canonical-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
