# PDC — Exact fractional connections and recursive depth
Joshua Elfers | Independent focused research fork | December 29, 2026 (Eastern)
 
## Scope and inherited results
Return exclusively to the 54 exact odd-composite/prime fraction connections of [Layer Synchronization and Geometric Symmetry](https://drive.google.com/drive/folders/1c4TscFt-q2nl-2soxmQTkZigJbh2Fsrn), with the [Nested Twin-Prime Return Periods](https://drive.google.com/drive/folders/1OFnU2bidiI0Y3viEUjrNQCbrEQIRDu0A) predecessor. The other placement/phase results remain informational. No new imposed geometry, external meter, shape, force, or guessed prime prediction. This fork independently reproduces the original contacts and the inherited census through 1B before extending it. Every prior artifact is read-only.

## 1. What constitutes a contact (exact theorem)
For even m>=4, p=m-1, q=m+1, C=3m-1, D=3m+1, A=3p=3m-3, B=3q=3m+3.
A,B are odd composites. They are consecutive in the odd-composite sequence iff C,D are prime. Then p/q=A/B is a prime-source consecutive ratio iff p,q are also prime. This requires all four p,q,C,D prime.

Conversely, if reduced consecutive-prime fraction p/q equals a raw consecutive-odd-composite fraction, p,q are odd and raw scale d>=3 odd. Odd-composite gap<=6 (odd multiples of 3 repeat at interval 6). Thus d*(q-p)<=6, so d=3, q-p=2. This proves the classification; no other scale or prime gap is possible for the defined two source families. A longer chain must consist of distinct consecutive contacts, not equality of one rational value across every level. Negation and reciprocation of the same ratio preserve equality. Each raw expression has its own provenance.

## 2. Fresh exhaustive scan
C++ segmented sieve over the integer center variable. For m>6, contact requires m multiple 30 (2,3 from twin structure; ±1 and ±1/3 mod5 cover all nonzero residues, so m must be 0 mod5); exceptions m=4 and 6 tested separately. For depth>=3, ±1,±1/3,±1/9 cover all nonzero residues mod7, hence m multiple210. Both exceptional starts fail at depth3 (35 and 55 composite respectively). For depth>=5, powers of 3 mod11 with both signs cover all ten nonzero classes, so m multiple2310. These are necessary, not sufficient; m beyond exceptions is large enough that divisibility by 5,7,11 implies compositeness. For each allowed m=W*k, we sieve each prime form W*3^j*k +/-1. For every prime l<=sqrt(bound), mark its solutions mod l provided form value>=l². A form coprime to l has exact linear congruence root; if coefficient divisible by l, the form cannot be 0 modulo l. Every composite has prime factor <=sqrt(value), so this removes exactly the composite candidates. Use outer enclosure bound final center+3<=B (slightly more conservative than merely last prime<=B); all tabular limits use this same convention.

Depth = number of successive twin-prime centers, so depth2=one contact, depth3=two linked contacts. Overlapping chain starts are counted, not maximal chains. Pairs: exhaustive sieve through outer endpoint 10B, 111,111,111 possible wheel positions plus two exceptions. All 66,968 matches independently checked with SymPy isprime for 267,872 endpoint tests (32/64-bit deterministic range). Subsets reproduce exact center sets of all original 54 and all 10,575 earlier billion links, not just counts.

| Outer endpoint bound | Depth >=2 | Depth >=3 | Depth >=4 |
|---:|---:|---:|---:|
| 100 | 2 | 0 | 0 |
| 1,000 | 4 | 0 | 0 |
| 10,000 | 6 | 0 | 0 |
| 100,000 | 17 | 0 | 0 |
| 1M | 54 | 1 | 0 |
| 10M | 306 | 6 | 0 |
| 100M | 1771 | 17 | 0 |
| 1B | 10575 | 49 | 0 |
| 10B | 66968 | 245 | 1 |

Targeted higher-depth search: depth4 through 100B, W=210, 17,636,684 candidate positions, ten starts. Independent trial division through square root confirms *all 80 prime endpoints* of the ten four-level chains; subset through 10B equals exact chains of pair census. No five-level chain through 100B or 1T (W=2310, 534,444 and 5,344,449 wheel candidates, respectively). No claim about absence beyond bound or globally maximal depth; no all-pairs scan through 100B or 1T. 

First four-level chain start m=211725990, centers 211725990 -> 635177970 -> 1905533910 -> 5716601730. For the first three rows, the "next outer" is the consecutive odd-composite enclosure at the subsequent center.

| Center | Twin prime fraction | Next outer fraction equal to it |
|---:|---|---|
| 211725990 | 211725989/211725991 | 635177967/635177973 |
| 635177970 | 635177969/635177971 | 1905533907/1905533913 |
| 1905533910 | 1905533909/1905533911 | 5716601727/5716601733 |
| 5716601730 | 5716601729/5716601731 | No next contact |

For all ten, predecessor m/3 is not a twin center and at least one level5 endpoint composite. All factorization witnesses recorded. Nine blocked by 11 (m nonzero mod11). Only m=3276614880 meets m divisible2310; its fifth left endpoint 265405805279 is prime, and 265405805281=17*102229*152717 is composite. Nine excluded by 11 and one other failure does not imply no deeper chain.

Original 54 (not just within 1M): 3 extend to third prime center — m=32970,180180,273000; last two go beyond original million bound at fifth/sixth prime endpoints. Third-center statuses: 30 neither prime, 11 right only, 10 left only, 3 both. None extends to fourth (full pair scan includes all possible fourth centers for these seeds).

## 3. The precise fractional transition
For a contact let L=A/C, T=C/D, R=D/B. Product L*T*R=A/B=p/q; reciprocal orientation reverses traversal with inverse factors, giving q/p. This telescoping identity is general, not a prime-specific law. The distinction is consecutive odd-composite endpoints and *both* internal endpoints prime.
 
Let r=(m-1)/(m+1), t=(3m-1)/(3m+1), with r=t not claimed. Exact transport of center across scale:
t=(2r+1)/(r+2), r=(2t-1)/(2-t). Iteration gives r_j=(3^j*m-1)/(3^j*m+1). Equivalently (1-r)/(1+r)=1/m and the next normalized contrast divides by 3 exactly. Verified all 66,968 transitions using exact fractions; true for arbitrary m, no prime filter. A recursive chain is a sequence of successful prime tests of this rational map, not an arithmetic proof that next numerator/denominator are primes.
 
## 4. Flank arithmetic exposes factor structure
Define P=pq=m²-1, Q=CD=9m²-1. For m even, Q-9P=8 and gcd(9P,Q)=1 (Q odd, any gcd divides 8).

L/R = AB/CD = 9P/Q = 1 - 8/Q.
L-R = -8/(3qC).
L*R = (pD)/(qC)=r/t.
L+R = (AB+CD)/(CB)=(18m²-10)/(3qC).

Example m=60: 177/179 and 181/183. Add 64790/32757, subtract -8/32757, multiply 10679/10919, divide 32391/32399. Division numerator 32391=9*59*61; denominator 32399=179*181. Their difference is 8. This exact reduced fraction exposes both lower and upper prime products. The number 8 is a generic algebraic consequence of the 3x scale and spacing, not a new prime-exclusive invariant. In fact for *any* even m>=4, the numerator/9 is P and denominator Q; both are semiprimes (products of two primes, counted with multiplicity) iff both levels are twins. All p,q,C,D>1, pairwise coprime within each level, so P,Q each have exactly two prime factors iff their two constituent factors are prime. This re-encodes primality, not a faster prime-generation method.

Reduced denominator / modular turn period (only if using rational-addition mod1 convention; no imposed physical PDC phase). Positive same-sign flanks; sign flips swap sum and difference denominators as appropriate.

| L orientation | R orientation | Sum | Difference | Product | Quotient L/R |
|---|---|---|---|---|---|
| proper | proper | 3qC | 3qC | qC | CD |
| reciprocal | reciprocal | 3pD | 3pD | pD | 9pq |
| proper | reciprocal | CD | CD | CD | qC |
| reciprocal | proper | 3pq | 3pq/gcd(m,3) | 9pq | pD |

Because p,q,C,D distinct primes, coprimality gives exact reduction, including seed m=4 (the gcd term handles its exception). The quotient for inverse pair is Q/(9P). 66,968 contacts x 4 independent reciprocal orientations x 4 independent signs x 4 operations = 4,285,952 exact integer rational operations; all reduced denominators matched formulas. No free phase fitting. 

## 5. Matched failure population 
Fresh standard sieve through 1M. All 3,303 lower twin centers whose outer enclosure would fit within the bound; 54 upper twin matches, 536 upper-left only, 517 upper-right only, 2196 neither. The original 54 are exactly the 11 cases. The identities in sections 3 and 4 hold in all these controls, including failed contacts; upper product Q has two prime factors counted with multiplicity exactly for 54. A single or two composite interior integers require >=3 or >=4 factors respectively. All 166,665 even center controls tested (m=4,6,... with last enclosure within 1M); lower/upper twin labels: neither 155249, upper only 8113, lower only 3249, both 54. Equation Q-9P=8, gcd(9P,Q)=1, and the factor-count equivalence checked across all controls via smallest-prime-factor sieve. Not sufficient to see a constant 8 or a reduced equal ratio to conclude that the contact is prime-related.

Among lower twins: 2216 structurally disqualified by mod5 (m>6 not divisible30); 1085 eligible centers divisible30 of which 52 contacts, plus both exceptional early seeds. The modular gate rules out many candidates without geometry, but 1033 eligible ones still fail. 

## 6. Keep focus
This fork reaches depth4; exact identities now link the lower prime product, upper prime product, and three constituent pathways of a contact, and explain what controls distinguish success from noncontact. The next narrow question is to investigate the additional prime-factor obstructions to continuation among candidates passing necessary modular gates, and whether denominator-factor structure of the failed flank operation reveals them in useful ways. Distinguish arithmetic equivalence, uniqueness of threefold consecutive-composite matching, and prime occurrence. No inference from finite counts about infinitely many contacts, prime generation, physical geometry, or a universal termination law. No earlier study changed. No external paid compute.

## Reproduction
Use an extracted archive with C++17 and Python3 + SymPy:
- g++ -O3 -std=c++17 scan.cpp -o scan
- ./scan 2 10000000000
- ./scan 4 100000000000
- ./scan 5 100000000000
- ./scan 5 1000000000000
- python analyze.py
- python controls.py
- python verify.py

Run log, all hit lists, depth tables, original 54 local paths and extension statuses, matched controls, four-level endpoint and obstruction factorization data, all-operation census, and exact source copies are included. The inherited delta dataset is provenance only (not needed for scan). Checksums cover all archive contents except the manifest itself.
