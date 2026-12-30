# PDC — Composite parity, twin spacing and family connectivity
Joshua Elfers | Independent research fork | December 30, 2026 (Eastern)

## Scope and continuity
Consolidates the three directions recorded in the immediately preceding controlled recurrence study: modular obstructions to exact twin chains, actual composite-count families (elementary and compound), and factor-provenance reroutes. Adds the user's whiteboard first-occurrence and odd/even questions. The previous report is included unchanged as inherited-controlled-study.md, originally in Library libfile_6dac1fbbf638819186d14aeeb935f2d8. Its inherited numerical inputs are copied separately. No previous PDC geometry, fork, data or report was edited. The original PDC lanes, signed and reciprocal orientations, four fractional options and whole/fraction overlays remain infrastructure; this fork tests the underlying magnitude/well arithmetic, not a fresh independent run of every geometry. Common reflection or reciprocal orientation does not change counts; provenance must still be preserved. No paid external compute used.

## 1. Whiteboard audit: consecutive vs compound
For consecutive primes p<q, count c=q-p-1. For nonconsecutive endpoints, subtract intervening primes too: c=q-p-1-I. Apart from 2–3, consecutive prime endpoints are odd, so widths are even and elementary c is odd.

First elementary lengths, in order of appearance:
| c | first p,q | status |
|---:|---|---|
|0|2,3|exception|
|1|3,5|twin|
|3|7,11|prime label|
|5|23,29|prime label|
|7|89,97|prime label|
|13|113,127|prime label|
|9|139,149|composite label|
|11|199,211|prime label|
|17|523,541|prime label|
|19|887,907|prime label|
|21|1129,1151|composite label|
|33|1327,1361|composite label|
|23|1669,1693|prime label|
|15|1831,1847|composite label|
|25|2477,2503|composite label|
|27|2971,2999|composite label|

All listed whiteboard examples through 211–223 are accurate. 523–547 contains 541 (c=22 not 23), with elementary lengths 17 and 5. 859–877 contains 863 (c=16 not 17), with elementary lengths 3 and 13. 211 is indeed the shared prime between two consecutive c=11 wells. c=19 first appears at 887–907. In an arbitrary nonconsecutive span with odd prime endpoints, count19 first appears at 3–31 (E14, O5, nine steps); c23 first at 5–37. These are different questions. Full firsts, counts, records, board audit and arbitrary spans c=1..31 provided.

Fresh sieve through 196,000,000: 10,869,898 primes, 10,869,897 consecutive gaps, 798,795 twin pairs. 108 distinct elementary labels including 0 and 1, 28 records including 0 and 1, max c247 at 191912783–191913031. First-occurrence order is not record-gap order. First nontrivial composite-valued record c21 comes after six prime-valued records; 12/26 nontrivial records overall are prime. Of observed distinct c>1 through 1,000, 7/8 are prime; through 196M 45/106=42.45% prime. Of all odd possible c=3..247 (including unobserved lengths), 52/123=42.28% prime. This is a descriptive comparison, not a calibrated probability distribution. Weighted by occurrence, 7,219,235/10,071,101=71.68% of nontrivial gaps have prime-valued c, driven by small frequent gaps. No demonstrated general prime preference or first-arrival law. See prime-valued-gap-count-cohorts.csv.

## 2. Exact parity and path invariant
For odd primes p_i,p_j, let h=j-i be the number of elementary steps, I=h-1 internal primes, d=q-p, E even composites, O odd composites, C actual composites.
E=d/2, O=d/2-h, C=d-h=E+O, E-O=h=I+1.
Equivalently E=(C+h)/2, O=(C-h)/2. This follows by counting the alternating even and odd integers and removing internal odd primes. Every odd-endpoint elementary well has E=O+1; the c=1,3,5,7 families have O=0,1,2,3 respectively. The 2–3 case is exceptional. Width, E, O, actual count and h are additive along joined prime paths. For an elementary well, O=(c-1)/2, E=(c+1)/2; for a nonconsecutive compound well each extra step contributes to E-O. Count and parity do not uniquely determine shape: 199–211–223 has c22, E12, O10, h2 and profile (12,12), whereas 523–541–547 has identical signature and profile (18,6). Likewise 23–29 (c5, E3 O2) differs from 11–19 (c5, E4 O1, profile 2;4;2).
The exact actual-count coordinate D(p_i)=p_i-i gives C=D(q)-D(p); D is strictly increasing for odd primes. Count plus starting prime gives at most one end prime; a parity signature plus profile preserves further structural detail. Every c is possible in compound spans at sufficiently small example endpoints for c<=31 as explicitly tabulated; do not define untested scale multipliers on even c. The inherited odd-count mapping k=prime number indexed (c+3)/2 (1-based) is retained for network work.

