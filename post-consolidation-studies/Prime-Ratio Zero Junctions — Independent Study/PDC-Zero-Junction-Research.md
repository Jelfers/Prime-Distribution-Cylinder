# Prime Distribution Cylinder — Zero Junctions Between Hierarchical Levels

**Independent study | December 28, 2026 | Joshua Elfers's PDC research**

## 1. Question and scope

Can zero act as a junction between prime-ratio hierarchy levels, especially where the direction of their arithmetic reverses? Does the junction persist when every ratio is inverted?

This fork extends the earlier prime-ratio hierarchy and alternating-family studies without modifying them. It deliberately tests arithmetic before imposing a cylinder, knot, well, or other spatial geometry. The selected experiment holds the middle prime fixed while doubling the number of prime-index steps outward in both directions. The optional seed 1 is excluded from the prime census, since 1 is not prime. This is not a census over every possible hierarchy or arbitrary fraction.

## 2. The common junction

For distinct primes a < b < c, form the neighboring fraction pair x=a/b and y=b/c. Use the two orientations (x,y) and (1/x,1/y), with the order unchanged. Write S=x+y, D=x−y, M=xy, Q=x/y.

| Operation | Forward orientation | Reciprocal orientation |
|---|---|---|
| Addition | S | S/M |
| Subtraction | D | −D/M |
| Multiplication | M=a/c | 1/M=c/a |
| Division | Q=ac/b² | 1/Q=b²/ac |
| Normalized balance | Z=(ac−b²)/(ac+b²) | −Z |

The sign of Z is the sign of D, Q−1, and log Q. The exact neutral condition is

    Z=0  ⇔  D=0  ⇔  Q=1  ⇔  b²=ac.

Allow the middle coordinate to vary continuously while leaving a and c fixed. The unique positive solution is b*=sqrt(ac), the geometric mean of the outer primes. When b<b*, forward contrast is positive; when b>b*, it is negative. Reciprocals reverse the signs but preserve the location at which they change. At b*, the fractions become equal to sqrt(a/c) (or both equal sqrt(c/a) in the reciprocal orientation). Their product is preserved everywhere between the endpoints.

For distinct prime endpoints ac cannot be a perfect square, by unique prime factorization. Its square root is irrational, so no actual integer or rational middle coordinate equals this particular neutral location. Every discrete prime window has nonzero Z. Zero here is a zero of **relative balance**, not a claim that any prime or fraction equals zero, nor that division by zero becomes defined.

## 3. A reversible path through zero

The reflection b' = ac/b exchanges the two fractions exactly:

    a/b' = b/c,   b'/c = a/b.

It preserves addition and multiplication, negates subtraction and normalized contrast, inverts division, and applied twice returns b. Both b and b' lie between a and c. Its only positive fixed point is sqrt(ac).

A continuous, explicitly chosen path b(t)=b^(1−t)(ac/b)^t, 0≤t≤1, has its unique neutral point at t=1/2. In logarithmic coordinates this is a straight reflection:

    log b' = log a + log c − log b.

Thus the prime center has an exact rational partner on the opposite side of the irrational balance point. An integer center need not map to an integer partner.

A second useful coordinate system is s=log M and d=log Q:

| Transformation | (s,d) |
|---|---|
| Original | (s,d) |
| Swap fractions by reflection | (s,−d) |
| Invert both fractions | (−s,−d) |
| Reflect and invert | (−s,d) |

Reciprocity is central inversion (a half-turn) in this coordinate system; exchange is reflection across d=0. These transformations commute and square to the identity. All four states form a rectangular orbit when both coordinates are nonzero. At d=0 the exchange pairs coincide; the reciprocal balance points still lie at opposite positions along that neutral axis. Because a<c, s≠0: the neutral axis is not a single common numerical origin. This suggests a family of balance junctions indexed by M, rather than automatically one universal spatial point. This is exact arithmetic symmetry, not proof of a physical or topological shape.

## 4. Hierarchy: the same junction condition at different scales

Index the primes p1=2, p2=3, etc. For a fixed center b=p_j, take a=p_(j−h), c=p_(j+h), with each endpoint present. Choose h=1,2,4,8,... . Larger h expands the interval but retains the central prime. M=a/c strictly decreases as h expands; its reciprocal strictly increases. Q can reverse direction relative to 1.

For five equally spaced **prime indices** a,u,b,v,c (offsets −2h,−h,0,h,2h), define three overlapping fine-window quotients

    L=ab/u², B=uv/b², R=bc/v².

The coarse quotient is exactly

    Q_(2h) = L B² R = ac/b².

Taking logarithms gives an exact hierarchical recursion:

    d_(2h)(j) = d_h(j−h) + 2 d_h(j) + d_h(j+h).

