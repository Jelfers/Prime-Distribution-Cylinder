"""Independent PDC zero/orientation experiment. No previous files are modified."""
import csv, json, math, pathlib
from fractions import Fraction
from math import gcd
import numpy as np

HERE=pathlib.Path(__file__).resolve().parent
def reduced(a,b):
    g=gcd(abs(a),abs(b))
    return (a//g,b//g) if g else (0,0)
def reciprocal(p): return p[1],p[0]
def numerator_flip(p): return -p[0],p[1]
def denominator_flip(p): return p[0],-p[1]
def halfturn(p): return -p[0],-p[1]
def quarter(p): return p[1],-p[0]
def add(p,q): return reduced(p[0]*q[1]+q[0]*p[1],p[1]*q[1])
def multiply(p,q): return reduced(p[0]*q[0],p[1]*q[1])
def write(name, rows):
    with open(HERE/name,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader();w.writerows(rows)
def label(p): return f'{p[0]}/{p[1]}'

N=500
directions={reduced(a,b) for a in range(-N,N+1) for b in range(-N,N+1) if a or b}
projective={(a,b) if b>0 or (b==0 and a>0) else (-a,-b) for a,b in directions}
assert len(directions)==2*len(projective)
for p in directions:
    a,b=p
    assert reciprocal(reciprocal(p))==p
    assert numerator_flip(numerator_flip(p))==p
    assert denominator_flip(denominator_flip(p))==p
    assert halfturn(p)==quarter(quarter(p))
    assert quarter(quarter(quarter(quarter(p))))==p
    assert quarter(p)==denominator_flip(reciprocal(p))
    assert all(f(p) in directions for f in [reciprocal,numerator_flip,denominator_flip,halfturn,quarter])
    if b:
        assert a*(-b)==(-a)*b # antipodal quotient equality by cross multiplication
        assert add(p,numerator_flip(p))==(0,1)
        assert add(p,denominator_flip(p))==(0,-1)
        assert add(p,(0,1))==p
        assert add(p,(0,-1))==halfturn(p)
        assert multiply(p,(1,1))==p
finite_count=sum(b!=0 for a,b in directions)

boundary=[(0,1),(1,0),(0,-1),(-1,0)]
write('boundary-transformations.csv',[dict(expression=label(p),reciprocal=label(reciprocal(p)),flip_numerator=label(numerator_flip(p)),flip_denominator=label(denominator_flip(p)),half_turn=label(halfturn(p)),clockwise_quarter_turn=label(quarter(p))) for p in boundary])
write('formal-boundary-operations.csv',[dict(first=label(p),second=label(q),formal_sum=label(add(p,q)),formal_product=label(multiply(p,q)),sum_has_direction=add(p,q)!=(0,0),product_has_direction=multiply(p,q)!=(0,0)) for p in boundary for q in boundary])

# Ordinary finite fraction arithmetic agrees with usual fractions after orientation is forgotten.
# Retaining denominator sign is an extra state; distributivity need not survive on that state.
small=[p for p in directions if max(abs(p[0]),abs(p[1]))<=12 and p[1]]
arithmetic_checks=0
for p in small:
    for q in small:
        ordinary_p=Fraction(*p);ordinary_q=Fraction(*q)
        for f,expected in [(add,ordinary_p+ordinary_q),(multiply,ordinary_p*ordinary_q)]:
            result=f(p,q)
            assert Fraction(*result)==expected
            # Positive independent rescaling of either operand must not change result ray.
            assert f((p[0]*3,p[1]*3),(q[0]*5,q[1]*5))==result
            arithmetic_checks+=1
x=(1,-1);y=z=(1,1)
lhs=multiply(x,add(y,z));rhs=add(multiply(x,y),multiply(x,z))
assert lhs!=rhs and Fraction(*lhs)==Fraction(*rhs)==-2

# Sieve through 10 million and compare prime/reciprocal branches under three norms.
MAX=10_000_000
sieve=np.ones(MAX+1,dtype=bool);sieve[:2]=False
for p in range(2,math.isqrt(MAX)+1):
    if sieve[p]:sieve[p*p::p]=False
primes=np.flatnonzero(sieve);p=primes.astype(float);ones=np.ones_like(p)
def normalize(v, norm):
    if norm=='L1': d=np.abs(v).sum(axis=1)
    elif norm=='L2': d=np.linalg.norm(v,axis=1)
    else: d=np.max(np.abs(v),axis=1)
    return v/d[:,None]
branches=[np.column_stack((p,ones)),np.column_stack((ones,p)),np.column_stack((-p,ones)),np.column_stack((ones,-p))]
targets=[np.array((1.,0.)),np.array((0.,1.)),np.array((-1.,0.)),np.array((0.,-1.))]
errors=[];norm_rows=[]
for norm in ['L1','L2','Linf']:
    normalized=[normalize(v,norm) for v in branches]
    assert np.array_equal(normalized[0][:,::-1],normalized[1])
    assert np.array_equal(normalized[2][:,::-1],normalized[3])
    distances=[np.linalg.norm(v-t,axis=1) for v,t in zip(normalized,targets)]
    for v in distances:
        assert np.all(np.diff(v)<0)
        assert np.array_equal(v,distances[0])
    norm_rows.append(dict(norm=norm,branches=4,primes=len(primes),first_distance=distances[0][0],last_distance=distances[0][-1]))
    if norm=='L2':
        for v,t in zip(normalized,targets):
            cross=np.abs(v[:,0]*t[1]-v[:,1]*t[0]);dot=v@t
            angle=np.degrees(np.arctan2(cross,dot))
            errors.append(angle)
        expected=np.degrees(np.arctan(1/p))
        assert all(np.allclose(angle,expected,rtol=1e-14,atol=1e-14) for angle in errors)
write('normalization-distance.csv',norm_rows)
examples=[2,3,5,23,101,9973,int(primes[-1])]
write('prime-limit-samples.csv',[dict(prime=v,positive_prime=f'{v}/1',positive_reciprocal=f'1/{v}',negative_prime=f'-{v}/1',negative_reciprocal=f'1/-{v}',angle_to_respective_boundary_deg=math.degrees(math.atan(1/v))) for v in examples])

# Separate PDC attachment experiment: keep the two centered prime ridges;
# compactify the magnitude axis with each of two monotone maps.
# The four boundary labels are limits, not arithmetic values for poles.
compact_rows=[]
for name,h in [('rational',lambda x:x/(1+x)),('arctan',lambda x:2*np.arctan(x)/np.pi)]:
    upper=h(p);lower=h(1/p)
    assert np.all(np.diff(upper)>0) and np.all(np.diff(lower)<0)
    assert np.allclose(upper+lower,1,rtol=0,atol=4e-16)
    for v in examples:
        hi=float(h(v));lo=float(h(1/v))
        compact_rows.append(dict(map=name,prime=v,prime_height=hi,reciprocal_height=lo,complement_sum=hi+lo,positive_prime_ridge=1,negative_prime_ridge=-1))
write('compactified-pdc-ridges.csv',compact_rows)

# Revisit distinct exact contacts from the existing all-variant fork as inputs only.
source=HERE/'prior-axis-contact-input.csv'
if not source.exists(): source=HERE.parent/'pdc-all-fractions'/'axis-contacts.csv'
contacts={}
if source.exists():
    with source.open() as f:
        for row in csv.DictReader(f):
            v=Fraction(row['contact'])
            p=(v.numerator,v.denominator)
            contacts[label(p)]=dict(fraction=label(p),negative_numerator=label(numerator_flip(p)),sum_numerator_flip=label(add(p,numerator_flip(p))),negative_denominator=label(denominator_flip(p)),sum_denominator_flip=label(add(p,denominator_flip(p))))
    write('prior-axis-contact-cancellation.csv',list(contacts.values()))

summary=dict(raw_pairs=(2*N+1)**2-1,oriented_directions=len(directions),projective_classes=len(projective),finite_oriented_directions=finite_count,
             arithmetic_and_rescaling_checks=arithmetic_checks,primes=len(primes),largest_prime=int(primes[-1]),normalized_branch_coordinates=12*len(primes),last_angular_error_deg=math.degrees(math.atan(1/int(primes[-1]))),
             prior_contact_values=len(contacts),boundary_pairs=16,compactified_height_evaluations=4*len(primes),
             distributivity_counterexample=dict(left=label(lhs),right=label(rhs),ordinary_value=-2),failures=0)
(HERE/'verification.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
