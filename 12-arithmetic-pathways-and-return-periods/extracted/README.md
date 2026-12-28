# PDC — Arithmetic Pathways, Reciprocal Orbit Invariant & Return Periods

Independent research fork • 28 December 2026 • Joshua Elfers / Prime Distribution Cylinder

## Continuity and scope

The immediate predecessor is PDC — Regional Junctions, Balanced Reciprocity and Imaginary Pathways (Drive archive 1Z5_LZfh68_Gg-j7SYDVar1geHnPBQ25y). All other PDC work is retained as read-only inputs. The copied PDC engine and lift are byte-identical. This fork investigates arithmetic with the existing retained-orientation model and balanced imaginary pathway. We do not change the base PDC coordinates, impose arithmetic connecting lines, or decide the final physical silhouette. The user's full zero expressions are retained, including the distinction between the singular raw all-zero pair and oriented zero/pole directions. All results are conditional on the stated rules; ordinary complex and rational arithmetic remain unchanged.

## 1. State and arithmetic conventions

Work with a nonzero pair (a,b) of complex numbers, identifying only positive real rescaling. Normalize by sqrt(|a|²+|b|²) when measuring geometry. Quotient q=a/b is defined as an ordinary complex number only when b != 0. A finite state can be written (q,u), where u=b/|b| is the retained denominator phase. The raw pair for this state is (q*u,u).

Inherited polynomial operations:
    A+B=(ad+bc,bd)
    A-B=(ad-bc,bd)
    A*B=(ac,bd)
    S(B)=(d,c) (raw reciprocal swap)
    A /_S B=A*S(B)=(ad,bc).
For finite ordinary inputs and nonzero divisor, numerical outputs are the usual operations. The retained phases for +, -, * are uv, where A=(q,u), B=(p,v). Raw division has phase uv*p/|p|. Genuine multiplication inverse I(B)=(1/p,conj(v)) has phase conjugate(v), so A /_I B=A*I(B) has phase u*conj(v). A raw swap is not always the genuine multiplicative inverse. This is why the full oriented algebra is not simply the ordinary complex field. The previous distributivity discrepancy remains: right side of A*(B+C) vs A*B+A*C gains denominator phase u despite equal quotient. This fork does not treat unequal orientations as numerical errors.

Ordinary numerical zero has phase circle Z(phi)=(0,e^(i phi)). Cross-add Z(phi) to A rotates both coordinates by phi, preserving q. The precise representative of multiplicative identity is 1/1; other phase-oriented ones have value 1 but are not full-state identities.

## 2. Balanced rotations and arithmetic

Inherit J_t(a,b)=(e^(-it)a,e^(it)b). Quotient rotates through angle -2t, while denominator phase increases by t. In particular H=J_(pi/4) has order 8 on oriented states and sends q through q,-iq,-q,iq,q,...; H^4 is common antipode, not identity, and H^8=id. J_(pi/2) is the previous balanced sign reversal. S J_t=J_(-t) S.

Exact identities for all valid finite states and real t,s follow by multiplying phases and quotient values:
    (J_t A)*(J_s B)=J_(t+s)(A*B)
    (J_t A)/_S(J_s B)=J_(t-s)(A/_S B)
    (J_t A)/_I(J_s B)=J_(t-s)(A/_I B)
    (J_t A)+(J_t B)=Z(t)+J_t(A+B)
    (J_t A)-(J_t B)=Z(t)+J_t(A-B).
The addition/subtraction common-turn correction is exactly the phase-zero t. It is necessary unless t=0 mod 2pi; the result may have quotient zero but still has orientation, so even cancellation does not remove the correction. Raw formal boundary outputs, when nonzero, obey the corresponding polynomial rotation identities as well. We primarily test finite valid operands and separately classify singular formal boundary outcomes.

