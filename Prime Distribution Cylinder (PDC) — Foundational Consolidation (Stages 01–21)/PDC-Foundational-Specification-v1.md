# Prime Distribution Cylinder (PDC)
## Foundational specification v1.0 — research freeze after Stage 21
**28 December 2026 | Joshua Elfers | Separate consolidation; no historical fork superseded as a record**

### Purpose

The PDC began as an integer layout in which primes controlled which side the following block of composites occupied. It became a family of number layouts, oriented fractions, arithmetic paths, local junctions and independent overlays. This specification freezes the logical foundation, not a final physical shape. It retains the strongest parts of the research and separates the optional constructions from what every implementation must preserve. It is not a claim to have discovered new ordinary arithmetic, a physical force, a new theorem about prime distribution, or a solution of Collatz.

Read this alongside **PDC-Cumulative-Research-Ledger-Stages-01-21.md**, which attaches the original source and evidence to every stage. The companion audit package contains source snapshots, archive/member checksums, and bounded independent contract checks. Stage references below refer to that ledger.

## 1. What is foundational

The minimal PDC consists of three separable components:

1. **Numbers and ordinary arithmetic.** Signed integers, rationals and (where specified) complex values. Numerical identity is never changed by placement, orientation, representation or the route taken.
2. **Distribution.** The original integer lane function, signed mirrors, and explicitly tagged alternative layouts. Every drawing is a selected representation of the number, not the number itself.
3. **Retained orientation.** The optional but established oriented-pair state model, its exact algebra, boundary states and named geometric transport baseline. Use it when investigating orientation; one point per number is insufficient to represent all oriented arithmetic.

A fourth component, **connections**, is a modular research extension: paths, reference sections, fractional anchor selections, tagged wells, and center/boundary masks. None is required to make the original PDC valid. It may use the preceding components but cannot change them silently.

**Default minimal visual baseline for future work:** preserve original O positive/negative integer distribution and surface placement, with unit separate from primes. Ordinary fractional interpolation is a neutral reference, not a verdict about the four prime-ratio alternatives. A, B and the longitudinal roll are independent views/layers. The orientation model is a separate coordinate system; no single final 3D embedding is mandated. This is a consolidation recommendation, not a retrospective change to any earlier fork.

## 2. Exact original integer placement (S01–02, S09, S13–14, S17)

Let π(n) count positive primes ≤ n; the symbol π in angles is the usual circle constant. Put s_O(1)=0; for n≥2:

- if n is prime, s_O(n)=0;
- otherwise s_O(n)=(-1)^(π(n)+1).

Use lane -1 left, 0 center, +1 right. Thus 1,2,3 center; 4 left; 5 center; 6 right; 7 center; 8–10 left; 11 center; 12 right; 13 center; 14–16 left; 17 center; 18 right; 19 center; 20–22 left; 23 center. The two first primes occupy adjacent centered positions; the first nonempty composite block begins at 4.

For n>0 put flat F(+n)=(s_O(n),n) and F(-n)=(-s_O(n),n), retaining sign as an independent tag. The positive and negative planes are drawn separately. Negative equivalents of primes are prime elements in the ring of integers, associates of positive primes; by the usual positive-prime definition negative integers are not termed prime numbers. ±1 are units, neither prime nor composite.

**Original upright surface:** radius R>0, θ(n)=πs_O(n)/2. For ε∈{+1,-1},

    C(εn)=(ε R sin θ(n), ε R cos θ(n), n).

Positive and negative occupy antipodal positions at the same magnitude; a half-turn is numerical negation in this projection. The cylinder's two composite seams and prime ridges are occupied as designed. A separately chosen axial origin/scale does not change classification. No zero is inferred by a geometric midpoint.

**Longitudinal roll:** with A>d>0, M positive magnitudes per revolution, radius R,

    C_long(εn)=(ε(-A+d s_O(n)), R cos(2π(n-1)/M), R sin(2π(n-1)/M)).

