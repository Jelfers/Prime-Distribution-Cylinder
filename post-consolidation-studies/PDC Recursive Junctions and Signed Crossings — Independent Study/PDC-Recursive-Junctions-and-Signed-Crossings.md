# PDC — Recursive Junctions and Signed Crossings

**Independent research fork | December 28, 2026 | Joshua Elfers**

## 1. Scope and continuity

This study extends two earlier independent forks: the geometric-mean zero junctions and the alternating prime-ratio families. They were read without modification. It asks (A) what happens when junctions themselves become anchors, and (B) what opposite-sign prime ratios reveal about intervening fractions, actual zero crossings, reciprocal orientation, and possible imaginary paths.

Reciprocal orientation means replace each ordered operand with its reciprocal, preserving its original slot. Signed orientation is an additional independent choice. The recursive positive-anchor census excludes the optional unit seed 1; the signed fraction census retains r₀=1/2 to match the alternating-family study. Neither a cylinder nor a physical force is assumed.

## 2. Recursive geometric means as new anchors

Let p_j be the j-th prime, p₁=2. Start with A⁽⁰⁾_j=p_j. The inherited local junction is the geometric mean of the neighboring anchors. Define

    A⁽ᵏ⁺¹⁾_j = sqrt(A⁽ᵏ⁾_(j−1) A⁽ᵏ⁾_(j+1)).

At every level define x=A_(j−1)/A_j, y=A_j/A_(j+1). All four operations remain meaningful:

    S=x+y, D=x−y, M=xy, Q=x/y,
    Z=(Q−1)/(Q+1)=D/S,
    d=log Q = log A_(j−1) + log A_(j+1) − 2 log A_j.

S,D,M,Q transform under reciprocity as (S/M, −D/M, 1/M, 1/Q). Z and d exactly negate. The new anchor relative to the old one is

    A⁽ᵏ⁺¹⁾_j / A⁽ᵏ⁾_j = sqrt(Q⁽ᵏ⁾_j).

Thus d>0 means the next junction is higher than its current anchor; d<0 means lower. A change of sign across successive recursive layers is a genuine turning point of the anchor trajectory. Reciprocal anchor positions move in the opposite direction. A sign reversal guarantees a continuous zero of signed contrast under any continuous interpolation joining the two contrast values; a precise crossing parameter depends on the chosen interpolation.

The entire recursion can be written exactly:

    A⁽ᵏ⁾_j = product[r=0..k] p_(j−k+2r) ^ (binomial(k,r)/2^k).

The new anchors are strictly increasing with j at each level and lie between the outermost original primes used. At k≥1, an outer prime has exponent 1/2^k. Unique prime factorization then proves that every such anchor is irrational: raise a purported rational equality to 2^k and compare valuations. Distinct support sets also distinguish anchors at different levels and indices (within this construction).

Furthermore

    d⁽ᵏ⁺¹⁾_j = (d⁽ᵏ⁾_(j−1)+d⁽ᵏ⁾_(j+1))/2.

No actual centered window can have Q=1, because raising Q to 2^k leaves a nonzero exponent of an outermost prime in its numerator. So even the new irrational anchor hierarchy has exact neutral junctions between its discrete anchors, not exact equality of consecutive neighboring ratios at the anchor sites.

### Why compare a second recursion?

The first rule omits the current anchor; it averages the two flanking anchors. It alternates prime-index parity. A second, equally natural rule places a new anchor between adjacent old anchors:

    B⁽ᵏ⁺¹⁾_i = sqrt(B⁽ᵏ⁾_i B⁽ᵏ⁾_(i+1)).
    B⁽ᵏ⁾_i = product[r=0..k] p_(i+r) ^ (binomial(k,r)/2^k).

Its curvature recurrence is d⁽ᵏ⁺¹⁾_i=(d⁽ᵏ⁾_i+d⁽ᵏ⁾_(i+1))/2. Comparing fixed left index i moves the effective center by half an original index each level; unlike A this is not the identical physical anchor center. A third control addresses that distinction by doing two adjacent midpoint passes and re-centering: the fixed-center log stencil [1,2,1]/4. It preserves the current center with twice the weight of either neighbor.

