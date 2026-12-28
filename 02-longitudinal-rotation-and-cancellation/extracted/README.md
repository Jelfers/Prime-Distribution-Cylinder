# Prime Distribution Cylinder (PDC): longitudinal rotation experiment
Date: 2026-12-28. This is a separate computational experiment; it does not modify the original PDC Google Doc.

## Definitions and experimental scope
For magnitude n >= 1, s(n)=0 for n=1 or a prime; composite blocks between primes alternate -1,+1 beginning with 4 at -1. Negative equivalents have reversed lateral placements. In the longitudinal geometry, magnitude determines angle and s(n) determines axial lane. For a same-sign addition by k on the positive half, the signed displacement is D_k(n)=s(n+k)-s(n); absolute displacement 0,1,2 means pure rotation, single lane, double lane, respectively. Subtraction reverses the corresponding addition; the negative half mirrors displacement signs. Cross-sign operations, zero placement, fractions, and connecting lines are not assumed.

## Reproduce
g++ -O3 -std=c++17 pdc_displacement.cpp -o pdc_displacement
./pdc_displacement > run_output.txt
g++ -O3 -std=c++17 pdc_weighted.cpp -o pdc_weighted
./pdc_weighted > weighted_output.txt

The first program generates primes with a sieve through 11,000,000 and assigns lanes with an alternating-block state machine. It tests every n=1..10,000,000 against each of the 136 shifts (1..128, 256, 512, 1000, 1024, 10000, 100000, 500000, 1000000), yielding 1,360,000,000 transition evaluations. It also tests every ordered positive addition n+k<=10,000 (49,995,000 evaluations), overlapping part of the fixed-shift scan. Four cancellation rolls are tested through a million magnitudes each. The second program checks the inherited weighted invariant on the same 1,360,000,000 fixed-shift evaluations.

CSVs: fixed_shifts.csv contains the full scan; early_window.csv and late_window.csv contain equal-sized starting windows 1..1,000,000 and 9,000,001..10,000,000; exhaustive_additions_by_shift.csv contains each shift for the finite exhaustive scan; weighted_displacement.csv records extrema and identity violations; cancellation_midpoints.csv records midpoint-coordinate measurements. Displacement signs refer to the positive half, increasing lateral coordinate is a rightward shift. Prime-prime excludes the unit 1, while absolute-displacement categories include it as centered.

## Results
- All n+k<=10,000: pure 20,000,700; single 10,787,100; double 19,207,200.
- Composite endpoint classification identity: same lane iff pi(n+k)-pi(n) is even, zero violations across all scanned fixed shifts and the exhaustive finite scan.
- Single lane iff exactly one endpoint occupies center (prime or 1). This explains almost-constant single displacement for odd k and variation for even k with prime pair abundance. At shifts 2,6,30, observed prime-prime counts are 58,980; 117,207; 156,517, respectively. Long-shift composite-to-composite same/opposite frequencies approach one another in the sampled ranges; no asymptotic theorem is asserted.
- For B(N)=sum_{n=1}^N (-1)^n s(n), the previous PDC identity has B in {-1,0}. For W_k(N)=sum_{n=1}^N (-1)^n D_k(n), index substitution gives W_k(N)=(-1)^k[B(N+k)-B(k)]-B(N), hence W in {-1,0,1,2}; for each fixed k its values are restricted to either {-1,0,1} or {0,1,2}. Verified zero failures over the fixed shift scan.
- Cancellation: fixed radius R=1, band centers +/-76 and lateral step 47 (display units), angles 2*pi*(n-1)/W, W=23,97,257,1024. Midpoints were obtained directly from independently computed positive/negative coordinates, not by a curve fit. Every midpoint lies on the central circular seam, axial coordinate 0 and radius 1 up to roundoff. Each roll repeats after W angular positions. Thus this model produces discrete points on a circle, not a spiral; the current cylindrical embedding fixes this result. Pair separation varies over 58,152,246 display units. No new zero location is assigned.