Here negation is axial reflection; retain the unwrapped magnitude/turn. Midpoints of signed equivalent pairs are on a central circle; at fixed integral M there are M discrete positions. This is a consequence of the mapping, not a spiral or a discovered universal zero set. Chords can produce a regular polygon rather than a circle. Do not conflate the two roll directions or require both simultaneously.

**Exact control invariant:**

    B(N)=Σ_{n=1}^N (-1)^n s_O(n)
        =-[1+(-1)^(N+π(N))]/2 ∈ {-1,0}.

At a prime both N and π increase, leaving the parity unchanged; otherwise it flips and yields exactly the summand. Base N=1 gives 0. The same proof works for *any* integer gate sequence starting at ≥2, with unit centered, gate count G(n), and s(n)=(-1)^(G(n)+1) at nongates. Thus B is a gate-construction identity, not a prime-specific theorem. Negative mirrored B is -B. Shifted signed displacement has exact formula W_k(N)=(-1)^k[B(N+k)-B(k)]-B(N), within [-1,2]. This does not bound unweighted movements.

For same-sign addition n→n+k, D_k=s_O(n+k)-s_O(n); |D|=0 pure rotation in the longitudinal display, 1 one lane step, 2 opposite seams. For two composite endpoints, |D|=0 iff an even count of primes lies in (n,n+k]; otherwise 2. One centered endpoint gives 1. Prime gaps determine the displayed transitions. Total absolute quarter-turn count for N≥4 is 2π(N)-3-I_prime(N), encoding the original known gate sequence. These are display classifications, not algebraic laws for addition.

### Independent inverted integer layers

For p_j the jth prime (p_1=2), both alternatives center 1 and all composites:

- A: s_A(2)=-1; s_A(p_j)=(-1)^(j+1) for j≥2 (2,3 both left).
- B: s_B(p_j)=(-1)^j (2 left,3 right).
- Above 2 A and B are opposite on primes and equal at composites. O differs from each by magnitude one at every n≥2; all share 1. Negative signs invert as above. Source colors and category gradients can distinguish layers but confer no mathematical interactions.

Keep IDs O/A/B. Even equal geometric coordinates or equal oriented states do not identify their layer identities. Under *linear interpolation of the same upper integer mesh* O/A reunite at p+1/2, O/B at p-1/2, p≥3 prime; the reciprocally mirrored layout gives reciprocal contacts. These are static section results, not arithmetic trajectory coincidences.

## 3. Fractions everywhere; distinguish points, relationships and routes (S03–05, S11, S17–20)

For any integer n, rational positions in [n,n+1] have form n+k/d, d>0 and 0≤k≤d. Equivalently raw pair (nd+k,d)=(d-k)(n,1)+k(n+1,1), a weighted vector combination, not ordinary fraction addition. Fractions are dense in every interval, including negative intervals. A whole integer can also participate in fractional relationships: 3 is half of 6; this is a ratio 3/6, not a new value of 3. Interval position, absolute value, ratio between integer sites and context are different.

Neutral lane interpolation for r≥1, n=floor(r), t=r-n:

    L_X(r)=(1-t)s_X(n)+t s_X(n+1).

Baseline below 1 is centered (use s(0)=s(1)=0 as limiting controls; no initial zero placement). Exact rational equality merges ordinary numerical values (9/2=18/4), not necessarily orientations or well tags. In the original O line interpolation, adjacent lane changes are ≤1; denominator cap D yields 3+2 Σ_{d=2}^D φ_Euler(d) lateral values. Other fractional rules remain selectable and may differ at the same value.

### Prime-derived proper-fraction anchor registry

p_0=1 solely as a unit seed, p_1=2, p_2=3, …; ratio r_i=p_i/p_{i+1}. Preserve all:
- O1: all i≥0, including 1/2.
- O2: all i≥1, excludes seed.
- O3: even i≥0 (1/2,3/5,7/11,…).
- O4: odd i≥1 (2/3,5/7,11/13,…).