Both positive-anchor constructions commute with inversion because the log is linear and log(1/A)=−log(A). No additional new force or rule is required for the reciprocal branch. Reciprocal counts are identities, not separate independent samples.

## 3. Executed results

All 50,847,534 primes through 1,000,000,000 (last 999,999,937) were enumerated and both A and B recursions tracked through level 32. Level 0 is the original, not an extra recursive pass. The sign of d at level 0 was computed from exact integer products using stable log1p(delta/b²); subsequent weighted log averages use double precision, with a conservative local magnitude screen and 113-bit quad-precision recomputation of potential cancellation signs. The screen is a numerical safeguard, not a formal rounding-error certificate. Exact zero impossibility is proved by prime factorization independently of the numerical scan. Distinct windows overlap heavily and are not independent trials.

| Measurement | Centered, flanking A | Adjacent B |
|---|---:|---:|
| Windows including level 0 | 1,677,967,500 | 1,677,968,028 |
| Same-index between-level comparisons | 1,627,119,968 | 1,627,120,496 |
| Sign reversals | 1,519,262,032 | 189,746,388 |
| Share reversing | 93.3712% | 11.6615% |
| Indices at least one reversal | 50,794,958 | 50,838,400 |
| Most reversals observed at one index | 32 | 10 |
| Candidates recalculated in quad precision | 5,982 | 0 |

For A, each comparison is the same centered prime-index site; for B, it is the same left index and a moving effective center. The count of indices with at least one reversal includes differing available depths near the ends. For A, 25,405,918 fixed indices reversed on all 32 transitions (among 50,847,468 indices with 32 transitions available, ~49.96%). One example is original prime 139 (index 34), whose d signs are +, −, +, −, ... through level 32. Its numerical log contrast falls in magnitude overall but not monotonically at every step. For B, the maximal example (left index) is 736,153,153 with 10 reversals. Representative exact-in-form track data and sampled log values are retained.

| Level | A reversals | B reversals |
|---:|---:|---:|
| 1 | 75.6060% | 34.4283% |
| 2 | 83.9155% | 25.2473% |
| 4 | 89.3257% | 18.3547% |
| 8 | 92.5961% | 13.3659% |
| 16 | 94.8319% | 9.6125% |
| 24 | 95.8063% | 7.8989% |
| 32 | 96.3802% | 6.8664% |

The amplitude decreases in both, despite opposite trends in frequency of sign reversal. From level 0 to 32 mean |log Q| falls from 3.02421e−7 to 9.27119e−8 in A and 1.42631e−8 in B. At level 32 A's neighboring sites have opposite signs 94.7271% of the time, while B's neighboring sites have opposite signs only 13.5317%.

### Control: is the oscillation caused by primes or the rule?

A pure alternating signal d_j=C(−1)^j is sent to −d_j by the flank-only stencil and to zero by the adjacent stencil. The center-retaining fixed-center stencil [1,2,1]/4 also sends that signal to zero. More generally e⁽ᵏ⁾_j=(−1)^(j+k)d⁽ᵏ⁾_j obeys the same centered averaging recurrence. The flanking rule preserves the alternating component while smoothing each parity strand; it switches which original parity supplies each fixed index at each step. This is an arithmetic property of averaging and does not require primes.

To test this, repeat to 128 levels through 10,000,000 (664,579 primes) and compare with a deterministic shuffle of the same prime gap multiset (first unit/even-prime steps retained; shuffle seed 20261228). The shuffled values are not a prime sequence. The full census above and this smaller control are distinct experiments.

| Level | A primes | A shuffled gaps | B primes | B shuffled gaps | Fixed-center retaining, primes |
|---:|---:|---:|---:|---:|---:|
| 1 | 75.8655% | 74.6769% | 34.5849% | 34.9943% | 25.1519% |
| 8 | 92.7661% | 92.0355% | 13.4195% | 13.2299% | 2.5038% |
| 32 | 96.4830% | 96.0800% | 6.9115% | 6.7843% | 0.6108% |
| 128 | 98.2993% | 98.0734% | 3.5095% | 3.4420% | 0.1495% |

