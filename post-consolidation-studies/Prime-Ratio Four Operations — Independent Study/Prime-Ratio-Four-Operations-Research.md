# Prime-Ratio Four Operations — Independent Study

**Date:** 2026-12-28  
**Researcher:** Joshua Elfers, with computational and mathematical assistance.  
**Scope:** Separate continuation of the prime-ratio rolling arithmetic and reciprocal study; independent of the consolidated PDC specification. No previous work is edited. Geometry is not imposed. No extra paid services are used.

## 1. Definitions and experimental boundaries

Optional unit seed p₀ = 1 (not a prime), then p₁ = 2, p₂ = 3, ... . Define rᵢ = pᵢ/pᵢ₊₁. The original four ratio options are: O1, all rᵢ including the seed; O2, all rᵢ starting at i=1; O3, even-indexed rᵢ; O4, odd-indexed rᵢ. The present experiment is specifically **overlapping adjacent ratios** rᵢ and rᵢ₊₁. The separate O3/O4 counts classify windows by parity of their **starting ratio index**, not arithmetic between two disjoint members of either option. O2 removes the first O1 window; no claim is made for the separate non-overlapping-pair operation.

For a triple a,b,c, set x=a/b, y=b/c. Compare (x,y) with (1/x,1/y); subtraction and division preserve order. Let S=x+y, D=x−y, M=xy, Q=x/y. The reciprocal orientation uses S', D', M', Q'. These are ratio reciprocals, not negative-number or imaginary orientations.

A segmented sieve generated every prime ≤1,000,000,000. Include 1 only as seed; use only complete triplets and quadruplets inside the bound. 50,847,534 primes, 50,847,533 triplets, 50,847,532 transitions, eight results per triplet (406,780,264 operation results). Exact integer arithmetic (128-bit cross-products) verifies equations and direction classifications; compensated long-double sums provide numerical aggregate approximations. An independent Python trial-division and rational-arithmetic check verified 1,228 triplets, 1,227 transitions through 10,000 and the first 200 stored rows. The scan took about 35 seconds after sieving. The archive stores sampled rows, aggregated results, exact counts and reproducible code; it does not contain hundreds of millions of individual results.

## 2. All operations on the same triple: exact identities

| Operation | Forward | Reciprocal |
|---|---|---|
| Addition | (ac+b²)/(bc) | (ac+b²)/(ab) |
| Subtraction | (ac−b²)/(bc) | (b²−ac)/(ab) |
| Multiplication | a/c | c/a |
| Division | ac/b² | b²/(ac) |

S' = S/M; D' = −D/M; M' = 1/M; Q' = 1/Q.

S²−D² = 4M; Q = (S+D)/(S−D); D/S = (Q−1)/(Q+1).
Since x,y>0, x = √(MQ), y = √(M/Q). Thus multiplication retains combined scale, division relative balance; these two reconstruct the other operations exactly. In particular S = √M(√Q+1/√Q), D = √M(√Q−1/√Q). These are algebraic dependencies for any positive inputs, not prime-only discoveries. Every individual operation is evaluated in ordinary arithmetic; no forced coupling or new operation is introduced.

Example 1/2, 2/3: (S,D,M,Q)=(7/6,−1/6,1/3,3/4). Reciprocal: (7/2,1/2,3,4/3).

By the prime number theorem consecutive-prime ratios approach 1, so the forward and inverse addition approach 2 from below and above respectively, multiplication approaches 1 from below and above, subtraction approaches 0, and division approaches 1. These are limiting statements, not monotone trends. The sign of subtraction exactly determines which side of 1 division occupies; reciprocation reverses both. No triplet can satisfy Q=1: ac=b² is impossible for distinct primes (including the exceptional unit-seeded triple).

| Forward division result | Count | Percent |
|---|---:|---:|
| Q < 1 | 26,086,936 | 51.3042% |
| Q > 1 | 24,760,597 | 48.6958% |
| Q = 1 | 0 | 0% |

The reciprocal counts swap. In the tested range, all comparisons agree with the raw gap classification: Q<1 exactly when g=b−a ≥ h=c−b; Q>1 when g<h. Equal gaps occurred 1,328,402 times and always Q<1. This raw gap rule is a finite observation plus the exact formula in Section 5; it is not asserted universally for unequal gaps.

## 3. The sliding-window direction result

Movement means comparison of a result on (x,y) with its result on (y,z), where z=c/d, and a,b,c,d are successive sequence entries.

