# PDC — Prime-Ratio Alternating Families: Independent Arithmetic Study

**Date:** 2026-12-28.  
**Researcher:** Joshua Elfers, with computational and mathematical assistance.  
**Status:** separate fork; no prior studies or PDC foundational specification modified. Arithmetic first; no geometry imposed.

## 1. Exact experimental definitions

Let p₀=1 be the optional unit seed (not prime), p₁=2, p₂=3, and subsequent entries increasing consecutive primes. Let rᵢ=pᵢ/pᵢ₊₁. O3 is the even-index family (1/2,3/5,7/11,13/17,...). O4 is the odd-index family (2/3,5/7,11/13,17/19,...). Study actual pairs of successive members within each alternating family: (rᵢ,rᵢ₊₂). This differs from the preceding study, which used overlapping adjacent ratios (rᵢ,rᵢ₊₁) and classified windows by starting parity. Each window is a consecutive sequence quadruple a,b,c,d with x=a/b, y=b/c, z=c/d. Here x,z are same-family operands and y is the other-family bridge.

Both orientations mean (x,z) and (1/x,1/z), with the order preserved. They do not mean negative or imaginary numbers. Denote four operation results S=x+z, D=x−z, M=xz, Q=x/z, and reciprocal-orientation values S',D',M',Q'. Ordinary arithmetic was used without an imposed trajectory, extra force or geometric interpretation.

The C++ segmented sieve enumerated every prime ≤1,000,000,000. Include only complete windows inside the bound. Counts: 50,847,534 primes, 50,847,532 four-entry windows (25,423,766 each O3 and O4), 406,780,256 individual operation results across both orientations. 50,847,531 cross-family transitions and 50,847,530 within-family transitions were examined. Exact integer cross-products were evaluated with 128-bit integers; aggregate logs/sums were computed using compensated long double. All eight outputs were recorded in the first 200 sample rows; full enumeration is reproducible from code. The scan took 29.64 seconds after sieving, and a second focused exact scan classified exceptions. The archive retains aggregate data rather than hundreds of millions of individual rows.

## 2. Mutual reconstruction

For a,b,c,d as above:

| Operation | Forward | Reciprocal |
|---|---|---|
| S | (ad+bc)/(bd) | (ad+bc)/(ac) |
| D | (ad−bc)/(bd) | (bc−ad)/(ac) |
| M | ac/(bd) | bd/(ac) |
| Q | ad/(bc) | bc/(ad) |

