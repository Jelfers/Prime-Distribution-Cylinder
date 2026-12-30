# Prime-ratio rolling arithmetic — independent numerical study
**December 28, 2026 | Joshua Elfers | New direction; no earlier PDC work altered**

## Research question and inherited rule
Begin with the original PDC four prime-ratio options, without any distribution geometry, phase, damping, well, matrix, or transport. Let p₀=1 be the optional **unit seed**, not a prime, and p₁=2, p₂=3, p₃=5, ... the positive primes. Let rᵢ=pᵢ/pᵢ₊₁. Option 3 takes even i, Option 4 odd i. Together they partition Option 1 (all i including seed); Option 2 removes seed. The user's arithmetic is the overlapping window of two successive ratios:
 
    Sᵢ=rᵢ+rᵢ₊₁   (rolling sum)
    Pᵢ=rᵢrᵢ₊₁   (rolling product)
    Dᵢ=2-Sᵢ     (sum deficit)
    Eᵢ=1+Pᵢ-Sᵢ  (gap interaction)
    Δᵢ=Sᵢ₊₁-Sᵢ (change)

This is ordinary arithmetic, not a PDC geometric forcing. Each window uses one ratio from each complementary family, so order distinguishes O3-first versus O4-first, not different sums of the same inputs. Changes Δᵢ compare two ratios in the SAME family as rᵢ. No external map or gate rule is imposed.