A single matched shuffled control is not a statistical null distribution, but it is strong evidence that the principal oscillation is generated by the selection of alternating strands, not exclusively by primes. Actual primes determine amplitudes, exact junction coordinates and sampled sign sequence. The numerical evidence does not establish the limiting rates as depth tends to infinity. Under monotone equally spaced positive integer anchors every initial log curvature is negative and averaging keeps it negative; no reversal mechanism is automatic for *all* inputs.

## 4. Opposite-sign members of alternating prime-ratio families

For four consecutive entries a,b,c,d (with optional a=1), set x=a/b>0, y=b/c>0, z=c/d>0. The former O3/O4 study used x,z to recover y. Now use u=−x and v=+z.

| Operation | Signed result | Reciprocal signed result |
|---|---|---|
| S=u+v | z−x=(bc−ad)/(bd) | −S/(xz) |
| D=u−v | −(x+z)=−(bc+ad)/(bd) | D/(xz) |
| M=uv | −xz=−ac/(bd) | 1/M |
| Q=u/v | −x/z=−ad/(bc) | 1/Q |

The same ordinary reciprocal identities S'=S/M, D'=−D/M, M'=1/M, Q'=1/Q apply; because M is negative, addition reverses sign whereas signed subtraction remains negative. Relative balance uses

    E = S/(v−u) = (bc−ad)/(bc+ad).
    E' = −E.

The exact balance condition is S=0 iff Q=−1 iff E=0 iff x=z. It is no longer a subtraction-zero and division-one condition, as in the positive pair. The direction-bearing operation switches from subtraction to addition.

At nonmatching distinct consecutive-prime ratios x≠z by unique factorization (including the optional unit). A matching sign mirror always has exact zero addition.

### The requested example and shorter gaps

| Pair (negative, positive) | Sum | Difference | Product | Quotient |
|---|---|---|---|---|
| −2/3, +5/7 | 1/21 | −29/21 | −10/21 | −14/15 |
| −3/2, +7/5 (reciprocal) | −1/10 | −29/10 | −21/10 | −15/14 |
| −2/3, +3/5 (adjacent) | −1/15 | −19/15 | −2/5 | −10/9 |
| −3/2, +5/3 (reciprocal) | 1/6 | −19/6 | −5/2 | −9/10 |
| −2/3, +2/3 (same ratio) | 0 | −4/3 | −4/9 | −1 |
| −3/2, +3/2 (reciprocal) | 0 | −3 | −9/4 | −1 |

The signed quotient still exposes the missing bridge's **magnitude**:

    |−14/15| = (2×7)/(3×5).

Factor 15 into ordered primes 3,5 to recover 3/5. The sign of the intermediate member is not determined by these data; both +3/5 and −3/5 can be assigned. The reciprocal quotient exposes 5/3. Other arithmetic retains the prior unsigned factor placements: sum/difference switch roles and signs; product is negative. The bridge plus the known consecutive sequence gives the adjacent 1/2 (seed convention) and 7/11. It is recovery of known indexed relations, not a prediction of missing primes.

On the real number line the interval [−2/3,+5/7] contains −7/11, −3/5, −1/2, zero, +1/2, +3/5, +7/11, and +2/3; it contains infinitely many other rationals and irrationals too. Even though 7/11 is later by prime index, its magnitude is inside the signed interval. Index order and ordinary numerical size are not the same. In the reciprocal interval [−3/2,+7/5], neither ±5/3 is contained: inversion takes each nonzero interior point to its own inverse and is discontinuous at zero.

### Actual membership of the intervening fraction

Count whether each of ±y belongs to [−x,+z]. A negative bridge fits iff y≤x, a positive one fits iff y≤z. With distinct ratios inversion reverses both inequalities. Thus a window holding both bridge signs in the forward orientation holds neither in reciprocal orientation, and vice versa; the windows with one sign retain one but switch its side.

| Magnitude bridge membership | Forward | Reciprocal |
|---|---:|---:|
| Both signs | 17,021,738 (33.4760%) | 17,021,738 |
| Exactly one sign | 16,804,056 (33.0479%) | 16,804,056 |
| Neither sign | 17,021,738 (33.4760%) | 17,021,738 |

