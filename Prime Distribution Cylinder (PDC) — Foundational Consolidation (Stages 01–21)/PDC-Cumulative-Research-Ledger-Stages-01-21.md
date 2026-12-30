# Prime Distribution Cylinder — cumulative research ledger
## Stages 01–21 | 28 December 2026 | Consolidated audit, v1.0
Joshua Elfers — independent freeze record. This ledger is not a replacement for any stage's original document, data, implementation, or archive. The companion foundational specification is the current recommended minimum contract.

## Audit scope and evidence discipline

All 21 stages were located. The six native source documents (S01–06) were read from Drive, and all 18 historical ZIPs (S02, S05–21) matched their current Google Drive SHA-256 and MD5 values. Every ZIP was opened and passed CRC validation; 381 archived non-directory member files were hashed. All 18 archive README records and the native texts are the basis of the chronology. Verification summaries and exact original reproducibility instructions are preserved in the audit package; the full raw datasets/code remain in the original archives. S01's original segmented-sieve C++ code is in the original Google Doc. S03/S04 report their computations in native documents with method descriptions, rather than standalone identified archives. Original source files were opened read-only. No historical file was rewritten.

Evidence codes used throughout:
- **E**: exact algebraic identity, proof, or general established mathematics, explicitly conditional if it depends on our choices.
- **C**: finite recorded computation, with sample scope; the current audit verifies source integrity and reviews the record, not a full independent re-execution of every historical run.
- **V**: display/geometry experiment or choice; computed geometry does not establish arithmetic identity.
- **H**: hypothesis or unchosen extension; not promoted to a validated universal statement.
- **N**: negative result, obstruction or control limiting interpretation.
- **R**: retained model convention, not a natural law.

Each record below identifies inputs, substantive results, limitations, disposition and successors. Archive links and source snapshot names are in the appended repository index. Counts are setting-labeled and may include overlap, not a count of statistically independent discoveries. A proof and its finite verification are not two independent mathematical discoveries. Historical timing is a recorded run measurement, not today's benchmark. Current bounded independent checks are separate from original counts; see audit/contract-checks.json. All source-specific wording is reconciled against the later foundations stages.

## Chronological ledger

### S01 — Original Prime Distribution Cylinder

**Source:** native original document. **Inputs:** user's first flat sketch, signed mirror and half-cylinder concept. **Rules (R):** 1 and positive primes centered; blocks of composites alternate left then right; s(n)=(-1)^(π(n)+1) at composite n. Negative lanes invert; ±n share axial magnitude and antipodal transverse coordinates on the joined cylinder. Units are not primes; negative primes are signed equivalents / prime elements of Z.

**E:** parity-weighted prefix B(N)=Σ(-1)^n s(n)=-(1+(-1)^(N+π(N)))/2∈{-1,0}; negative B is -B; combined seam populations exactly balance by pairing. **C:** direct segmented sieve through 1,000,000,000 reports 50,847,534 primes, largest 999,999,937; left/right 474,494,049 / 474,658,416; B=0 at 500,000,001 prefixes, B=-1 at 499,999,999; zero invariant/closed-form violations. Raw population imbalance +164,367; combined seams each 949,152,465. Runtime reported 3.622 s. **V:** physical negation is 180° rotation in original upright model; projection without sign tags loses seam information.

**Disposition:** retain as immutable baseline O. **Correction:** S17 proves the invariant for arbitrary gate sequences; it is not evidence of unique prime balance. No fraction, zero or connecting lines in S01. S02 changes the roll, not lanes; S03 adds ordinary fractions; S13 provides inverse layouts.

### S02 — Longitudinal rotation and displacement

**Sources:** native Doc and archive. **Inherited:** S01 placement. **R/V:** magnitude becomes circumferential angle 2π(n-1)/M, sign bands adjacent axially, C(εn)=(ε(-A+d s(n)),Rcosθ,Rsinθ); A>d. Negation is axial reflection. Define D_k=s(n+k)-s(n), classes |D|=0/1/2. **E:** composite endpoints remain on same lane iff even crossed prime count; one centered endpoint makes one step. W_k(N)=(-1)^k[B(N+k)-B(k)]-B(N), bounded -1…2. Fixed-radius pair midpoint (0,Rcosθ,Rsinθ) repeats in M discrete locations, not spiral; geometric midpoint ≠ arithmetic zero.

**C:** 136 shifts over 10m starts (1.36bn transitions); 49,995,000 ordered positive sums result≤10,000 (protocols overlap). Exhaustive pure/single/double: 20,000,700 /10,787,100 /19,207,200. k=1 pure 86.708%; k=23 pure 43.77937%, single 13.29151%, double 42.92912%; k=1m pure 44.573%. All fixed-shift W identities passed. Four midpoint period/radius tests through 1m magnitudes, radii within roundoff. At display A=76,d=47 separations 246/152/58; circle location independent of lanes.

**N:** no asymptotic assertion from scanned rates; prime-pair residue patterns are expected arithmetic constraints. **Disposition:** retain as independent view and displacement diagnostics. S05 adds fraction polygon midpoint comparison; S17 generic gate explanation also covers inherited W.

### S03 — Positive flat fraction extension

**Source:** native Doc. **R:** positive rational q=n+t, n=floor(q), t∈[0,1); L(q)=(1-t)s(n)+t s(n+1). Limiting s(0)=0, zero not plotted. Equivalent fractions coincide numerically. **E:** ordinary lane changes 0 or 1 between adjacent O integer anchors, never opposite seams consecutively. Denominator cap D gives 3+2Σφ(d), d=2…D lateral coordinates (5,9,13 for 2,3,4). Examples 7/2,9/2 left-half; 11/2,13/2 right-half; 5/2 centered; 17/2,19/2 left.

**C:** exact rational enumeration 450,000 distinct noninteger reduced fraction positions with denominator cap 12 across 10,000 unit intervals; lane enclosure and integer anchor preservation passed. **H:** surface vs interior chord bends intentionally unresolved. **Disposition:** neutral reference interpolation, not forced fraction-prime placement. Later S04–05 add anchors, S11 generalizes weighted pair construction to every interval, S18 separates categorical points from continuous sections.

### S04 — Four prime-ratio anchor options

**Source:** native Doc. **R:** p_0=1 optional unit seed, p_1=2. ratios r_i=p_i/p_{i+1}. O1 all indices; O2 i≥1; O3 even including seed; O4 odd. **E:** odd nonempty gap = right, even = left, following O. Ratio records normalized gap 1-(p_next-p)/p_next. O3∪O4=O1 disjoint; product of chain with seed 1/p_m, without 2/p_m. Ratios tend to 1 (PNT), reciprocal chain products to 0, distinct genuine ratios. Ordering by prime index vs magnitude not equivalent.