## 3. Twin centers and equal lengths
Twin-pair center m is the sole intervening composite, and is even. Except m=4 (3,5), m is divisible by 6: if m is 0 mod2 and not 0 mod3 then one of m±1 is divisible by 3. Observed centers start 4,6,12,18,30,42,60,72,102,108,138,150,180,192,198,... . Differences after initial 2 are positive multiples of 6, not monotone. Distinct center increments: 416 including2, maximum3012. First new increments start 2,6,12,18,30,36,72,60,48,24,150. Details in first-1000-twin-centers.csv and twin-center-increment-firsts.csv. Exactly 7978 successive center differences of 6. At distance6 the surrounding consecutive prime profile is 2,4,2 (four primes). This is a compound c5 well; the elementary c5 profile is simply gap6.

Equal consecutive gaps: an arithmetic progression of L prime terms, all >L, demands its difference d divisible by each prime r<=L; otherwise an r-term block includes a multiple of r. Necessary not sufficient; small exceptions allowed. Thus 199,211,223 is possible with d12. Fresh longest equal-gap run through196M is five gaps (six consecutive primes) at 121174811+30*j for j=0..5; c29. There is one such six-term run in sieve. 14 five-term windows, 18,157 four-term, 305,845 three-term windows (overlaps included). See equal-gap-run tables.

## 4. Compound count families force local obstructions
Beyond small exceptional primes, profile 2,4,2 consists of two twin centers m,m+6, so their four endpoints must avoid zero residues mod5. m=0 mod6, and m mod5 must be2, hence m=12 mod30 (next center18 mod30). In general m≡12 mod30 means m≡2 mod5, 3m≡1 mod5; therefore 3m−1≡0 and 3(m+6)+1≡0. These are the forced obstructions. Their difference20 gives cofactors 4 apart. They are a factor5-linked gap4 bridge when both cofactors are prime. For m=12, 35/55=7/11.
Fresh 7977 nonexceptional center-spacing6 cases (source endpoints <=196M; expanded bridge enclosures tested by exact integer primality even if beyond the source sieve), 103 both cofactors prime; six scaled intervals contain twins, none of those twins directly continues at next triple. Matched source/bridge translation m±t*11550 (t=1..4) preserves source and cofactor residues mod2310; 101/7937 observed (1.2725%) vs 1014/63496 controls (1.5970%). Not enrichment. First m=6 exception because 5 itself is prime.
Compound c7 profile 4,2,4, centered at interior twin m with prime endpoints m±1,m±5; m≡12 or18 mod30 (nonexceptional). Direct triple necessarily has one of 3m±1 composite divisible by5. 15,720 such source configurations; 368 gap4 factor5 reroutes, 20 with interior twins and none continuing to another direct triple. Counts with small exceptions checked in code. The modular obstruction is exact; further bridge existence remains primality-dependent.

## 5. Exact recursion and deeper gates
For exact consecutive odd-composite contact twin centers m,3m,...,3^(L-1)m, require each pair 3^j m±1 prime. For each prime r>=5 let h_r be the smallest positive j with 3^j = ±1 mod r. The forbidden residues ±3^(-j) contain 2 min(L,h_r) distinct nonzero classes. Thus beyond small prime-endpoint exceptions r is forced to divide m exactly when h_r=(r-1)/2 and L>=h_r. Include 2,3 from ordinary nonexceptional twin centers. This is a necessary modular filter, not sufficient for primality; non-forced primes still forbid some residues. The script computes gates through depth30 (primes through 2L+1 suffice for forced factors).
Depth 1: W=6; 2:30; 3–4:210; 5–7:2310; 8:39270; 9–10:746130; 11–13:17160990; 14:497668710; 15:15427730010. 13 is never forced, because 3^3=1 mod13 and its forbidden set has size 6 rather than12. The full gate/residue CSVs include all levels through30. Rechecked 40 prime endpoints of the four inherited depth5 starts and all eight sixth-attempt endpoints independently with SymPy, plus modular factor table. The previous 100T depth5/300T depth6 excluded bound is inherited; there is no new exhaustive high-bound scan. Keep four valid starts and sixth obstructions in evidence.

