import numpy as np, json, csv
from math import gcd,pi
from pathlib import Path
here=Path(__file__).parent
N=1_000_000
isprime=np.ones(N+2,bool);isprime[:2]=False
for p in range(2,int(N**.5)+1):
    if isprime[p]: isprime[p*p::p]=False
pc=np.cumsum(isprime);lanes=np.where(isprime,0,np.where(pc%2==0,-1,1));lanes[:2]=0
r=np.arange(1,N+1,dtype=float);s=lanes[1:N+1]
assert np.all(np.diff(lanes[1:N+1])<=1) and np.all(np.diff(lanes[1:N+1])>=-1)
pr=np.flatnonzero(isprime[5:N])+5
assert np.all(lanes[pr-1]==-lanes[pr+1])
assert np.all(lanes[pr+1]-lanes[pr]==lanes[pr]-lanes[pr-1])
T=np.cumsum(np.abs(np.diff(lanes[1:N+1])))
assert np.array_equal(T[2:],2*pc[4:N+1]-3-isprime[4:N+1])
w=lambda x: 2*x/(1+x*x)
def state(q,phase):
    norm=np.hypot(np.abs(q),1)
    e=np.exp(1j*phase)
    return np.array([q*e/norm,e/norm])
def J(x,t):return x*np.array([np.exp(-1j*t),np.exp(1j*t)]).reshape((2,)+(1,)*(x.ndim-1))
def S(x):return x[::-1]
def dist(x,y):return np.sqrt(np.sum(np.abs(x-y)**2,axis=0))
maxerr={}; rows=[]
def check(name, x, y, tol=3e-12):
    e=float(np.max(np.abs(x-y)))
    assert e<tol,(name,e);maxerr[name]=max(e,maxerr.get(name,0));return e
rational=np.array([a/b for a in range(1,193) for b in range(1,a+1) if gcd(a,b)==1])
# Both large integers and rational magnitudes and reciprocals.
R=np.concatenate((r,1/r,rational,1/rational))
for qsign in [1,-1]:
    q=qsign*R
    ph=np.pi*(1-2*np.arctan(R)/np.pi)
    x=state(q,ph)
    check('balanced_flip_gap',dist(x,J(x,pi/2)),np.sqrt(2))
    check('balanced_flip_value',J(x,pi/2)[0]*x[1]+x[0]*J(x,pi/2)[1],0)
    check('double_flip_antipode',J(J(x,pi/2),pi/2),-x)
    check('four_flip_identity',J(x,2*pi),x)
    check('reciprocal_reverses_turn',S(J(x,pi/2)),J(S(x),-pi/2))
    for t in [pi/8,pi/4,pi/2,3*pi/4]:
        y=J(x,t);a,b=y
        check('quotient_rotation_cross_product',a*x[1],np.exp(-2j*t)*x[0]*b)
        check('rotation_gap',dist(x,y),2*abs(np.sin(t/2)))
        # In inherited u,v coordinates, movement between sides of real quotient torus.
        u=(b+1j*a)/np.sqrt(2);v=(b-1j*a)/np.sqrt(2)
        check('imaginary_side_coordinate',np.abs(v)**2-np.abs(u)**2,-qsign*w(R)*np.sin(2*t))
        a2,b2=S(y);u2=(b2+1j*a2)/np.sqrt(2);v2=(b2-1j*a2)/np.sqrt(2)
        check('reciprocal_side_exchange',np.abs(v2)**2-np.abs(u2)**2,-(np.abs(v)**2-np.abs(u)**2))
    # Previous equal-magnitude negation metrics N and D and their balanced exchange.
    n=np.array([-x[0],x[1]]);d=np.array([x[0],-x[1]])
    check('endpoint_negation_complement',dist(x,n)**2+dist(x,d)**2,4)
    check('reciprocal_exchanges_N_D',dist(x,n),dist(S(x),np.array([S(x)[0],-S(x)[1]])))
    del x,n,d,y