**C:** sieve to 10m, 664,579 primes, last 9,999,991; 664,578 pairs (664,577 nonempty gaps), each genuine parity family 332,289, zero side mismatches. 664,455 ratios ≥.99, 653,474 ≥.9999; increases 342,828, decreases 321,749 with no ties. Minimum genuine 3/5, max 9,999,971/9,999,973. Similar means .9999772121/.9999779127. First 1,000 genuine pairs telescope 2/7927, including seed 1/7927.

**N:** no substantive demonstrated parity-family statistical difference. **Disposition:** keep all four and separate reciprocal source; never classify ordinary rationals as primes. S05 tests geometry, S17 continuity, S18 ordering and inversion, S20 graph incidence.

### S05 — All-variant geometry of fractions

**Sources:** native Doc and archive. **R/V:** all four options, ratio/reciprocal/both sources; proper fraction layouts baseline, centered, split, alternating gates (left immediately above 1/2 reference). Above 1 unchanged. Four display stages S03 flat, upright positive, joined signed, longitudinal. Surface, coordinate chords, anchor chords (gate midpoint controls for side excursions). Equal rational anchors merged, tags may remain. Finite cutoff explicit.

**C:** first 32 primes, cap D=24, through magnitude 12, M=23, 370 labeled settings; 1,294,176 signed coordinates, 4,440 integer anchors, 485,316 symmetries, 9,324 selected anchor checks, 900 gate alternations, all passed. 3,984 exact axis-contact tests. Option1 both-source K=32 sample 225 distinct proper-fraction values; anchor-chord strictly internal 0 centered /50 split /159 gates, surface and coordinate chord 0. Exact opposite-seam midpoint 43/66 between 7/11 and 2/3. Option1/2 both-source contact counts at K=8,32,128,1024 are 3,14,56,524; O3/4 none in split layout. Longitudinal fractional midpoint polygons min radius cos(π/M), M=2,6,12,23,97 checked.

**N:** +43/66 and -43/66 coincide in that projection but remain different nonzero values; no arithmetic zero. Gate cutoff may change assigned side. **Disposition:** preserve all as separate configurable geometry. S18 introduces a genuinely complementary B boundary rule (not identical to split); S19 tests contact robustness. Browser UI mocked, not live-verified.

### S06 — Zero and oriented fractions

**Sources:** native Doc and archive. **R:** ordered raw pair (a,b) mod positive scaling, real signs retained; 0/1 and 0/(-1) distinct rays of ordinary zero; ±1/0 formal pole directions; 0/0 singular origin. Circle/diamond/square normalizations preserve directions but not forced shape. **E:** prime magnitude branches approach four boundary directions, angle arctan(1/p); applies to any increasing magnitudes. Compactification h(r)=r/(1+r) or 2atan(r)/π, h(r)+h(1/r)=1. Raw swap exchanges matched zero and pole; numerator/denominator negations each change quotient sign; common antipode preserves quotient. Quarter-turn on real pair sends q→-1/q, not q→iq. Cross-add numerator vs denominator cancellation returns different zero orientations; adding 0/(-1) twice restores oriented state. Distributivity fails as an oriented equality (ordinary quotient agrees).

**C:** 664,579 primes ≤10m, 7,974,948 normalized positions, 2,658,316 compact height checks; 608,928 distinct oriented rays in nonzero pairs of components ±500 (304,464 projective classes); 267,912 paired finite arithmetic/rescale checks; 14 S05 contact values each canceled both ways. **N:** division by zero not numerical; Z*P, P+P formal 0/0 failures. **Disposition:** retain oriented boundary distinction, not extra numbers; S07 clarifies arithmetic, graph continuity, S08 complex lifts. Reported UI only mocked.

### S07 — Zero unification and regional arithmetic

**Source:** archive, inherited S06. **E:** finite real state (q,denominator sign); add/cross-sub/multiply signs multiply, raw reciprocal flips sheet exactly for negative q, unlike true inverse. Distributed expression gains factor b over non-distributed raw pair; same quotient, orientation differs iff multiplier denominator negative. Real positive/negative arcs have different zero/pole adjacencies: negative-only real oriented path from Z- to P- cannot continuously exist on the real pair circle. Earlier signed magnitude compactification remains a projection, not that lift.

**C:** 366 finite rays, 49,027,896 distributivity triples, 24,513,948 orientation mismatches, zero numerical mismatches; 535,092 binary checks. Both components complex resolves the sheet obstruction, full normalized S³, phase circles zero/pole; 373,248 bounded Gaussian triples, 326,592 orientation discrepancies, zero quotient differences. Two negative strands exp(±iθ(r))(-r,1)/√(1+r²), θ=π(1-h(r)), connect Z- to P-, preserve negative quotient and swap on reciprocity. 10,001 samples each map, max residual <9e-16.

**N/H:** real denominator alone cannot continuously extend raw reciprocity across nonzero complex numbers; strand endpoints are a choice, raw swap at -1 cannot fix a single oriented point. **Disposition:** retain real and expanded complex state; S08 analyzes torus/closure; S11 adds balanced sign route.

### S08 — Complex orientation and two-strand construction

**Source:** archive. **R/E:** preserve old layout independently, finite q plus denominator phase. Real values/pole locus in normalized C² is Clifford torus via u=(b+ia)/√2,v=(b-ia)/√2; full complex S³. Zero/pole disjoint circles linked once (standard Hopf link); projected ring torus, not original cylinder. Two negative strands form a simple loop; winding (-1,-1), length minimum π√5/2 under negative-only metric constraint (angular map attained, rational length ≈3.52428 vs minimum 3.51241). Closure under raw reciprocal and numerator negation generates eight branches (4 per sign), K4,4 graph, 16 edges, cycle rank 9. With k=tan(phase/2), addition/multiplication of phase uses projective (ut+vs:vt-us). Not a new quotient value.

**C:** 1,375,062 original coordinates retained, 8,250,372 orientation checks, 161,202 torus points, 100,001 zero and pole points each, 200,001 per strand; 1,679,616 exact projective rotation comparisons. 240,979,052 bounded arithmetic operations over 7,762 states/1,295 rational values, ≈11.27% staying in chosen sections, not universal. 39,895 reduced positive rational magnitudes≤256 yielded 132,936 distinct cancellation-zero phases, max sampled gap ≈0.448°. **E:** continuous values generate full zero phase, rational values dense in it; full fibers support arithmetic outputs. **N:** selected branches insufficient; don't equate physical negation and common phase. **Disposition:** retain pair-space geometry, not projected knot; S17 formalizes closure, S18 projection noninjectivity.