This is a discrete second difference of log prime values. Divide by the squared scale to see the normalized contrast in log coordinates as a convex weighted average of the three fine curvatures, with weights 1/4, 1/2, 1/4. A coarse reversal relative to the center requires the neighboring log contrasts to oppose and outweigh twice the center's contrast. If all three fine signs agree, reversal relative to that sign is impossible. The center does not determine the parent by itself; nor do the exterior windows.

If fine and coarse signs disagree, the two geometric means lie on opposite sides of the fixed middle prime. There is an exact zero between the levels under a natural continuous interpolation. Set A_f=a_f c_f, A_c=a_c c_c and interpolate A(t)=(1−t)A_f+t A_c, holding b fixed. In this deliberately chosen interpolation, Q(t)=A(t)/b² and the reciprocal quotient is its inverse. If Delta_f=A_f−b² and Delta_c=A_c−b² have opposite signs, the unique zero occurs at

    t*=|Delta_f| / (|Delta_f| + |Delta_c|).

Both orientations reach zero balance at the same t, with opposite direction. The t coordinate is specific to this interpolation; it is not an inherent fractional prime index. A log-linear interpolation instead has t=−log(Q_f)/(log(Q_c)−log(Q_f)); it also respects reciprocity but generally yields a different t. Neither construction presupposes a physical route.

### Worked examples

At b=7, the fine pair uses outer primes 5 and 11; the coarse pair uses 3 and 13.

| h | Fractions | Sum | Difference | Product | Quotient | Balance Z |
|---:|---|---|---|---|---|---|
| 1 | 5/7, 7/11 | 104/77 | 6/77 | 5/11 | 55/49 | 3/52 |
| 2 | 3/7, 7/13 | 88/91 | −10/91 | 3/13 | 39/49 | −5/44 |
| 1 inverted | 7/5, 11/7 | 104/35 | −6/35 | 11/5 | 49/55 | −3/52 |
| 2 inverted | 7/3, 13/7 | 88/21 | 10/21 | 13/3 | 49/39 | 5/44 |

Fine root sqrt(55)≈7.416 and coarse root sqrt(39)≈6.245 straddle 7. Since b²=49 and the endpoint products are 55 and 39, the chosen linear-product junction is exactly t=3/8. The two orientations reverse in opposite directions through that same t; neither original fraction goes to zero.

At b=79 the fine endpoints are 73,83 and the coarse endpoints are 71,89. The integer differences ac−b² are −182 and +78, giving the reverse crossing with t=7/10.

## 5. Executed census

All primes through 1,000,000,000 were enumerated; the largest is 999,999,937. Exact integer products and comparisons are used for sign/zero/root decisions, not floating point equality. Both orientations are evaluated through their exact identities; no double-counting.

| Quantity | Result |
|---|---:|
| Primes | 50,847,534 |
| Dyadic levels | 25 |
| Actual centered windows | 1,204,079,488 |
| Exact neutral windows | 0 |
| Same-center fine-to-coarse transitions | 1,153,231,956 |
| Direction reversals | 211,674,744 |
| Forward positive to negative | 118,182,393 |
| Forward negative to positive | 93,492,351 |
| Reversal share | 18.3549% |
| Eligible prime centers | 50,847,532 |
| Centers with a reversal at least once | 49,830,867 (98.0006%) |
| Most reversals at one center | 16 (three centers) |
| Reversals with both roots in adjacent prime gaps | 27,732,640 |

These are overlapping windows, not independent observations. The per-center denominator includes centers with at least one valid window, including boundary centers; available depth varies. The 98% describes only this finite experiment, not a probability or universal rule. Reciprocal orientation exchanges the directional subtotals with no change in the overall reversal count.

