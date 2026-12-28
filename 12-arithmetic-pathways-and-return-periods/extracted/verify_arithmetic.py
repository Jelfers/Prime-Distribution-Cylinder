from pathlib import Path
from fractions import Fraction
import numpy as np, json,csv,math,itertools
H=Path(__file__).parent
def add(A,B):a,b=A;c,d=B;return a*d+b*c,b*d
def sub(A,B):a,b=A;c,d=B;return a*d-b*c,b*d
def mul(A,B):a,b=A;c,d=B;return a*c,b*d
def swap(A):return A[1],A[0]
def rawdiv(A,B):return mul(A,swap(B))
def transform(A,k):return (1-1j)**(k%8)*A[0],(1+1j)**(k%8)*A[1]
def common(A,k):return (1+1j)**(k%8)*A[0],(1+1j)**(k%8)*A[1]
def exacteq(A,B):
    a,b=A;c,d=B
    # Gaussian integer arithmetic exact in this bounded data; dot/cross products below 2^53.
    bound=max(max(float(np.max(np.abs(v.real))),float(np.max(np.abs(v.imag)))) for v in (a,b,c,d))
    assert bound<2**24
    dot=a*np.conj(c)+b*np.conj(d)
    return (a*d==b*c)&(dot.imag==0)&(dot.real>0)
values=sorted(set([Fraction(n) for n in range(-64,65)]+[Fraction(a,b) for b in range(1,13) for a in range(-12,13)]))
# Give sample base pairs a variety of complex denominator orientations, not just real ones.
P=np.array([complex(1,2),complex(2,-1),-1j,1,-1,1j],dtype=complex)
phase=P[np.arange(len(values))%len(P)]
a=np.array([v.numerator for v in values],dtype=complex)*phase
b=np.array([v.denominator for v in values],dtype=complex)*phase
A=a[:,None],b[:,None];B=a[None,:],b[None,:];valid=np.broadcast_to(a[None,:]!=0,(len(a),len(a)))
N=len(values)**2
baseP=mul(A,B);baseD=rawdiv(A,B);baseS=add(A,B);baseM=sub(A,B)
counts={'multiply_turn_addition':0,'raw_divide_turn_subtraction':0,'addition_common_turn_with_zero_correction':0,'subtraction_common_turn_with_zero_correction':0,'addition_uncorrected_exact_orientation_matches':0,'subtraction_uncorrected_exact_orientation_matches':0}
for k in range(8):
    Ak=transform(A,k)
    for l in range(8):
        Bl=transform(B,l)
        assert np.all(exacteq(mul(Ak,Bl),transform(baseP,k+l)))
        counts['multiply_turn_addition']+=N
        assert np.all(exacteq(rawdiv(Ak,Bl),transform(baseD,k-l))[valid])
        counts['raw_divide_turn_subtraction']+=int(np.count_nonzero(valid))
        if k==l:
            for op,label,base in [(add,'addition',baseS),(sub,'subtraction',baseM)]:
                X=op(Ak,Bl);Y=transform(base,k)
                assert np.all(exacteq(X,common(Y,k)))
                counts[label+'_common_turn_with_zero_correction']+=N
                matches=exacteq(X,Y)
                assert np.all(matches==(k==0));counts[label+'_uncorrected_exact_orientation_matches']+=int(matches.sum())