O3 and O4 partition O1. O2 = O1 minus seed. The even generating gap corresponds to original left composite side, odd to right, except empty early gaps and the explicitly nonprime seed. Reciprocal primes 1/p form a separate optional source; select ratio-only, reciprocal-only, or union; merge equal rational values but retain source tags. Ratios approach 1 but are not monotone in prime-index order; 1/p approaches 0 monotonically. Full ratio-chain products telescope to 1/p_m with seed, 2/p_m without. This is a ratio identity, not additional prime status for rational numbers.

**Original fractional variants (S05):** baseline and centered anchors; split anchors (genuine ratio families on inherited sides, other fractions and reciprocal anchors centered); alternating gates referenced immediately above 1/2 as left. These finite variants remain intact. Keep explicit cutoff and order. Surface wrap, coordinate chords, direct anchor chords are different maps. Opposite-seam chord through axis can superpose +q and -q for q≠0; it does not create numerical zero.

**Complementary fraction sections (S18–19):** G selected anchors center with ordinary side excursions; B selected anchors on boundary with ordinary points centered. This later B is distinct from old split layout and from integer layer B (use IDs frac-G, frac-B and int-B). B boundary signs may be by generating source-index or alternating numerical order; O3 ratios therefore all left under one policy but alternate under the other. G/B categorical rules are not continuous across the dense ordinary fractions. For a continuous display use a declared common mesh with each anchor and gap midpoint, interpolate controls, not every categorical point. On a half-gap of matching sign the two layers exchange 0 and ±1; complementary strictly monotone progress yields exactly one contact, one per anchor. With linear progress q*=(3a_i+a_neighbor)/4. Synthetic anchors obey it too; nonmonotone controls can produce several contacts. Never infer a new prime theorem from this count. Prime-index and numerical-value orderings are separately tagged. Native upper, reciprocal-mirror and translated cell (tile) scopes are proposals, not equal layouts.

Infinite anchors accumulate at endpoints. Exact full-amplitude boundary anchors approaching a centered unit cannot give a continuous limiting lane there. The optional lower taper 4r(1-r) preserves interior sign but changes amplitude; damping w(r)^β alone, w=2r/(1+r²), does not fix the unit discontinuity. Use explicit sampling/cutoff and taper flags. Do not choose a final anchor option by default.

## 4. Orientation extension and equality contract (S06–12, S17–19)

A full normalized oriented pair v=(a,b)∈C², nonzero, is identified only under positive real rescaling. Normalize by sqrt(|a|²+|b|²). For finite quotient q=a/b with b≠0, define phase t=arg(b)/(2π) mod 1:

    F(q,t)=exp(2πit)(q,1)/sqrt(1+|q|²).

All phases measured in turns unless angles explicitly marked radians. The ordinary quotient is unchanged by common phase. For the pole b=0, retain numerator phase; no ordinary quotient. Do not normalize the zero vector (0,0).

Always identify the level of comparison:
- **Numerical:** q=p, independent of phase or representation.
- **Full oriented state:** exact quotient and same phase modulo one; pole phase compared separately.
- **Display:** selected geometric coordinates may coincide without full or numerical equality.
- **Provenance:** layer, source tags, well ID, operation route and unwrapped turns can distinguish equal states; never infer route history solely from the endpoint.

Real q fibers and the pole comprise a Clifford torus in S³; all complex pairs comprise S³. The zero and pole fibers, and any two distinct complete quotient fibers, are Hopf-linked (absolute linking number one) in this normalized representation. This is standard geometry of the chosen extension. It is not a prime-specific knot or a proof that a twisted figure-eight silhouette is the final PDC. Distinct fibers are disjoint. Projection to old 3D cylinder can erase sign and phase information. Stage 18's simultaneous display uses θ=2π[t-h(r)-offset(q)] with h=1/[2(1+r)] and balanced offset 0 positive, 1/4 negative; then (εsinθ,εcosθ,r). Selected phases recover old sections but both signs' entire fibers project to the same circumference. Retain q,t separately.

### Zero in its full expression

