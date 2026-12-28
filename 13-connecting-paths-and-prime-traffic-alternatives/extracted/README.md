# PDC — Arithmetic Connecting Paths & Prime-Only Traffic Alternatives

Independent fork • Joshua Elfers • 28 December 2026
Immediate predecessor: PDC Arithmetic Pathways, Reciprocal Orbit Invariant & Return Periods (Drive ID 1QdY8zHwmRlbxtZcR6L2woK4V-q826Zip).
All prior files are read-only inputs; original engine and lift are byte copies. No final shape, physical force, or ordinary division by zero is imposed. This is the first explicit connecting-path experiment, not an assertion that these are the only possible paths. The initial flat/cylindrical placement and lifted oriented-pair space remain distinct models. Earlier local fraction anchor options remain unchanged in previous forks.

## 1. Three integer traffic rules

Let p_j be the jth positive prime (2=p_1). Use signed lane s in {-1,0,+1}, left=-1 right=+1. Unit 1 is centered in all models.

Original: primes centered; composites in the successive prime gaps alternate, s(n)=(-1)^(prime_count(n)+1). This is the actual inherited rule.
Alternative 1: composites centered; p_1=2 left; p_j for j>=2 occupy (-1)^(j+1). Thus 2 and 3 left; 5 right; 7 left; 11 right; 13 left.
Alternative 2: composites centered; p_j=(-1)^j including 2 left; 3 right; 5 left etc.
For all n>=3, alternative lanes are negatives of one another; at 2 both are -1. These are independent alternatives, not edits to the inherited PDC.

Flat positive point remains (s(n),n) and inverse negative point (-s(n),n) under the prior mirrored magnitude-height convention. Upright positive half-cylinder uses (sin(pi*s/2), cos(pi*s/2),n); negative half is transverse antipode. The standalone tool shows all three integer lane patterns and selected upright integer cylinder (longitudinal height compressed visually). These are reference positions, not connecting lines. Arithmetic paths below use lifted geometry rather than pretend all complex states belong to the original three-dimensional cylinder.

For every p>=5, original passing through prime has opposite-side neighbor composites, so movement through center is in the same direction. Both alternatives place adjacent composites at center, giving an isolated excursion whose departure reverses its arrival direction. Alternatives A and B differ at 2,3: A keeps both left, B jumps directly from left to right. Total absolute quarter-turns T(N) and signed lane sum S(N):
- Original T=2*pi_count(N)-3-I_prime(N), N>=4 (inherited).
- A T=2*pi_count(N)-2-I_prime(N), N>=3; T(2)=1.
- B T=2*pi_count(N)-I_prime(N), N>=2.
- At N>=2 A's signed lane sum is -1 for odd prime count and -2 for even; B's is -1 for odd and 0 for even. Their sums total -2 exactly for every N>=2. Thus both are globally bounded, a direct consequence of alternating prime assignments, not a new prime distribution theorem. Original unweighted signed lane sum need not have this construction-derived bound.
Sieve through N=1m: pi=78,498; original counts (left,center,right)=(458,755,78,499,462,746); A=(39,250,921,502,39,248); B=(39,249,921,502,39,249). Signed sums +3991,-2,0; absolute quarter-turn totals 156,993/156,994/156,996. Exact formula checked at every applicable endpoint for each model and 78,496 prime positions p>=5 per alternative.

## 2. Extend the new traffic rules to fractions cautiously

Retain the old linear interpolation of integer lanes for noninteger r>=1. In this fork use the common reciprocal-symmetric coupling lane LANE(r)=s(max(r,1/r)) with that interpolation. Thus fractions exist in every interval and the same control applies to reciprocal magnitudes. It is not an assertion that the prior finite 37 discrete/continuous prime-fraction anchor layouts are now replaced or that every fraction has its own primality status. Those local lane alternatives await a separate inversion-specific study.
Let w(r)=2r/(1+r²), theta_a=pi-2atan(r), theta_r=pi/(1+r), and phi_±=±theta+(pi/2)*LANE*w^beta, beta=0,1,2, as previously. For this common phase selection, balanced negative counterparts use J_(pi/2) (phase +pi/2); imaginary axis counterparts use J_(pi/4) or J_(3pi/4). Antipodal copies add pi. These are selected positions in the full oriented fiber, not all states. No previous phase/physical negative conventions changed.