# Positive rational baseline sums/differences: how often rotating the operands lands on the balanced orbit of the unrotated result?
positive=np.array([complex(v) for v in values if v>0]);r=positive[:,None];s=positive[None,:]
same=r==s;nonzero=~same
orbit={'positive_magnitudes':len(positive),'ordered_pairs':int(r.size*s.size),'sum_matches':0,'sum_cases':0,'nonzero_difference_matches':0,'nonzero_difference_cases':0,'zero_difference_matches':0,'zero_difference_cases':0}
unit=np.array([1,-1j,-1,1j,1,-1j,-1,1j],dtype=complex)
# For exact numerical comparison use integer pairs instead of floating q.
pv=[v for v in values if v>0];num=np.array([v.numerator for v in pv]);den=np.array([v.denominator for v in pv]);
R=num[:,None]*den[None,:];S=den[:,None]*num[None,:];same=R==S;nonzero=~same
for k in range(8):
    for l in range(8):
        m=(k+l)%8
        M=(R*unit[k]+S*unit[l]==(R+S)*unit[m])
        D=(R*unit[k]-S*unit[l]==(R-S)*unit[m])
        assert np.all(M==((k%4==0)and(l%4==0)))
        assert np.all(D[nonzero]==((k%4==0)and(l%4==0)))
        assert np.all(D[same]==(k%4==l%4))
        orbit['sum_matches']+=int(M.sum());orbit['sum_cases']+=M.size
        orbit['nonzero_difference_matches']+=int(D[nonzero].sum());orbit['nonzero_difference_cases']+=int(nonzero.sum())
        orbit['zero_difference_matches']+=int(D[same].sum());orbit['zero_difference_cases']+=int(same.sum())
# Continuous normalized-pair arithmetic.
rng=np.random.default_rng(20261228);n=1_000_000
def sample():
    r=rng.integers(1,129,n)/rng.integers(1,129,n)
    q=r*np.exp(1j*rng.uniform(-np.pi,np.pi,n))
    u=np.exp(1j*rng.uniform(-np.pi,np.pi,n))
    return normalize((q*u,u))
def normalize(A):
    a,b=A;norm=np.hypot(np.abs(a),np.abs(b));return a/norm,b/norm
def inv(A):
    a,b=A;return np.conj(a)*np.abs(b)**2,np.conj(b)*np.abs(a)**2
def J(A,t):return np.exp(-1j*t)*A[0],np.exp(1j*t)*A[1]
def chi(A):a,b=A;return 2*a*b,np.abs(a)**2-np.abs(b)**2
def ph(u):return u/np.abs(u)
def eq(A,B):return np.maximum(np.abs(A[0]-B[0]),np.abs(A[1]-B[1]))
errs={}
def chk(name,x,y,tol=2e-10):
    e=float(np.max(np.abs(x-y)));assert e<tol,(name,e);errs[name]=max(errs.get(name,0),e)
x=sample();y=sample();X,z=chi(x);Y,w=chi(y);t=rng.uniform(-np.pi,np.pi,n);s=rng.uniform(-np.pi,np.pi,n)
for A,C,Z in [(x,X,z),(y,Y,w)]:
    chk('sphere_identity',np.abs(C)**2+Z**2,1)
    rot=J(A,t);RC,RZ=chi(rot)
    chk('balanced_chi_invariance',RC,C);chk('balanced_z_invariance',RZ,Z)
    SC,SZ=chi(swap(A));chk('reciprocal_chi_invariance',SC,C);chk('reciprocal_z_reversal',SZ,-Z)
    opt=J(A,np.angle(A[0]/A[1]));rec=swap(A)
    dist2=lambda F,G:np.abs(F[0]-G[0])**2+np.abs(F[1]-G[1])**2
    min2=2-2*np.abs(C)
    chk('reciprocal_minimum_cross_orbit_squared_distance',dist2(opt,rec),min2)
    assert np.all(dist2(rot,rec)>=min2-3e-14)
    h=ph(C);loop=normalize(rawdiv(A,A));unit=np.ones_like(h)/np.sqrt(2)*h
    chk('raw_self_division_unit_phase_a',loop[0],unit);chk('raw_self_division_unit_phase_b',loop[1],unit)
    proper=normalize(mul(A,inv(A)));chk('true_self_division_identity_a',proper[0],1/np.sqrt(2));chk('true_self_division_identity_b',proper[1],1/np.sqrt(2))
    hA=normalize(inv(A));chk('raw_reciprocal_vs_true_inverse_a',swap(A)[0],h*hA[0]);chk('raw_reciprocal_vs_true_inverse_b',swap(A)[1],h*hA[1])
