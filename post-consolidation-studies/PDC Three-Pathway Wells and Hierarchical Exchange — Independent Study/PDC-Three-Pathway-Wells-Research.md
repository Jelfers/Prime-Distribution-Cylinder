# PDC — Three-Pathway Wells and Hierarchical Exchange
**Independent study · December 28, 2026 · Joshua Elfers**

## 1. Scope and continuity

This fork builds from:
- Stage 20, Reciprocal Wells and Dual Junctions: a well is a tagged endpoint connection W_ab, not necessarily a numerical midpoint; equal quotients in distinct contexts need not have the same well ID. Reciprocal orientation and line-graph incidence are retained.
- Stage 21, Dual Binary Wells: center and boundary masks remain independent tagged components, not automatically coupled.
- PDC Foundational Specification v1: no forced final shape, phase identification, binary mask action or zero division.
- Prime-Ratio Zero Junctions: local positive geometric mean, reflection and exact log curvature.
- Recursive Junctions and Signed Crossings: real-linear, homogeneous fraction-coordinate, and lifted-log complex midpoint paths through/between signed fractions; both reciprocal orientations, centered and adjacent anchor recursion, even/odd families.

Parent Drive: [Recursive Junctions and Signed Crossings](https://drive.google.com/drive/folders/1Lmc0rSAYbvWbA2c1Mm467PcRD2jhgc44). Earlier source snapshots were read, not modified. This is a candidate arithmetic routing layer, not a revised foundational specification.

For a<b<c<d or a<b=c<d, let x=a/b>0, y=c/d>0. A signed path connects u=−x to v=+y. Store its well context as the ordered pair of tagged wells W_ab and W_cd, with an explicit mediator W_bc if b<c, or the shared anchor b, counted once if b=c. This higher-level well is an experimental context, not replacement of existing tags or incidence graph. The G/B center/boundary layouts can carry the same context independently; their prior placements and masks are not changed here. Both reciprocal orientations mean (−x,+y) and (−1/x,+1/y) with slots unchanged. A sign mirror is checked algebraically as another independent transformation.

## 2. Three pathways independently: two kinds of real clock and one complex clock

Set g=sqrt(xy)>0 (scale) and delta=(log x−log y)/2 (imbalance). q denotes the arithmetic coordinate carried by a path, not the coordinate assigned to an original integer on PDC.

### R — ordinary numerical path
R(t)=−x(1−t)+yt. Zero occurs at

    t_R=x/(x+y)=ad/(ad+bc).

If the reciprocal endpoints are independently joined by a straight line, their zero is at t_R'=1−t_R. The pointwise reciprocal 1/R(t) is a different path; the zero becomes a pole at the original parameter. No value of ordinary 1/0 is assigned.

### H — numerator and denominator path
Use oriented pair H(t)=((1−t)(−a)+tc,(1−t)b+td). Its ordinary quotient is real on the whole interval, and zero is reached at

    t_H=a/(a+c).

The integer weights c,a give the oriented pair (0,bc+ad); raw coordinate swap gives (bc+ad,0) at that same parameter. If instead we reconstruct reciprocal endpoints in positive-denominator form (−b,a),(d,c), their independently constructed homogeneous zero occurs at t_H'=b/(b+d). Raw swap is NOT this independently normalized interpolation; the negative endpoint's representative has changed sign.

**R and H trace the same real numerical segment**, not intrinsically distinct geometric curves. H(t)'s quotient equals R(rho(t)), where

    rho(t)=td/[b(1−t)+dt].

The two clocks differ because H interpolates retained representatives. Multiplying endpoint pairs independently by positive scales changes t_H and t_H', but neither the numerical endpoints, t_R nor g. Example: −2/3 and +4/6 have equal magnitude, t_R=1/2 and g=2/3, but t_H=1/3. A same-representative mirror, −2/3 and +2/3, has t_H=t_R=1/2. This is why well identity tags matter; do not infer an intrinsic physical time from t.

For ordered increasing numerators and denominators t_H,t_H'<1/2, t_H<t_R, t_H'<t_R'. Define odds(t)=t/(1−t). There is a precise shared identity:

    odds(t_R) = odds(t_H)/odds(t_H') = (a/c)/(b/d) = x/y.

Consequently logit(t_R)=logit(t_H)−logit(t_H')=2 delta. Real and homogeneous clock contrasts encode the same balance, including the reciprocal sign change. Distinct prime factors forbid exact t_R=1/2 and forbid an equality of the later H event with the earlier R event in the census (prime factor valuations differ). Coincidence in clock time does not identify the zero and pole as ordinary numbers.

### G — geometric mean path
Use lifted phase +pi or −pi at the negative endpoint, phase 0 at the positive endpoint:

    G_±(t)=g exp((1−2t)delta ± i pi(1−t)).

Both never hit zero; at t=1/2 their hubs are ±ig, the two roots of uv=−g². Reciprocal inversion maps G_+(t) to the lower branch of the reciprocal well of radius 1/g, and the lower branch to the upper. This chosen log interpolation entails an arc of a logarithmic spiral if x != y, or semicircle if equal; not a proof that PDC takes that global shape. Exact branch labels must be carried. Normalized z=q/g makes both imaginary hubs ±i; inversion of a well changes g to 1/g and delta to −delta.

Example requested earlier, −2/3 and +5/7: g²=10/21, g≈0.6900655593. Raw H zero is (0,29) and swapped formal pole (29,0).

| Event | Forward canonical | Reciprocal canonical |
|---|---:|---:|
| H zero | 2/7 | 3/10 |
| R zero | 14/29 | 15/29 |
| G hub | 1/2 | 1/2 |
| G upper hub (inverse travels lower) | +i sqrt(10/21) | −i sqrt(21/10) |

The pointwise raw swapped H has its pole at 2/7, not 3/10. Example interleaving −7/11,+11/13: H=7/18, R=91/212, H'=11/24, G=1/2, R'=121/212.

## 3. A single internal exchange that relates all three

There is an endpoint-determined map, with no arbitrary tuning:

    J_g(q)=uv/q=−g²/q.

It exchanges u and v; for every nonzero finite q its partner has product −g², and J_g(J_g(q))=q. On the extended complex quotient line it exchanges zero and the formal pole. Its only fixed quotients are ±ig (no real fixed quotient). In particular, both imaginary paths obey

    J_g(G_±(t)) = G_±(1−t).

The imaginary hub is where an internal signed exchange meets its own reflection. The real path is different: applying J_g to R traces the complementary real-projective arc through the pole, not the same finite segment. The direct and complementary real arcs share endpoints only, as do the upper and lower complex branches. Thus ordinary real/H, complementary pole, upper G and lower G represent four quotient routes sharing endpoints, with R and H two clocks on one of the routes. No compulsory gluing or physical dynamics is inferred.

### Orientation-preserving lift (retain the numerator/denominator pair)

Take the real-normalized matrix

    M_g = [[0,−g],[1/g,0]].
    (N,D) -> (−g D,N/g).

It implements J_g on the quotient N/D and is conjugate to the quarter-turn M_1 by diag(g,1). Positive normalization is allowed, but simultaneous negation is retained as an orientation tag instead of silently identified.

    M_g² = −I.
    M_g⁴ = I.

This gives an exact **four-step cycle of the four zero/pole expressions** at every nonzero radius, under positive normalization of the axis pairs:

    (0,1) -> (−1,0) -> (0,−1) -> (1,0) -> (0,1).

As ordinary numerical coordinates, the two zero labels are both zero; the denominator-zero labels are pole directions, not defined real numbers. As stored oriented pair states, they are distinguished. Two steps restore the quotient but not the pair orientation. Four restore the full pair. The true matrix inverse is −M_g, not M_g; the two induce the same involution on quotient values but opposite oriented routes.

The imaginary fixed quotients are not fixed full pairs:

    M_g(ig,1) = i(ig,1).
    M_g(−ig,1) = −i(−ig,1).

Thus the two imaginary hubs undergo opposite quarter-phase turns under the selected lift while their numerical quotient remains unchanged. This is a choice of a determinant-one real lift with known phase, not a claim that the complex number itself rotates while fixed.

Raw reciprocal swap S=[[0,1],[1,0]] obeys S M_g S=−M_(1/g), hence reverses the oriented cycle; sign mirror D=diag(−1,1) obeys D M_g D=−M_g. Inversion of a signed quotient also obeys J_(1/g)(1/q)=1/J_g(q). Both are exact in projective coordinates, including the formal endpoints. Raw swap is not the earlier true oriented inverse rule at arbitrary phase; we identify only the quotient and explicit selected lift here.

A real route-loop test: take positive-denominator lifts w(t)=(R(t),1). Complementary route from u to v uses M_g w(1−t). Its start is a positive multiple of (u,1) while its end is a negative multiple of (v,1). Therefore the direct route and pole route return different orientation labels at the same numerical endpoint. Traversing the real-projective loop once reverses the raw pair sign, twice restores it. Complex lifts (G_±(t),1) start and end with positive denominator in that gauge; other phase lifts must be separately specified.

## 4. One local chart shows where the paths coexist

Normalize z=q/g and introduce a complex projective chart

    C(z)=(z−i)/(z+i).

This is simply an invertible change of coordinate on the extended complex plane, not an alteration to the earlier real U_c chart or original PDC. In homogeneous normalized pairs its matrix is [[1,−i],[1,i]]. Its determinant is 2i. Exact mapping:

| Well coordinate q | C(q/g) |
|---|---|
| 0 | −1 |
| Formal real pole | +1 |
| +ig | 0 |
| −ig | Chart pole |
| Signed endpoint u | One boundary point |
| Signed endpoint v | Its antipodal point |

All real quotients lie on |C|=1; the finite real segment through zero maps to one semicircle, its complementary real route through the pole maps to the other. G_+ lies strictly inside the disk (except endpoints); G_- lies outside (its hub is the chart pole), and can be displayed inside the reciprocal chart 1/C. C does not identify the two imaginary hubs, zero or pole. The pair tags distinguish both orientations of each real axis point. Exact actions:

    C(J_g(q)/g) = −C(q/g).
    C(−q/g) = 1/C(q/g).
    C((1/q)/(1/g)) = −1/C(q/g).

Conjugate complex branches map to radial reciprocal images, C(conj(z))=1/conj(C(z)). Reciprocity exchanges interior/exterior; the internal signed exchange is a half-turn on this chart. These satisfy the arithmetic within one well context and can be drawn on center/boundary components without choosing a cylinder, knot, physical depth or merging earlier layers. The chart's circle is a coordinate representation of the extended real line, not data that imply a literal circular or twisted well.

See PDC-Three-Pathway-Well-Charts.png for the two complementary chart views, and PDC-Three-Pathway-Cycle-and-Clocks.png for the oriented four-cycle and exact example clocks.

## 5. Hierarchical exchanges compose into transport

For two signed wells of radii g,h, use their independent gates on the same global quotient q (not silently rescaling q at the handoff):

    J_h(J_g(q)) = (h/g)² q.
    M_h M_g = diag(−h/g,−g/h).

Two swaps produce multiplication by a positive factor, and reverse traversal order produces division by that factor. Equal radii give quotient return but pair sign reversal. True inverse traversal of each lifted gate, with correct sign, restores the full pair. If h>g the quotient magnitude increases; h<g it decreases. Reciprocal orientations exchange that growth/shrink. If one uses independently normalized local q/g at each site, a handoff rescaling is another selected rule; the stated dilation is in shared global coordinates.

For three wells with m the geometric mean of radii l,r, the exact four-gate circuit closes:

    M_m M_r M_m M_l = diag(m²/(rl),rl/m²) = I   if m²=rl.

No arbitrary phase cancellation or force is needed for these selected real lifts. A truncated circuit or arbitrary three radii need not close. Inherited centered/adjacent geometric recursion of anchors makes log radii averages of their neighbors too, because log g is a linear combination of log anchors. Thus the closure applies to those radius junctions in both orientations. The irreducible exchange is the normalized real quarter-turn, while the inter-well scale difference determines the dilation.

### Alternating families give an exact multiplication route

For four consecutive h-step ratios x,y,z,w, including possible signs, the two alternating families form child wells A=(x,z), B=(y,w), with signed products m_A=xz, m_B=yw. The parent has X=xy,Y=zw and m_P=XY=m_A m_B. Define E_m(q)=m/q for nonzero product m. Then

    E_(m_P) composed with E_(m_A): q -> m_B q.
    E_(m_A) composed with E_(m_P): q -> q/m_B.

That is the actual other family's **signed product**, not a fitted factor. Both orientations satisfy the same statement. A two-step exchange route across hierarchical levels implements multiplication; opposite order implements division. This is an algebraic construction of a transport channel, not evidence that only this route is possible.

Example A=(−2/3,+5/7), B=(+3/5,+7/11):
m_A=−10/21, m_B=21/55, m_P=−2/11, parent=(−2/5,+5/11).
Applying child A's exchange then parent exchange yields q -> (21/55)q; reversing their order gives q -> (55/21)q.

If B is also crossing, its product is −21/55 and the parent has both positive endpoints. The same route multiplies by −21/55. More generally sigma=sign(uv), g=sqrt(|uv|), gate M_(g,sigma)=[[0,sigma*g],[1/g,0]]. For same-sign endpoints sigma=+1, fixed quotients ±g are real and M²=I. For opposite-sign endpoints sigma=−1, fixed quotients ±ig are imaginary and M²=−I. A parent is opposite-sign exactly when one, but not both, child products is negative. Thus **crossing parity selects the type of exchange**; it does not force every parent well to have an imaginary hub. The lift phase is retained separately from quotient multiplication: M_P M_A=sigma_A diag(sigma_B g_B,1/g_B), so the extra simultaneous sign depends on the child lift.

## 6. Exact large prime-span census

Every prime through 1,000,000,000 was enumerated (50,847,534; last 999,999,937). Study r_i^(h)=p_i/p_(i+h), h=1,2,4,...,16,777,216. For h=1, use optional seed p0=1 to match prior O1 and O3; excluding seed gives O2 counts by subtracting the seed window (not prime). Or use stride s=2 and partition by start parity into O3/O4. For general h, compare (−r_i^(h),+r_(i+s h)^(h)), s=1 adjoining, s=2 alternating. All starts fitting the bound are counted; grouping by floor(i/h) mod 2 partitions residue chains. Wider h compares same left original index, not the earlier fixed-middle-prime experiment. Integer products and signed 128-bit cross comparisons are exact. All data overlap and reciprocal branch counts are identities, not independent samples.

The four canonical clock orderings reduce to a rational test:
    both H clocks precede both R clocks
    iff min(a/c,b/d) > max(a/c,b/d)^2.
The cross comparison is b²c vs ad² or a²d vs bc², chosen by sign of ad−bc. All wells obey their own H-before-R inequality; the stronger condition is whether the *other orientation* H also precedes the earlier real event. If this fails, the clocks interleave. This is a schedule of normalized *chosen* parameters, not physical time.

| Quantity | Exact count |
|---|---:|
| h,stride configurations | 50 |
| Signed nonmatching well windows | 2,374,604,595 |
| Both H clocks earlier than both R clocks | 2,252,820,535 (94.8714%) |
| Clocks interleaved | 121,784,060 |
| Exact H/R ordering ties | 0 |
| Same-start fine-to-double-span comparisons | 2,272,909,530 |
| Direction / logit sign reversals | 710,681,614 |
| Forward well radius increases | 7,600,416 |
| Forward well radius decreases | 2,265,309,114 |
| Equal radii | 0 |
| Exact grouped-parent magnitude product checks | 1,153,231,980 |

At adjacent h=1, O1 windows=50,847,533 and O2=50,847,532. The latter simply excludes first seed window (which has both H first). O3/O4 at h=1 each has 25,423,766 alternating windows; both H first counts 18,745,885 and 18,741,267 respectively. Other h rows are retained in span-wells.csv.

| h | Adjacent clocks fully ordered | Alternating clocks fully ordered |
|---:|---:|---:|
| 1 | 39.8695% | 73.7246% |
| 2 | 55.5512% | 88.0283% |
| 4 | 73.9337% | 97.2718% |
| 8 | 89.9160% | 99.8487% |
| 16 | 98.3242% | 99.9995% |
| 32 | 99.9496% | 99.99997% (17 interleaved) |
| 4,096 | 99.9949% | 99.9965% |
| 1,048,576 | 98.6569% | 99.0777% |
| 8,388,608 | 84.6740% | 86.3357% |
| 16,777,216 | 39.6170% | 0.0000% |

The rate is not monotone or invariant: at the largest spans the finite sample has strongly asymmetric prime magnitudes and fewer valid starts. Near-perfect phase separation over intermediate scales is a finite result for canonical representatives and the selected hierarchy.

All forward increases occurred in the alternating case; adjacent radius g²=p_i/p_(i+2h) strictly decreases on widening. A specific increase has fine (107/109,113/127), coarse (107/113,131/139), so the two-exchange dilation is 1813433/1774891>1. Our earlier example fine (2/3,5/7) and coarse (2/5,11/17) yields 231/425<1; reciprocity reverses it to 425/231. Only 0.3344% of all eligible widening comparisons yielded radius growth, which is not universally impossible. Note that grouping pairs and widening h at the same start are different tests.

Reciprocal-prime star control (1,p_i),(1,p_(i+h)): H_forward=1/2=G hub time; H_inverse=t_R_inverse=p_i/(p_i+p_(i+h))<1/2, t_R_forward>1/2. These exact equalities contrast with strict timing separation in disjoint prime-ratio pairs. Full counts N−h per selected displacement are analytic from enumerated N, not another full search; 11,472 individual small exact star checks verified the formulas. Exact matched same-representative mirrors have all clock parameters 1/2 but distinct geometric hubs, zero and pole. Different raw scales may shift the H clocks despite matching numerical magnitudes (4,096 exact scaling controls).

## 7. Recursion on geometric-mean junction anchors

Re-use earlier anchor rules on the actual prime list (no unit):
- Centered A_i^(k+1)=sqrt(A_(i-1)^k A_(i+1)^k).
- Adjacent B_i^(k+1)=sqrt(B_i^k B_(i+1)^k).
Both commute with reciprocation. For every actual level form neighboring ratios of its ordered anchors, and compare adjacent (stride 1) or alternating (stride 2) signed wells. Anchors are positive algebraic irrationals from level 1; the H pair representations now encode these actual anchors, not pretend integers or rational fractions. Each coefficient of the log combination is averaged in precisely the inherited stencil.

Numerical census through 10,000,000 primes bound (664,579 primes) and 128 recursive levels:
- 342,871,938 actual nonmatching well windows across both kernels/strides, 340,213,632 same-index transitions (adjacent kernel moves effective center by half-index per level). 139,272,059 logit sign reversals across the overlapping configurations.
- 336,383,416 fully ordered clock windows; 6,488,522 interleavings.
- 171,436,356 potential same-representative mirror control windows using actual level lengths for both kernels (formula count, not separately simulated). These always have exact parameter alignment at half.
- For every valid recursive transition, max absolute log quotient residual of four-exchange circuit ≤1.1102230246251565e−16; formula exact. The radius is independently recomputed from smoothed log gaps in each window. Close numerical sign candidates are recalculated at 113-bit precision with a local screening threshold; this is a numerical safeguard, not formal interval rounding certification. Independent small integer-power checks and prior row reconciliation below.

| k | Centered, stride 1 | Centered, stride 2 | Adjacent, stride 1 | Adjacent, stride 2 |
|---:|---:|---:|---:|---:|
| 1 | 56.3569% | 96.0679% | 75.4829% | 91.5114% |
| 8 | 80.0378% | 100.0000% | 99.9991% | 99.9998% |
| 32 | 93.0651% | 100.0000% | 100.0000% | 100.0000% |
| 128 | 99.0041% | 100.0000% | 100.0000% | 100.0000% |

Percentages indicate both H events preceding both R events, with 100% rows actually zero interleavings at those displayed levels. Centered stride 1 still has 6,616 interleavings at k=128. The distinctive directional oscillation from earlier work also depends on which stride samples it:

| k=128 | Direction reversing between levels |
|---|---:|
| Centered, stride 1 | 98.2993% |
| Centered, stride 2 | 55.3310% |
| Adjacent, stride 1 | 3.5095% |
| Adjacent, stride 2 | 3.4805% |

Reason: for log-gap sequence h_i=log(A_(i+1)/A_i), stride-1 logit d1(i)=h_(i+1)−h_i; stride-2 d2(i)=h_(i+2)−h_i=d1(i)+d1(i+1). The pure alternating component cancels in the latter even when centered recursion preserves it. This is a property of these linear kernels and ratio selection, not proof of prime-exclusive oscillation. Prior matched-gap shuffle already showed the centered oscillation is rule-driven. In recursive averaging, radii sometimes increase and decrease roughly equally, unlike strictly widening adjacent spans; do not conflate these hierarchical axes.

## 8. Verification and reproducibility

Actual local computations, not a prediction of results:
- Independent trial division through 10,000 and Fraction checks: 19,791 exact span windows; 39,582 exact reciprocal oriented-matrix tests; 237,492 exact path/clock samples; 9,026 grouped-parent checks; 17,336 coarse-exchange checks.
- 43,938 exact recursive windows at depth up to 8, using integer power representations of the irrational anchors, independently checking signs and both-clock order, and 39,032 exact recursive comparisons and geometric closure checks.
- 36,864 exact signed route checks (all 16 sign assignments and both orientations in sampled blocks), 4,096 scaling controls, 11,472 reciprocal-star checks. 4,112 numerical complex path samples from both branch choices and reciprocal orientations.
- Reconciliation: h=1 sign and window counts with prior signed corpus, all 258 (2 kernels ×129 levels) adjacent-stride logit sign/direction counts with previous 128-layer corpus, parity subdivisions and full aggregate counts. All passed.
- Earlier file hashes captured before and verified after work; local integrity receipt included. A new fork and only new files saved. No other paid services invoked; account-level billing/usage not independently observable.

Reproduce in a fresh extraction using `sh run.sh` (C++17/OpenMP, libquadmath, several GB memory for full census; Python standard library for verification; NumPy/matplotlib for visualization). Source files: spans.cpp, recursive-wells.cpp, prior-sieve.cpp (inherited unchanged copy), verify.py, extra-check.py, plot.py. Data in output/, exact small runs in small/. Inherited count references and checksums included. All results on the 1B and 10M bounds separately labeled. Do not infer infinite limiting rates from finite windows.

## 9. What to retain

An arithmetic well can carry scale, signed balance, a representative-dependent clock, a branch label, a pair orientation and its endpoint provenance without forcing any earlier geometry. The three paths are compatible yet distinct in support, clock or lift. In the signed well the endpoint-product involution unifies them; zero/pole exchange, imaginary hubs and four-step pair return are exact. Across scales, composing exchange gates realizes multiplication/division and, with geometric-mean radii, a four-exchange full-state return. Same-sign and opposite-sign products choose real versus imaginary fixed quotients. No need to identify 0/1 with 0/−1 as *stored states* even though both equal zero as numbers; no ordinary values assigned to ±1/0. Center/boundary or physical embedding remains an open research choice. Preserve the exact rules as optional transport modules before further dynamics or geometry.