Reference: [PDC foundational consolidation (Stages 01–21)](https://drive.google.com/drive/folders/1eeuPMTRsDS5QFdrGNEWUkKtL062lPJlg), specification §3 and ledger S04, S18, S20. All prior research read-only.

## 1. Exact arithmetic identities (no numerical extrapolation)

For three consecutive elements a=pᵢ, b=pᵢ₊₁, c=pᵢ₊₂, the gaps are g=b-a and h=c-b. For genuine primes they are prime gaps; a=1 is a unit-seeded initial exception. Put x=g/b and y=h/c.

    S = a/b+b/c = 2-x-y
    P = a/c = (1-x)(1-y)
    D = x+y
    E = 1+P-S = xy = gh/(bc)
    D = (1-P)+E
    0 < E ≤ D²/4

The sum deficit measures the sum of both relative gaps; the product cancels b exactly and measures the endpoint relationship. E quantifies the extra correction from treating the two gaps separately, rather than just the full endpoint span. E>0 and is second-order in the deficit. The ratio E/D² measures gap balance, reaching 1/4 precisely for equal normalized gaps (not possible for unequal genuine prime ratios). Sum and product uniquely recover the unordered two numerical ratios as roots of z²-Sz+P=0. They do not provide a new independent prime-generation algorithm.

By the prime number theorem pᵢ₊₁/pᵢ→1, so every rᵢ→1, Sᵢ→2, Pᵢ→1, Dᵢ,Eᵢ→0. The sequences need not be monotone. Product of all successive rolling products telescopes too:

    Π_{i=0}^m Pᵢ = p₀ p₁/(pₘ₊₁ pₘ₊₂) = 2/(pₘ₊₁ pₘ₊₂).

Exact cumulative product uses endpoint primes; no huge products need be enumerated.

## 2. Full computation through 1,000,000,000

Segmented sieve inclusive of integer cutoff, unit seed prepended. Every triple whose three elements lie within the cutoff and every moving step with four available elements was evaluated. A total of 50,847,534 primes (last 999,999,937); 50,847,534 ratios, 50,847,533 rolling sums/products, 50,847,532 differences. All sum/deficit/gap-interaction/rounded-span algebra identities and relative-gap comparisons were tested using integer numerators and 128-bit cross-products; no floating point was used for up/down, raw gap exception, exact ceiling criterion or ordering/counts of extrema. Reported averages use long-double compensated summation; alternating-prefix residual is numerical validation of an exact algebraic identity. The seed is never counted as prime. Independently implemented trial division and Python Fractions through 10,000 verifies 1,228 triples, 1,227 differences and the 200 early CSV rows.

Magnitude bands classify triples by their shared middle b and changes by the STARTING middle b; only complete windows inside cutoff are counted. A decade row means the interval above the preceding power of ten and through its upper bound (not cumulative). First band b≤10. Ratio-family rows use ratio denominator as coordinate, hence slightly different boundary counts. All family labels follow original index parity even when excluding the unit seed later.

### Decade trend

| Middle prime range | Average D=2-S | Average P | Average bD/ln b | Percentage rising |
|---|---:|---:|---:|---:|
| 10–100 | 0.2121618509 | 0.8007500274 | 2.172862 | 61.904762 |
| 100–1,000 | 0.0319109143 | 0.9684023394 | 2.049566 | 64.335664 |
| 1,000–10,000 | 0.0043231042 | 0.9956830818 | 2.008042 | 56.644675 |
| 10,000–100,000 | 0.0005507244 | 0.9994493766 | 2.004708 | 55.171589 |
| 100,000–1,000,000 | 0.0000668307 | 0.9999331708 | 2.002601 | 54.349404 |
| 1,000,000–10,000,000 | 0.0000078576 | 0.9999921425 | 2.000712 | 53.675175 |
| 10,000,000–100,000,000 | 0.0000009035 | 0.9999990965 | 2.000162 | 53.173689 |
| 100,000,000–1,000,000,000 | 0.000000102141725 | 0.999999897858278 | 2.000041807 | 52.792575 |

The ordinary sum approaches 2 (not monotonically), the product approaches 1. Rescaling the deficit by b exposes the approximate absolute two-gap span; dividing that by natural log b makes the average near 2 in large bands. This agrees with the familiar average prime spacing scale log b; it does not mean individual values concentrate at 2 on this scaled coordinate. The largest rolling sum in the scan was 1.9999999939999952 at (999999191,999999193,999999197), a 6-wide prime triplet. There were 759,264 strict record highs, exact comparison (all records regenerate from source). Last triple (999999893,999999929,999999937) gave about 1.999999955999997; record not necessarily at the last triple. The mean E/D in the last magnitude band was 1.8594e-8, small but nonzero. Across all windows total D≈39.5334478757, total (1-P)≈38.6917927109, total E≈0.8416551648, as expected by the identity. These cumulative values are finite, not convergence claims.

## 3. Directional pattern: compare gaps TWO positions apart

For four consecutive sequence entries a,b,c,d:

    Δᵢ = (b/c+c/d)-(a/b+b/c) = c/d-a/b
       = (b-a)/b - (d-c)/d
       = gᵢ/b - gᵢ₊₂/d.

Same family comparison: i even changes O3, odd changes O4. If later raw gap is smaller or equal, Δᵢ is strictly positive (since d>b). A larger later gap typically gives negative Δ, but exact criterion compares *normalized* gaps, not raw gaps. When h=d-c>g=b-a, positive change is possible exactly when g(d-b)>(h-g)b. There is no categorical theorem saying raw larger gap must lower S for all primes.

| Changed family | Comparisons | Increases | Decreases | % increasing | Net signed change |
|---|---:|---:|---:|---:|---:|
| O3 | 25,423,766 | 13,433,237 | 11,990,529 | 52.8373216 | 0.499999963999997 |
| O4 | 25,423,766 | 13,436,415 | 11,987,351 | 52.8498217 | 0.333333325333333 |
| All | 50,847,532 | 26,869,652 | 23,977,880 | 52.8435716 | 0.833333289333330 |

No exact ties: distinct reduced adjacent-prime ratios cannot equal one another, including the unit seed. There were 2,888,592 equal raw-gap comparisons and ALL rose. For raw unequal gaps, 23,981,060 rose and 23,977,880 fell, corresponding to 50.0033153% rising. Equal-gap cases explain 99.8900% of the count excess of rises over falls. Later raw gap smaller: 23,981,057 (all rose); later gap larger: 23,977,883 (only three rose). The three exceptions were first four entries 1,2,3,5; 2,3,5,7; and 3,5,7,11. For every remaining window in the computed range (beginning 5,7,11,13), comparing the raw skipped gaps was enough to classify direction. This is a finite regularity, not a proof for untested primes.

In the last decade, equal-gap count share 5.580084%, rising share 52.792575%; excluding raw equal cases removes most positive bias. Across entire sample O3/O4 rise rates differ by 0.0125001 percentage points; with exact same-gap comparisons removed, they are 49.9973665% and 50.0092643%. Their mean raw gaps in the last band are 19.95852 and 19.96511; normalized individual-gap means 5.10655e-8, 5.10762e-8. No convincing demonstrated distinct distribution law for parity families. No independent-sample statistical test claimed: observations share primes and overlap. Excluding seed removes only first sum and first change; retain original indices.

## 4. Exact complementary balance, different from the earlier geometry invariant

For all m≥0,

    S₀-S₁+S₂-...+(-1)^m Sₘ = r₀+(-1)^m rₘ₊₁.

Every interior ratio cancels: simple expansion proves it for ANY sequence, not specifically primes. With r₀=1/2 and ratios approaching 1, the even-ending sums approach 3/2, odd-ending sums approach -1/2. At each prefix it is bounded strictly between -1/2 and 3/2; parity and exact terminal ratio determine it. At the full scan the last m=50,847,532 is even, value 1/2+999999929/999999937 ≈1.4999999919999992. Computed 50,847,533 numeric prefix comparisons; maximum long-double residual 3.293e-16. Exact identity follows from algebra, independent trial-division Fraction test also passed.

Likewise split the observed changes:

    sum_{i even} Δᵢ = last even-index ratio minus 1/2
    sum_{i odd}  Δᵢ = last odd-index ratio minus 2/3.

Both net changes telescope independently. Through the final cutoff, exact nets O3=999999857/1999999858 and O4=999999913/2999999811; limiting values 1/2 and 1/3, respectively. The amount of up/down movement is much greater: accumulated absolute changes 7.2440714033 O3 and 7.1025156018 O4, combined 14.3465870050, while combined signed net ≈0.8333332893. This is cancellation of overlapping differences, not monotone convergence. No asymptotic total-variation claim. The balance comes from overlap, not prime-specific gate distribution (as with the earlier generic-gate invariant, algebra controls the boundedness).

## 5. Recovering an integer span from a fractional sum

Another direct consequence of D=(b-a)/b+(c-b)/c is

    b(2-S) = (c-a) - (c-b)²/c.

So scaling by the middle prime gives the exact two-gap span MINUS a positive correction depending only on the later gap. Example corresponding to the user's first sizeable drop:

    a=19,b=23,c=29
    S=19/23+23/29≈1.6191904048
    23(2-S)=10-36/29≈8.7586206897.

The actual outer span c-a=10. Since genuine odd-prime endpoints have even distance, the ceiling to the next even integer reconstructs span if (c-b)²/c <2:

    c-a = 2 ceil[b(2-S)/2]    if a,c odd and 0<(c-b)²/c<2.

**All 50,847,531 consecutive triplets with all three primes odd met the criterion through one billion; zero failures.** Largest correction 196/127≈1.543307 at (109,113,127). Ordinary integer ceiling works whenever correction <1, failing exactly three times: (5,7,11), (19,23,29), (109,113,127). These aren't failures of even ceiling. At high magnitude, e.g. last band, largest observed correction ≈0.00040342, so scaled deficit almost exactly equals an even span. This is a conditional exact integer reconstruction plus finite empirical bound on prime gaps. It is not a proof that the correction always stays below 2 at arbitrary primes, nor an independent prime predictor (middle prime and exact sum already encode input). Rounding should use full rational or sufficient precision, NOT user-displayed 3-decimal inputs.

## 6. Disposition
Keep these as separate arithmetic relationships, without geometry. Strongest exact observations: sum and product jointly describe two normalized gaps; changes isolate complementary families; alternating sums and family-wise differences telescope; scaling retrieves actual prime-gap span under a stated inequality. Strongest finite observation: after 3 early exceptions, simple raw-gap comparison determined direction across remaining tested windows, and equal raw gaps account for nearly all positive directional imbalance. Broad high-magnitude averages provide no demonstrated special difference between odd/even-index families. The study does not introduce new PDC placement, phase or transport, or alter prior works. 
Future work only upon request: investigate longer overlapping windows, signed rational transforms, cumulative product, and matched nonprime sequences as controls, retaining exact endpoints. Do not attribute generic cancellation identities to primes.

## Reproduce
On a local C++17 toolchain:

    g++ -O3 -std=c++17 rolling.cpp -o rolling
    ./rolling 1000000000
    python verify_small.py

The actual run took 2.15 s for sieve and 45.52 s for scan in the recorded environment; not a guaranteed benchmark. Source, decade/family summaries, early 200 rows, all three raw-direction exceptions, exact criterion for odd-prime rounding, console output, key results, and independent verification JSON supplied. The full 759,264-row record-high CSV (~89 MiB) is generated by the command; the bundled sample contains first and last 50 records and exact full-file SHA-256. Empty rounding-exception CSV has header only. Full 50.8m-window table is not stored, but all computed summary counts and raw reproducibility code are preserved. No high-range results claimed beyond the completed inclusive bound. 