For independent t,s, addition has q' = e^(-2it)q + e^(-2is)p and output phase e^(i(t+s))uv. Subtraction analogous. In general its result is not on the J orbit of A+B (or A-B). For two positive magnitudes r,s and H^k,H^l, the target phase of an orbit match forces exponent m=k+l mod 8; magnitude equals r+s only when numerical directions agree (triangle inequality). Direction must then agree with H^m, forcing k=l=0 mod 4. Only 4 of 64 cases match. For nonzero difference r-s, the minimal magnitude |r-s| is also only attained when the directions agree, giving the same 4/64. For equal r=s, subtraction reaches zero when k=l mod 4: 16/64, with the phase retained. These are comparisons to ONE specified unrotated baseline orbit, not claims that the full state space has an arithmetic closure problem. As usual in full oriented model, + and * are commutative/associative but retained phase distributivity fails in general.

Exact Gaussian-integer test on 287 distinct finite rational inputs (signed integers -64..64 and reduced rational values |a|<=12, b<=12, with a mix of integral complex denominator phases) using integer factors (1-i)^k and (1+i)^k for H^k. Those are positive-scaled versions of the desired transforms. The test compares raw complex cross-products and strictly positive real Hermitian dot products, with all Gaussian-integer intermediate products below exact integer limit of binary64. Results: 5,271,616 multiplication turn-addition checks, 5,253,248 valid raw division turn-subtraction checks, 658,952 addition and 658,952 subtraction common-turn checks (11,842,768 total). Every identity passed. Other tests: positive rational baseline orbit comparison over 143 positive magnitudes (1,308,736 cases per operation); matches 81,796 for addition, 81,224 nonzero differences of 1,299,584, and 2,288 zero differences of 9,152. Continuous turns and general complex quotient phases independently checked with one million deterministic seeded random ordered pairs; finite magnitude ratios generated as integers 1..128 divided by integers 1..128, numerical complex phase and pair phase chosen independently.

## 3. An exact invariant of balanced rotation and raw reciprocity

For unit-normalized pair (a,b), define
    chi=2ab (complex)
    z=|a|²-|b|² (real).
Then |chi|²+z²=1 by expanding (|a|²+|b|²)^2. Both coordinates are unchanged by J_t, since inverse phase multipliers cancel in ab and preserve magnitudes. Raw S leaves chi unchanged and sends z->-z. In terms of r=|q|, earlier w(r)=2r/(1+r²)=|chi|, and z=(r²-1)/(r²+1). Thus reciprocal magnitudes map onto the same point in the chi disk but on opposite sides of the companion sphere. Zero and pole have chi=0 but z=-1 and +1 respectively, not the same orbit.

These invariants completely specify a balanced J orbit: z fixes |a| and |b|; chi fixes the product and hence the sum of the component phases when both nonzero. All pairs with these data differ by inverse phase rotations. At zero/pole, the one nonzero component can also be rotated arbitrarily. Every (chi,z) on the unit sphere occurs by choosing component magnitudes sqrt((1+z)/2), sqrt((1-z)/2) and appropriate sum phase. Therefore the full normalized complex-pair space (S³) decomposes into circles labeled by a sphere of invariants (a version of the standard Hopf fibration, here obtained directly from our selected balanced rotation). Any two distinct balanced J orbit circles are linked with absolute linking number one: conjugate the first component to make J a common rotation; distinct circle fibers are then unit circles lying on distinct complex lines. An invertible complex linear transformation takes their two independent line directions to the coordinate axes. Radial normalization gives a homeomorphism of the sphere; the resulting two orthogonal axis circles are linked once (the inherited zero/pole proof). This is an exact structural statement about complete balanced-rotation orbits, not a claim that the original PDC prime paths form one specific knot. No new numerical crossing counts used here. It also does not collapse the 0/0 origin into the direction space.

At unit magnitude r=1, S lies on the same balanced orbit, exactly S(A)=J_arg(q)(A). This applies to every unit complex value, including q=i giving t=pi/2, q=-i giving t=-pi/2, q=1 identity, q=-1 t=pi (antipodal state). For r !=1, no J_t can perform S because z changes. Minimum normalized chord distance between the reciprocal J orbits:
    d_min² = min_t ||J_t A - S A||²
           = 2 - 4 |a||b| = 2-2|chi|
           = 2(r-1)²/(1+r²).