The counts of both and neither correspond to local minima and maxima in the ratio sequence. These extrema must alternate, so the counts differ by at most one in any finite sequence of distinct neighboring values. Exact aggregate equality in this sample is not prime-specific.

## 5. Signed exact census and exact zero

Enumerate (−r_i,+r_(i+s)) for strides s=0,1,2,4,8,16,32, r_i=p_i/p_(i+1), with unit p₀=1. Stride=0 is a mirror pair, stride=1 adjacent ratios, stride=2 same alternating family. Integer cross-products give exact addition sign and exact normalized balance criteria. Both reciprocal orientations follow the exact transformation above and are not counted twice. These seven census sets overlap.

| Stride | Windows | Positive sum | Negative sum | Exactly zero |
|---:|---:|---:|---:|---:|
| 0 | 50,847,534 | 0 | 0 | 50,847,534 |
| 1 | 50,847,533 | 26,086,936 | 24,760,597 | 0 |
| 2 | 50,847,532 | 26,869,652 | 23,977,880 | 0 |
| 4 | 50,847,530 | 26,831,350 | 24,016,180 | 0 |
| 8 | 50,847,526 | 26,835,723 | 24,011,803 | 0 |
| 16 | 50,847,518 | 26,838,894 | 24,008,624 | 0 |
| 32 | 50,847,502 | 26,848,834 | 23,998,668 | 0 |

305,085,141 nonmatching signed pairs yielded no exact zero sum. All 50,847,534 matching pairs yielded exact zero in both orientations. For stride 2, 11,172,193 sums have |S|≤10⁻⁸ in each orientation; 19,346,235 have |E|≤10⁻⁸ (identical under reciprocity). Closest normalized balance over stride 2: 6/999972350191130615, about 6.00017e−18, for a,b,c,d=(999986171,999986173,999986177,999986179). It is not zero. Distinct prime-ratio magnitudes cannot cancel exactly, but matching signs cancel independently of primeness.

## 6. Three different recursive routes across opposite signs

The endpoint interval contains zero, but a *chosen path* determines how and whether it reaches zero. Here are three different exact constructions.

### A. Real linear midpoint recursion

For u=−x,v=z, interpolate

    R(t)=(1−t)(−x)+t z, 0≤t≤1.
    R(t*)=0 at t*=x/(x+z)=ad/(ad+bc).

The midpoint is S/2; for the requested pair it is 1/42. The exact zero occurs at t=14/29, ~0.482759, not the midpoint. Interpolating the reciprocal endpoints independently puts zero at t'=z/(x+z)=1−t*=15/29; its midpoint equals −1/20. A matched pair gives t=t'=1/2. Real reciprocal of the original path R(t) is instead undefined at its zero and diverges with opposing signs as t approaches it. These are different paths.

Repeatedly bisecting each interval creates t=m/2^k. A rational zero is hit at finite depth iff its reduced denominator is a power of two. For nonmatching prime-ratio pairs, gcd(ad,bc)=1 even for stride 1 (outer prime factors versus the middle square). Thus a finite dyadic hit requires ad+bc to be a power of two. The scan found **zero such hits among all 305,085,141 nonmatching pairs across the six nonzero strides**. Every matching pair hits zero at level 1. This is finite evidence, not a proof of impossibility in all prime pairs. For nonconsecutive ratios, −3/7 and +11/17 is a counterexample to a blanket impossibility: t=51/128, reached at depth 7.

### B. Fraction-coordinate (homogeneous) interpolation

Retain numerator and denominator as separately oriented coordinates. Interpolate between vectors (−a,b),(c,d):

    H(t)=((1−t)(−a)+t c, (1−t)b+t d).
    numerator = 0 at t=a/(a+c).

For −2/3,+5/7 this is t=2/7 (not 14/29). With integer weights c and a, respectively:

    c(−a,b)+a(c,d) = (0,bc+ad).
    For the example: 5(−2,3)+2(5,7)=(0,29).

