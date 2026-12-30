# PDC — Exact transition function and invariant audit
Joshua Elfers | Independent research fork | December 30, 2026 (Eastern)

## Scope and continuity
Parent fork: PDC Profile Gates and Closed Routing Cycles, https://drive.google.com/drive/folders/1VwAaqOKpvbNT8yoK9l0LJDJ2HxZGjeh_. Library parent report libfile_1df483c5d6cc8191a285619f2c134881 and archive libfile_5ea93dd19c508191b09c17725c991bed. Read the parent report and checked its manifest; copied the exact scale map, source twins, transition edges, factor route witnesses and simple-cycle table as unchanged inputs. User asks to formalize the pictured two-cycle transition function including domain and modulus and test an invariant across >=50 twin pairs. Preserve existing selection rules: none was specified. Do not invent a deterministic choice of child, modulus, geometry or operation. No previous fork edited.

## 1. Exact transition rule
Define T={m in positive integers: m-1,m+1 prime}. Twin pair represented uniquely by m, equivalently fraction (m-1)/(m+1). Ordinary subset T0=T excluding m=4 (the pair 3/5); proof that m divisible by6 on T0 by parity and mod3. Normalize x=m/6, X={positive integers x:6x-1,6x+1 prime}. Both coordinates only label twins; x is not the quotient p/q. D(p)=p-pi(p) on odd primes, strictly increasing; C(a,b)=D(b)-D(a) exact actual composite count strictly between odd prime endpoints a<b. Inherited finite map C→k in inherited-scale-map.csv: literal actual odd C=gap-1, multiplier k is prime number indexed (C+3)/2 (1-based). Use exactly 51 recorded families, not all odd lengths; 50 applicable reroute multipliers k>=5 since 3m±1 is never divisible by3.

Direct candidate: f(m,0)=3m if 3m±1 are both prime. Otherwise define a route label lambda=(sigma,k,v,j), sigma in {-1,+1}, e=3m+sigma composite, k present in inherited map, u=e/k prime integer, v odd prime with |D(v)-D(u)|=C(k); source endpoint e is divisible by k. Enclosure L=k*min(u,v), R=k*max(u,v). S sorted set of interior twin centers t in T with L<t-1<t+1<R. j integer from1 to |S|. f(m,lambda)=jth S element. Domain is disjoint union of admissible direct labels and admissible reroute labels paired with m in T; codomain T. Unlabeled F(m)={f(m,lambda):lambda admissible}; may be empty or have >1 value. F:T→power set T. A deterministic selection function on active centers requires an extra stated policy, not present in original model. Route orientation and raw labels preserved. Neither geometry nor a choice rule is implicit in the pictured cycle.

Normalized x→y:
y=3x+d_lambda, d_lambda=(t-3m)/6 integer for ordinary source and child. Direct d=0. For any chosen modulus M, y=3x+d_lambda mod M, but d_lambda depends on full integer state and route; not a single-valued recurrence on Z/MZ. Intrinsic gate is route-specific k: 3m+sigma=0 mod k, equivalently x=-sigma*18^(-1) mod k. Inverse exists as k>=5 prime. Original model has no imposed global modulus. Ordinary domain itself satisfies m=0 mod6; whole domain including m4 satisfies m=0 mod2.

## 2. Audited corpus and test
All 58,980 source pairs with p+2<=10M, parent sieve range196M. Original data: 78,503 unique transitions (78,502 ordinary, 1 exception m4→12), 3,739 sources with at least one output (3,738 ordinary), 1,439 ordinary sources have exactly one output, 2,299 have several; maximum464 outputs at center32142. First100 active ordinary centers (chronologically selected, no cherry picking) have 4,237 edges and 1,209 distinct destination centers. Full ordinary edges 710 direct +77,792 reroute edges; 77,952 reroute-child incidences with duplicates due distinct route labels. All 5,732 inherited route rows independently checked for factorization, composite failed endpoint, prime cofactors and endpoints, exact actual count by direct prime enumeration, width/strict interior, child twin primality and route-specific residues. Reconstruct unique edge set from all child lists, exact match. Direct primality rechecked. First100 results and all cohort/modulus tables included. Data audit is of existing edge sample, not fresh enumeration of all higher-magnitude routes; bounded independent low-root search below proves specific exact results for full fixed finite map.