The preceding raw return-period formula applies unchanged with new lane inputs:
- Centered reduced positive rational a/b in rational height has period a+b.
- Centered integer n has n+1.
- Displaced integer (either lane sign) has raw beta=0 period 2(n+1) when n even, (n+1)/2 when n=1 mod 4, and n+1 when n=3 mod 4.
- Displaced integer beta>=1: P=(n+1)(n²+1)^beta divided by 1 for even n, 2^(beta+1) for n=1 mod 4, 2^beta for n=3 mod 4.
The prior proof is algebraic gcd reduction; no dependency on prime/composite classification beyond input lane. Both alternatives shift the long damped rational return periods from composites to primes, while all composites and unit now have n+1. Both alternatives have identical periods at every integer despite reversing most prime signs. Raw beta=0 alone does not separate prime/composite periods. Angular map still has no finite return at nonunit rational r for rational lane shifts, by inherited irrational-angle proof; unit selected phase has period 2. These are conditional geometric periods, not independent primality tests. True inverse always removes raw-loop drift.
Computed 9m labeled integer model/coupling cases, 6,235,488 unique lane/magnitude/beta comparisons of exact gcd for both branches; all matched formulas. Maximum damped/squared alternative periods in scanned 1m integers occur at prime 999983, rather than largest even composite: 499,975,000,416,997,680 and 249,979,000,705,988,126,099,904,663,600. Examples in integer-return-periods.csv. At 1m composite both alternatives give 1,000,001 for all beta.

Rational comparison on 11,230 reduced magnitudes a/b>=1 with a,b<=192, each beta, plus reciprocity congruence. A vs B periods differ in 1,872 raw and 60 each damped/squared cases, all strictly between 2 and 3 (or reciprocal partner interval 1/3 to 1/2). Above or at 3, their lane interpolations mirror; no sampled difference in period. Their absolute lane values differ on 1,872 of these fractional magnitudes. Distinct local fractional period behavior is a consequence of how they treat the adjacent 2 and 3 prime pair. No claim of global period equality for arbitrary fraction layouts.

## 3. Candidate arithmetic paths derived by gradual application of an operand

For finite quotient q, use state F(q,phi)=e^(i phi)*(q,1)/sqrt(1+|q|²). Ordinary arithmetic values preserved; orientation phase retained. Cross-add, multiply, raw reciprocal and actual multiplicative inverse as in prior fork.
Choose A=F(q,phi), B=F(p,alpha). Select a real-valued lift alpha of the denominator phase (alpha+2*pi*k also represents B). For p!=0 select a logarithm lambda=ln|p|+i*psi with exp(i*psi)=p/|p|. These choices affect intermediate paths, not endpoints. For a fixed operand and continuous t in [0,1], use:

 Addition:          F(q+t*p, phi+t*alpha)
 Subtraction:       F(q-t*p, phi+t*alpha)
 Multiplication:    F(q*exp(t*lambda), phi+t*alpha)
 Raw division:      F(q*exp(-t*lambda), phi+t*(alpha+psi))
 Genuine division:  F(q*exp(-t*lambda), phi-t*alpha)

Derivation: for addition/subtraction interpolate operand B_t=(t*p, e^(it alpha)), starting at 0/1; for multiplication/division interpolate B_t=(exp(t lambda),e^(it alpha)), starting at 1/1. At every t, the path state is the actual inherited arithmetic applied to A and B_t. At t=1 this reaches the ordinary arithmetic result with inherited orientation. Finite nonzero multipliers preserve nonzero q; additive paths are straight segments in numerical quotient plane with independent denominator phase progression. These are one semigroup/linear flow choice, not unique geodesics or mandatory paths. Phi and alpha lifts can be explicit rather than reduced to principal angle. Changing alpha by a full turn, or choosing different logarithm branch psi, can change the path while keeping endpoint state exact.

For negative real operand p, previous route rule tau=sign(LANE(r))*sign(r-1) chooses psi=-tau*pi when tau!=0: left/right determines upper/lower imaginary route. Center permits both; lab's auto chooses upper for display, explicit override offered. Reciprocal factor reverses psi and sign of magnitude movement. Original model routes composites offcenter; new models route primes offcenter instead. For imaginary axis input use signed principal psi (with optional denominator winding). Zero input has a default selected phase 0 in lab; full zero fiber remains available via phase rotations, not a claim zero has only one orientation. The positive/negative/inverse physical cylinder placement is not modified. We deliberately do not snap t-intermediate states to the canonical lane of their numerical value; this would be a distinct experimental flow.