### S09 — Prime-controlled complex orientation coupling

**Source:** archive. **Inherited:** S01 s, S08 phases. **E:** absolute quarter-turn count T(N)=2π(N)-3-I_prime(N) for N≥4; signed quarters telescope to s(N). **C:** 100m integers, π=5,761,455, T=11,522,907, zero violations. **R:** phase shift Lβ=(π/2)s(max(r,1/r))w(r)^β in radians, w=2r/(1+r²), β=0,1,2; uncoupled control. Local lanes by linear interpolation. This choice couples existing gate traffic to orientation without changing layout.

**E:** raw coupling has no single limiting endpoint, damped β>0 preserves endpoints/link winding. Gap variation π w(p+1)^β for β=0,1,2; accumulated length diverges β≤1 and converges β>1 for endpoint-convergent β>0, by reciprocal prime sum comparisons. **C:** variation/π to 100m 5,761,453 /4.977627813 /0.496315044. Complementary +r/-r phase cancellation gives 2L: raw centered vs composite distinguishes 0/1 vs 0/(-1), damping retains signed lane at finite r. 8m integer/map/mode cancellations. Inverse negative-phase convention can erase signal; antipodal offset reverses labels, so not intrinsic test. 100m sums and products each over operands 1..10k: direct lane-phase matches 13,566,323 sums and 10,796,707 products; nonclosure exact. 3,352 local reciprocal mismatches in 7,589 fractional tests. 

**Disposition:** preserve conditional coupling and damping variations; no default. S10 retains both complementary local lanes rather than averaging. S17 generic-gate controls, S19 no drift on real horizontal paths. Primes do determine gate rotation input, not universal rotation law.

### S10 — Infinity link and reciprocal branches

**Source:** archive. **R/V:** positive and negative two-strand loops Cσ=exp(iεθ)(σ sin t,cos t). With zero relative phase offset, loops touch at shared zero; offset π moves contact to pole; other phase offsets give disjoint two-component link, |link|=1 by deformation to Hopf fibers. Unshifted union wedge of circles (figure-eight topology, not a single knot). **C:** 42 crossing-count tests (2 height maps,7 offsets,3 views,3,200 segments each) all |link|1. 

**E:** equal-magnitude numerator sign and denominator sign reversal distances d_N=2r/√(1+r²), d_D=2/√(1+r²), squared sum 4, exchange under reciprocity. Twin gap 2 sinθ; angular only =d_N d_D=2w. 8m paired tests; <1.8e-15 residual. Tangent line acute angle at common zero 53.13° angular, 35.31° rational absent coupling; β=1 lacks a unique limiting tangent, β=2 retains it. Nearest-point scans over both branches depend on offsets/maps, not universal attraction.

**R/C:** complementary phases θ+(π/2)w^β ell(r) and -θ+(π/2)w^β ell(1/r) preserve both lanes through swap; 45,534 cases across 222 settings. Raw rational twins at 1/3 and 3 in O1/O3 ratio gates; not all continuous variants. **N:** no chosen final knot or pull; no linking number at contact itself. **Disposition:** preserve loop/link experiments, S11 noncoincident junctions, S17–19 clarify projections/transport.

### S11 — Regional junctions, balanced reciprocity and imaginary pathways

**Source:** archive. **E/R:** Z and pole distinct full fibers, 0/0 excluded despite all directions scaling toward it. Balanced J_α=(e^-iα a,e^iα b) rotates quotient -2α; J_(π/2) negates q, chord distance √2 independent of magnitude, order four on full state, swap reverses action. Only equal/opposite quarter-turns give uniform negation distance among fixed component phase rotations. J_(±π/4) passes through ∓iq. In torus coordinates departure from real locus = -ε w(r) sin(2α). Four distinct cardinal zero/pole endpoints; four balanced loops with two components, 12 vertices/16 edges/rank6; adding zero circle makes connected rank9, pole circle adds rank to13. Not forced contact.

**R:** optionally choose imaginary route with τ=sign(s(r)) above 1 and inverted at reciprocal r<1, both at center. Fixed J cancellation gives quarter-turn shifted lane phase; 12m integer/reciprocal checks. Fractions n+k/d as weighted raw pairs on EVERY interval; exact 11,230 reduced magnitudes a/b≥1, a,b≤192. **C:** 37 finite fractional layouts×two controls×three β, 2,493,060 rational contact tests; six nonunit *setting occurrences* (at 3/1 and 1/3 or 2/1 and 1/2), no additional nonunit contact in tested β=2. Angular rational-lane correction cannot yield nonunit rational contacts (root of unity in Q(i) argument). 56 prior-axis-contact occurrences still projections. Discrete lane sum cancellation reference 190,134, 1,614 nonzero opposite-lane cases; continuous controls 139,974, two such. Full zero orientation may conceal information; not total path memory.

**Disposition:** retain J and exact fraction relationship; route selections and finite contacts remain optional. S12 develops invariant sphere and return periods.

### S12 — Arithmetic pathways, reciprocal orbit invariant and return periods

**Source:** archive. **E:** balanced rotations compose additively for × and subtractively for genuine/raw division; common-turn +/cross-sub requires extra zero-phase correction. Exact J orbit labels χ=2ab, z=|a|²-|b|², |χ|²+z²=1; orbit completeness and distinct fibers linked. S reflects z; reciprocal within same J orbit iff r=1. Minimum reciprocal orbit chord gap √(2-2|χ|). Multiplication and both divisions descend to χ,z with rational denominator 1±z_Az_B; +/− need relative direction, do not descend. Raw loop phase drift h=χ_B/|χ_B|, independent of balanced position; true inverse no drift.

**C:** 11,842,768 Gaussian-integer rotation/arithmetic checks; 2m continuous state geometry cases; one million continuous complex sample pairs. **E:** rational phase f=±1/(1+r)+s(r)w(r)^β/2, exact minimal raw-loop period reduced denominator. Centered reduced r=a/b gives a+b, centered integer n gives n+1. For displaced integer n, β=0: 2(n+1) even, (n+1)/2 for n≡1 mod4, n+1 for n≡3 mod4. β≥1: (n+1)(n²+1)^β divided by 1, 2^(β+1), 2^β respectively. Angular phase nonunit rational magnitudes have no finite period for rational correction (Q(i) root-of-unity proof); dense circle orbit. 3m integer period calculations through 1m, 6m branch checks; 33,690 bounded rational cases. 2,493,060 local branch period comparisons, 4,986,120 reciprocal checks; p=5 upper plus gives period6, local complementary gives 3/39/507 in a ratio-gate example. 

