import numpy as np, math, json,csv
from fractions import Fraction
from pathlib import Path
H=Path(__file__).parent
N=1_000_000
prime=np.ones(N+2,bool);prime[:2]=False
for p in range(2,math.isqrt(N)+1):
    if prime[p]:prime[p*p::p]=False
count=np.cumsum(prime)
original=np.where(prime,0,np.where(count%2==0,-1,1)); original[:2]=0
altA=np.where(prime,np.where(count%2==0,-1,1),0);altA[2]=-1
altB=np.where(prime,np.where(count%2==0,1,-1),0)
lanes={'original':original,'alternative_1':altA,'alternative_2':altB}
assert altA[1:14].tolist()==[0,-1,-1,0,1,0,-1,0,0,0,1,0,-1]
assert altB[1:14].tolist()==[0,-1,1,0,-1,0,1,0,0,0,-1,0,1]
P=np.flatnonzero(prime[5:N])+5
assert np.all(original[P-1]==-original[P+1])
for a in (altA,altB):
    assert np.all(a[P-1]==0) and np.all(a[P+1]==0)
    assert np.all(a[P]-a[P-1]==-(a[P+1]-a[P]))
assert np.all(altA[3:N+1]==-altB[3:N+1])
assert np.all(np.cumsum(altA)[2:N+1]+np.cumsum(altB)[2:N+1]==-2)
traffic={};n=np.arange(1,N+1)
for key,arr in lanes.items():
    x=arr[1:N+1];T=np.cumsum(np.abs(np.diff(x)))
    if key=='original':assert np.all(T[2:]==2*count[4:N+1]-3-prime[4:N+1]);minn=4
    elif key=='alternative_1':assert np.all(T[1:]==2*count[3:N+1]-2-prime[3:N+1]);minn=3
    else:assert np.all(T==2*count[2:N+1]-prime[2:N+1]);minn=2
    traffic[key]={'left':int(np.sum(x==-1)),'center':int(np.sum(x==0)),'right':int(np.sum(x==1)),'signed_lane_sum':int(x.sum()),'absolute_quarter_turns':int(T[-1]),'turn_formula_checks':N-minn+1}
# Exact rational-map return periods. For either sign of lane, equal period for integer n.
def turnfrac(n, beta, l, eps=1):
    return Fraction(eps,n+1)+Fraction(l,2)*Fraction(2*n,n*n+1)**beta
def law(n,beta,l):
    if l==0:return n+1
    if beta==0:return 2*(n+1) if n%2==0 else (n+1)//2 if n%4==1 else n+1
    return (n+1)*(n*n+1)**beta//(1 if n%2==0 else 2**(beta+1) if n%4==1 else 2**beta)
periods=[];checks=0; maxima={k:{str(b):(0,0) for b in range(3)} for k in lanes}
for n in range(1,N+1):
    # test both possible lane signs and center exactly; gives every actual model and both branches.
    ls={int(a[n]) for a in lanes.values()}
    for beta in range(3):
        d=n+1;g=n*n+1;wn=(2*n)**beta;wd=g**beta;D=2*d*wd
        for l in ls:
            U=2*wd+l*wn*d;V=-2*wd+l*wn*d
            x=D//math.gcd(U,D);y=D//math.gcd(V,D)
            assert x==y==law(n,beta,l);checks+=1
        for key,a in lanes.items():
            l=int(a[n]);p=law(n,beta,l)
            if p>maxima[key][str(beta)][0]:maxima[key][str(beta)]=(p,n)
            if n<=24 or n in (97,98,999983,999999,N):
                periods.append({'model':key,'n':n,'prime':bool(prime[n]),'lane':l,'beta':beta,'return_period':p})
# Reduced rational magnitudes across whole intervals incl reciprocals. Common upper lane linear interpolation.
fracrows=[];fcounts={str(beta):{'cases':0,'alternative_period_different':0,'alternative_abs_lane_equal':0,'different_after_upper_3':0} for beta in range(3)}
for a in range(1,193):
 for b in range(1,a+1):
    if math.gcd(a,b)!=1:continue
    r=Fraction(a,b);n,k=divmod(a,b);w=2*r/(1+r*r)
    lin={key:Fraction((b-k)*int(x[n])+k*int(x[n+1]),b) for key,x in lanes.items()}
    for beta in range(3):
        f={key:1/(1+r)+l*w**beta/2 for key,l in lin.items()}
        for key,l in lin.items():assert f[key]-(-1/(1+1/r)+l*w**beta/2)==1
        p={key:v.denominator for key,v in f.items()}
        c=fcounts[str(beta)];c['cases']+=1;c['alternative_period_different']+=p['alternative_1']!=p['alternative_2'];c['alternative_abs_lane_equal']+=abs(lin['alternative_1'])==abs(lin['alternative_2'])
        c['different_after_upper_3']+=r>=3 and p['alternative_1']!=p['alternative_2']
        if a<=14 and b<=5:
            for key in lanes:fracrows.append({'r':str(r),'model':key,'lane':str(lin[key]),'beta':beta,'period':p[key]})
def write(name,rows):
 with (H/name).open('w') as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
write('integer-return-periods.csv',periods);write('fraction-return-period-examples.csv',fracrows)
result={'N':N,'prime_count':int(prime[1:N+1].sum()),'traffic':traffic,'prime_reversal_checks_each_alternative':len(P),'signed_lane_complement_checks':N-1,'exact_unique_lane_period_comparisons':checks,'labeled_integer_return_period_cases':9*N,'maxima':{k:{b:{'period':str(v[0]),'n':v[1]} for b,v in x.items()} for k,x in maxima.items()},'fraction_period_comparison':fcounts,'errors':0}
(H/'traffic-verification.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
