# PDC — Elementary and Compound Wells
Joshua Elfers | Independent research fork | December 29, 2026

## Research question and continuity
Does a single well between adjacent integers behave differently from a compound well with one or more internal integer anchors? Compare the unique adjacent positive primes 2,3; unit anchoring (1,n); anchoring at 2 and 3; consecutive prime gaps 2 and 4; recursive decompositions and inherited nested twin-prime wells. No existing model or file is modified. No new geometric force or operator is presumed.

Inherits the previous independent study, PDC Nested Twin-Prime Return Periods and Whole-Number Layers (Drive folder 1OFnU2bidiI0Y3viEUjrNQCbrEQIRDu0A), in particular the 10,575 m -> 3m links, 49 maximal three-center chains, and exact modular rotation clock. Copied source CSVs are included unchanged. Their SHA-256 hashes are in SHA256SUMS. This study uses the ordinary numerical coordinate r, with modular return period equal to its reduced denominator (integer returns in one step). This is not the earlier PDC phase h(r)+lane/4, a physical oscillation, or an assertion of new number theoretic laws. For the reciprocal orientation, invert each input fraction before computing. Negative signed copies have the same denominator; both-negative operands negate addition/subtraction and preserve multiplication/division, while a single negative swaps sum/difference up to sign and negates product/division. Negative endpoint reflection preserves positive endpoint ratios when both endpoints change sign. The four prior placement layouts/fraction orientations and zero/imaginary geometry are not recomputed here; this fork isolates the arithmetic that can later be placed on them. All calculations below use nonzero endpoints.

## 1. Separate the two kinds of wells
Elementary E(k) = k/(k+1), one interval between neighboring integers. Compound W(a,b) = a/b for 1 <= a < b, and reciprocal b/a. It can be represented directly or as a product of elementary factors E(a)*...*E(b-1). There are b-a elementary edges and b-a-1 internal integer anchors, not a finite count of all fractional junctions. Infinitely many rationals exist even in an elementary well; the count is at the integer-resolution layer.

A single well has no internal integer at which to define a two-child operation. Nonetheless one may perform operations on its endpoint residuals 1/a,1/b (or a,b). A compound well has two-child operations as well as ordinary endpoint operations. Do not conflate these with operating on the entire list of elementary ratios.

For coprime endpoints a,b, endpoint residuals have +,-,* reduced period ab; division b/a period a. Reciprocated endpoint residuals yield integer +,-,* (period 1), division a/b period b. Adjacent integers are always coprime, so this is not exclusive to primes. The endpoint pass explicitly evaluated all four both orientations for adjacent endpoints, all unit-anchored pairs, consecutive prime gaps, 2-to-prime and 3-to-prime pairs through 1,000,000: 17,883,904 labeled exact results.

2 -> 3: direct 2/3, reciprocal 3/2, clock 3 and 2. This is the only consecutive positive-prime gap of width 1, since 2 is the only even prime. It has one elementary edge and no internal integer. At endpoints 1/2 and 1/3: + = 5/6, - = 1/6, * = 1/6, / = 3/2; reciprocal inputs 2,3 give 5,-1,6,2/3. The common endpoint period is 6. Equality of subtraction and multiplication here is a generic identity for consecutive integers, not a prime-only effect. Unit 1 -> 2 is another elementary edge, but not a prime pair, and its corresponding clocks are 2 and 1. The same direct numerical fraction 2/3 also appears at 4/6 and 6/9; those representations have different integer subdivisions, not different rational values.

## 2. Two-child arithmetic at an internal junction
For a<c<b, set x=a/c, y=c/b. In the reciprocal orientation set x'=c/a, y'=b/c.

| Operation | Proper | Reciprocal |
|---|---|---|
| + | (ab+c²)/(bc) | (ab+c²)/(ac) |
| - | (ab-c²)/(bc) | (c²-ab)/(ac) |
| * | a/b | b/a |
| / | ab/c² | c²/(ab) |

