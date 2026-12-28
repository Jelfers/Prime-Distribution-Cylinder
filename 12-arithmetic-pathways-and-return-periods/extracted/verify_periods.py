import math, json, csv
from pathlib import Path
import numpy as np
from fractions import Fraction
H=Path(__file__).parent
N=1_000_000
prime=np.ones(N+2,dtype=bool);prime[:2]=False
for p in range(2,math.isqrt(N)+1):
    if prime[p]:prime[p*p::p]=False
pc=np.cumsum(prime)
lane=np.where(prime,0,np.where(pc%2==0,-1,1));lane[:2]=0
rows=[];sample=[];peaks=[]
counts={str(beta):{'prime':0,'composite':0,'unit':0,'prime_period_p_plus_1':0,'formula_matches':0,'branch_and_reciprocal_checks':0} for beta in (0,1,2)}
maxima={beta:(0,0) for beta in (0,1,2)}
for n in range(1,N+1):
    l=int(lane[n]);d=n+1;g=n*n+1
    cls='prime' if prime[n] else 'unit' if n==1 else 'composite'
    for beta in (0,1,2):
        Wnum=(2*n)**beta;Wden=g**beta
        D=2*d*Wden
        A=2*Wden+l*Wnum*d
        B=-2*Wden+l*Wnum*d
        # gamma/(2*pi) = +/-1/(n+1) + lane*w^beta/2.
        p1=D//math.gcd(A,D);p2=D//math.gcd(B,D)
        assert p1==p2
        # Reciprocal exchanges the two angular branches; phase fraction for reciprocal minus branch differs by -1.
        recA=-2*n*Wden+l*Wnum*d
        assert (A-recA)%D==0
        if l==0:expected=d
        elif beta==0:expected=2*d if n%2==0 else d//2 if n%4==1 else d
        else:
            expected=d*g**beta//(1 if n%2==0 else 2**(beta+1) if n%4==1 else 2**beta)
        assert p1==expected
        c=counts[str(beta)];c[cls]+=1;c['formula_matches']+=1;c['branch_and_reciprocal_checks']+=2
        if cls=='prime' and p1==d:c['prime_period_p_plus_1']+=1
        if p1>maxima[beta][0]:maxima[beta]=(p1,n)
        if n<=30 or n in (97,98,99,100,997,999,1000,999983,999999,N):
            sample.append({'n':n,'classification':cls,'lane':l,'beta':beta,'period':p1,'phase_turn_numerator_reduced':A//math.gcd(A,D),'phase_turn_denominator_reduced':p1})
# Rational magnitudes and upper-lane interpolation. No finite periods for angular map at nonunit rational r (see proof).
fractions=[]
fracTests=0;fracMaxima={beta:(0,'') for beta in (0,1,2)}
for a in range(1,193):
    for b in range(1,a+1):
        if math.gcd(a,b)!=1:continue
        n,k=divmod(a,b)
        l=Fraction((b-k)*int(lane[n])+k*int(lane[n+1]),b)
        r=Fraction(a,b);w=2*r/(1+r*r)
        for beta in (0,1,2):
            f=1/(1+r)+l*w**beta/2
            reciprocal_minus=-1/(1+1/r)+l*w**beta/2
            assert f-reciprocal_minus==1
            d=f.denominator;fracTests+=1
            if d>fracMaxima[beta][0]:fracMaxima[beta]=(d,str(r))
            if (a,b) in [(1,1),(3,2),(4,3),(5,2),(7,3),(7,5),(11,7),(13,11),(191,192),(192,191),(63,2)]:
                fractions.append({'magnitude':str(r),'reciprocal':str(1/r),'interpolated_lane':str(l),'beta':beta,'period':d,'exact_turn':str(f)})
def write(name,rows):
    with (H/name).open('w') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
write('integer-arithmetic-return-periods.csv',sample);write('fraction-arithmetic-return-periods.csv',fractions)
summary={'integer_max':N,'prime_count':int(prime[1:N+1].sum()),'exact_integer_period_checks':3*N,'counts':counts,'integer_maxima':{str(k):{'period':str(p),'magnitude':n} for k,(p,n) in maxima.items()},'fraction_period_checks':fracTests,'fraction_maxima':{str(k):{'period':str(p),'magnitude':n} for k,(p,n) in fracMaxima.items()},'angular_nonunit_rational_period':'no finite return (proof; dense rotation)','errors':0}
(H/'return-period-summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
