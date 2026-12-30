# PDC — Overlapping Prime Families and Composite Count Network
Independent fork | 2026-12-29 (America/New_York)

## Question and continuity
Extend the termination and larger-prime-gap study, keeping every original artifact intact. The inherited source-window population and the original-54 reuse and dual-bridge evidence are copied into this fork, not edited in place. Prior Drive study: https://drive.google.com/drive/folders/13SyOc1kqqhZ83UbVxlMskM4JyoHQVo65 . The current study concerns positive magnitude ratios; reciprocals preserve all interval memberships by reversing endpoint order, and sign reflection preserves them by reflecting the interval. No new PDC geometry or well dynamics are imposed.

## Exact definitions
For consecutive odd primes p,q with gap d=q-p, there are d-1 composite integers strictly between them. The inherited scaling rule uses the (d/2+1)-th prime (1-indexed): gaps 2,4,6,8 give multipliers 3,5,7,11 respectively. An open enclosure (kp,kq) contains all its interior primes. A child is a consecutive interior prime pair; a span is any nonconsecutive interior prime pair, retaining intervening prime count. Fraction p/q equals kp/kq; the interior child fraction is in general NOT equal to the parent fraction. Reciprocal q/p equals kq/kp.

For indexed primes p_i,p_j (j>i), the literal count of intervening composites is
C(i,j)=p_j-p_i-(j-i).
Define D(p_i)=p_i-i. Then C(i,j)=D(p_j)-D(p_i), which is additive at prime junctions. For odd positive actual count c, as a separate experimental generalization use the ((c+3)/2)-th prime. Even c remains unassigned; a distance-based comparator uses the (d/2+1)-th prime for nonconsecutive spans. Neither rule is an established prime predictor. A matched test includes both intervals only when fully within the same sieve limit.

## Recomputed scope
Odd-only sieve through 196,000,000; revalidated all 303,006 inherited parent windows (51 observed gap sizes; all adjacent gaps observed to 1 million, plus primary gap 2,4,6,8 source windows to 10 million). Primary source windows: 259,940. Max source endpoint 9,999,973; max target endpoint 195,799,771. Verify all counts, bounds, integer scaling and exact fraction identities in code. All outputs are deterministic.
No arbitrary extension of even-count spans; only primary windows enumerated for nonconsecutive spans. Higher primary parent gap sources have a wider input range than other gaps: raw incidence counts are not normalized transition probabilities.

## 1. Multiparent membership
2,375,370 consecutive child incidences; 1,872,063 distinct children; 415,440 occur in multiple source windows; maximum 7 parent memberships. Of 157,162 distinct twin pairs, 38,524 repeat. Within the first four source gap families, 6,927 children (1,162 twins) have two or more distinct gap-family memberships. Same-gap parent windows never overlap in their open interiors because the primes are consecutive and the multiplier is fixed, so repeated child membership comes from different scale families.
Example: 37/41 * 5 -> 185/205 contains 191,193,197,199; 23/29 * 7 -> 161/203 contains these same four primes AND 163,167,173,179,181. Three consecutive prime-pair children are shared by both. Parent/child incidence table is included.

## 2. Actual composite count and enclosure layers
191/193,193/197,197/199 have counts 1,3,1. Therefore 191/199 has 5 actual composites despite width 8; the two interior primes 193,197 must not be counted as composites.
Multiplicative path: (191/193)(193/197)(197/199)=191/199. Additive composite metric: 1+3+1=5. Overlap identity: C(191,197)+C(193,199)=C(191,199)+C(193,197), i.e. 4+4=5+3. General proof follows immediately by writing each C as a D-coordinate difference. This is an exact pair of composable invariants, not a new prime theorem.
The 193/197 pair scales by 5 to 965/985, with interior primes 967,971,977,983: child gaps 4,6,6. The 191/199 span scales by 7 to 1337/1393 with internal primes 1361,1367,1373,1381; 1361/1367 and 1367/1373 each have exactly 5 composites. The width comparator scales 191/199 by 11 to 2101/2189; one gap-6 child 2131/2137 returns to count 5.
435,971 distinct nonconsecutive spans across primary parent windows; 439,701 incidences; 3,710 spans overlap parent families. 152,933 eligible odd composite counts; 18,011 actual-rule intervals fully within bound; 16,617 matched both. Remaining intervals are not failures, they were not tested.
Matched actual-count rule: 14,515/16,617 (87.35%) had at least one child pair (consecutive OR nonconsecutive) with the same literal composite count; 108,755 matching pair incidences. 11,000 had a nonconsecutive child of that count. Width-rule comparator: 14,930/16,617 (89.85%); 119,756 matching pair incidences; 11,322 had a nonconsecutive child of that count. Restricting children to consecutive pairs only gives 12,347 vs 13,120. For the specific family count 5, matched 198: 38 actual-rule and 76 width-rule hits. Wider intervals confound the comparison; no inference of prediction or statistical advantage over size-matched controls. The general composite-count rule is not identical to the distance rule.
Both orientations hold for geometric reversal of endpoints, not independent tests of prime occurrence.

## 3. Failed twin candidates as factor reroutes
For twin-source scaled interval (3p,3q), test the two candidate odd interior endpoints 3p+2,3q-2. For each nonprime endpoint e, find every observed multiplier s>=5 dividing e with prime cofactor u, then test both immediately adjacent prime pairs involving u for the family gap corresponding to s. Keep all such edges; endpoint failure is not guaranteed to reroute.
101,929 failed endpoint occurrences; 3,624 reroute-edge incidences, of which 3,381 connect to a source in the inherited corpus, 243 leave it. The corpus-induced directed graph has 256,890 internal scale edges and 3,381 internal reroute edges. Strong components all singleton; no self-loops. No global acyclicity claim, and graph excludes the new nonconsecutive-span edges and outside-corpus nodes.
18 distinct (origin, destination) reunions through two or more distinct factor-reroute parents and one scale step per parent. Example 71/73 -> 213/219. 215=5*43 and 217=7*31. The two routes 43/47 -> 215/235 and 31/37 -> 217/259 share 223/227,227/229,229/233. The middle pair returns to twin type. This is convergence of paths, not fraction equality or a closed cycle.

## 4. Recommended next test
Build the span-aware graph using the additive composite coordinate and exact multiplicative ratio labels; include interval overlap and factor-based failed-endpoint routes as separate edge types. Compare actual-count and width scaling to properly matched-width/prime-density controls, and stratify by initial gap and scale. Track expansion, shared children, return depth, multiplicity and termination. Extend the bound only as needed. Retain even-count spans without assigning a speculative multiplier. Do not equate graph relationships with equality of ratios or physical influence.
This fork is empirical evidence of a network of overlapping relationships, not proof of any conjecture about prime distribution.

## Reproduction
From the extracted archive directory, install/use Python 3 with NumPy and SciPy already available. Run:
  python network.py
  python span_recurrence.py
The scripts use the bundled inherited-source-windows.csv. They generate the full edge list, transition and overlap tables, examples, JSON results, and span recurrence data. The original run logs and SHA-256 manifest are retained. No prior original files are changed.
