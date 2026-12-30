# PDC — Nested Twin-Prime Return Periods and Whole-Number Layers
Joshua Elfers | Independent research fork | December 29, 2026

## 1. Continuity and what the period means
This is a new study, not an edit of any of the preceding PDCs. Inherits the independent even-number family 2n/(2n+2)=n/(n+1), its reciprocal, two unity-centered residuals, all 3,424,506 twin centers through 1B in the preceding interconnected-well study, 10,575 m->3m links, and 49 maximal three-center chains. The old even-only branch remains preserved; this fork expressly investigates links to prime families. Previous geometry and the phase h(q)+lane/4 are neither changed nor silently identified with the clock below.

For a rational r=a/b in lowest terms, its modular rotation order (return period) is b: after b repeated additions of r, the orientation modulo a full turn returns. Integers including zero have order 1 for this clock; their numerical values and oriented zero tags remain different. Negative r reverses the step, same order. Reciprocal orientation means replacing a nonzero input by its numerical reciprocal. Signs and orientations on each operand are tested independently. Raw unreduced pairs retain provenance separately. This is not a claim about all possible PDC phase lifts or time in a physical system.

## 2. Three distinct fractional clocks
At twin center m, let p=m-1 and q=m+1 denote its prime endpoints. Define:
- center residual H_m=1/m, from (2m+2)/(2m)-1.
- direct twin fraction T_m=p/q, reciprocal q/p. Orders q,p respectively; the proper deficit is 2/q and reciprocal excess 2/p.
- combined residual J_m=1/P_m, P_m=pq=m²-1, from dividing the adjacent reciprocal even fractions: ((m+1)/m) / ((m+2)/(m+1)) - 1 = 1/[m(m+2)] when the starting index is m, or use starting index p=m-1 to obtain 1/(pq).
- even neighbor E_m=m/(m+1), reciprocal (m+1)/m.
- outer composite enclosure C_m=(m-3)/(m+3), defined for twin enclosures m>=12. It satisfies (1-T_m)/(1+T_m)=1/m and (1-C_m)/(1+C_m)=3/m. At a scaled link m->3m, C_(3m)=T_m. The reduced period q (or p after reciprocal) survives, although the raw numerator and denominator are both tripled. A raw denominator 3q yields a q-step orbit, not 3q.

The earlier 3,424,506 pair records were decoded and the underlying local formulas and parity/gcd conditions checked across the complete inherited census, including all 3,424,504 complete enclosing composite wells. This verifies algebraic certificates for four arithmetic operations on 1/p and 1/q and doubled 2/p and 2/q in direct and reciprocal orientations (16 labeled local channels per center), not an independent fresh sieve or individual replay of every earlier geometry computation. An independent deterministic trial-prime test verified the 42,202 distinct endpoints of the 21,101 connected centers.

A new useful equality at each twin center: reciprocal excess minus proper deficit equals their product, 2/p-2/q=4/(pq)=(2/p)(2/q). This follows from q-p=2 and also holds for any odd integer pair separated by 2. For twin prime endpoints, the combined clock has precisely the divisors 1,p,q,pq. Inverting the two excess/deficit magnitudes yields p/2 and q/2; their sum is m, their difference in increasing endpoint order is -1, their product pq/4 has period 4, and their ratio is p/q (the reciprocal for opposite order). No novel prime generation claim.

## 3. Pairwise nested periods: center versus endpoints
At a link m->3m:
H_m and H_(3m) have orders m and 3m; one divides the other. For positive proper orientation:
+ 4/(3m), order 3m/gcd(4,3m)
- 2/(3m), order 3m/2
* 1/(3m²), order 3m²
/ 3, order 1.
For reciprocal orientation (m,3m), + 4m, - -2m, * 3m² (all order 1), / 1/3 (order 3). For mixed signs + and - exchange magnitudes as dictated by arithmetic. Among 10,575 links, the center sum gcd is 4 on 5,301 and 2 on 5,274.