Representative scale rows (h is the parent level's distance in prime-index steps, with fine level h/2):

| h | Same-center reversals | Share of valid parent windows | Parent balance root in an adjacent prime gap |
|---:|---:|---:|---:|
| 1 | — | — | 100.00% |
| 2 | 12,750,814 | 25.08% | 80.77% |
| 4 | 12,771,354 | 25.12% | 61.81% |
| 16 | 12,789,975 | 25.15% | 33.91% |
| 256 | 12,832,991 | 25.24% | 9.69% |
| 4,096 | 12,911,906 | 25.40% | 2.82% |
| 16,384 | 12,707,880 | 25.01% | 1.41% |
| 65,536 | 11,465,130 | 22.61% | 0.43% |
| 131,072 | 6,990,583 | 13.82% | 0.07% |
| 262,144 | 1,200,728 | 2.39% | 0.00% |
| 524,288–16,777,216 | 0 | 0.00% | 0.00% |

At h=262,144 all valid parent roots have at least ten intervening primes between root and central prime. Very broad intervals in this finite sample all have Q<1; from h=524,288 the consecutive compared signs agree. This does not settle the behavior at much higher primes or different index scales. The inherited result about reversals at fixed h as the center moves is a different question from this study's changing h at fixed center.

For an example of repeated crossings, the prime 463,833,281 changes sign 16 times as successive scales increase. The complete exact track is retained in output/max-reversal-track.csv.

### Near zero versus exactly zero

For h=2, using the descriptive threshold |Z|≤10⁻⁸:

- 4,937,166 of 12,750,814 reversing parent windows qualify (~38.72%).
- 7,728,323 of 38,096,716 non-reversing parent windows qualify (~20.29%).
- 3,382,084 reversing windows have both fine and coarse normalized contrasts within the threshold (~26.52%).

The threshold is illustrative, not an optimized or significance-tested criterion. Near-zero endpoints may be enriched among reversals at this scale, but near-zero balance alone is not sufficient or necessary for a reversal. Moreover, an actual crossing is defined by the sign change rather than the threshold.

A particularly close nonzero case is b=999,986,173 with coarse endpoints 999,986,167 and 999,986,179. Here ac−b²=−36 and

    |Z| = 18/999972346191185911 ≈ 1.80004978 × 10⁻¹⁷.

The root is only about 1.8×10⁻⁸ below b, and the fine and coarse signs differ. Ordinary double precision can hide this distinction and report Q=1. Exact arithmetic does not. There is no discrete exact cancellation even in this example.

## 6. What this supports for PDC

1. Treat zero as a neutral **relation**, not necessarily a new number placed at a physical coordinate.
2. Attach a distinct candidate junction to each unordered pair of outer primes; its real coordinate is their geometric mean.
3. Use the paired orientation signs to label the two sides of a junction. A sign change across levels identifies an arithmetic crossing shared by both orientations.
4. A path that swaps the fractions can preserve their sum and product while reversing their contrast. Reciprocity instead reverses the contrast and inverts the product. They are distinct, compatible operations.
5. A junction need not be in the immediate gap of the central prime. Root location can be local or cross many prime-index positions depending on scale.
6. The earlier proposed zero cylinder can potentially represent these balances, but do not conflate this with 0/1, 0/(−1), ±1/0 or 0/0. Standard arithmetic leaves denominators of zero undefined; retaining labels for those expressions is a separate geometric-design hypothesis.
7. The positive/reciprocal orientations tested here are not the same as positive/negative signed integers. Applying sign changes to both fractions would be another independent operation and requires its own explicitly defined placement.

The exact identities work for positive ordered numbers generally, not just primes. Prime-specific here are the chosen digital samples, nonexistence of rational geometric means for distinct primes, and empirical distribution of crossings. No novel prime law or necessity of a particular geometry is claimed.

## 7. Reproduction and independent checks

- junction.cpp: exact integer census; prior-sieve.cpp: inherited sieve reference, unchanged copy.
- run.sh: builds with C++17/OpenMP and reproduces the full and small scans without network access.
- verify.py: independent exact rational and trial-division checks through 10,000; validates both orientations and reflection, reversal interpolation, examples, and reconciles all 25 full-scale rows with the preceding hierarchy results.
- reference-hierarchy-layers.csv: unchanged input from preceding hierarchy archive.
- output/junction-by-scale.csv: exact counts by level, zero-junction locality, signs, crossing fractions and threshold counts.
- output/center-track-counts.csv: distribution of actual available levels and reversal counts.
- output/max-reversal-track.csv: exact rational track for a representative 16-crossing center.
- output/examples.csv: exact representative and closest-root examples.
- output/summary.txt and verification.json: census and verification receipts.
- small/: independent small-bound raw data.
- plot.py and PDC-Zero-Junction-Overview.png: numerical and schematic visualization.
- prior-integrity-check.txt: preexisting local files checked against their previous manifest, 379 unchanged at the time of the check.

Reproduction: extract this archive into a new directory, then run `sh run.sh` (requires sufficient memory for the 1-billion ceiling and a C++17 compiler with OpenMP). Optionally run `python3 plot.py` with NumPy and matplotlib. The verification passed 10,244 exact small-window checks, 1,829 exact interpolation checks, 102 example-row checks, and reconciliation of 25 full-scale rows.

The prior Prime-Ratio-Hierarchy-Study.zip was read, not modified. SHA-256 at intake: 569c20ac7ecbcd4bc16dfd84c6c8155feebe639605a79cd8cde53c742bcc019a. The inherited reference CSV SHA-256: b9cc48e4e735e7dfd319e96bb5633f9235c3db21ed7e4a61bab0f0c916bbbbb0.

This new independent fork does not overwrite or relocate prior research.