## 4. Actual return paths and minimum separation

Let p be nonzero, q nonzero or zero finite. Set gamma=psi+2alpha, chi_B/|chi_B|=exp(i gamma). Raw divide then multiply:
    outgoing(t) = F(q exp(-t lambda), phi+t(alpha+psi))
    returning(1-t) = F(q exp(-t lambda), phi+(alpha+psi)+(1-t)alpha).
Their numerical quotient is the same at matched positions. Their phase difference is (1-t)*gamma. The chord distance between matching oriented normalized pair states is exactly
    d(t)=2|sin((1-t)*gamma/2)|.
At turning point t=1 they meet; at final numerical return t=0 they differ by the inherited oriented-unit phase unless gamma=0 mod 2pi. Additional intermediate contacts can occur when (1-t)gamma is an integer turn. True divide then multiply uses outgoing phase phi-t alpha and the returning phase coincides pointwise at matched quotient locations, so retraces exactly. This statement includes q=0; poles and singular origin not included in ordinary division. Winding changes the path gap function and contacts but not endpoint period. No assumption of a physical attraction/repulsion force or unique metric.

## 5. Circle vs spiral emerges on the invariant sphere

For finite q !=0 define x=ln|q|, eta=arg(q)+2phi (unwrapped along nonzero paths). Then invariant chi=sech(x)*exp(i eta), z=tanh(x). On multiplication by fixed finite nonzero operand, x(t)=x0+t ln|p| and eta(t)=eta0+t gamma. On raw division, x(t)=x0-t ln|p|, eta(t)=eta0+t gamma; true division reverses both increments.
This is linear in the logarithmic-magnitude/phase coordinates; in sphere coordinates it gives:
- If ln|p| and gamma both nonzero, continued application produces a winding (loxodrome-type) curve toward a compactification pole, with decreasing radius |chi| near the limit. Infinitely many windings occur only in extended unwrapped t, not a single finite edge.
- If ln|p|!=0 and gamma=0, it is a meridian.
- If ln|p|=0 and gamma!=0, it follows a circle of constant z (possibly a partial arc for one operation). If both zero, invariant position constant, though full state can still move within the balanced fiber.
These conclusions are conditional on selected unwrapped operand flow. Gamma=0 mod 2pi is not the same as unwrapped zero; a full-turn increment may still wind. They are invariant-sphere curve types, not a conclusion about the old cancellation-locus circle or a globally imposed PDC shape. Additive paths may cross q=0 where |chi|=0 and eta has no unique value. Full normalized oriented states can still be continuous there.

## 6. Interior zero crossings and alternate winding

For q=r>0 and p=-s<0 with s>r, additive path q+t*p reaches zero at t0=r/s in (0,1). Orientation at that instant is e^(i(phi+t0 alpha)), not fixed by the fact that q=0. If alpha is replaced by alpha+2pi without changing B's initial/end state, the same numeric zero has another phase shifted by 2pi*t0, chord gap 2|sin(pi*t0)|. For q=2, p=-4, t0=1/2, two such zero states are antipodal. At endpoints of any path additional full-turn phase lifts agree; every interior t0 is genuinely distinct. For any finite complex A,B, straight additive path crosses zero iff they are collinear with suitable opposing direction/length (or endpoints); otherwise no zero crossing. It does not reach a pole with finite operands at finite t.

Exact rational-angle census: rational height, positive-branch orientation for +n and balanced negative counterpart for -m, 1<=n<m<=192, 18,336 paths per model/beta combination; 165,024 total. All interior zeros preserved different phase under alternate winding; 96 antipodal halfway cases per setting. Distinct zero phases ranged 18,326..18,336 per original lift setting, and 18,328..18,336 per alternate lift (see data; these are finite setting-labeled counts and collisions, not all possible zero states). Prior full zero circle is maintained. This explicitly distinguishes a numerical crossing from a shared oriented geometric location; no forced merge at 0/0.