Set P=m²-1 and Q=9m²-1=9P+8. The two endpoint periods are coprime, since any common divisor divides 8 and both are odd. More importantly, actual twin endpoints form four distinct primes. For J_m=1/P, J_(3m)=1/Q:
+ (P+Q)/(PQ), order PQ
- (Q-P)/(PQ), order PQ
* 1/(PQ), order PQ
/ Q/P, order P.
Reciprocal orientation P,Q: +,-,* return order 1, / P/Q order Q. Independently selecting orientations and signs preserves the appropriate proved gcd conditions. Joint order PQ has 16 divisors, including four prime periods and all their products. A nonprime even-center control can share coprimality of the two P values; the specific 16-divisor structure here uses actual primality of all four endpoints.

For T_m,T_(3m), proper +,-,* all have order (m+1)(3m+1); proper division has order (m+1)(3m-1). Reciprocal +,-,* order (m-1)(3m-1); reciprocal division order (m-1)(3m+1). Mixed orientations select corresponding endpoint prime at each level. Equal numerator/denominator provenance remains distinct: T_m and C_(3m) agree numerically, so + gives 2T_m (same odd-prime order), - gives 0 (order 1 in this clock), * gives T_m² (order q²), / gives 1 (order 1). Reciprocating switches p and q. The equal numerical zero does not resolve oriented zero-state distinctions.

First link m=4->12: twin fractions 3/5,11/13; center orders 4,12; endpoint periods P=15,Q=143; joint PQ=2145=3*5*11*13. Proper J sum=158/2145, difference=128/2145, product=1/2145, quotient=143/15. The times to return are 2145,2145,2145,15. Inversion gives integers 158,-128,2145 and ratio 15/143, periods 1,1,1,143.

## 4. Three-level nested return periods
All 49 observed maximal triple chains m,3m,9m participate. All have m divisible by 210. For m>6, twin centers are multiples of 6; two consecutive scaled twin centers oblige m divisible by 5 (the residues ±1 in m and 3m cover nonzero residues mod 5); three oblige m divisible by 7 (±1,±3,±9 cover nonzero residues mod 7). More rigorously inverse powers of 3 produce the same coverage. The early exceptional centers 4 and 6 cannot form a third actual twin pair. This is a necessary modular condition, not a sufficient recipe for primality.

All three P_i=m_i²-1 are pairwise coprime (six distinct prime endpoints). Combining the three 1/P_i with +,-,* and either parenthesization yields period P_1 P_2 P_3. Exactly 64 divisors (six independent prime factors) occur in the joint cyclic order: one trivial divisor, six single-prime periods, 15 two-prime, 20 three-prime, 15 four-prime, 6 five-prime, one full six-prime period. This is standard divisor structure, not proof of additional geometric dimensions.

Center periods have a different behavior. For H_m,H_(3m),H_(9m), proper positive:
+ both: 13/(9m); order 9m/gcd(13,9m). 46 chain starts not divisible by 13; 3 divisible by 13.
- left: 5/(9m), order 9m/5; right: 7/(9m), order 9m/7.
* both: 1/(27m³), order 27m³.
/ left: (H_m/H_(3m))/H_(9m)=27m, order 1; right: H_m/(H_(3m)/H_(9m))=1/(3m), order 3m.
The - and / differences come from ordinary nonassociativity: they are different expressions, not evidence that a prescribed geometry changes arithmetic.

Example m=32970->98910->296730:
P1=1087020899, P2=9783188099, P3=88048692899.
Joint endpoint period =936356459268002003336612511899.
Center pure-op periods: addition 296730, subtraction left/right 59346/42390, multiplication 967655134971000, division left/right 1/98910. The denominator of H_m and of its inverse are different orientation records. No length-four chain was found in inherited bounded census; none is ruled out universally.

## 5. A whole-number fractional layer (experimental specification)
Do not equate quotient values 10/10=1/1=1 with 10/1=10. They can instead describe a whole in different tagged units. Introduce reference scale L>0 (symbolic L may be left unspecified) and coordinate n/L along with L. Decode n=L*(n/L). Both 10/10 with scale 10 and 10/1 with scale 1 can encode absolute quantity 10, while their coordinates are different; 1/1 scale 1 encodes 1. A fixed integer n divided by an increasing scale tends to zero; literal n/infinity is not a finite fraction and collapses all fixed integers in that limit. Therefore use an explicit scale tag, not ordinary infinity as a denominator.