Multiplication exactly reconstructs the unsplit well independently of c. Other operations preserve a different aspect of the intermediate path rather than generally reconstructing a/b. If a,b are distinct primes and c is coprime to both: exact periods for the two orientations are respectively (bc,bc,b,c²) and (ac,ac,a,ab). For consecutive primes p,q with q<2p, every internal integer c is coprime to both. The bound q<2p was checked for all 50,847,533 gaps in this run (also follows in general from Bertrand's postulate).

Therefore a reciprocal division retains the same endpoint-product period pq at every internal junction; the proper division depends on c². A common integer reference layer L=pq contains every reciprocal division output; a layer refined to L*powers as needed, specifically pq*c² for the two quotient periods together, contains both. Since pq and c² are coprime, knowing the reciprocal period alone cannot encode which c was chosen. Add/subtract additionally have the cross-periods of the middle anchor and one endpoint.

Example 3 -> 4 -> 5:
proper outputs 31/20, -1/20, 3/5, 15/16; reciprocal outputs 31/12, 1/12, 5/3, 16/15.
Example 7 -> 9 -> 11:
proper 158/99, -4/99, 7/11, 77/81; reciprocal 158/63, 4/63, 11/7, 81/77.

For odd prime endpoints let m=(p+q)/2, h=(q-p)/2. The exact identity m²-pq=h² gives proper midpoint quotient 1-h²/m² and reciprocal 1+h²/(pq).
Gap 2: h=1, a one-unit square deficit; gap 4: h=2, a four-unit square deficit. Twin midpoint is even (multiple of 6 for p>3); gap-4 midpoint is odd (multiple of 3). These are consequences of parity and residues modulo 6, not fitted patterns. For gap 2 the midpoint is the only internal integer; for gap 4 there are three choices, two even and one odd composite. At 7 -> 11:

| Split c | Proper division | Reciprocal division | Proper period | Reciprocal period |
|---:|---:|---:|---:|---:|
| 8 | 77/64 | 64/77 | 64 | 77 |
| 9 | 77/81 | 81/77 | 81 | 77 |
| 10 | 77/100 | 100/77 | 100 | 77 |

Here the route crosses unity without changing the reciprocal return period: c<sqrt(pq) implies proper quotient >1, c>sqrt(pq) implies <1. No internal integer gives exact equality because distinct prime product cannot be square. All consecutive prime gaps >=4 possess at least one split on each side (c=p+1 and c=q-1 suffice). A gap of 2 cannot reverse this way at integer resolution. The proper period change is not a change in the endpoint pair, but a change in the route.

## 3. Billion-integer census and bounded pattern
Fresh sieve to 1,000,000,000; 50,847,534 primes, 50,847,533 consecutive gaps, last prime 999,999,937; 130 gap widths. Gap 1: 1, gap 2: 3,424,506, gap 4: 3,424,679, gap 6: 6,089,791. Largest observed gap 282, from 436,273,009 to 436,273,291. Total elementary edges 999,999,935; possible internal composite anchors 949,152,402. All 50,847,532 compound consecutive-prime intervals evaluated on their exact midpoint using the reduced numerator/denominator formulas for all four operations and both orientations: 406,780,256 labeled results. Explicit gcd verification at low bound, high gaps, and deterministic samples; general reduction follows by coprimality proof. Every possible internal junction's two division periods are certified by the same proof and the per-gap bound, not by enumerating 949M separate records.

The integer square root of pq was computed exactly (floating estimate corrected using integer products) for every odd consecutive-prime gap. All gaps in this census satisfy floor(sqrt(pq))=m-1. This follows from the observed aggregate counts as above-unity splits can never exceed h-1; equality of aggregate and maximal possible count means each gap attains it. Exactly h-1 internal choices have proper quotient >1 and h choices <1; 449,152,435 versus 499,999,967 total. The difference is exactly 50,847,532, the number of compound intervals. This equal-to-one imbalance per compound interval is a finite computational result, not asserted beyond the bound. The condition is equivalent to h²<2m-1 (equality impossible for distinct prime endpoints), or sqrt(q)-sqrt(p)<sqrt(2). Pure reciprocity exchanges the counts. The 2/3 gap has no such choices. This is a particularly direct testable structural consequence of local well width.

## 4. Unit, 2, and 3 anchored families
1 -> n: direct 1/n, reciprocal n, periods n and 1. No factor classification of n required. At odd n>1, c=(n+1)/2 always coprime to n, so reciprocal child quotient c²/n retains full endpoint period n. At even n=2d>=4, choose c=d or d+1 (two nearest integer midpoints). The lower choice has period 1 if d even, 2 otherwise; upper period n if d even, n/2 if d odd. These are exact gcd identities, regardless of whether the destination is prime. For example 1 -> 6 via 3 produces 9/6=3/2 (period 2); via 4 gives 16/6=8/3 (period 3). At n=2 no split.

2 -> odd prime q>3: two nearest integer midpoints c=(q+1)/2,(q+3)/2, one odd and one even. In reciprocal division c²/(2q), odd c retains 2q; even c loses exactly factor 2 and gives period q. For 2 -> 5 via 3 or 4, respectively 9/10 and 8/5, periods 10 and 5. No c is a multiple of q (internal). This difference is structural, not random. General internal split c even or odd obeys the same rule. A 2-anchored compound interval is not necessarily a consecutive-prime gap.

3 -> odd prime q>3: exact symmetric midpoint c=(3+q)/2, not divisible by 3; preserves period 3q. When an internal c is divisible by 3, that factor is removed and period becomes q. Example 3 -> 11 via 6 gives 36/33=12/11, period 11; via 7 gives 49/33, period 33. For any odd distinct prime endpoints, the exact symmetric midpoint is coprime to both and preserves pq. The 3-anchored family is not unique in that respect. The 2 and 3 anchor families can include other primes as internal points.

Census: 50,847,533 odd-prime destinations for unit symmetric splits; 50,847,532 prime destinations >3 for each of 2- and 3-anchored tests, with one full and one halved nearest split per 2-anchored destination (classification by theorem). Exact independently reduced operations through 1M on all such 2,3 destinations and all 1 -> n (including composites and both near-midpoint choices for even n).

## 5. Hierarchy beyond midpoint
Exact reduced arithmetic program hierarchy.cpp through 1,000,000 (78,498 primes):
- All 921,484 internal composite-anchor choices in consecutive prime gaps, explicit gcd and proof checks for both quotient periods.
- Recursive floor midpoint binary trees subdividing each gap to its elementary leaves: 921,484 internal nodes, 999,981 leaves, depth 0 through 7; 287,950 alternative ceil split settings where indistinguishable by distance from true midpoint (only a one-step alternative at each original tree node, not every possible tree).
- 1,499,997 unit-anchored split settings and 235,488 2/3-anchored settings.
- All overlapping prime-index stride triples (stride 1,2,4,...,32768), alongside integer midpoint floor and the other nearest choice for odd spans. 1,124,898 prime-index triples. Both orientations, all four operations. Total 48,929,720 exact labeled results, including overlapping categories.

For consecutive prime-index triples (p_i,p_(i+1),p_(i+2)), proper division Q=p_i*p_(i+2)/p_(i+1)^2 is >1 in 37,779 of 78,496 cases and <1 in 40,717; no exact ties. At stride 1,024 the counts are 8,938 and 67,512; at stride 2,048, 3 and 74,399; at stride 4,096 0 and 70,306. At larger tested strides 0 above. This is a finite, overlapping-window observation, not proof of a new trend or significance. By contrast symmetric integer midpoint always has Q<1 for distinct odd endpoints, whereas the prime-index midpoint is constrained to be prime and not necessarily the numerical midpoint. The special endpoint 2 requires nearest-integer choices. Prime-index and integer-coordinate hierarchies are separate constructions; don't infer one from the other.

In recursive subdivision every multiplication child reconstructs its parent even when child endpoints are composites. Other operations depend on internal nodes: gcd cancellation can occur in composite subintervals, so pq-style clock invariance for prime endpoint intervals should not be blindly transferred to all levels.

## 6. Same rational value, different depth
All elementary-ratio lists for consecutive prime gaps through 100,000 were folded with all four operations in both orientations, left and right association. Also processed all inherited nested links and triple-start copies.
For E(a),...,E(b-1): multiplication telescopes to a/b regardless of grouping and reciprocal to b/a. Addition associative; subtraction/division not generally associative. Left-associative division equals ab/(a+1)^2 and reciprocal (a+1)^2/(ab); for a one-edge interval it is just the original fraction (no actual division). Right-associative division gives a different alternating expression in general.

All 10,575 inherited twin-center links m -> 3m and 49 inherited three-center starts: compare the starting twin interval (m-1,m+1) with its tripled and (for triple starts) ninefold versions. The triple-start ninefold scaled interval is a copy of the starting interval, NOT a claim that it is the outermost twin-prime interval itself. When scaled endpoints and middle are all multiplied by the same factor, the two child fractions are unchanged. All 84,992 two-child operation invariance checks pass. But the scaled interval now contains six or eighteen elementary steps, compared with two. Fully unfolded left reciprocal division changed return period from pq to 9pq in 10,574/10,575 triple-scale links; the seed 3->5 scaled to 9->15 instead gives 20/27, period 27 due to cancellation. All 49 ninefold copies give period 81pq. Example p=59,q=61, m=60:
- direct 59/61 = 177/183; centered split 59/60,60/61 =177/180,180/183.
- compressed reciprocal quotient = 3600/3599, period 3599, at both scales.
- fully unfolded reciprocal product still 61/59; left reciprocal division at expanded scale is 31684/32391, period 32,391=9*3,599.
- At threefold scale none of the unfolded +,-,/ values matches its compressed root (either orientation or either association), while all products match. This is observed across the 10,575 links. 492,640 labeled fold results including singleton passthroughs and repeated-category roots; these are not 492,640 independent samples.

This is the clearest candidate for why compound wells matter to PDC: endpoint values may stay identical as hierarchy changes, but arithmetic of the path can expose how many subdivisions, which junctions, and how the operator is applied. All are ordinary exact arithmetic identities, not evidence of new physical forces or intrinsically preferred geometry.

## 7. Recommendation and limits
Keep elementary edge, compound interval, chosen internal split, raw scale and reduced rational as distinct records. Adopt no extra operation yet. Track (endpoint pair, chosen c or tree, operator and association, sign and reciprocal orientation, reduced rational, modular period). A direct ratio alone discards structure. Multiplication can contract the route without changing the value; division can retain endpoint clock in reciprocal midpoint routing or expose resolution when fully unfolded. Addition/subtraction expose junction dependence via cross-denominators. Use these as testable candidate route descriptors, not imposed geometrical behavior. Next: test whether a common reference layer plus the previous routing/placement overlays distinguishes actual path histories that are numerically identical, and whether prime-index routes or geometrically symmetric routes give additional reproducible distinctions. Preserve 0/±1 and ±1/0 tags at zero, but do not divide by zero as ordinary rational arithmetic. No claim that the bounded square-root pattern, prime-index direction drift, or scaled return periods imply a new prime generator or twin-prime conjecture.

## Reproduction
Build with g++ -O3 -std=c++17; run in this directory:
- g++ -O3 -std=c++17 scan.cpp -o /tmp/pdc_scan && /tmp/pdc_scan 1000000000
- g++ -O3 -std=c++17 hierarchy.cpp -o /tmp/pdc_hierarchy && /tmp/pdc_hierarchy
- g++ -O3 -std=c++17 endpoints.cpp -o /tmp/pdc_endpoints && /tmp/pdc_endpoints
- python folds.py

CSV orientation 0 = proper inputs, 1 = reciprocated inputs. Level means gap width for gap categories, tree depth for binary tree categories, stride for index categories, scaled multiplier for scale categories, prime-destination flag in unit anchor categories. Counts are labeled outcome counts, not distinct rationals or separate statistical observations. Fold operations are ordered expressions; singleton outputs are passthroughs. The source census includes complete aggregate per gap and operation summaries, not a raw record for every arithmetic result. Inherited CSVs are immutable copies. No need to re-run external services. No earlier files changed.