**N:** long periods computed by gcd, not iterated. No prime-specific period; local lane alters it (S13 inversion). 4,096 formal boundary operation cases include 96 singular outputs, not evaluations of 0/0. **Disposition:** retain exact conditional phase arithmetic and orbit formulas.

### S13 — Actual connecting paths and prime-only traffic alternatives

**Source:** archive. **R:** A primes on flanks 2,3 left then alternating; B 2 left 3 right then alternating; composites/1 center. **E:** signed lane sums A=-1/-2, B=-1/0 at odd/even prime count, sum -2 for N≥2. Original absolute turn formula updated A=2π-2-I (N≥3), B=2π-I (N≥2). 1m sieve O left/center/right 458,755/78,499/462,746; A 39,250/921,502/39,248, B 39,249/921,502/39,249. 9m setting-labeled period cases; long damped periods transferred to primes; A/B integer periods identical, fractional differences between 2 and 3 owing to early adjacent primes.

**R/E:** explicit partial-operand paths for +,-,×,raw/true ÷ (see spec). Raw divide-multiply matched location gap 2|sin((1-t)γ/2)|, γ=arg p+2 operand phase; true retraces. On χ,z sphere log magnitude and χ phase linear in progress: circle if scale unchanged, meridian if no unwrapped turn, winding loxodrome if both change (continued time). Additive interiors can reach zero with differing orientations for distinct full-turn operand lifts; e.g. 2→-2 via adding -4 at half progress, antipodal zero phases for one extra winding. 

**C:** 165,024 exact interior-zero path cases; 184,320 endpoint tests over 64 integers, three models, β 0–2 and five operations; only 63 of 183,744 nonzero endpoints on chosen branch set; 576 zero outcomes. 39,600,576 numeric path checks, max residual <1.8e-14. **N:** paths are choices, no forced snap. **Disposition:** retain separate algebra vs trajectories. S14 overlay, S15 exact contact formulas.

### S14 — Independent shared-space overlay

**Source:** archive. **R:** O blue, A amber, B violet with independent category gradients and identity; no interlayer coupling. **E:** O/A and O/B differ by one lane for each n≥2: same-height base chord √2 (unit radius). Linear upper interpolation contacts O/A=p+1/2, O/B=p-1/2, p≥3; reciprocal variants 2/(2p±1). A/B share composites, 1,2; opposite-sign A/B projection collisions at primes≥3 are numerical inequalities. At equal q, same phase only when lift agrees; raw union phase sets may coincide even when base positions differ.

**E/N:** contact sets with reciprocal/unit controls have nonunit 2-adic valuations ±1; product/division closure restricted to unit operand/result; no two members add/subtract to another member in each specified family. Phase offset δ between layers yields exact interchange defect δ(a)+δ(b)-δ(result), with true division minus δ(b), not automatic commuting. **C:** all intervals through 10m, 414,720 operation comparisons, 532,512 contact arithmetic tests passed; mock UI not live browser. **Disposition:** retain independent overlays and algebraic contact distinction, S15 dynamic path comparison.

### S15 — Independent arithmetic pathways and exact reunions

**Source:** archive. **E:** same progress, matching quotient path, affine phase diff d+t e (raw negative factor adds route difference k; true division -e). Solve exact rational integer-crossings; where negative paths wind oppositely, quotients meet at endpoints only. Damped positive integer direct reunions require A_operand>B_operand and appropriate relative sign; t=(w(A)/w(B))^β. Example O/A for 7,4 β=1, reunion t=119/200, true divide no reunion; 7/3 true t=7/15 and loop t=7/30,23/30. O/A/B 7,5 triple t=91/125, β2 square. This is conditional synchronized reunion under specified phase progress, not coupling.

**C:** 2,179,548 pair comparisons (186 signed operands,7 operations,3 layer pairs,3 β): 223,356 entire trajectories equal, 222,278 isolated interior contacts with differing endpoints, 490,796 endpoint-only, 1,243,118 none. 396,180 different quotient routes. 157,356 numeric-zero comparisons, 140,864 differing phases /16,492 same. 210,000 triple settings 29,245 isolated interior triple reunions; 8,452 inherited JS checks and 80 imaginary checks. 
**N:** synchronized-only census; distinct layers even at same state. **Disposition:** keep as analysis technique, S16 cycles; S18–19 warn actual section intersections depend on path progress.

### S16 — Repeated arithmetic cycles (Collatz, cosine, φ, π)

**Source:** archive. **R:** carry phase between steps, fixed canonical operands, no reset; Collatz odd step split multiply3 then add1. On 1→4→2→1, relative phase periods O/A/B =4,20,100 laps β=0,1,2 both division modes; A/B periods 2,10,50. Rational-map full-state triple returns 24,120,600; angular map absolute return impossible by irrational-angle proof despite relative reunions. **C:** 100k seeds all reached 1, longest 350 steps at 77,031, max intermediate 1,570,824,736. 600k seed/setting membership comparisons. β0 exact relative reunion eligibility at q=1: 49,766 yes/50,234 no (parity condition on even steps and lane class); β1/2 true only 1,2; raw 1 only. Denominator obstruction: for damped seeds in bound only 1,2,3,7 survive necessary factor criterion, exact check excludes 3,7. Not a classification beyond cutoff or Collatz conjecture proof.

**E/C:** cosine projection can falsely identify opposite phases; documented laps 1,3 at β0, 5,15 at β1, 25,75 at β2. Constant b=cos(π/3)=1/2 experiment is NOT iteration cos(x): raw relative period 2,5,25. Golden ratio multiplier raw drift irrational, no finite positive reunion O/A/B (A/B aligned). Pi β0 B/O period2, other pairs irrational; β1/2 all pair drifts irrational, relative vector rationally independent with 1; 10k near-return scan only numerical. True inverse loop restores all immediately for any positive multiplier. **Disposition:** park externally imposed dynamics, no RCD or other project changes. Revisit only as probes of a frozen transport.

### S17 — Foundations and arithmetic compatibility