ΔS=z−x; ΔM=y(z−x), so addition and multiplication necessarily move together. They reverse both directions under reciprocation. Division changes via ΔQ=y/z−x/y=(y²−xz)/(yz), and ΔQ' has the opposite sign because Q'=1/Q. Subtraction changes via ΔD=2y−x−z, and ΔD'=2/y−1/x−1/z.

With H=2xz/(x+z), G=√(xz), A=(x+z)/2 (harmonic, geometric and arithmetic means), H<G<A when x≠z. The exact allowed regimes away from ties are:

| Middle ratio y | ΔD | ΔQ | ΔD' |
|---|---|---|---|
| y<H | − | − | + |
| H<y<G | − | − | − |
| G<y<A | − | + | − |
| y>A | + | + | − |

For any positive ratios subtraction can never increase in both orientations simultaneously. But both can decrease, and division and subtraction can move in opposite directions. Those exceptional regimes are mathematically possible.

**Observed for consecutive primes ≤1 billion: only the outer two regimes occurred; neither middle regime nor any equality occurred.** 22,835,522 transitions lay below H; 28,012,010 lay above A. Consequently subtraction and division moved together in both orientations, and *all four operations reversed direction* under reciprocation, with zero exceptions and no ties across 50,847,532 transitions.

| Forward addition & multiplication | Forward subtraction & division | Count | Percentage |
|---|---|---:|---:|
| ↑ | ↑ | 15,024,643 | 29.548421% |
| ↓ | ↓ | 10,990,513 | 21.614644% |
| ↑ | ↓ | 11,845,009 | 23.295150% |
| ↓ | ↑ | 12,987,367 | 25.541784% |

All four moved together in 26,015,156 transitions (51.163065%). The two independent directional groups opposed each other in the remainder. These are frequencies of change rather than signs of result. Both parity classes show no exceptions, see joint-transitions.csv. Raw gaps were all equal in 72,131 quadruples; their first and third gaps summed to twice the second in 1,860,798 quadruples. Neither group caused a middle-mean exception.

**Controls:** The odd-integer sequence 1,3,7,13 gives x=1/3,y=3/7,z=7/13: ΔD=−4/273 while y²−xz=8/1911>0; ΔD'=−4/21. Thus subtraction decreases, division increases, and both subtractions decrease, ruling out a general positive-ratio theorem. Even using prime entries 3,5,13,53 (not consecutive) gives a counterexample: ΔD=−262/3445, y²−xz=34/44785>0, ΔD'=−106/195. See controls.json for exact all-operation results. The absence of these regimes in the consecutive-prime census is an open observation, not evidence of a property exclusive to primes or proof of persistence to infinity.

## 4. Cumulative cancellation across the rolling sequence

For windows i=0 through m inclusive, division telescopes multiplicatively:
Π Qᵢ = Π (rᵢ/rᵢ₊₁) = r₀/rₘ₊₁.
Π Q'ᵢ = rₘ₊₁/r₀.
With the optional unit seed, these approach 1/2 and 2. Without the seed they approach 2/3 and 3/2. The finite forward product does not monotonically decrease; it remains greater than the limit since the final forward ratio is always below 1. Reciprocal product stays below its limit.

| Endpoint limit for prime census | Forward division product |
|---:|---:|
| Last middle prime ≤ 100 | 0.5206185567 |
| ≤ 1,000 | 0.5060180542 |
| ≤ 10,000 | 0.5017046024 |
| ≤ 1,000,000 | 0.5000100002 |
| ≤ 100,000,000 | 0.5000000900 |
| All complete windows through 1,000,000,000 | 0.50000000400000028 |

Intermediate checkpoints are indexed by middle prime, so may include the next endpoint beyond the decade. Final census includes only entries within the billion bound. Last triple = 999,999,893; 999,999,929; 999,999,937. Exact cumulative product = 999999937/(2×999999929); reciprocal = 1.999999983999999 approximately. Every intermediate prefix verified in log space; maximum numerical telescoping residual 1.09×10⁻¹⁹.

Compare the four operations:

- Σ Dᵢ = r₀−rₘ₊₁ → −1/2; inverse → +1.
- Σ (−1)ⁱ Sᵢ = r₀+(−1)ᵐ rₘ₊₁: two limiting values 1.5 and −0.5. Inverse → 3 and 1. (These are the inherited rolling addition invariants.)
- Π Mᵢ = p₀p₁/(pₘ₊₁pₘ₊₂) = 2/(pₘ₊₁pₘ₊₂) → 0; reciprocal diverges to +∞. Individual even- or odd-window product of M telescopes over every second prime.
- Π Qᵢ = r₀/rₘ₊₁ → 1/2; inverse → 2.