|Cohort|Sources|Edges|GCD of raw-center differences|3-free-core equal|
|---|---:|---:|---:|---:|
|All (including m4)|3739|78503|2|716|
|Ordinary all|3738|78502|6|715|
|Ordinary direct|710|710|12|710|
|Ordinary direct m>6|709|709|60|709|
|Ordinary reroutes|3028|77792|6|5|
|First100 active ordinary|100|4237|6|17|

Modular preservation means y=x mod M, tested on normalized centers (all ordinary edges).
|M|Direct successes/710|All ordinary successes/78502|All ordinary %|
|---:|---:|---:|---:|
|2|710|39677|50.543|
|3|233|26344|33.558|
|5|709|26674|33.979|
|7|232|15810|20.140|
|41|20|2013|2.564|
|47|12|1787|2.276|
|82|20|1049|1.336|
|2310|20|107|0.136|

Proof no normalized modulus M>1 can be universally conserved on all allowed edges: exact reroutes 12→42 and18→42, normalized 2→7 and3→7, differences5 and4, gcd1. Thus only ordinary raw modulus divisors of6 survive. This statement concerns same-residue invariants, not all possible functions of state.

Stronger selector result: m18 has exactly output42; m828 has exactly output2382 via e2483=13*191, source181/191 actual C9, scaled2353–2483. Normalized singleton transitions 3→7 and138→397 have differences4 and259, gcd1. These sources and all candidate routes are below independently exhausted low-root bound. Hence even an arbitrary deterministic selector defined on every active ordinary twin cannot preserve any fixed nontrivial normalized residue. Selecting a restricted subdomain could change result.

No normalized modulus M>1 makes all output residues a single value for each source. F(150) contains centers822 and828 in the same (451,1763) enclosure; x'=137,138 differ1. Even reducing all outputs modulo one fixed M cannot erase the branching. It follows that the exact current network is not a deterministic modular map on X or its residues. This does not prohibit defining a different selector.

## 3. A genuine direct invariant and exhaustive distinction
I(m)=m/3^v3(m), v3 multiplicity of factor3. Every direct transition preserves I exactly; all other prime valuations (including v2) likewise. For m>6 with direct continuation, a mod5 residue argument forces m divisible5 as both m±1 and3m±1 are primes >5. Thus m divisible30, x divisible5, y=3x differs from x by a multiple of10 (raw mod60). All709 nonexceptional direct transitions preserve normalized mod10. Ordinary direct exception m6 (5/7) has x1→3; all710 preserve normalized parity (max common raw modulus12).

Only 5 of 77,792 reroute edges preserve I: five self-returns m=642,2712,3768,10458,16230. No different-destination reroute preserves I in corpus. Exact finite-model proof: if I(n)=I(m), then n/m=3^h for some integer h. Case h=1 impossible for a reroute because one failed endpoint of 3m is composite. For h>=2, |n-3m|>=6m; for h<=0, |n-3m|>=2m. For route width <=2k*C and failed endpoint e=3m±1 on enclosure boundary, |n-3m|<=2k*C+1. Thus any candidate preserving I via reroute must have m<=B+1, B=max(k*C)=30623. All candidate enclosures within 5B+4=153119. Independent pure-Python sieve through153119, enumerate all factor reroute choices and all possible child twins, not merely children below B. 475 roots,4350 unique reroute edges (4430 incidences), exact match to inherited low-root graph; preserving I precisely 5 self loops. Therefore across full model with this finite scale set, I preserved by direct transitions and self-reroutes ONLY. A different scale set would require recalculating bound and testing. No claim for unrestricted rerouting. This is an exact classification proof, not evidence for a general prime law.