So the cancellation produces the fraction expression 0/29, which reduces numerically to 0/1. Swapping coordinates produces 29/0 at the *same parameter*. This is a pole marker, not a defined real number. Approaching from opposite sides has reciprocal limits with opposite signs. Negating the whole vector preserves the ordinary ratio while reversing the label, yielding (0,−29) and (−29,0). Thus the four oriented expressions the user has been interested in—0/1, 0/(−1), 1/0, −1/0—are naturally represented after separately scaling and labeling the two coordinate axes. Ordinary projective identification does not distinguish simultaneously negated pairs; retaining the sign label would be an extra modeling choice. Neither 0/0 nor division by zero is assigned a conventional real value.

Here a finite dyadic hit requires a+c a power of two for nonmatching prime numerators. The exact census found 18 nonmatching events across the six tested nonzero strides: 3,4,4,2,3,2 for stride 1,2,4,8,16,32 respectively. The deepest was stride 16, t=130973/262144, first reached at level 18. A small stride-2 example −5/7,+11/13 reaches 0/142 using integer weights 11 and 5 at t=5/16 (level 4), and swaps to 142/0. All matching pairs hit at level 1. The requested −2/3,+5/7 has t=2/7 and therefore no exact dyadic hit in this particular interpolation.

### C. Geometric midpoint recursion in complex space

The geometric mean of opposite signs no longer lies on the real axis, because

    sqrt(uv) = sqrt(−xz) = ± i sqrt(xz).

For the example, the two complex midpoint choices are ± i sqrt(10/21)≈±0.69006556i. Under exact reciprocal inversion +i sqrt(10/21) maps to −i sqrt(21/10)≈−1.44913767i; the other branch maps to the opposite reciprocal. For matching −x,+x the two choices are ±ix. The magnitude of each geometric midpoint is between the endpoint magnitudes; it never equals zero. For a fixed signed product, these are the two algebraic roots.

One consistent lifted-log midpoint construction chooses phase π (or −π) for the negative endpoint and phase zero for the positive endpoint. For the upper branch,

    z(t)=exp((1−t)(log x+iπ)+t log z_magnitude).

Recursive midpoint bisection produces dyadic t=m/2^k along this path, and 1/z(t) gives the inverse on the lower side. No finite point of this path equals zero. Log radius is linear in phase; the resulting path is a log-spiral arc when endpoint magnitudes differ, and a semicircle if equal. This is a property of this chosen log interpolation, not an inference that PDC as a whole is a spiral or circle. Taking principal complex square roots independently at every stage can change paths; lifted branch labels must be carried explicitly. The archive provides dyadic sample paths through depth 8 and a numerical diagram.

### Shrinking the *numerical* gap

Reducing index stride does not necessarily bring both endpoints closer to numerical zero, because consecutive prime ratios cluster near 1 at large primes. To deliberately approach zero choose a fixed prime numerator a=2 and a larger prime denominator p, with matched signs −2/p,+2/p. The sum remains exactly zero, their distance is 4/p, and the midpoint complex roots ±2i/p approach zero. The inverted signed pair has endpoints −p/2,+p/2 with distance p and roots ±ip/2, moving farther away. This is a different ratio sequence from the four original consecutive/alternating options, chosen as a control of ordinary magnitude.

| Denominator p | Forward distance 4/p | Reciprocal distance p |
|---:|---:|---:|
| 3 | 1.333333 | 3 |
| 101 | 0.03960396 | 101 |
| 10,007 | 0.0003997202 | 10,007 |
| 1,000,003 | 0.000003999988 | 1,000,003 |
| 999,999,937 | 0.000000004000000252 | 999,999,937 |

Zero is approached in the direct magnitude orientation while the reciprocal orientation separates without bound. It is not reached by nonzero individual endpoints at any finite denominator.

## 7. Joint arithmetic of alternating families with signs

The earlier exact reconstruction of the wider ratio layer still holds with signs. For family pairs (x,z) and (y,w) write S₀,D₀,M₀,Q₀ and S₁,D₁,M₁,Q₁ for all four operations. All operands nonzero. For X=xy,Y=zw,

    X+Y=(S₀S₁+D₀D₁)/2
    X−Y=(S₀D₁+D₀S₁)/2
    XY=M₀M₁
    X/Y=Q₀Q₁.