for op,den,C,Z,key in [(mul,1+z*w,X*Y,z+w,'multiply'),(rawdiv,1-z*w,X*Y,z-w,'raw_divide'),(lambda A,B:mul(A,inv(B)),1-z*w,X*np.conj(Y),z-w,'true_divide')]:
    out=normalize(op(x,y));O,V=chi(out)
    chk(key+'_chi_sphere_law',O,C/den);chk(key+'_z_sphere_law',V,Z/den)
    exp=normalize(J(out,t+s if key=='multiply' else t-s));got=normalize(op(J(x,t),J(y,s)));chk(key+'_continuous_turn_covariance',eq(got,exp),0)
loop=normalize(mul(rawdiv(x,y),y));h=ph(Y);chk('raw_divide_multiply_numeric_return_orientation',eq(loop,(x[0]*h,x[1]*h)),0)
true_loop=normalize(mul(mul(x,inv(y)),y));chk('true_divide_multiply_full_return',eq(true_loop,x),0)
# Common rotation of ordinary addition, including the retained orientation correction.
for op,key in [(add,'add'),(sub,'subtract')]:
    out=normalize(op(x,y));expected=J(out,t);f=np.exp(1j*t);got=normalize(op(J(x,t),J(y,t)));chk(key+'_continuous_zero_correction',eq(got,(expected[0]*f,expected[1]*f)),0)
# Same invariant coordinates need not determine addition: simple explicit examples, same orbit.
# Unit magnitude: reciprocal stays on balanced orbit with t=arg(q).
v=np.exp(1j*rng.uniform(-np.pi,np.pi,n));u=np.exp(1j*rng.uniform(-np.pi,np.pi,n));unitpair=normalize((v*u,u))
chk('unit_magnitude_swap_is_balanced_turn',eq(swap(unitpair),J(unitpair,np.angle(v))),0)
# Boundary classifications on cardinal orientations and finite complex examples, using exact small Gaussian integers.
labels={'zero':[(0,u) for u in [1,1j,-1,-1j]],'pole':[(u,0) for u in [1,1j,-1,-1j]],'finite_nonzero':[(q*u,u) for q in [1,-1,1j,-1j,2,1+1j] for u in [1,1j,-1,-1j]]}
def cls(A):
    a,b=A
    return 'singular_0/0' if a==b==0 else 'pole' if b==0 else 'zero' if a==0 else 'finite_nonzero'
boundary=[]
for name,op in [('add',add),('subtract',sub),('multiply',mul),('raw_divide',rawdiv)]:
    for L,A in labels.items():
        for R,B in labels.items():
            ct={}
            for a,b in itertools.product(A,B):
                c=cls(op(a,b));ct[c]=ct.get(c,0)+1
            boundary.append({'operation':name,'lhs':L,'rhs':R,'tested_pairs':len(A)*len(B),'zero':ct.get('zero',0),'pole':ct.get('pole',0),'finite_nonzero':ct.get('finite_nonzero',0),'singular_0/0':ct.get('singular_0/0',0)})
with (H/'formal_boundary_operations.csv').open('w') as f:
    writer=csv.DictWriter(f,fieldnames=boundary[0].keys());writer.writeheader();writer.writerows(boundary)
out={'distinct_finite_rational_inputs':len(values),'ordered_pairs_per_step_pair':N,'exact_route_counts':counts,'positive_sum_difference_orbit_test':orbit,'continuous_complex_ordered_pair_tests':n,'max_numerical_residuals':errs,'formal_boundary_tests':sum(x['tested_pairs'] for x in boundary),'formal_boundary_singular_outputs':sum(x['singular_0/0'] for x in boundary),'errors':0}
(H/'arithmetic-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