For integer L, retain winding w=floor(n/L) and remainder r=n-Lw; angular displacement r/L and winding preserve n, even when several n share the same angular position. A circle can be viewed as the remainder, with axial coordinate the winding; this is a candidate embedding rather than an imposed new PDC shape. At coordinate n/L, return order L/gcd(n,L). Primality of n alone does not determine it: depends on layer L.

For q=a/L, s=b/L, lifted whole-number arithmetic to preserve actual unscaled integer operations:
a+b => q+s; a-b => q-s; ab => L*q*s; a/b => (q/s)/L (b nonzero). Fraction arithmetic itself remains ordinary q+s,q-s,q*s,q/s. These are deliberately distinct operations, with the scale tag transporting one layer to the other. 75,276 exact scale identities tested for integer operands -20..20 at nine positive scales.

Construct common denominator L = lcm(largest center period, product of disjoint endpoint periods). Every center clock and endpoint clock in a chain becomes an integer step L/d. Every actual twin fraction is an integer numerator on that scale. For 10,574/10,575 pair links the largest center period and joint endpoint period are coprime; the one seed exception m=4->12 shares factor 3, giving L=8580 rather than 12*2145. All 49 triple chains: coprime center and endpoint clocks, L=9m*P1*P2*P3. This enables exact independent modular coordinates (Chinese remainder decomposition), not a claim of physical independence or new dimensions.

Example m=32970 triple: L=277845052158594234450073030655790270, and it contains all six prime endpoint periods and three nested center periods. Another simple layer L=15: 1/3=5/15 and 1/5=3/15; their sum, difference and product are 8/15,2/15,1/15. Quotient 5/3=25/15 has a winding and a remainder; reciprocal 3/5=9/15. The two primitive clocks can be represented as integer positions 5 and 3 on a shared 15-tick layer.

Common-layer operation checks: all 10,575 links, three families (center, twin, semiprime), all independently chosen reciprocal and sign combinations, four operations =2,030,400 checks. Every twin and semiprime output in this pairwise experiment belongs to the original common layer. Every multiplication of two direct center residuals requires refining L by the factor m to represent exact output. The mixed operation (1/m)/(3m) also requires refinement by m. Remaining center pair cases fit. For the direct three-center product, refinement factor 3m² at all 49 chains. In general if result r has reduced denominator d and d does not divide L, refine to lcm(L,d), rather than force a rounded location. This is a useful structural dynamic: primitive-endpoint interactions across different levels can close in a finite shared integer layer, while center interactions may generate a finer layer. Not global closure of all possible arithmetic or all prior PDC phases.

## 6. Reproducibility and limits
Run from extraction: python study.py; python common_layer.py (Python standard library, included copy of all-twin-centers.delta, no network needed). Original source hash in summary.json; no preceding file modified. Counts: 6,084,928 exact pair-operation evaluations, including all nested links and both types of local residuals on connected centers; 200,704 comparisons of two bracketings (401,408 expression evaluations) on the 49 triples, all four operations in both slots, four families with independently chosen reciprocal and signs; 2,030,400 common-layer checks reuse many of those inputs, not independent samples. See pair-results.csv, triple-results.csv and common-layer-operation-summary.csv. All computations passed. The pair census is not a fresh independent re-sieve of one billion; connected endpoints were independently confirmed by deterministic trial division. This is a new modular return-period fork, not a re-execution of every previous phase-dependent geometry, binary routing, or continuous path solver. The even-only original remains separate.

The most promising next experiment is to treat each prime period as an independently addressable channel in the common finite layer, then ask which original PDC centered/boundary layouts and zero-well operations can carry those channels without arbitrary phase correction. Compare with composite-factor controls, and test refinement paths rather than impose an infinite scale. Preserve all provenance and signed zero/pole distinctions. No proof of novel primality law, infinite twin primes or new physical forces.