This remains true after inverting all four signed inputs. It also reveals a new routing distinction: a signed interval crosses zero exactly when its two endpoints have opposite signs, i.e. its product is negative. The wider interval crosses zero iff exactly one of the two component family pairs crosses zero. Two crosses cancel sign parity, rather than requiring a wider crossing.

Example: x=−2/3,z=+5/7 and y=−3/5,w=+7/11 give X=+2/5,Y=+5/11 (two component crossings, neither grouped endpoint negative). Change y to +3/5 and leave w=+7/11: X=−2/5,Y=+5/11, yielding S=3/55, D=−47/55, M=−2/11,Q=−22/25. Its reciprocal wider layer yields S=−3/10,D=−47/10,M=−11/2,Q=−25/22. Independent exact checks for all 16 sign assignments and both reciprocal orientations across 1,226 small five-entry blocks passed.

## 8. What to retain, and what not to claim

- The recursive junction hierarchy is closed under reciprocal inversion. It generates irrational anchors and a provable link between anchor motion and local ratio balance.
- Flank-only and adjacent averaging are different transport/channel rules. One preserves alternating parity and strongly promotes oscillatory turning; the other suppresses it. The control indicates this is not a prime-specific discovery. Exact prime values control the detailed paths and coordinates.
- Opposite-sign ratios switch which arithmetic operation signals balance: + goes to 0 and ÷ to −1. Products and quotients stay negative. The missing prime-ratio magnitude is still retrievable, while its sign needs an orientation decision.
- Actual real zero, oriented numerator-zero / reciprocal denominator-zero, and imaginary geometric means are compatible distinct pathways; they are not numerically interchangeable. The real crossing coordinate depends on interpolation.
- Multiplying two crossings cancels sign parity, whereas multiplying a crossing and a noncrossing preserves one. This is a precise way to model signs in a hierarchical transport layer.
- There is no evidence yet that these rules force a cylinder/knot, a particular physical attraction/repulsion, or a new law about prime distribution. The experiments use selected recursive kernels and strides; additional rules must be specified rather than inferred from the picture.

## 9. Reproducibility and verification

The full scan uses a locally compiled C++17/OpenMP sieve and data reductions; no external computation services. Numerical curvature magnitudes and deep-window sign censuses use stable logarithmic arithmetic and quad screening as documented. Exact signed products, bridge membership, dyadic depth conditions, and sample values use integer comparisons. The two orientations are related by exact identities, not apparent numerical agreement. The optional image and complex path samples are computed locally from the equations.

Independent Python fraction and trial-division verification passed 21,978 recursive log-curvature sign checks via **exact integer power products** through prime 10,000; 8,540 signed-window tests including both orientations; 1,227 bridge factor recoveries and membership checks; 2,473 dyadic hit validations; 39,232 grouped arithmetic sign-assignment tests; and 66 independent 80-digit recomputations of representative full-depth tracks. Earlier level-0 and stride-2 counts were reconciled; full histograms were reconciled with recorded transitions. The extra center-retaining control is computed independently in its own C++ source, not an independently exact full census.

Files:
- recursive.cpp, prior-sieve.cpp (unchanged inherited sieve copy), center-retaining.cpp, run.sh, verify.py, paths.py.
- output/: full 1-billion census; levels, extrema, signed arithmetic, exact dyadic cases, path samples and verification.
- deep/: 10-million, 128-level recursion plus fixed-center-retaining control; shuffled/: matched gap-shuffle control, seed 20261228.
- small/: exact-check reference census through 10,000, depth 8.
- inherited-junction-by-scale.csv: byte-identical input copy from prior zero-junction study; inherited.sha256 and prior-before.sha256 identify earlier files; prior-integrity-check.txt confirms previously present local files unchanged.
- PDC-Recursive-Signed-Overview.png: plots of computed observations and chosen path illustration.
- package-checksums.sha256: archive contents, excluding itself.

Reproduce in a new extracted directory with `sh run.sh` (C++17, OpenMP and libquadmath; the 1-billion scan requires sufficient memory). Python verification uses standard library only; `python3 paths.py` optionally requires NumPy and matplotlib. No preexisting research was updated or moved.