## 4. Exact reroute residue filter
e=3m+sigma divisible by k. A child n strictly within scaled enclosure has n±1 primes greater than k, so n != ±1 mod k. This implies n != 3m mod k, since 3m=-sigma. More generally delta=n-3m must avoid 0 and 2sigma mod k. Normalized d=delta/6 avoids 0 and sigma*3^(-1) mod k. All 77,952 route-child incidences satisfy both exclusions. This is a transition restriction, not a universal conserved state value. Correctly distinguishes direct multiplication mod k from rerouting away from obstructed residues. Only817 of77952 route incidences preserve origin mod their own multiplier k (1.048%), not universal.

## 5. The pictured cycle: exact shared factor and local invariant
m=150→642 via failed e451=41*11, source11/43 actual C23, k41, enclosure451–1763. m642→150 via failed e1927=47*41, source3/41 actual C27, k47, enclosure141–1927. Both e=3m+1 share factor41 and switch its role from multiplier to cofactor. Therefore m≡27 mod41, equivalently x=25 mod41, necessarily on both of those selected states. Actual x25,107 differ82 so maximal normalized pair-specific conserved modulus82. Its extra factor2 is not guaranteed by common obstruction factor41 alone. F(150) has32 children; F(642) has47. The loop is a valid selected path, not inevitable dynamics. The same first enclosure includes 821/823 (center822, x137) and827/829 (center828, x138).

General conditional relation: if a prime r>=5 divides origin obstruction 3m+sigma and destination obstruction 3n+tau, n ≡ (sigma*tau)m mod r; same side preserves residue, opposite side negates it. Across77952 route incidences, multiplier k is also obstruction at target on same side817 times, opposite side798, either1615. Cofactor u retained same114, opposite112, either226. These are counts by labelled incidence, not distinct origins. Examined all possible route label combinations for the six nontrivial simple cycles: only 149;641 has a common factor of the selected failed endpoints across the full cycle, namely41. No requirement all cycles share one.

All six nontrivial simple cycles normalized point-difference GCD: 82,176,1165,1115,5,1. Self loops trivially preserve every residue. The four-node cycle's normalized GCD1 proves even closed pathways need not preserve a nontrivial common residue pointwise.

For a selected path with normalized y=3x+d, after L steps x_L=3^L*x_0+sum(3^(L-1-i)*d_i). Closure iff weighted sum=(1-3^L)*x_0. Pictured two-cycle offsets +32,-296 give 3*32-296=-200=(1-9)*25. All11 simple-cycle closures verified. This is derived from repeated affine transitions, not an independent conservation law or predictor unless offsets specified by admissible labels.

## 6. Conclusions and next priority
- Full network: no nontrivial fixed normalized-residue invariant; no canonical modulus or unlabeled deterministic function. Do not claim absence of arbitrary invariants; any invariant of all observed edges must be constant on their weak components (observed ordinary graph 1117 components, largest30219 of58261 nodes; sample-dependent).
- Direct vs rerouted: exact invariant I(m) and residue filter distinguish branches. Preserve both transition types with labels rather than artificially imposing a common law.
- Local selected cycle: shared41 obstruction explains local congruence under same sign, not a global conservation law; investigate role-preserving and role-switching routes as a future control-aware question.
- Proceed with the preceding cycle minimality/route selection roadmap using exact f and tests as prerequisites. Compare deterministic policies in separate experiments, do not retrofit policies that guarantee a desired loop.

## Reproduce
Python3 + SymPy. Extract independent archive; use working directory containing archived parent tables. Run audit.py, residue_filter.py, obstruction_transfer.py, core_exhaustive.py, selector_test.py. Results CSV/JSON/logs included, exact route witnesses and first100 active-source audit. Manifest covers all inputs and outputs. No paid external computation; separate fork, no existing work changed.
