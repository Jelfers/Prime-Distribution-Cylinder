# PDC — Termination and larger prime-gap families
Joshua Elfers | Independent research fork | December 29, 2026 (Eastern)

## Research scope
Continue the [Exact Fractional Connections and Recursive Depth](https://drive.google.com/drive/folders/1PNt6tg76F1XRqT7Do6Yb_7QI7mYtJEPz) study, investigating the factors of failed triple-scale twin connections and the user's new consecutive-prime gap-to-prime-multiplier sequence. No change to earlier models or artifacts; no additional assumptions about cylinder geometry or phase. All tests use exact arithmetic, prime sieves and factorizations. The user examples (35/55, 65/85, 95/115) are retained unchanged.

## 1. A termination has an exact arithmetic cause
Twin center m: preceding endpoints p=m-1 and q=m+1, attempted upper endpoints 3m-1, 3m+1. Each new endpoint is coprime to pq, because modulo p or q it is one of +/-2 or +/-4; p,q are odd primes. Therefore no failed endpoint's prime factor can be either preceding prime. A prime r !=3 divides 3^j*m +/-1 iff m falls in the corresponding residue class +/-3^(-j) modulo r. Once previous levels are prime, newly covered residue classes explain obstructions. In particular mod5 covers all nonzero classes for two levels, mod7 for three, mod11 for five. Small seed exceptions must be handled explicitly.

For 54 original successful starts, follow the chain to the first failed next pair. Factor both endpoints (including prime survivor where present). 86 failed-endpoint occurrences, 84 unique composite values (overlapping original starts can share a terminal endpoint). Least-factor counts among occurrences: 5:2, 7:36, 11:11, 13:7, remainder in CSV. Original seed m=4 terminates at 35=5*7, seed m=6 at 55=5*11.

All 66,968 inherited pair contacts whose larger enclosure was <=10B: newly inspect 9m-1 and 9m+1, extending potential endpoint bound to 30B. These are next attempts, not all possible third-level chains through 30B. 559 both prime, 6,625 left-only, 6,613 right-only, 53,171 neither. 66,409 fail, 119,580 distinct failed composites. Smallest prime factor among either failed endpoint: 7=44,753; 11=6,268; 13=3,544; 17=1,860; 19=1,396; 23=940; other=7,648. Exactly 44,753 nonexception seeds fail mod7 gate (m>6 and m not divisible7). Two exceptional m=4,6 fail mod5. Of 22,213 m divisible210, 559 continue; eligibility by small factors is not sufficient. Verify all 133,936 next endpoints with SymPy isprime (deterministic range below 2^64); vectorized ascending small-prime test through 1000 then exact factorint for remaining 12,074 composite endpoints. All smallest factors divide endpoint; all 133,936 endpoints checked coprime to the immediately preceding prime product using arbitrary-precision integers.

## 2. Larger-gap scaling
For each consecutive odd-prime pair p<q, let d=q-p=2h (there are d-1 intervening composite integers) and k=prime_(h+1) in 1-based ascending prime order. Then p/q=kp/kq exactly. This is one explicit generalization of the user's 3,5,7,11 multipliers; exclude (2,3) from the even-gap scheme. Each scaled *open* interval is counted. Unlike gap2, the new larger composite endpoints need not be consecutive odd composites. Every raw scaled expression retains source/provenance. Negative and reciprocal versions retain exact quotient relations; no new placement rules are imposed.

| gap | scale | open interval width | example |
|---|---:|---:|---|
| 2 | 3 | 6 | 3/5=9/15, twin 11/13 |
| 4 | 5 | 20 | 7/11=35/55, twin 41/43 |
| 4 | 5 | 20 | 13/17=65/85, twin 71/73 |
| 4 | 5 | 20 | 19/23=95/115, twins 101/103 and 107/109 |
| 6 | 7 | 42 | 23/29=161/203, twins 179/181,191/193,197/199 |
| 8 | 11 | 88 | 89/97=979/1067, twins 1019/1021,1031/1033,1049/1051,1061/1063 |

Fresh source+target prime sieve to 195,888,393 (accounts for +420 scaled controls). Complete first four gap families p,q<=10M; complete 51 observed even gap sizes through 1M (largest114). Union 303,006 source intervals. Full primary counts (259,940 intervals):
| gap | intervals | >=1 twin | >=2 | total twin occurrences | max observed |
|---:|---:|---:|---:|---:|---:|
| 2 | 58980 | 711 | 0 | 711 | 1 |
| 4 | 58621 | 5446 | 97 | 5543 | 2 |
| 6 | 99987 | 15885 | 938 | 16858 | 4 |
| 8 | 42352 | 14618 | 2441 | 17311 | 5 |

Numbers count *source intervals*, not unique interior twin pairs across overlapping intervals. Larger windows naturally contain more twin primes. Controls p+210,q+210 and p+420,q+420 (scaled by same k; not required to be primes or consecutive primes) preserve width and residues mod2,3,5,7. Hit counts +210/+420: gap2 737/852, gap4 6326/6537, gap6 16776/16931, gap8 14852/14836. No evidence that the proposed scale sequence enriches number of twins versus these limited controls. Not independent random statistical trials; nearby windows may overlap and may differ in residues at other primes. Source cutoff 10M differs from the old cutoff on outer scaled endpoint; exact 54 reconstructed with scaled outer<=1M. All additional gap results retained without selectively dropping failures.

## 3. The termination-to-gap bridge is exact
If failed endpoint e=s*a with s,a prime, and an actual adjacent prime pair a,b (in either order) has d=2*(prime_index(s)-1), then e is an endpoint of that scaled gap-family enclosure. No guarantee of interior twins. A factor may create links to both preceding and following prime when both gaps match; distinguish unique composite endpoints, source fractions, and endpoint-to-fraction incidence counts.

For 84 unique composite endpoints of original54, check scale5/7/11 with prime cofactor and exact adjoining prime gap. Scale5: 2 semiprime candidates, 2 linked endpoints, 1 distinct enclosure containing twin (35/55). Scale7: 10 semiprime candidates, 7 linked endpoints/fractions, 3 with interior twin. Scale11: 2 semiprime candidates, no matching gap8. Full next-attempt population 119,580 unique failed endpoints: scale5 2 candidates/2 links/1 enclosure, scale7 6,777 candidates/1,931 linked endpoints/2,075 endpoint-fraction incidences (131 with at least one twin, 2 multiple), scale11 2,444 candidates/310 links (72 with twin, 7 multiple). Direct primality and intermediate checks on all accepted adjacent source pairs, including fractions outside source cutoff10M. Each scale-specific source fraction has at least one failed endpoint from the named population; multiple incidences may correspond to same enclosure (the gap4 seed pair is one). No claim all composite failures have a gap-family reuse.

Example from original54 start m=58110: preceding twin pair 174329/174331; 522991=7*74713 prevents continuation at its upper endpoint. Consecutive source primes 74707/74713 create 522949/522991, which contains 522959/522961. New twin is from alternate gap family, not the failed triple-scaled pair.

### Two failed endpoints can jointly form a scaled enclosure
For *all* source intervals in section2, determine whether each scaled exterior endpoint equals 3m +/-1 for some genuine preceding twin center m. Unique candidate m determined by residue mod3; divisible by3 cannot be such endpoint. Independently verify all 35 accepted exact bridges by explicit primality, source adjacency and rational equality. Counts by gap: 4:26, 6:0, 8:6 (primary bound10M); 26:2, 38:1 (additional family bound1M). Only 2 of the 26 gap4 bridges contain a twin, and 2 of 6 gap8; the three larger-gap bridges all contain twins. These are failed endpoint witnesses for any twin center, not only the 54 or 66,968 inherited starts.

General constraint: for preceding twin centers x,y (>6 hence divisible6), the separation of two failed endpoints is 3(y-x)+epsilon2-epsilon1, epsilon in {-1,+1}. Necessarily scaled width d*k ==0,+2,-2 mod18. The only exceptional centers 4,6 have both tripled interior candidates prime and therefore no failed endpoints. This excludes gap6 scale7 width42 (42==6 mod18) globally under this precise double-termination test. A single endpoint reuse is still permitted and observed.

For gap4 k=5 width20 (==2 mod18), mandatory signs left minus/right plus and source twin center distance6. If x,x+6 are successive-in-position twin centers >6 then x=2 mod5 (proof residues of x±1,x+5,x+7 cover four nonzero-blocking classes; equality exceptions do not apply); 3x-1=5a, 3x+19=5(a+4). For bridge, a and a+4 must prime. Middle a+2 divisible3 so then source gap is exactly4. Independent reverse scan 1,297 eligible x,x+6 clusters through source quotient a+4<=10M, exactly 26 bridges, same exact count as forward scan. The p=7 mod18 condition follows from 5p=3x-1 with 3x divisible18. Example x=12,18 gives 35/55 and 7/11 with 41/43 inside.

For gap8 k=11 width88 (==-2 mod18), mandatory signs left plus/right minus; source twin center distance30; p=5 mod18. Example source 5744741/5744749=63192151/63192239, preceding twin sources 21064049/21064051 and 21064079/21064081; enclosure contains 63192221/63192223. Arithmetic bridges are not evidence of causal forces.

## 4. Branches preserve the original fraction
For any scaled endpoints A=k*p, B=k*q and each actual interior twin (u,v), three adjacent-in-selected-route ratios L=A/u, T=u/v, R=v/B give L*T*R=A/B=p/q. If several twins occur, each is a different path preserving the same quantity. This cancellation is general, not unique to primes; source and branch labels retained. For all 40,423 twin occurrences in the primary four families, independently reconstruct interior twins via fresh sieve; all match original census. Test four ops on flanks using independent reciprocal orientations and signs, 2,587,072 exact Fraction evaluations, all reduced denominators matched.

Define center C=(A+B)/2, halfwidth w=(B-A)/2, twin center t=C+delta; Q=uv=t²-1, P=AB=C²-w². Then L/R=P/Q, L-R=(P-Q)/(Bu), product=(pv)/(qu), sum=(P+Q)/(Bu), reduced as required. Difference Q-P=w²+2C*delta+delta²-1, generalizes old constant8 at w=3,delta=0. Since all inner u,v primes greater than p,q,k, coprime to A,B, division exposes exact outer and inner products without cross-cancellation. For direct positive L,R, sum/difference denominators B*u, product q*u, division u*v; both reciprocal orientations swap corresponding endpoint factors; mixed reciprocal/direct uses gcd(k,u*q +/- v*p) reduction, explicitly tested.

For two reflected twin centers C-delta,C+delta, Q_left+Q_right-2P=2(w²+delta²-1).
- gap2: all 711 interior twins centered.
- gap4: possible twin centers exactly C±3; both at once in 97 intervals, symmetric sum difference constant216. Example 95/115: outer product10925, inner products10403 and11663; Compute 10403+11663-2*10925=216. Each path independently reconstructs 19/23.
- gap6: no symmetry about C for internal twins, since C not divisible3 and actual internal twin centers multiples6; no centered twin. Actual max observed4, geometric slots6.
- gap8: C odd divisible3, no centered twin; 264 intervals contain symmetric pairs, 265 symmetric branch pairs. Offsets vary, hence sum difference varies as derived.
These are arithmetic constraints rather than a forced shape.

## 5. Decision
There are two distinct mechanisms worth retaining: (a) triple-scale exact *adjacent odd-composite* contacts that can terminate through prime divisibility; (b) wider-scale enclosures (not necessarily adjacent odd composites) that permit branching and sometimes reuse those very failed endpoints. User's rule establishes exact fractional equality, but does not guarantee a new twin or improve twin density over tested controls. Future narrowly relevant research: construct a typed graph in which failed endpoint -> scale-conditioned adjacent prime fraction -> interior twin is a verified edge, and determine which paths return to previously observed families, merge, or terminate, keeping arithmetic distinct from any visualization. No novel prime-generation theorem, proof of infinite paths, physical implication, or universal prediction claimed. No previous work changed and no external paid computation used.

## Reproduction
Python 3, NumPy and SymPy. Extract fresh copy, run python study.py; python reuse.py; python branching.py; python verify.py. CSVs, JSON counts, logs, immutable inherited contact lists, and checksums included.