- Z(0)=(0,1) raw, i.e. 0/1, and Z(1/2)=(0,-1), i.e. 0/(-1), both ordinary zero, distinct orientations. In finite (q,t) notation Z(δ)=(0,δ).
- P(0)=(1,0), P(1/2)=(-1,0): formal positive/negative pole directions 1/0 and -1/0. Division by zero remains undefined in ordinary arithmetic.
- Each zero and pole has an entire phase circle, including imaginary cardinal phases. Neither fiber is the raw origin. 0/0=(0,0) has no normalized direction or unique ratio. Scaling all pairs toward that origin does not define a limit for quotient independent of route.
- Raw swap S(a,b)=(b,a) exchanges zero and pole with matched orientation. Common phase half-turn (-a,-b) keeps numerical quotient; numerator or denominator flip negates it. Do not equate these with original display half-turn.

### Exact finite arithmetic (retained phase, NOT a replacement of ordinary arithmetic)

For A=(q,t), B=(p,u) finite:

| Operation | Numeric component | Retained phase mod 1 |
|---|---|---|
| Cross-add | q+p | t+u |
| Cross-subtract | q-p | t+u |
| Multiply | qp | t+u |
| True additive inverse of A | -q | -t |
| True multiplicative inverse of B (p≠0) | 1/p | -u |
| True divide (p≠0) | q/p | t-u |
| Raw swap S(B) (p≠0) | 1/p | u+arg(p)/(2π) |
| Raw divide (p≠0) | q/p | t+u+arg(p)/(2π) |

Representative polynomial operations are (ad+bc,bd), (ad-bc,bd), (ac,bd), raw division (ad,bc) for pairs (a,b),(c,d). These formulas may produce formal boundary directions in a separate symbolic experiment; all-zero output has no state. Ordinary pole arithmetic is not defined.

Add identity Z(0) (raw 0/1), multiply identity (1,0) in (q,t) notation (raw 1/1). Cross-subtract A-A=Z(2t); true additive inverse cancels to Z(0). Adding Z(δ) rotates phase at fixed q, chord distance 2|sin πδ| under normalized metric, the same at every finite q. No default region-specific pull. Distributing multiplication adds an extra multiplier phase to the distributed side; same quotient but not generally same state. + and × each are associative and commutative in the finite lift; the full state is not a ring or field with both. The ordinary quotient projection obeys ordinary arithmetic.

**Closure requirements:** if a single chosen phase c(q) is required to satisfy both c(q+p)=c(q)+c(p) and c(qp)=c(q)+c(p), multiplication by zero and addition force c(q)=0 (even positive-only via 2q). Nontrivial selected sections cannot be arithmetic-closed. A closed finite phase-fiber system including zero needs a common finite phase subgroup across all represented values, not varying allowed orientations by value. Centered rational-map seeds at unbounded primes generate cancellation phases 1/(p+1) and a dense subgroup; topological completion gives full circle. This density argument holds for unbounded nonprime gates too. Arithmetic closure is not automatically topological closure. Preserve actual output phase; explicit corrections or resets are separate actions.

### Balanced rotation and invariant orbit map

J_α(a,b)=(exp(-iα)a,exp(iα)b) for α in radians: quotient rotates by -2α, phase increases by α/(2π). J_(π/4) gives imaginary quarter-turn numeric progression, order eight on full state; J_(π/2) negates quotient, has constant normalized chord gap sqrt(2), returns numeric value after two steps and full state after four. Swap reverses J. Centered/gate-selected route orientation is a separate choice; no force.

χ=2ab, z=|a|²-|b|²; |χ|²+z²=1. χ,z constant along each balanced J orbit; raw swap reflects z. Product χ' = χ_Aχ_B/(1+z_Az_B), z'=(z_A+z_B)/(1+z_Az_B) where defined. Raw divide replaces denominator by 1-z_Az_B and z numerator by z_A-z_B; true divide conjugates χ_B. Addition does not descend to the orbit labels. Raw divide-multiply by B returns the numeric A but phase drifts by 2u+arg(p)/(2π)=arg(χ_B)/(2π); true inverse returns full state. A rational drift a/b in lowest terms gives period b, irrational drift no finite positive period. This orbit decomposition is distinct from the common-phase quotient fibers.

## 5. Three independent trajectory types and transport contract (S13–19)