## 6. Generalized factor routing and reunion
Use inherited 58,980 source twins (through 10M) and the 51 known odd actual-count/scale rules, of which 50 (k>=5) are applicable to factor reroutes, since a failed triple endpoint is not divisible by 3. At each failed next triple endpoint e=3m±1, for each applicable k dividing e such that u=e/k is prime, seek source primes v with D(v)=D(u)±c. Require whole destination enclosure [ku,kv] inside 196M. Retain raw endpoints, source/destination prime profiles, k, C,E,O,h, interior children and matched controls. For each width, translations ±t*2310*k in target space (t=1..4) preserve small-prime residues and width. Controls need not correspond to factor-reroute graph edges and are dependent; compare incidence descriptively. 101,929 failed endpoint occurrences; all 3,624 prior elementary edges reproduced exactly; no missing bounds.
| Shape|Edges|At least one twin child|At least one child with another direct triple|Controls hit/trials|
|---|---:|---:|---:|---:|
|Elementary|3624|1153|29|9306/28808|
|Compound|2108|2035|581|15656/16195|
|All|5732|3188|610|24962/45003|
Observed vs control twin occurrence 31.82% vs32.30% for elementary; 96.54% vs96.67% for compound. These controls are slightly unequally weighted by availability near bounds, so no claim of precise statistical inference. Compound width is greater for a count, giving more opportunities for children. 77,952 twin child incidences (not unique), 907 continuing twin incidences.
Of 358 distinct alternative-route pairs, 155 elementary-only (18 intersect with shared prime children, 30 child reunion witnesses, 5 twin). 203 compound-involved pairs (30 share children, 1341 child witnesses including 155 twin incidences). Overall 1371 unique origin-to-child reunion witnesses. See explicit CSV witnesses. Provenance is essential: 11/13 terminates at 35=5×7. Its elementary branch is 7/11 scaled by5 to 35/55, containing 41/43. Its compound branch is 5/13 (profile 2,4,2; actual c5) scaled by7 to 35/91, containing 41/43,59/61,71/73. 59/61 directly continues to 179/181. A different origin, 29/31, fails at91=7×13 and reaches the same compound enclosure. This combines twin center separation, count shape and exact factor branching. The raw fractions on each scaling route are equal to their own scaled equivalents; the enclosed child fractions need NOT equal those values or constitute an arithmetic identity. No prime prediction, global directed cycle or special geometric shape inferred.

## 7. Research ledger and next step
RETAIN: parity step-count invariant; additive D-coordinate; exact profile/prime-congruence gates; twin-center spacing obstruction; provenance-preserving reroutes; four depth5 witnesses. All distinguish forced identities from empirical prime incidences.
REJECT as supported conclusions: generic prime-valued gap growth pattern; systematic enrichment in twin child frequencies; arbitrary compound results independent of width; automatic prime generator. Keep controls and negative results.
NEXT: compare recurrence at fixed (C,h,profile), exact width and congruence exposure. Count unique destinations rather than raw incidences, test parity-equivalent but profile-different wells, and study forced residue obstructions on rejoining paths. Preserve all prior geometry; defer geometry, unrelated systems and further depth scanning until the controls or mathematical gates justify it. No independent evidence in this run that reversing orientation changes magnitude arithmetic.

## Reproduce
Python 3 with numpy, pandas, sympy. Extract this archive into a fresh directory. Run:
1. python analyze_gaps.py (generates primes.i32 and gap/first/parity tables)
2. python bridge_and_gates.py
3. python reroute.py
4. python verify.py
The 42 MB temporary sieve is not archived; it is generated by step1. All inherited source inputs, report, new CSVs, scripts, JSON, logs and SHA256SUMS supplied. Verification: 108 first occurrences/counts, parity class witnesses, all 5732 edge records, 160 direct SymPy controls, 103 double-bridge witnesses, 1371 unique reunions and exact inherited elementary match. Fresh sieve bound 196M. Source data restricted to prior twin corpus; not a global enumeration of all factor reroutes through196M.
