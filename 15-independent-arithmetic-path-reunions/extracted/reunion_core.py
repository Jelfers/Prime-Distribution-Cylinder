from fractions import Fraction as F
from collections import Counter
from itertools import product, combinations
import csv,json, math
from pathlib import Path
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