Keep distribution sections (chosen layout controls), orientation fibers (available states at fixed q), and arithmetic pathways (specified paths) independent. Numerical crosses of an anchor, static section equality, synchronized arithmetic reunion, common full state, and alignment created by correction are different events. If studying log or linear interpolation, declare progress parameter, operand phase lift, log branch, and whether phases carry or reset. Endpoints alone do not define paths.

**Carried arithmetic path:** start (q,t), operand (p,u). With λ=ln|p|+iψ, exp(iψ)=p/|p| for p≠0, unwrapped u and progress x∈[0,1]:
- add/sub q±xp, phase t+xu;
- multiply q exp(xλ), phase t+xu;
- raw divide q exp(-xλ), phase t+x(u+ψ/(2π));
- true divide q exp(-xλ), phase t-xu.
The chosen winding controls intermediate states. Multiplication by zero can use a separately declared contracting path. Finite additive zero crossings may have different phases even for identical start/end states. True divide then multiply retraces on corresponding log paths; raw inverse loop can drift. For same progress and quotient path, equality of two affine carried phase paths occurs when d+x e is an integer (d initial difference, e increment difference); check matching numeric path as well. Linear-quotient progress is a separate control not mere reparameterization if phase remains linear in progress.

**Metric-horizontal baseline (Stage 19):** given a piecewise smooth quotient path in the finite chart and initial oriented state, use inherited Euclidean metric on normalized C² and remove vertical phase tangent. It minimizes instantaneous squared lift speed:

    dt = -Im(conj(q) dq)/(2π(1+|q|²)).

This is a named baseline, not forced ordinary arithmetic. It is reparameterization-invariant, reversible, unitary-covariant, and has constant phase on finite real paths. Coordinate changes near poles must use the normalized pair or another chart. The oriented real route (sin θ,cos θ) visits 0/1 → 1/0 → 0/(-1) → -1/0 → 0/1, two compactified real numeric laps for a full return. This is a formal compactified path, not division by zero. A real finite sign crossing and the route over the pole end at opposite orientations.

For q=r exp(iθ) a CCW full numeric revolution gives drift -r²/(1+r²) turns. For reduced r=a/b>0, exact period a²+b²; reciprocal same period, complementary drift. Odd prime divisors of a²+b² are 1 mod 4; factor 2 exactly once only if both a,b odd. This is a standard number-theoretic restriction and applies to all reduced rational radii, prime-selected or not. For real path loops no phase drift; for complex radial/angular loop 1→2→2i→i→1 drift -3/40 turns (-27°), inverse +27°, 40 circuits restore orientation. Actual path and chosen metric cause geometric memory. Do not attribute it to prime gates. Carry law has different endpoint behavior; calculate Z(t_arith-t_horizontal) if an actual inherited arithmetic endpoint is required. This is an explicit vertical correction, not evidence of naturally forced contact.

Separate optional phase couplings from baseline: h_r=1/[2(1+r)] or h_a=atan(1/r)/π, local lane shift L(r)w(r)^β/4 turns (β=0,1,2), ± branches and antipodes; reciprocal-local branch can use L(1/r) rather than average. Negative offset +1/4 in balanced examples differs from numerator-only negation in earlier stages. Specify it rather than infer it from display sign. Rational-map return periods and angular-map nonreturns are conditional on these selected phases. No prime-crossing local edge correction is mandatory. Stage 17 experimental edge perturbation produces phase memory by construction; all potential-difference corrections telescope and can be null controls.

## 6. Modular research extensions (S20–21 and final transport discussion)

**Tagged reciprocal well module.** An unordered pair of distinct integer sites (a,b), a<b, defines a contextual edge well W_ab, ratio a/b in one direction and b/a in the other. Fraction-valued wells and integer-valued junctions form an incidence graph; viewing via shared endpoints produces its line graph, not equivalent cycles. Ratios equal across different endpoint pairs (2/3=4/6) do not identify the wells. Ordinary interval subdivision is separate. All four ratio options and optional reciprocal star preserved. O3/O4 individually matchings; union is chain. Reciprocal spokes can create triangles through 1 (only if selected).