The minimizing angle is t=arg(q) for finite nonzero q, from maximizing Re(e^(-it)a*conj(b))=|a||b|. At zero/pole every angle has distance sqrt(2). The gap goes to 0 at r=1 and sqrt(2) at both compactification ends, is exactly invariant under reciprocal. This is a minimum in the chord metric of the normalized pair space, not original cylinder screen/lateral displacement. Invariance, sphere identity, unit reciprocal rotations and minimum-distance formula were numerically checked on two millions of labeled continuous complex states with largest geometric residual about 2e-15.

## 4. Arithmetic on the invariant sphere

Write C_A=chi_A, z_A=z; C_B=chi_B,z_B=w (here w is a signed z-coordinate, not the earlier w(r) magnitude damping). Normalized multiplication gives
    chi(A*B)=C_A*C_B/(1+z_A*z_B)
    z(A*B)=(z_A+z_B)/(1+z_A*z_B).
This follows from multiplying a,c and b,d and renormalizing: |ac|²+|bd|²=(1+z_A*z_B)/2. Raw reciprocal reflects z but preserves chi; genuine inverse reflects z and conjugates chi. So
    chi(A/_S B)=C_A*C_B/(1-z_A*z_B)
    chi(A/_I B)=C_A*conj(C_B)/(1-z_A*z_B)
    z(A/_S B)=z(A/_I B)=(z_A-z_B)/(1-z_A*z_B).
These laws hold when the displayed denominators are nonzero and input operations defined. At finite nonzero magnitudes, z is inside (-1,1), so no denominator vanishes; in that region the z law is tanh addition of log magnitudes, since z=tanh(log r). Product and both division forms descend to the invariant-orbit sphere: they don't require detailed positions within input orbits. Raw division multiplies the chi phase, true division subtracts it. Addition and subtraction do not descend: e.g. A=B=1/1 gives sum 2, but replacing B by J_(pi/2)B gives zero while invariant orbit label of B is unchanged. More generally the absolute sum or difference magnitude sweeps the interval [|r-s|,r+s] as relative numerical rotation changes. To determine additive geometry, more than invariant orbit labels is required. Continuous complex tests checked the exact sphere laws with max residual 2.18e-12 (conditioning near compactification ends); formulas are algebraically exact.

## 5. Repeated divide-multiply excursions, and the role of oriented one

For nonzero finite B=(p,v), define h_B = v²*p/|p| = chi_B/|chi_B|. Raw B/_S B is (numeric 1, orientation h_B) since (a,b)*(b,a)=(ab,ab). True B/_I B is (1,phase 1). Thus h_B is independent of where B is on its balanced rotation orbit, AND invariant under reciprocal swap. Precisely S(B)=Z(arg h_B)+I(B). The raw reciprocal uses the same numerical inverse as the genuine inverse, but different phase. This exposes a direct arithmetic meaning of the balanced invariant chi.

The loop operator T_B(A)=(A/_S B)*B has q_A unchanged and multiplies A phase by h_B:
    T_B^k(A)=(q_A,u_A*h_B^k).
It is a common-phase rotation at fixed quotient, not a J rotation of A. Replacing raw divisor operation by genuine inverse restores the full input state on every iteration. A raw loop returns exactly after the smallest k>0 for which h_B^k=1, if such k exists. In this model one can also view raw loop correction as adding Z(-arg h_B). This is an exact multiplicative inverse correction, not a new law of ordinary division. Verified raw loop, true loop, self-division unit phase and reciprocal-vs-inverse relationships over the one-million complex pair tests.

## 6. Prime-controlled cycle periods, exact under rational height

Use inherited common reciprocal-symmetric lane s(r)=s(max(r,1/r)), linear interpolation of integer traffic at nonintegers above one; for rational r it is rational. For positive r, selected phases phi_± = ±theta(r)+L with L=(pi/2)*s(r)*w(r)^beta, beta=0,1,2, w(r)=2r/(1+r²). Balanced negative counterpart and raw reciprocal have exactly the same h_B. Rational height map theta=pi/(1+r) gives h_B=e^(2pi*i*f), with
    f = ±1/(1+r) + s(r)*w(r)^beta/2.