**Source:** archive. **E:** clarify numerical/full-state/visual/path equality. Full finite phase addition and multiplication separately commutative/associative; genuine add inverse (-q,-t), cross-subtraction different by Z(2u); quotient projection ordinary arithmetic. Single-section +,* closure forces c(q)=0; finite phase fibers must be common subgroup if closed; unbounded centered rational seeds generate dense circle closure (prime seeds not unique), angular centered p=2 sufficient irrational phase. LCM of p+1 finite subgroup size through ≤100 =862,657,598,880, through ≤1000 98 digits, ≤10000 841 digits. 158,425 exact algebra tests and 11,344 JS tests.

**CRITICAL N/E:** invariant B and shifted bounds apply to *any* gate set with count G. 42 arrays incl 12 parity-slot shuffles,12 matched random,12 odd-only, periodic, no lane, direct alternating, A/B/O; 38 obey gate rule, 1,167,360 exact prefix checks, zero violations. Direct nongate alternation violates boundedness. **R:** carry/reset/endpoint-potential controls return in true closed product rectangle; optional reversible local correction E_a=(a-1)/(a+1)(W(q)+W(qa))/8 turns, W=s w^β. Holonomy formula H=[(k(a)-k(b))(W(n)-W(nab))+(k(a)+k(b))(W(na)-W(nb))]/8. β0 exact no-return iff at least one opposite-corner lane differs. 1→2→6→3→1 H=1/48, reverse -1/48. 806,400 loop comparisons, O undamped 81.808% nonreturn within matched odd/gap-shuffle range; no-lane0; A/B composites 0, primes 100%, owing to imposed composite closure. Not prime-specific transport evidence.

**E/N:** local lanes and reciprocal upper can differ; paired sections retain both. 111 layouts/cutoffs, 38,811 mismatch of 81,627 points; 21,828 nonzero lower hidden when upper centered. Full-amplitude anchors accumulating at 1 incompatible with continuous centered unit; optional 4r(1-r) taper changes amplitudes. Uniform Z correction gap depends only on delta, not region. **Disposition:** central logical audit; foundational closure and controls accepted, edge correction/taper experimental. S18–19 adopt split trajectory controls. 

### S18 — Complementary fractional trajectories (all options, both orientations)

**Source:** archive. **R:** three independent paths: distribution sections, full orientation fibers, arithmetic trajectories. G center anchors/boundary ordinary, B boundary anchors/center ordinary; two sign policies source-index and sorted. Native/mirror/tile scopes; dense categorical fractions cannot be exact continuous section through every point. Common mesh anchors and intervening midpoint controls. **E:** exactly one interior contact per anchor for common linear mesh: q*=(3a_i+a_neighbor)/4 matching-side half-gap. **C:** 18,792 contacts/18,792 anchors across 72 configurations K=32,128,512, O1–4 and sources. K512 O1 prime-index ordering 267 increases/244 decreases,342 reversals, max173 overlapping open intervals; reciprocal chain monotone. Anchor-only B chords may hit axis; common mesh no axis contacts in all72. Noninjective cylinder projection of full ±r fibers same circumference, despite q distinct. 1,354,752 reciprocal phase checks and 10,800 projection checks passed.

**C:** 24 settings K16, 748 paths each =17,952 paired comparisons. 1,246 isolated arithmetic reunions,32 whole path matches,3,600 same end incl whole. 3,264 individual section-root paths: 7,720 G and 6,216 B interior hits. 113,054 interior numerical crossings of shared G/B distribution contact values; 2 natural G shared-phase hits (signed mirrors), zero B, zero both. Example G from 1/3 multiply2 with linear quotient progression meets section at 1/2, t=1/2, phase5/24. **N:** linear vs log distinct intermediate phases, not equivalent reparameterization. **Disposition:** keep three trajectory classes. S19 tests robustness and withdraws invariance of two natural hits.

### S19 — Stable geometry and arithmetic transport

**Source:** archive. **E/N:** one contact per anchor generalizes from linear to complementary strictly monotone common mesh, independent of primes. 72 prime configurations,24 synthetic (uniform/random/quadratic); 18,792 prime and5,160 synthetic anchor occurrences, 25 interpolator pairings, 598,800 conditional contacts certified by theorem/root brackets. Nonmonotone example gives three contacts 1/6,3/8,5/8. Replayed 113,054 S18 numerical crossings; 24,028 multiplicative/division log candidates, no rational progress, hence zero natural shared section hits. Two linear G hits vanish. 34,368 nonzero alignment defects,90 naturally aligned endpoints. This is correction to robustness, not contradiction of S18 fixed model.

**R/E:** metric-horizontal lift dt=-Im(conj(q)dq)/(2π(1+|q|²)); reversible, reparameterization-invariant, unitary covariance conditional on chosen metric. Real finite paths constant phase; compactified real route double-lap, four 0/±1 and ±1/0 landmarks. Radius r=a/b reduced exact period a²+b², reciprocal same. Odd prime period factors ≡1 mod4, 2 once if a,b odd. Complex radial-angular rectangle H=-τ[(rs)²/(1+(rs)²)-r²/(1+r²)]; 1→2→2i→i→1 -3/40 turn, reverse +3/40. Standard curvature connection, not ordinary arithmetic imposed. 
**C:** 39,895 rational radii ≤256 components, 1m integer radii,9,396 anchor occurrences,13,440 real rectangles all return; 28 numerical circles/45 rectangles with numerical errors ≈7e-8 turns; 19,864 reference-phase transformations,1,200 arithmetic endpoint correction checks. **N:** no automatic prime turns on real horizontal paths; correct to inherited arithmetic endpoints explicitly. **Disposition:** retain as named baseline, not unique law. Key incorporation gate for foundation, S20–21 modular extensions.

### S20 — Reciprocal wells and dual junctions

**Source:** archive. **R/E:** tagged pair (a,b) with a<b becomes fraction well label a/b, reverse b/a. Well and integer types in incidence graph; line graph adjacency at shared integer not new arithmetic cycles. Equivalent ratios may be different endpoint contexts (2/3 vs4/6). O1 chain, O2 chain excluding seed, O3/4 separate disjoint matchings whose union reconnects; reciprocal-prime star links via1 only when selected. Union triangles independent cycles. 60 graph settings incl K=4096,66,844 anchor/well matches; O1/O2/O3/O4 ratio+star independent cycles 4095/4095/2047/2048. Star alone has 8,386,560 pairwise well adjacencies, zero original graph cycles.