Products of disjoint prime factors are coprime, including the exceptional seed a=1. The fully reduced denominator of Q (or numerator of Q') is **bc**. Factor it into the two ordered primes b<c and rebuild the bridge **b/c**. In the reciprocal orientation the missing member is c/b. The remaining factors give the outer primes. The factor placement is exact at all 50,847,532 windows by arithmetic and distinct prime factors; we do not claim to have independently factored 50 million large semiprimes. An independent Python trial-division and Fraction test actually reconstructed every input quadruple and bridge from each of the eight individual operation results across the first 1,227 windows through 10,000 (9,816 reconstructions).

The other operations also preserve the quadruple, conditional on the known increasing consecutive-prime sequence. M partitions them into alternating factors a,c and b,d. S and D have reduced denominator bd, since neither b nor d can divide ad±bc; factoring it recovers b,d and their predecessors a,c. Their reciprocal reduced denominators ac identify a,c and therefore their successors b,d. The unit seed is included by convention: a product with only one prime factor in the expected two slots identifies 1 and that factor. Without the consecutive-prime construction one cannot make all those identifications from just the sum or difference. S and D together give ad and bc from their common denominator; division supplies the bridge factorization most directly.

Example O4 2/3 and 5/7: S=29/21, D=−1/21, M=10/21, Q=14/15=(2×7)/(3×5). Bridge 3/5. O3 3/5 and 7/11 originally has the O4 bridge 5/7. The initial 1/2 is supplied only by convention; the following 7/11 is directly recovered by dividing 5/7 by 11/13 (65/77). Each family reconstructs the interior members of the other from consecutive selected pairs; the boundary requires the preceding/following entry. This is information recovery, not prime prediction.

Another exact relation: M×(b/c)=a/d, or M'×(c/b)=d/a. The bridge allows an alternating-family product to become a three-step contiguous prime ratio.

## 3. Joint family arithmetic yields a wider ratio layer

Take x=a/b, y=b/c, z=c/d, w=d/e in order, with x,z in one family and y,w in the other. The two family windows each contain one of the other family's bridging fractions. Let (S₀,D₀,M₀,Q₀) be operations on (x,z), and (S₁,D₁,M₁,Q₁) operations on (y,w).

Define X=xy=a/c and Y=zw=c/e. Thus X,Y are consecutive *two-prime-step* ratios instead of the original one-prime-step ratios. All four joint operations close exactly:

- X+Y = (S₀S₁+D₀D₁)/2.
- X−Y = (S₀D₁+D₀S₁)/2.
- XY = M₀M₁ = a/e.
- X/Y = Q₀Q₁ = ae/c².

Identical formulas using S',D',M',Q' give operations on 1/X,1/Y. The cross combinations follow from ordinary distributivity; they are not exclusive to primes. Exact equality was asserted on every one of **50,847,531** five-entry blocks in both orientations. Independent Python Fraction checks reproduced 1,226 blocks and verified the first 200 saved rows. In particular the new division Q₀Q₁ returns the squared shared middle prime in its denominator (forward), and numerator (reciprocal).

Worked example:
| Operation | O4: x=2/3,z=5/7 | O3: y=3/5,w=7/11 |
|---|---|---|
| + | 29/21 | 68/55 |
| − | −1/21 | −2/55 |
| × | 10/21 | 21/55 |
| ÷ | 14/15 | 33/35 |

This reconstructs +,−,×,÷ for X=2/5 and Y=5/11: 47/55, −3/55, 2/11, 22/25. Reciprocal layer (5/2,11/5) has 47/10, 3/10, 11/2, 25/22. This operation can be applied recursively to grouped ratios, yielding a mathematical hierarchy of contiguous larger prime intervals (two-step, four-step, etc.), without defining geometry. A high-order hierarchy census beyond this first grouping was not conducted.

## 4. Cumulative cancellation distinguishes the families

Within each parity class, consecutive windows of division telescope independently:
Π (rᵢ/rᵢ₊₂) = starting ratio / last ratio of that family. Multiplying the two independent family products yields the combined endpoint ratio p_n/(3p_{n−2}), where p_n is the last prime in the census. Consecutive-prime ratios tend to 1 by the prime number theorem, giving the following exact limits.

| Family | Forward division product at 1B | Limit | Reciprocal product at 1B | Limit |
|---|---:|---:|---:|---:|
| O3 | 0.5000000180000019 | 1/2 | 1.9999999279999952 | 2 |
| O4 | 0.6666666720000003 | 2/3 | 1.4999999879999994 | 3/2 |
| Both | 0.3333333480000015 | 1/3 | 2.9999998679999925 | 3 |

Last five entries: 999999797, 999999883, 999999893, 999999929, 999999937. Exact combined quotient product = 999999937/(3×999999893). The final individual products are 999999929/(2×999999893) and (2×999999937)/(3×999999929). Numerical accumulation is approximate; exact endpoint identities hold.

For each family Σ D telescopes as start−end; forward O3→−1/2, O4→−1/3; reciprocal O3→1, O4→1/2. Alternating sums of S give start+ or −end depending on parity of number of windows; O3 limits 1.5 and −0.5, O4 limits 5/3 and −1/3; inverse limits 3 and 1, 2.5 and 0.5. These are consequences of overlap. The combined product of M over all four-entry windows is p₀ p₂/(p_{n−2}p_n)=3/(p_{n−2}p_n)≈3.0000005100000665×10⁻¹⁸. The reciprocal product diverges as n increases. O3 and O4 per-family products of M have their own factors; avoid treating them as if they separately telescope by division. Checkpoints are in family-prefix-checkpoints.csv. No monotonic trend or new prime-exclusive law is claimed.

## 5. Movement within and between families: synchronization is not universal

Compare consecutive same-family windows (rᵢ,rᵢ₊₂) → (rᵢ₊₂,rᵢ₊₄), stride 2, or adjacent opposite-family windows (rᵢ,rᵢ₊₂) → (rᵢ₊₁,rᵢ₊₃), stride 1. Movement means sign of new result minus old result, not the sign of the result itself. Every transition was compared exactly.

| Direction disagreements | Within family (50,847,530) | Across families (50,847,531) |
|---|---:|---:|
| Forward addition vs multiplication | 0 | 34,286 |
| Forward subtraction vs division | 7,536 | 25,169 |
| Reciprocal addition vs multiplication | 0 | 37,652 |
| Reciprocal subtraction vs division | 3,371 | 118,682 |
| Addition not reversing under reciprocal | 0 | 71,938 |
| Subtraction not reversing under reciprocal | 10,907 | 143,851 |
| All four reverse under reciprocal | 50,836,623 | 50,631,742 |

No individual operation result tied on any tested transition in either orientation. Multiplication and division always reverse direction upon reciprocation, since reciprocal results are exact reciprocals. Within a family the shared input makes sum and product move together algebraically. The preceding adjacent-ratio study had zero subtraction/division transition disagreements in the same 1-billion range, but **this does not extend to the alternating families**. Forward disagreement rate within a family = 0.01482078%; reciprocal = 0.00662962%. Across families no input ratio is shared between compared windows, hence the perfect sum-product coupling also breaks. All four directions reverse together 99.9785496% within families and 99.5756156% across families.

The exact first recorded within-family forward counterexample: 5471/5477, 5479/5483, 5501/5503. The difference changes from −10990/30030391 to −11046/30172949 (decreases); division changes from 29997493/30008483 to 30150937/30161983 (increases). Same underlying gap steps, 6,4,2. With positive x,y,z, subtraction's direction compares the middle ratio with the arithmetic mean of outer ratios, while division compares it with their geometric mean; reciprocal subtraction compares with their harmonic mean. This explains how opposite signs are algebraically possible even with a shared input. The new census demonstrates that the middle-mean ranges actually occur in these families.

### Gap balance isolates every observed exception

A separate focused exact scan compared raw gap pairs (g,j)=(b−a,d−c) from the old window with (h,k) from the next window. Sum balance means g+j=h+k; difference balance means g−j=h−k. The following are exact counts summed across families:

| Transition type | Relevant gap balance | Number of balanced transitions | Direction exceptions in that balance | Outside balance |
|---|---|---:|---:|---:|
| Cross | Sum: + vs × forward | 1,319,403 | 34,286 | 0 |
| Cross | Sum: + vs × reciprocal | 1,319,403 | 37,652 | 0 |
| Cross | Difference: − vs ÷ forward | 1,702,411 | 25,169 | 0 |
| Cross | Difference: − vs ÷ reciprocal | 1,702,411 | 118,682 | 0 |
| Cross | Sum: orientation non-reversal | 1,319,403 | 71,938 | 0 |
| Cross | Difference: orientation non-reversal | 1,702,411 | 143,851 | 0 |
| Within | Difference: − vs ÷ forward | 1,250,970 | 7,536 | 0 |
| Within | Difference: − vs ÷ reciprocal | 1,250,970 | 3,371 | 0 |
| Within | Difference: orientation non-reversal | 1,250,970 | 10,907 | 0 |

Within-family difference balance is equivalent to the selected gaps forming an arithmetic progression. Raw gap balance is a **necessary condition for every observed exception** in the entire census, not sufficient and not proved at arbitrary size. Explanation: x=1−g/b, z=1−j/d, so S=2−g/b−j/d, D=j/d−g/b, M=S−1+gj/(bd), Q=1+D/z. At high primes the leading-order arithmetic is controlled by raw sums and imbalances of gaps divided by nearby prime sizes. When those raw gap measures tie, smaller differences due to denominators and second-order terms can distinguish directions. This is a testable candidate mechanism, not a proof of a universal restriction. Exact data in exception-gap-balance.csv; source explain_exceptions.cpp; sample direction and aggregate reconciliation verified by verify_aggregates.py.

## 6. Outer gap recovery, and limitations

For each four-entry window define g=b−a and j=d−c; the intervening gap c−b is separate. Exact identities:
b(2−S)=(g+j)−j(d−b)/d
b(1−Q)=(g−j)+j(c−a)/c.

For all-odd-prime windows g,j are even. If both corrections are strictly less than 2, recover outer span and imbalance by rounding b(2−S) upwards to the next even integer and b(1−Q) downwards to the preceding even integer. Then g=(span+imbalance)/2, j=(span−imbalance)/2. The intervening gap is obtained from the exact bridge, not from this rounding method.

There were 50,847,530 all-odd-prime quadruples. Both outer gaps recovered in 50,847,528; two exceptions, (3,5,7,11) where both conditions fail and (17,19,23,29) where the span correction exceeds 2. The raw sign rule Q>1 iff j>g failed in three windows, including two unit/even-prime windows and (3,5,7,11). All three appear in gap-recovery-exceptions.csv. These contrast with the zero rounding/sign failures in the prior adjacent study. Q=1 never occurs, exactly because distinct primes prohibit ad=bc. Totals: Q>1 23,977,880 windows, Q<1 26,869,652 windows. The reciprocal classification swaps. This is encoding known gaps, not predicting primes.

## 7. Recommendations for PDC (not a change to the foundation)

1. Hold onto the exact bridge: each alternating family reconstructs the missing interior members of the other, given exact prime-factor placement and sequence order.
2. Hold onto joint closure: four operation results on a wider interval are algebraic functions of the two families' operation results. The two-step layer is exact and recursively extensible by multiplication of ratios.
3. Retain reciprocal cancellation as an arithmetic invariant, not evidence of a physical force. With unit seed O3 and O4 separately approach 1/2 and 2/3; jointly 1/3, inverse 3.
4. Do not legislate universal subtraction–division directional lock. Analyze the gap balance mechanism before assigning geometry to disagreement regions. These are constrained, rare arithmetic movements, not yet a proven new prime theorem.
5. Future research: compare with matched nonprime gap profiles, derive sufficient inequalities guaranteeing raw-gap dominance, and explore recursively wider interval layers and parity pairing. The present study does not impose a cylinder, fractal, knot, well, physical force, or dynamic recursion.

## 8. Reproduction and archive inventory

Run in new working directory:
```sh
g++ -O3 -std=c++17 scan.cpp -o scan
./scan 1000000000
python verify_exact.py
g++ -O3 -std=c++17 explain_exceptions.cpp -o explain_exceptions
./explain_exceptions 1000000000
python verify_aggregates.py
```
Main supports bounds ≥1000 and ≤1 billion; independent factor reconstruction is defined for bound ≥10,000 and expects 200 samples. A band counts windows by ending prime d and transitions by the starting window's ending prime, so a transition can reach beyond a decade band's boundary but never beyond the final census bound. CSV exact fractions are deliberately left unreduced to display factor placement; Python Fraction handles reduction. Sample direction records may repeat when multiple exception flags fire. The independent gap-balance pass reuses the main exact rational operation definitions but independently enumerates and classifies movement. It is not an independent implementation of primality; the Python trial-divisor check covers the smaller scale.

Files: scan.cpp, explain_exceptions.cpp, verify_exact.py, verify_aggregates.py, run-summary.txt, family-stats-by-band.csv, family-prefix-checkpoints.csv, transition-stats-by-band.csv, transition-patterns.csv, first-200-windows.csv, first-200-cross-family-blocks.csv, direction-examples.csv, exception-gap-balance.csv, gap-balance-exception-examples.csv, gap-recovery-exceptions.csv, independent-check.json, aggregate-verification.json, prior checksums and source-checksums. No binaries or full per-window census stored. Previous PDC and independent studies unchanged; 379 already archived PDC files verified via their original hashes. Prior consolidation, rolling, reciprocal and four-operation study hashes recorded separately. No paid services invoked; account-level usage accounting cannot be independently inspected.

Prior repositories:
- PDC foundational consolidation: https://drive.google.com/drive/folders/1eeuPMTRsDS5QFdrGNEWUkKtL062lPJlg
- Prime-ratio rolling study: https://drive.google.com/drive/folders/1Cr6ZwI107fhI8fS4Z4zwsjZkFW31GQ91
- Prime-ratio four operations: https://drive.google.com/drive/folders/1hjYrfwB4T01qEs8GJxTnPQoB5czBakBk