For reduced r=a/b and rational lane, f is rational. Its reduced denominator is the exact minimal loop period. If s(r)=0, this gives period a+b since gcd(a,b)=1. Centered prime p gives p+1 on both strands, but this generalization also applies to centered nonprime rational points; it is not a characterization of primality. Unit r=1 gives period 2 for the selected orientation (not the actual identity 1/1 phase). Reciprocal interchanges strands up to integer turns and retains h_B. J retains it by the general invariant proof.

For composite integer n>1, lane s(n)=±1, introduce d=n+1, g=n²+1. Both branches and both signs of lane have equal period; for beta=0,
    P(n)=2d   if n even
         d/2  if n=1 mod 4
         d    if n=3 mod 4.
For every integer beta>=1,
    P(n)=d*g^beta / c,
    c=1 if n even; 2^(beta+1) if n=1 mod 4; 2^beta if n=3 mod 4.
Proof: f=±1/d+(s/2)(2n/g)^beta. For beta>=1 the common denominator is D=d*g^beta and numerator ±g^beta+s*2^(beta-1)*n^beta*d. No odd prime divides both: a prime dividing n+1 intersects n²+1 only at 2, and gcd(n,n²+1)=1. If even n then D odd. If odd n, v2(g)=1. For n=3 mod 4, first summand has v2=beta, second >=beta+1, so gcd has exact v2=beta. For n=1 mod 4 the summands each have v2=beta, their sum or difference is divisible by 2^(beta+1), which is the entire power of 2 in D. Beta=0 follows directly from ±1/d±1/2. These are exact conditional formulas. For beta>0 periods grow like n^(2beta+1) for composites compared to p+1 for centered primes, with the parity correction above.

Sieve and exact integer gcd verified every n through 1,000,000 for beta 0,1,2: 3m tests, branch-period and reciprocal-phase checks 6m; no exceptions. Prime count 78,498. Maximum periods in all three modes were at n=1,000,000: 2,000,002; 1,000,001,000,001,000,001; 1,000,001,000,002,000,002,000,001,000,001. Period examples in CSV; no actual loop of astronomical length iterated. Rational test on a,b<=192, r>=1, 11,230 reduced magnitudes and three beta choices gives 33,690 exact period cases. Examples: centered 3/2 or 2/3 period 5; 7/5 or 5/7 period 12. For noncentered fractions use the general reduced denominator formula, not integer-only simplification.

## 7. Angular scaling gives exact nonperiodicity for rational magnitudes

Inherit angular theta=pi-2 atan(r), while L/pi is rational for any positive rational r, rational-valued lane and nonnegative integer beta. The raw loop rotation h=e^(2i phi) on positive q is of finite order precisely if phi/pi rational, hence atan(r)/pi rational. For rational r>0, exp(2i atan(r))=(1-r²+2ir)/(1+r²) lies in Q(i); if atan(r)/pi rational it is a root of unity. Twice its real part is a rational algebraic integer, hence integer. Candidate real parts 0, ±1/2, ±1; ±1/2 would have irrational imaginary part. Only ±1,±i are possible, and finite positive r forces r=1. The argument is the inherited rational angular contact obstruction applied to loop periods. Thus all nonunit rational magnitudes have irrational rotation fraction and no finite return in the angular model; the common-phase orbit is dense on its circle (standard density of irrational circle rotations, e.g. pigeonhole argument yields arbitrarily small nonzero rotations among powers, whose multiples approximate every angle). Unit r=1 on common inherited branch remains period 2. The conclusion extends to local fraction lane choices that remain rational. It does not apply categorically to irrational r or arbitrary phase assignments. This is an exact proof, not a numerical declaration that long cycles were absent.

## 8. Local fraction placement alters the cycle periods