**E:** endpoint-derived factor (a/b,c(a)-c(b)) telescopes numerical and phase; true reverse exact. Independent fractional factors can differ; modular zero adjustment explicit. 534,752 endpoint factor and inverse checks; none of corresponding independently selected canonical undamped mirror alignments. 57,616 multi-edge chain windows (1–12 steps tested) no natural selected alignment; one-step controls align. Positive reciprocal mirrored undamped G product phase1/2 vs B phase0; negative factors reverse; taper/native scope changes pattern. 2,139,008 combinations. Triangle 3→2→1→3 independent well holonomy G31/120 vs B1/120 turn. General undamped H0=1/4+(b-a)(a-1)(b-1)/[4(a+b)(a+1)(b+1)] in (1/4,1/2); quarter shifts cannot give zero or half-turn. ALL 1<a<b (not just primes). C:114,504 raw/tapered triangle circuits, none full return on one traversal; reversal distinct, true reverse cancels. Tapered absence bounded only, huge periods denominators not enumeration.

**R/E:** recenter via unitary U_c, local zero global q=c, local pole -1/c; charts compose without memory, not field homomorphisms. Same role-inversion for integer centers; do not collapse local zero to global zero. Source reassembly: K512 source-index all512 match, numeric-order B270 match/242 antipodal. Candidate adjacent-integer, same-lane and union graph selection; no final edges fixed. **Disposition:** retain incidence and exact reversal controls; independent phase factors and local charts modular, no physical pull/shape or gluing yet. S21 adds separate masks, not proven intrinsic well properties.

### S21 — Dual-layer binary wells and matrix pathways

**Source:** archive, user six quadrant patterns. **R:** six row-major patterns 0000,0011,1100,1001,0110,1111; complete 16 includes 1010,0101 and odd-parity patterns. Independently indexed 4-bit center C and boundary B, 256 joint assignments. Storage vs ordinary integer/complex matrix action separate; not arithmetic mod 2. **E/C:** 16 masks ranks0/1/2 =1/9/6. Serial full-rank 36/256; disjoint reversible only I and X or reverse. Parallel shared-scale stacks recover 210/256 (45 rank1,1 rank0), 54/81 both individual rank1 jointly recover, 17,010 exact reconstruction checks. Separate normalization loses relative scale; diag projection example (2,0),(0,3) gives original2/3 only if shared scale retained. Serial 82 commute,174 not; 644,864 sample comparisons incl 88,165 both undefined and70,532 one undefined,173,811 same defined quotient,312,356 different. Display rotation/reflection/layer exchange orbits 70/55/34 optional identifications only.

**E:** two shears A(a,b)=(a+b,b), D(a,b)=(a,a+b) generate positive primitive pairs uniquely from 1/1 (Calkin–Wilf tree); 2^n values at depth n and 4^n histories if each op can occur in either site, provenance not physical phase. Depth16 test 131,071 total pairs; 66,736 labeled anchor reconstructions all four options. Signed/imaginary active-entry alphabet {0,1,-1,i,-i}, 625 one-matrix lifts: ranks0/1/2 =1/144/480, 96 scaled unitary, exact projective/full return classifications including full periods 4,8,24. Example M=[[1,i],[i,1]], M²=2iX, M⁴=-4I, M⁸=16I; from 0/1 quotient returns zero after4 with antipode, full after8. Gaussian-unit shears generate Q(i) via Euclidean algorithm up to common unit; 83,232 bounded Gaussian pairs checked, 55,764 primitive. Not arbitrary complex phase. 61,520 exact local-chart conjugation tests, preserve rank. 

**N/H:** masks not linked to prime/composite status; no imposed serial/parallel action, complement constraint, physical location or metric. 390,625 signed/imaginary pair combinations not exhaustively tested. All rank/tree/Euclidean facts standard, not prime discoveries. **Disposition:** preserve experimental module, prefer joint shared-scale tests if revisited; not promote mandatory binary router to foundation.

## Post-stage-21 concept (not a 22nd completed stage)

User suggested differentiating wells as transport layer for +,−,×,÷ and channels between integer sites. Ordinary 2→5 may be +3 or ×(5/2); integer multiplication alone cannot reach 5 directly from 2. Endpoint-derived ratio vs displacement are two different route contracts. Possible factors and intermediate steps, true reversals and phase behavior should remain explicit. No selected routing topology, channel constraint, arithmetic-dependent well role, simulation or new physical shape yet. The consolidation deliberately pauses extension here.

## Cross-stage correction / dependency ledger

| Topic | Early implication or choice | Reconciled position |
|---|---|---|
| B bound (S01–02) | prime-controlled balance | S17 exact generic gate theorem; prime structure enters sequence, not invariant proof. |
| Cancellation circle (S02) | possible circle or spiral | exact fixed-radius midpoint circle, chord polygon S05; not numeric zero. S13's loxodrome is on different orbit sphere under specified operation flow. |
| Negative half-turn | numerical negation | S01 physical half-turn differs from pair antipode (same q), J balanced rotation (order4) and longitudinal reflection. Specify convention. |
| Four zero expressions (S06) | four oriented landmarks | S07–08 complex phase circles; 0/±1 same numeric zero; poles formal; 0/0 singular. S19 ordered real 2-lap route, S20 local zero is chart center, not ordinary zero. |
| Twisted infinity geometry (S08–11) | selected loops with gaps and contact | Hopf link/Clifford torus follows from chosen pair space; touching loops wedge, disjoint offset link not single knot; no unique PDC shape. |
| Primes govern phase | original gates direct traffic | S09 explicit coupling transmits lane, sign convention may hide it; S17 matched controls; S19 real horizontal paths have zero phase drift. |
| One selected state per q | canonical endpoint assumed | S17 closure obstruction; arithmetic generally leaves reference section; explicit Z correction recorded, full fiber needed in topological completion. |
| Reciprocal ≡ inverse | raw swap representation | S07–12 true inverse vs raw swap phase; raw loop drift not ordinary division; cross-subtraction not true additive inverse. |
| Four fraction choices | choose best or merge | O3/O4 disjoint chain indices, O1 seed vs O2; overlapping ratio/reciprocal sources share values, not source tags. Numeric order differs from prime index. Preserve all. |
| Center/boundary fraction lines | categorical points treated as continuous | S17–18 density/endpoint continuity obstruction. Common mesh/taper are declared geometry choices. |
| Distribution crossing | one per prime anchor | S18 exact within matched monotone mesh; S19 synthetic anchors duplicate; nonmonotone produces multiple. |
| Arithmetic contact hits | two natural shared phases | S19 log progression eliminates both in sampled replay; preserve S18's conditional linear result. |
| Arithmetic order memory | phase encodes traversed lanes | carry remembers increments, not order; endpoint potentials telescope; optional S17/S20 discrete transports generate circulation, S19 horizontal complex path curvature is distinct. |
| Well identity | quotient labels suffice | S20 multiple contexts share equal ratios; incidence vs line graph cycles; local chart not new numerical identity. |
| Binary quadrants | physical routing states | S21 optional tagged masks, exact matrix rank and generator results; no required prime assignment, phase or gluing. |