For addition of oriented zero, path q(t)=q, phi(t)=phi+t alpha, exactly zero-phase adjustment. For multiplication by oriented zero, a selected continuous factor path B_t=(1-t,e^(it alpha)) ends at the desired oriented zero and contracts q to zero. For raw formal division by oriented zero with q!=0, the same factor path approaches q/(1-t), normalized pole direction (exp(i(arg(q)+phi+alpha)),0). This is a boundary limit and matches the inherited polynomial pair formula. Ordinary division by zero is undefined. If q=0 and divisor also zero, endpoint polynomial pair is (0,0); no normalized orientation exists, even if an approaching path has a limit, so lab rejects that endpoint. Genuine inverse of zero is not defined. Other pole operand flows not introduced; prior formal polynomial classifications retained. No identification of the singular raw origin with zero or pole fibers.

## 7. Actual arithmetic endpoints are not guaranteed to be selected PDC orientations

An independent exact rational-height census uses positive integer operands 1..64, plus selected branch on both input states, all 3 traffic models and beta=0/1/2. At result q!=0 compare inherited branch set phi=±theta+L, antipodes, and balanced negative offset pi/2 if q<0. Result phase is from actual cross-add/subtract/multiply/raw/true divide; selected target phases use common upper lane interpolation for rational r. 184,320 total arithmetic cases, 576 zero outcomes, 183,744 nonzero. Only 63 nonzero endpoints naturally belong to one of the four selected orientation branches (22 original, 20 A, 21 B, each over 61,248 nonzero cases). Restricted census, NOT a global arithmetic closure rate and not comparable without qualification to the prior all-branch/real-sheet angular tests. Full oriented state remains closed for valid finite operations.

If we optionally require an endpoint at a particular selected result phase phi_target, adding Z(phi_target-phi_result) supplies an exact connecting correction at the same numerical value. The lab's phase winding and zero operation illustrate such rotations, but this fork does not force an arithmetic result to snap to selected branch or automatically add corrections. A natural next study is to examine different target selection criteria (nearest orientation, continuation of previous route, primality-controlled target), keep corrections explicit, and see how their path networks differ. This separates arithmetic-defined endpoints from layout-selected destinations.

## 8. Computation and reproduction

- python verify_traffic.py (NumPy, exact Python integer/fraction calculations): 1m sieve, all applicable lane/turn formulas, period and fraction checks. The labeled counts include shared lane evaluations where formulas coincide.
- python verify_paths.py (NumPy): deterministic 100,000 rational-magnitude pairs per setting with independently chosen real/imaginary directions, both height maps, three models/three beta settings (1.8m labeled pairs). 39,600,576 individual numeric checks of interpolated operand, endpoint, invariant sphere, matched position loop gap, true retrace, zero phase adjustment, alternate winding, and zero-boundary limit. Maximum residual below 1.8e-14; continuous formulas proven algebraically above. Finite numeric sample is not proof by itself. Exact zero census included.
- python verify_canonical.py (exact Python Fractions): selected target branch comparison and sample exact corrections.
- node verify-ui.js: checks model formulas, endpoint gap and exact winding example, all UI controls in mocked DOM/canvas; 126,972 finite mock drawing operations. Installed Chromium executable missing, so live browser rendering was not certified. Standalone HTML relies only on JavaScript and canvas. Open PDC-arithmetic-connecting-paths-lab.html in a browser; original and both alternatives, rational/angular heights, raw/damped/squared, plus/minus strand, numerator/denominator phase winding, real/fraction/pure imaginary inputs (magnitude 1/1000..1000 or 0), all operations, step slider, camera azimuth/elevation. It depicts original selected integer cylinder positions (height compressed), quotient plane, denominator orientation, invariant sphere, and full normalized-pair adaptive 3D stereographic projection (2D viewing angle may obscure gaps; projection chooses one of eight poles away from sampled path). The displayed path is a finite 481-point sample, including exact identified zero crossing; analytic paths are the formulas above. At very high winding finite sampling may not resolve every detail. The tool does not handle arbitrary complex-number text beyond real/pure imaginary input or all formal pole arithmetic; computation does include complex directions from real/imaginary and intermediate complex points. No browser dependency for source/tests. 
All source, data, tests, archive and prior integrity manifest included. Research remains a separate fork. The next logical investigation is to connect the actual raw endpoints to layout-selected destinations using explicit zero corrections and to test whether alternative prime-directed windings plus local fraction anchors produce stable networks without losing ordinary quotient equivalence.