These hold by overlapping inputs, not because primes have a special algebraic privilege. In particular, simply adding Q−1 is not the same as multiplying Q: the observed sums of Q−1 and 1/Q−1 are −0.50911893032071375 and +0.89582329437536014. Their sum is the nonnegative symmetric defect Σ(Q+1/Q−2)=ΣD²/M=0.38670436405464639. Log division defects do cancel exactly through Σ log Q=log r₀−log rₘ₊₁. At 1 billion the even/odd window partial products are 0.36287159192129356 and 1.3778978986827101, respectively. No convergence of these parity products or raw sums is proved here.

## 5. Arithmetic recovers both adjacent integer gaps

Define g=b−a, h=c−b, span s=g+h, imbalance k=g−h. All three following identities are exact:
b(2−S) = s−h²/c;
b(S'−2) = s+g²/a;
b(1−Q) = k+gh/b.

The first measures total distance across the two gaps with a small correction. The third measures the difference of the gaps with a small positive correction. For a,b,c all odd primes, s and k are even integers. If h²/c<2 and gh/b<2, then

s = 2 ceil[b(2−S)/2],
k = 2 floor[b(1−Q)/2],
g = (s+k)/2, h = (s−k)/2.

Both inequalities were independently checked with exact integer arithmetic at every odd-prime triple in the census: **50,847,531 successes, zero failures.** Unit-seeded and even-prime triples are excluded because the even-gap argument does not apply. Largest gh/b observed was 8/7 ≈1.142857 (5,7,11). The prior addition result recovered the total span; adding division obtains the split into the individual gaps.

Worked example (19,23,29): S = 1080/667 ≈1.6191904; Q = 551/529 ≈1.0415879. b(2−S) = 254/29 ≈8.75862 → next even integer 10. b(1−Q) = −22/23 ≈−0.956522 → preceding even integer −2. Therefore g=(10−2)/2=4, h=(10+2)/2=6, reproducing 19→23→29 exactly. Use exact values or sufficient precision, not rounded three-decimal inputs.

This is information recovery, not a predictor of unknown primes. The pair of adjacent ratios already contains both adjacent integers. The identities prove the conditional recovery algorithm; the two inequalities have only been verified through this bound. This is the strongest new gap-specific computational result of this study.

## 6. Implications and next steps

Keep foundational PDC unchanged. Evidence supports the algebraic pairing (+,×) as an unconditional directional relationship; investigate (−,÷) as a provisional direction-locking phenomenon for consecutive-prime ratios. Multiplication and division supply an exact two-coordinate representation of the same positive input pairs: combined scale and imbalance. A future visualization could use log M and log Q as coordinates (both change sign under reciprocation) and derive S,D as readouts. Do not interpret these as physical forces or assert that a cylinder, knot, circle or spiral has been proved.

Next mathematical priority: explain why neither middle-mean regime occurred; prove sufficient gap/size conditions, seek counterexamples at larger bounds and compare matched integer and nonconsecutive prime sequences. Analyze options using disjoint pairs separately only after retaining the precise indexing distinctions.

## 7. Reproduction / artifacts

On a machine with C++17 and Python 3, run in a **new working directory** with these source files:
```sh
g++ -O3 -std=c++17 scan.cpp -o scan
./scan 1000000000
python verify_exact.py
python controls.py
```

The sieve supports bounds 10 through 1 billion; independent verifier assumes the first 200 rows are available. Band CSVs classify by the starting window's middle prime (not cumulative unless the file says prefix); O3 and O4 classify starting-index parity. CSV first sample and signed integers preserve order. Exception CSV has header only. Long-double machine rounding may differ slightly on another platform; direction, recovery and counts are exact.

Files: run-summary.txt, division-by-band.csv, division-prefix-checkpoints.csv, first-200-triples.csv, operation-movement-by-band.csv, joint-transitions.csv, mean-region-examples.csv, gap-recovery-exceptions.csv, independent-check.json, controls.json, source files and checksum manifests. The archive includes an unmodified copy of the earlier reciprocal study zip for provenance. Earlier PDC local files were checked against the existing prior-files manifest, and earlier consolidated and rolling files were separately hashed. Nothing in those prior records was altered.

Prior reference folders:
- PDC foundational consolidation: https://drive.google.com/drive/folders/1eeuPMTRsDS5QFdrGNEWUkKtL062lPJlg
- Earlier prime-ratio rolling arithmetic study: https://drive.google.com/drive/folders/1Cr6ZwI107fhI8fS4Z4zwsjZkFW31GQ91