For integer reference phase c(n), an endpoint-derived factor from b→a is (a/b,c(a)-c(b)), exact recovery and reversible telescoping. Independently selected factor phases may give loop circulation; reverse true traversal negates it. This is a separate discrete connection, not metric-horizontal transport. Keep endpoint-derived control.

**Local chart at any real c.** Apply U_c=(1,-c;c,1)/sqrt(1+c²) to pair. Local coordinate z=(q-c)/(1+cq); local zero is global q=c, local formal pole global q=-1/c (global pole if c=0). U is unitary; transition maps compose without memory if mere chart changes. Keep global zero and local reference origins distinct. No mandatory well depth, pull, metric gluing or connection topology. Inverting the roles gives integer wells for fractions and fraction wells for integers.

**Dual binary mask module.** Each well may store independently tagged 2×2 center and boundary masks, 4 bits each, 16 per layer, 256 combined. Store or act, not both implicitly. Ordinary matrix action on (a,b) (not mod 2) followed by positive normalization when nonzero. Rank 0 annihilates (undefined direction), rank 1 collapses quotient to an image direction, rank 2 reversible. Parallel action keeps both outputs with shared relative scale; serial chooses order explicitly. Do not automatically recombine, impose complement/disjoint constraints, normalize channels independently, or equate entry rotation with numerical rotation. Optional Gaussian-unit phases and rational/complex shear operators remain separate. Exact results and caveats in S21. No prime-dependent mask assignment or physical coupling established.

**Unimplemented post-S21 routing idea:** distinguish additive displacement and multiplicative factor channels rather than treat a line as a unique operation. From 2 to 5, +3 or ×(5/2) both work ordinarily; multiplication by a positive integer alone cannot reach 5 from 2. If staying in integer-only steps, 2→10→5 (×5 then ÷2) uses a different intermediate; true reverse returns. Such paths may retain tags or phases but do not alter numerical equality. Wells could select or mediate channels; no rule is committed about which gates to enter, whether a well has one operation type, or whether the route must physically pass through a well. No new stage is opened here.

## 7. Acceptance criteria for future forks

- Original examples and signed mirror exact; negatives and units classified properly. Verify generic-gate identity, avoid citing it as prime-specific.
- Preserve independent previous geometry, all four fraction options, reciprocal source tags, fraction orientations, and original/alternative layer identity. Explicitly distinguish categorical points, curves and projections.
- Every finite operation projects to its ordinary arithmetic result, including cancellation. Distinguish raw and true inverses and cross-subtraction. No assigned quotient for b=0 or 0/0.
- No implicit phase snap, correction, gate coupling, matrix action or well identity merge. Record chosen metric/transport, winding, phase convention and parameters. Compare exact endpoint and phase, not screen distance alone.
- Use control gates, alternative anchor meshes, path reversal, no-lane and true-inverse baselines. Report finite tests with scope. A prime-specific claim must survive appropriate nonprime controls and have a reason beyond the sieve supplying the classification.
- Save each new study separately, cite this freeze and the relevant source stage, log explicit differences, proofs, computation commands/results, controls and limitations. Preserve all historic artifacts as read-only.

## 8. Freeze decision

Hold: original distribution rule, ordinary arithmetic, independent layers, fraction density and anchors as configurable research inputs, oriented-pair representation and boundary distinctions, carried arithmetic contract, no-go/closure theorems, and named horizontal reference transport.

Preserve but do not promote to compulsory structure: all prior alternative roll directions, lower layouts, damping, winding and phase-section conventions, prime-controlled corrections, trajectory/mesh experiments, reciprocal well network, local coordinate charts, center/boundary masks and matrix actions, selected repeated arithmetic cycles. The audit validates definitions and conditional results, not an integrated unique physical geometry.

Open questions deliberately parked: simultaneous full faithful display; final silhouette and twisted/gapped topology; actual well-site gluing and allowed channels; selection of anchor policy; gate-specific connection versus controls; coupling to other dynamics. The next direction starts as an independent fork from this state only when requested. No previous work changed and no extra mathematical model selected by fiat.
