# PDC — Independent arithmetic pathways and exact reunions (stage 15)
Date: 2026-12-28. New fork. The original and every preceding fork are preserved.
Parent: **PDC-independent-layer-overlay-fork.zip** (Drive file ID 1t7H3Bc_Z_vryPKxychcSzq7faUBvrtpl). All 11 prior Drive ZIPs were matched against the local archive bytes using MD5; every prior local file was checked against the SHA-256 manifest. See prior-drive-inventory.json and prior-integrity-result.txt.

## Scope and continuity
Inherit the same three layer maps O (original: primes and 1 centered, composites alternating by prime gap), A (prime boundary: 2 and 3 left then alternating), B (prime boundary: 2 left, 3 right, alternating). Each layer is a different tagged model; a shared geometric location does not change tags or cause a coupling. Negative reciprocal/lane/phase rules and complete arithmetic path generator are inherited byte-for-byte in inherited-paths.js.

The prior stage found same-value static base-cylinder contact locations at p+1/2 for O/A and p-1/2 for O/B (p odd prime), and reciprocal partners under the optional reciprocal lane geometry. This fork studies *dynamical oriented-state equality during arithmetic*, not intersections of those static lane curves.

For q finite, nonzero, set r=|q|, L_X(r) as inherited reciprocal interpolation, w(r)=2r/(1+r²). The canonical denominator phase of layer X on a fixed common strand is phi_X(q)=common phase(q)+(pi/2)L_X(r)w(r)^beta, beta=0,1,2. Common phase includes the rational or angular height and quadrant offset. The normalized oriented state is (q*exp(i phi),exp(i phi))/sqrt(1+|q|²). At q=0 the denominator phase is retained; 0/0 is not represented. Two states with finite quotient agree exactly iff quotient agrees and phase agrees modulo 2pi. This is a higher-dimensional ordered-pair equality, not automatically identical position on the prior upright geometric cylinder.

## Exact comparison theorem
For the same input A, B in layers X and Y, use turns (1 turn=2pi). Define d=(phi_Y(A)-phi_X(A))/(2pi), e=(phi_Y(B)-phi_X(B))/(2pi). Each is an exact rational for rational real magnitudes under all three beta settings:
d=(L_Y(|A|)-L_X(|A|))*w(|A|)^beta/4 and similarly for e.
The common angular or rational height term cancels, as do common branch/quadrant/winding choices. Let k=(theta_Y(B)-theta_X(B))/(2pi), where theta is the inherited negative-factor route. For signed nonzero real operands, k is -1,0,+1. Pure imaginary operand routes have k=0. Positive operands have k=0.
In units of operation progress t in [0,1], relative phase difference:
- Addition/subtraction: d+t e (same quotient trajectory, whether k is zero or not).
- Multiplication: d+t e.
- Raw pair division: d+t(e+k).
- True inverse division: d-t e.
- Raw divide -> multiply: d+2t(e+k) for t<=1/2; d+2t e+k for t>=1/2.
- True inverse divide -> multiply: d-2t e for t<=1/2; d+(2t-2)e for t>=1/2.

For multiplicative paths of nonzero inputs, the quotients are equal at all synchronized t when k=0. When k != 0, the negative-factor routes diverge through opposite imaginary directions: they coincide only at the ends of each segment (t=0,1 for direct path and t=0,1/2,1 for a two-leg loop). Never mistake simultaneous phase equality alone for full-state equality in this case.
For an affine segment with endpoints (t0,d0),(t1,d1), solve t=t0+(t1-t0)(j-d0)/(d1-d0) for every integer j in range. Retain only times with matched quotients. If d0=d1 is integer and quotients agree throughout, all states within that segment match. This supplies the exact census without time-grid approximation.

For direct paths with k=0 and no nonzero integer phase wrap, a nontrivial reunion occurs at t=-d/e for add, subtract, multiply, raw divide; t=d/e for true divide, if t is strictly between 0 and 1. For positive integer operands >=2, O vs A/B, and damped settings, |d|=w(|A|)^beta/4, |e|=w(|B|)^beta/4; if signs are suitable then t=(w(|A|)/w(|B|))^beta. With beta>0 the weight decreases for r>1, so A>B is necessary for an interior direct meeting. Damping changes the meeting time, not the compatible direction of relative lane differences. For both strands and height maps the same exact times hold for same-branch layer comparisons.
For k=0, raw divide->multiply meets when d+2t e is integer (so the direct first-leg meeting occurs at half its direct progress time). True division->multiply retraces phase and quotient; a direct reunion at t* in (0,1) is met again at t*/2 and 1-t*/2.