# Prime-conditioned cancellation at integer magnitude and reciprocal:
# use complementary branches, then J to produce negative partner.
for side,R0 in [('integer',r),('reciprocal',1/r)]:
    for model in ['angular','rational']:
        th=pi-2*np.arctan(R0) if model=='angular' else pi/(1+R0)
        for beta in [0,1,2]:
            L=pi/2*s*w(R0)**beta
            a,b=state(R0,th+L)
            c,d=J(state(R0,-th+L),pi/2)
            check('complementary_cancellation_numerator',a*d+b*c,0)
            phase=(b*d)/np.abs(b*d)
            check('complementary_cancellation_zero_phase',phase,np.exp(1j*(pi/2+2*L)))
            check('prime_and_unit_reference',phase[s==0],1j)
            delta=np.angle(phase/1j)
            if beta>0: assert np.all(np.sign(delta[s!=0])==s[s!=0])
            else: check('raw_composite_antipodal',phase[s!=0],-1j)
            rows.append({'region':side,'height_map':model,'beta':beta,'magnitudes':N,'primes':int(isprime[1:N+1].sum()),'composites':int(np.count_nonzero(s)),'unit':1,'center_zero':'0/i','composite_orientation':'0/(-i)' if beta==0 else 'signed deviation from 0/i','max_error':maxerr['complementary_cancellation_zero_phase']})
# Optional route selection: lane sign above 1, opposite for reciprocal region.
# At zero lane, preserve both routes instead of arbitrarily choosing one.
routeCounts={'left_integer':int(np.count_nonzero(s==-1)),'right_integer':int(np.count_nonzero(s==1)),'both_integer':int(np.count_nonzero(s==0))}
for R0,route in [(r,s),(1/r,-s)]:
    x=state(R0,np.zeros_like(R0));sgn=np.where(route==0,1,route)
    t=sgn*pi/2
    factors=np.array([np.exp(-1j*t),np.exp(1j*t)])
    y=x*factors
    check('lane_selected_balanced_gap',dist(x,y),np.sqrt(2))
    check('lane_selected_reciprocal_direction',S(y),S(x)*factors[::-1])
    # At halfway, the sign of the imaginary quotient is opposite to route direction.
    half=x*np.array([np.exp(-1j*t/2),np.exp(1j*t/2)])
    check('lane_selected_imaginary_waypoint',half[0]*x[1],-1j*sgn*x[0]*half[1])
# All four cardinal zero and pole directions and J/S actions.
z=np.array([[0,0,0,0],[1,1j,-1,-1j]])
p=S(z)
for X in [z,p]:
    sep=np.abs(X[:,None,:]-X[:,:,None]);distance=np.sqrt(np.sum(sep**2,axis=0))
    check('cardinal_boundary_separation',distance,np.array([[0,2**.5,2,2**.5],[2**.5,0,2**.5,2],[2,2**.5,0,2**.5],[2**.5,2,2**.5,0]]))
check('J_zero_phase_forward',J(z,pi/2),np.roll(z,-1,axis=1))
check('J_pole_phase_backward',J(p,pi/2),np.roll(p,1,axis=1))
# Graph for balanced J orbit of two-branch closed positive loop. Unit nodes intersect same-sign antipodal loops only.
edges=[]
for k in range(4):
    # q sign is (-1)^k. At r=1, two phases are k*pi/2 ± pi/2.
    for e in [-1,1]:
        unit=('U',k%2,(k+e)%4)
        edges.extend([(('Z',k),unit),(unit,('P',k))])
def graph_stats(E):
    V=set(sum(([a,b] for a,b in E),[]));groups={v:v for v in V}
    def root(a):
        while groups[a]!=a:a=groups[a]
        return a
    for a,b in E:groups[root(a)]=root(b)
    C=len({root(a) for a in V})
    return {'vertices':len(V),'edges':len(E),'components':C,'cycle_rank':len(E)-len(V)+C}
graphs=[]
for label,E in [('selected_strands',edges),('plus_zero_circle',edges+[(('Z',k),('Z',(k+1)%4)) for k in range(4)]),('plus_zero_and_pole_circles',edges+[(('Z',k),('Z',(k+1)%4)) for k in range(4)]+[(('P',k),('P',(k+1)%4)) for k in range(4)])]:
    graphs.append({'model':label,**graph_stats(E)})
assert [g['components'] for g in graphs]==[2,1,1]
with (here/'prime-zero-cancellation.csv').open('w') as f:
    writer=csv.DictWriter(f,fieldnames=rows[0].keys());writer.writeheader();writer.writerows(rows)
out={'integer_max':N,'prime_count':int(isprime[1:N+1].sum()),'prime_turn_checks':N-3,'prime_gap_centers':len(pr),'rational_upper_magnitudes':len(rational),'magnitudes_with_reciprocal_and_integer_samples':len(R),'signed_magnitude_cases':2*len(R),'prime_cancellation_cases':12*N,'lane_route_counts':routeCounts,'max_residuals':maxerr,'graphs':graphs}
(here/'geometry-verification.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