## Research decision register

**Accepted baseline:** O and mirrored sign; original ordinary fractions; separation of numeric/full state/display/path/identity; oriented pair phase algebra and closure obstruction; zero/pole boundaries; metric-horizontal named comparator; independent overlays. Retain all versions as archives. Use original surface as a suggested neutral picture, not a decision to discard longitudinal or interior options. 

**Conditional exact findings:** arbitrary-gate invariant; shift/turn identities; rational ratio chain telescoping; oriented closure/phase and Hopf geometry theorems; balanced sphere and raw cycle periods; interpolation contact theorem; path-reunion algebra; horizontal period and curvature; incidence cycle counts/telescoping; matrix rank and shear reach. They are mathematically meaningful under stated assumptions. None establishes a new unconditional prime distribution law.

**Preserved experiments:** A/B interval alternatives, all fraction sources/layouts/tapers, branch/winding/sign couplings, S17 local edge law, S18 route progression, repeated-cycle menu, S20 independent well-factor circulation and center charts, S21 matrices. No forced final merge.

**Open, not solved:** injective combined signed 3D display of all full states; exact universal contacts outside stated meshes; prime-dependent transport passing controls; geometry and gluing of local wells; actual operator/channel routing; arbitrary continuous and irrational pathways; physical force claims and division-by-zero definitions are outside present model; no Collatz proof. Need not pursue these in chronological order. 

**Resume point:** S21 is the last archived study. No new direction has been inferred or started. New work should cite this frozen specification and appropriate stage inputs, state experimental deltas, maintain separate folder/archive, and use explicit claims/evidence/decision register. Do not change historical sources.

## Verified original repository locations (all 21 stages)

