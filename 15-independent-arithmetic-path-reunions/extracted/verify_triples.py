from reunion_core import *
from collections import Counter
# All three independently generated paths, same chronology.
# Contact set for a pair consists of exact points plus closed intervals.
def overlap_points(c1,c2):
 _,_,_,_,p1,i1=c1;_,_,_,_,p2,i2=c2
 p=(p1&p2)|{t for t in p1 if any(a<=t<=b for a,b in i2)}|{t for t in p2 if any(a<=t<=b for a,b in i1)}
 intervals=[]
 for a,b in i1:
  for x,y in i2:
   lo,hi=max(a,x),min(b,y)
   if lo<hi:intervals.append((lo,hi))
   elif lo==hi:p.add(lo)
 p={t for t in p if not any(a<=t<=b for a,b in intervals)}
 return p,intervals
rows=[];examples=[];audit=[]
ops=('add','subtract','multiply','raw_divide','true_divide','loop','true_loop')
for beta in (0,1,2):
 D={n:(shift(F(n),'A',beta)-shift(F(n),'O',beta),shift(F(n),'B',beta)-shift(F(n),'O',beta)) for n in range(1,101)}
 for op in ops:
  s=Counter()
  for a,b in product(D,repeat=2):
   d,e=D[a],D[b]
   c1=contacts(segments(op,d[0],e[0],0));c2=contacts(segments(op,d[1],e[1],0))
   p,intervals=overlap_points(c1,c2)
   s['cases']+=1;s['identical']+=intervals==[(Z,ONE)];s['any_triple']+=bool(p or intervals)
   s['interior_triple']+=any(Z<t<ONE for t in p)
   s['interior_distinct_endpoints']+=any(Z<t<ONE for t in p) and not (Z in p or ONE in p or intervals)
   if beta in (1,2) and op in ('add','subtract','multiply','raw_divide','true_divide') and a>=2 and b>=2:
    # With damping and positive integer operands, no relative phase wraps.
    # For a triple interior meeting, the relative lane vectors must be proportional
    # after adjusting the sign for true division. Thus both operands must have
    # the same lane-vector class (both composite or 2, or both odd prime).
    if any(Z<t<ONE for t in p):
     assert ((prime[a] and a>2)==(prime[b] and b>2)),(a,b,op,beta,p)
   if a==7 and b==5:
    examples.append({'beta':beta,'op':op,'a':a,'b':b,'times':';'.join(map(str,sorted(p))),'intervals':str(intervals)})
  rows.append({'beta':beta,'operation':op,**{k:s[k] for k in ['cases','identical','any_triple','interior_triple','interior_distinct_endpoints']}})
def write(name,data):
 with open(name,'w') as f:
  w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
write('triple-reunion-census.csv',rows);write('triple-reunion-7-and-5.csv',examples)
print(json.dumps({'cases':sum(r['cases'] for r in rows),'interior_triple_cases':sum(r['interior_triple'] for r in rows),'interior_despite_distinct_endpoints':sum(r['interior_distinct_endpoints'] for r in rows),'errors':0},indent=2))