## Concrete examples, chosen without changing the math
O/A, beta=1, A=7, B=4: d=-7/100 turn, e=2/17 turn. Add, subtract, multiply and raw pair division intersect exactly at t=119/200. Start and end orientations differ. Quotients at reunion: 9.38, 4.62, 7*4^(119/200)=15.9706920222..., 7/4^(119/200)=3.0681200246... respectively. True division has no reunion for this pair. Raw divide->multiply gives t=119/400.
O/A true division 7/3 and its true inverse loop: d=-7/100, e=-3/20. Direct reunion at t=7/15; loop reunions at 7/30 and 23/30.
O/A/B, beta=1, A=7,B=5: all three coincide at t=91/125 for add, subtract, multiply, raw division. Multiplication quotient 7*5^(91/125)=22.5917...; no triple meeting for true division. At beta=2, triple reunion time is (91/125)^2=8281/15625. At beta=0, direct reunion is at the endpoint, not interior.
For positive integer n>=2, the vector of relative lane differences (A-O,B-O) lies on one of two diagonal axes: equal components for composites AND 2, opposite components for odd primes. Unit has zero difference vector. For direct paths with positive integer operands under damping, the two components must cancel simultaneously for a triple reunion. The two vectors therefore have to lie on the same axis, and have opposite directions for additive/raw operations or the same direction for true division. Additionally A>B is required for an interior reunion. This gives the exact same-class condition, with prime 2 in the composite-like geometric class. It does NOT imply the same number-theoretic properties for 2 and composites.

## Zero
For real nonzero A,B, numerical zero occurs in addition at t=-A/B, subtraction at t=A/B, if that t is in [0,1]. The same zero orientation is reached only if d+t e is integer. Numerical cancellation is not necessarily orientation cancellation. O/A at beta=1 for 7+(-7) both end at numerical zero, yet their orientations differ by -14/100 turn=-50.4 degrees. Formal poles and 0/0 are not used in this census; no identification of distinct oriented zero representatives is imposed.
Across the specified sample: 157,356 numerical-zero comparison cases; 140,864 had different oriented states, 16,492 coincident. Counts aggregate pair, beta, operation and operands; not universal rates.

## Census design and results
Exact rational pairwise census uses 186 signed nonzero operands (93 magnitudes): integers 1..40, reciprocals 1/2..1/16, both prime-bracketing fractional families through p=19 with reciprocals, and ten ordinary rational controls. Every ordered pair, seven operations, three layer pairs, beta=0,1,2. 2,179,548 comparison conditions; 223,356 entire trajectories identical; 0 non-entire shared intervals; 222,278 isolated interior-contact cases (every one with distinct oriented endpoints at both ends); 490,796 endpoint-only; 1,243,118 no synchronized contact. Of the nonidentical trajectory cases, 169,660 ended at the same oriented state. 396,180 comparisons followed different quotient routes due to negative-factor turn choice.
Separate exact triple census: 1..100 positive integer ordered operands, 7 operations, 3 betas, 210,000 settings, 29,245 interior triple reunion cases, all with distinct oriented endpoints. Direct addition/subtraction/multiplication/raw division: 1,550 interior triple cases each for beta=1 and beta=2, zero beta=0. True direct division 1,501 each beta=1 and beta=2. Loop counts in CSV.
Independent evaluation of inherited JS path generator: 8,452 checks (2,113 exact times, two height maps, two same-branch choices) and 80 imaginary-axis checks; no violations; maximum residual phase ~4.5e-16 turns, maximum normalized pair gap at theoretical exact contacts <1.84e-15. This bridges exact algebra and actual inherited numerical geometry. Specific cases remain model-dependent, not a claim of new fundamental arithmetic, number prediction, physics, or physical coupling.

## Files and reproducibility
- verify_reunions.py: pairwise exact rational census, sample and outputs. Python standard library. 
- reunion_core.py: same core definitions extracted for independent triple census. verify_triples.py: triple exact tests.
- verify_js.js: checks census against inherited arithmetic path implementation using Node. 
- exact-path-reunion-census.csv, path-examples.csv, selected-expressions.csv, zero-reunion-census.csv, zero-orientation-examples.csv, triple-reunion-census.csv, triple-reunion-7-and-5.csv: auditable exact counts and times.
- verification.json, js-verification.json, triple-output.txt: computation summary.
- render_examples.js and render_preview.py: plot from actual inherited phase trajectories, included example-paths.json and PNG. The plotted vertical coordinate is denominator orientation in degrees, not 3D cylinder height. Same quotient along these positive multiplication examples makes equal phase a full-state equality. 
- prior-drive-inventory.json: all 17 preexisting repository items and 11 matched archive hashes. prior-files.sha256 and prior-integrity-result.txt: local file integrity.
Re-run from this directory: python verify_reunions.py; python verify_triples.py; node verify_js.js; node render_examples.js; python render_preview.py (matplotlib, numpy).
Scope limitations: synchronized same-progress meetings only, fixed same branch/winding per layer, inherited piecewise-linear phase parameterization, tested samples as described (not exhaustive complex or arbitrary rational inputs); no cross-layer interaction imposed. Fractional meeting times are exact; irrational intermediate quotient examples are shown approximately. No new interactive tool was built because previous overlay already permits varying these operations; static preview and full audit code are supplied.