The prior fork retained two complementary local lanes instead of averaging: phi_+(r)=theta(r)+(pi/2)*w^beta*l(r), phi_-(r)=-theta(r)+(pi/2)*w^beta*l(1/r), and antipodes. For the rational map, same h phase formula on each strand but with its own lane. Tested 37 inherited model specifications (32 selected primes), two local lane options (original discrete below 1 and continuous interpolation between inherited control points), three beta modes, 11,230 upper rational magnitudes, 2,493,060 exact BigInt comparisons of branch periods plus 4,986,120 reciprocal phase congruences. The branch-specific raw reciprocal relations stay exact. Period mismatches between the two branches do occur and are recorded in CSV. None of the sampled period mismatches occurred when local lane values were equal (observational result for this census). All upper-prime branches had p+1, but opposite branch can take the noncentered local reciprocal lane, so not all prime branches share p+1. Example option 1 ratios-only gates, inherited discrete local lanes, p=5: upper lane=0, reciprocal lane=+1; plus branch periods 6 for all modes, complementary minus branch periods 3,39,507 for beta 0,1,2 respectively. This directly establishes that arithmetic return behavior depends on the fraction pathway, not only primality or magnitude. Full census summaries and examples preserved. No extrapolation beyond the finite layouts and sample; no universal primality theorem claimed. Balanced negative companions constructed via J have the same h; independently chosen negative orientations may change it.

## 9. Full zero/pole expressions and singular formal products

The polynomial pair formulas can be evaluated on zero and pole directions as formal geometric algebra, provided the output pair is nonzero. They must not be interpreted as ordinary numeric division by zero. Use Z for any oriented zero, P any oriented pole, F any finite nonzero quotient. Under addition/subtraction, Z with Z gives zero, Z with F gives finite nonzero, P with finite gives pole; P+P and P-P yield (0,0) regardless of phases. Multiplication Z*P or P*Z produces (0,0); Z*F gives Z, P*F and P*P give P; Z*Z is Z. Raw division using swap: F/_S Z yields P, F/_S P yields Z; Z/_S P yields Z, P/_S Z yields P; Z/_S Z and P/_S P yield (0,0). These are exact classifications of polynomial representatives. For finite F+F or F-F, numerical cancellation may give Z; F*F or F/_S F never yield zero when F nonzero. Pole orientation vs numeric infinity is not assigned. Four cardinal phases each of zero/pole plus 24 finite states (six nonzero complex q, four phases) tested all 4,096 operation/ordered-input cases, 96 singular all-zero outputs. The singular results have no orientation and are not valid normalized points. In particular self-division of either zero or pole has chi=0 and raw output (0,0), not an oriented 1. This explains why the preceding h=chi/|chi| return-period argument does not extend to either boundary. Approaching (0,0) from arbitrary unnormalized pair directions can lead to any quotient or fail to converge, as in previous fork. No definition of 0/0 is imposed.

## 10. Reproduce and limitations

Run python verify_arithmetic.py (NumPy); python verify_periods.py (NumPy and standard exact integer/fraction arithmetic); node verify_local_fraction_periods.js. All three were executed; CSV/JSON and console outputs included. Numeric complex tests are deterministic seeded samples rather than proof; exact raw Gaussian integer tests stay within binary64 exact integer limits; gcd/divisibility tests use unbounded Python/JS integers. The normalized pair-space chord geometry is an inherited representation, not a measured physical force. The linked-circle decomposition and invariant sphere follow from the chosen balanced action and do not identify a final shape for the original prime cylinder. The selected rational vs angular height and local fraction lane choices are experimental. No previous coordinate/asset altered, and integrity checked against the manifest.

Next cursor: use the invariant sphere as a compact arithmetic map without replacing the original placement; study how additive paths change orbit labels and carry zero-phase correction; distinguish exact arithmetic connecting paths from optional display projections; analyze closed compound expressions with net phase and their cancellations. Compare different prime-lane controls and preserve the prior full zero/pole geometry. Keep the user's suggested twisted gap geometry open until constrained by these relationships.