All original items reside in the existing [ChatGPT Google Drive folder](https://drive.google.com/drive/folders/10bNF4Ona1C4mJJo0ZCPvBhKzROTE3lth). Links are the verified connector URLs; the original documents retain their earlier names. SHA-256 and full member checksums appear in audit/archive-integrity.csv and audit/archive-members.csv. The source-catalog.json records exact native document revisions, text and archive metadata.

**Stage 01**
- Native source: [Prime Distribution Cylinder (PDC)](https://docs.google.com/document/d/15_YuHMvRFwyH43wr4AL6NIpeFsnwX1DbH0z12NRWsCo); snapshot audit/S01-native-document.txt.

**Stage 02**
- Native source: [Prime Distribution Cylinder (PDC) — Longitudinal Rotation Fork](https://docs.google.com/document/d/1v7A96uwvubFvnB5bY3U6SbR9TIO-R5JupOMzx8jXp-o); snapshot audit/S02-native-document.txt.
- Archive: [PDC-longitudinal-rotation-experiment.zip](https://drive.google.com/file/d/1YEvpD3t6BKroMhonAmG06-ZJg9HYazjE/view?usp=drivesdk); SHA-256 `45dc33c5e7edc04166dd2bbb21a525b33ea90f60c720476e9933d4a813771f21`; source audit/S02-README.md, verification summaries where available.

**Stage 03**
- Native source: [Prime Distribution Cylinder (PDC) — Fraction Extension Fork](https://docs.google.com/document/d/1H7PqmuMGkuAh-XjDApMgc3H8wwW_e17pwzfDLRdUW1Y); snapshot audit/S03-native-document.txt.

**Stage 04**
- Native source: [PDC Fraction Extension Fork — Prime-Ratio Anchor Experiment](https://docs.google.com/document/d/1Tefp5DzUo2IvwBY0JNqQ6F2B3T2ls57rmwZID19kRUQ); snapshot audit/S04-native-document.txt.

**Stage 05**
- Native source: [PDC Fraction Extension Fork — All-Variant Geometry Experiment](https://docs.google.com/document/d/1un0nc90UPvmhSZZRCMHWm8AKlNfEUwiitYjnV3h1zXA); snapshot audit/S05-native-document.txt.
- Archive: [PDC-all-fraction-variants.zip](https://drive.google.com/file/d/1iF1Qu9wySdzntx8qVAGkP8AZh54XKcvF/view?usp=drivesdk); SHA-256 `08ce37318af6fc5644970608e92006df39294cce4b78ff6b9cff17ec3b8014a5`; source audit/S05-README.md, verification summaries where available.

**Stage 06**
- Native source: [Prime Distribution Cylinder (PDC) — Zero and Oriented Fractions Fork](https://docs.google.com/document/d/1DjaIP6SfFnLFkGVTGuwRwnXIHjEWrZILSEHq4iy85aw); snapshot audit/S06-native-document.txt.
- Archive: [PDC-zero-geometry-experiment.zip](https://drive.google.com/file/d/1TA0NAMSZcD9g82G3X6zpyv0uIGzywm7D/view?usp=drivesdk); SHA-256 `e3549b496df773a259adc67aaf6afc2270b417bdb6b62afab02cc731cccf5cc8`; source audit/S06-README.md, verification summaries where available.

**Stage 07**
- Archive: [PDC-zero-unification-and-regional-arithmetic.zip](https://drive.google.com/file/d/1zUf-_BJZY6WaGa85V-UOFexZJPJ3KeJu/view?usp=drivesdk); SHA-256 `ce78160ce735d282e1ff49f96ac1544c91cb8d3497bf5c103eaa6a096b3cd225`; source audit/S07-README.md, verification summaries where available.

**Stage 08**
- Archive: [PDC-complex-orientation-and-two-strand-fork.zip](https://drive.google.com/file/d/19GDk8PIoNs5eUpl1I7MPzzHjZs3wNOC_/view?usp=drivesdk); SHA-256 `1cf5ce4dfacf4d56cafe54771a883953fb6a5de1fb133143032f207d81dafe3c`; source audit/S08-README.md, verification summaries where available.

**Stage 09**
- Archive: [PDC-prime-controlled-complex-orientation-fork.zip](https://drive.google.com/file/d/1ixYx7AKkC_VQNstH-upl4tIHZzwDMnHN/view?usp=drivesdk); SHA-256 `d5df5092ce11b432b02a9327f035b1ad1a6eb85c1c3a177ec2ce7cf0ee92f433`; source audit/S09-README.md, verification summaries where available.

**Stage 10**
- Archive: [PDC-infinity-link-and-reciprocal-branches-fork.zip](https://drive.google.com/file/d/1Sqx6kYxhnhAKOc9LFZNmgpfAq_3THQ_S/view?usp=drivesdk); SHA-256 `b4c53560a2dbee7288a371b8a0d41abf52bd5325cdc5a1f05928e993c6ffd6d7`; source audit/S10-README.md, verification summaries where available.

**Stage 11**
- Archive: [PDC-regional-junctions-and-imaginary-pathways-fork.zip](https://drive.google.com/file/d/1Z5_LZfh68_Gg-j7SYDVar1geHnPBQ25y/view?usp=drivesdk); SHA-256 `e9b222f6cb4b9d79cbaed2c71ae3ed27e609ed2c7abec95912df0dcc9b5b7475`; source audit/S11-README.md, verification summaries where available.

**Stage 12**
- Archive: [PDC-arithmetic-pathways-and-return-periods-fork.zip](https://drive.google.com/file/d/1QdY8zHwmRlbxtZcR6L2woK4V-q826Zip/view?usp=drivesdk); SHA-256 `f696fb0198bb29ea7805fa628b8bbf8442db396344ab5fa5c170e07e102e785b`; source audit/S12-README.md, verification summaries where available.

**Stage 13**
- Archive: [PDC-connecting-paths-and-prime-traffic-alternatives-fork.zip](https://drive.google.com/file/d/13gEVdTuRis09k8lb6gthWZKsFwnTrHv3/view?usp=drivesdk); SHA-256 `e986834239d1920796b75e016e458c645b20b56db4349c7d4f2b2b4a497c9614`; source audit/S13-README.md, verification summaries where available.

**Stage 14**
- Archive: [PDC-independent-layer-overlay-fork.zip](https://drive.google.com/file/d/1t7H3Bc_Z_vryPKxychcSzq7faUBvrtpl/view?usp=drivesdk); SHA-256 `81760630e1105ad819e4702449969319103b738c3e0290efd8aa1a3d8b6e0117`; source audit/S14-README.md, verification summaries where available.

**Stage 15**
- Archive: [PDC-independent-arithmetic-path-reunions-fork.zip](https://drive.google.com/file/d/1BqoGT3dbyG_uYtR_SmKyXBS4uXZE85V3/view?usp=drivesdk); SHA-256 `29904b2498c9bd4ceda468ff839fb0f57d7200e95b12912bd97a7a4934f9eea4`; source audit/S15-README.md, verification summaries where available.

**Stage 16**
- Archive: [PDC-repeated-arithmetic-cycles-fork.zip](https://drive.google.com/file/d/193AJ3In-drVHvR3kcXuXyzhElgRhrt5w/view?usp=drivesdk); SHA-256 `6c89b25fcedfc4e875a2e25e13e34850a1f08a3be8422d56a636639fd800c348`; source audit/S16-README.md, verification summaries where available.

**Stage 17**
- Archive: [PDC-foundations-and-arithmetic-compatibility-fork.zip](https://drive.google.com/file/d/15G74GbEY1gBTC1E0rhYv-23PQGu39po3/view?usp=drivesdk); SHA-256 `9e8e433ebbc697225195ee379ed81051983b80ef556c079f308eb2b4bbab0fef`; source audit/S17-README.md, verification summaries where available.

**Stage 18**
- Archive: [PDC-complementary-fractional-trajectories-fork.zip](https://drive.google.com/file/d/1FzpXunS_gRzsK5w3DS4a86KlIQ_6DRKD/view?usp=drivesdk); SHA-256 `e8c0247ac4f5f7b6553db87f8ff2cbb2270468c977eeb2b618de918d7ccd4c66`; source audit/S18-README.md, verification summaries where available.

**Stage 19**
- Archive: [PDC-stable-geometry-and-arithmetic-transport-fork.zip](https://drive.google.com/file/d/1eoHh_BVAGLxPord_2cEqxLDIiHL23Mzw/view?usp=drivesdk); SHA-256 `95d1378c11850773741639c8508840b6d0e15d40c77cade6148e7817fd8ee049`; source audit/S19-README.md, verification summaries where available.

**Stage 20**
- Archive: [PDC-reciprocal-wells-and-dual-junctions-fork.zip](https://drive.google.com/file/d/1yBMjLRggy388gXvOtjcsc_MW-1-oXxRj/view?usp=drivesdk); SHA-256 `541f28a2034d13045b809f928a4b8463523e744df65f518f898e5e88b64f914f`; source audit/S20-README.md, verification summaries where available.

**Stage 21**
- Archive: [PDC-dual-layer-binary-wells-and-matrix-pathways-fork.zip](https://drive.google.com/file/d/1vSL-emP6ODyRtEPN5Lf774dOuS229yNr/view?usp=drivesdk); SHA-256 `4cddb5f08c1f637cd8b0abd482d534efca27c7749e6661b5a8d6ab4480ce4c58`; source audit/S21-README.md, verification summaries where available.

## Audit package and reproducibility

The companion ZIP contains both consolidation documents, the Drive metadata/native text snapshots, original archive README and available verification JSON snapshots, a full archive and per-member manifest, and an independent compact contract-check script and executed result. Full historical data and source code remain in their verified linked original ZIPs; the package does not duplicate all raw data. Original README reproduction commands are preserved. The audit does not claim all historical computational runs were independently rerun, all interfaces were live-browser tested, or every historical proof externally peer reviewed.

### Current consolidation checks actually executed

- Historical Stage 21 pre-work SHA-256 manifest: all 379 earlier local paths still match.
- All 18 current Drive ZIP checksums (SHA-256 and MD5) match local archive bytes; all 381 member files passed CRC and were hashed.
- Reimplemented independent sieve/state machine through 1,000,000: 78,498 primes, 458,755 left composites, 462,746 right composites; 500,001 zero prefixes, final B=-1; absolute turns 156,993. Original sketch through23 and alternative separation checked.
- 24,576 arbitrary-gate prefixes across every gate subset of 2..12, 27,000 signed rational phase-state triples, 39,895 reduced-rational radius period/complement tests, 19,800 generic-well triangle quarter-shift checks, and all 256 binary mask assignment rank checks passed. These are targeted independent sanity checks, not fresh high-range simulations or new research stages.
- The original billion-integer scan and all earlier large censuses are historical recorded runs, not rerun for this consolidation. Earlier interfaces have not been recertified in a live browser.
