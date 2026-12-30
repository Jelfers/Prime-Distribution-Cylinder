# PDC — Layer synchronization and geometric symmetry
Joshua Elfers | Independent research fork | December 29, 2026 (Eastern time)

## Research question and continuity

Test undoing the geometric side inversion while preserving numerical negation and reciprocation, independently assign whole and fractional roles, and compare their junctions, arithmetic transport, and return periods. This extends the [Adaptive Geometry and Global Prime Wells](https://drive.google.com/drive/folders/1nwmgrtXXU8VQrYakZ-3iC9qNaDW_vu-v) and its [Binary Wells and Ordered Pathway Memory](https://drive.google.com/drive/folders/1Y9hTcb9Sp4WvMHz0m-tD6rc4UPoEd0tH), [Arithmetic Pathway Preservation](https://drive.google.com/drive/folders/1M3xy6NiWPXFCb9HcIFjeG25kR-5oK9kx), [Elementary/Compound Wells](https://drive.google.com/drive/folders/1LJVC6GyfoVSGk4X5rNo5J0kVUjgPRtBX) and [Nested Twin Wells](https://drive.google.com/drive/folders/1OFnU2bidiI0Y3viEUjrNQCbrEQIRDu0A) predecessors. Previous artifacts are read-only inputs (six snapshots included; hashes and byte equality checked). This is a targeted continuation, not a re-execution of every historical fork or every possible 3D embedding.

Main finding: keep three forms of synchronization separately — exact numerical junctions between source families; placement synchronization governed by source or value order; operator-dependent timing and phase synchronization. The first has a strong prime-specific characterization; much of the second and third follows from imposed geometry or general algebra. Do not confuse them.

## 1. Exact shared fractional wells

Fresh sieve through 1,000,000, 78,498 primes, 78,497 consecutive prime ratios plus the optional unit seed 1/2. For distinct consecutive even composites / odd composites / all composites, compare reduced fractions with prime-source ratios, retaining unreduced labels and scale.

| Family | Source pairs | Shared ratios | O1 | O2 | O3 | O4 |
|---|---:|---:|---:|---:|---:|---:|
| Odd composites | 421501 | 54 | 54 | 54 | 25 | 29 |
| Even composites | 499998 | 1 | 1 | 1 | 0 | 1 |
| All composites | 921500 | 1 | 1 | 1 | 0 | 1 |

Every odd contact is exactly a threefold nested twin: p/(p+2)=3p/(3p+6) with both 3p+2 and 3p+4 prime. The 54 are exactly the subset of the 10,575 inherited nested links whose larger q is at most 1M. Examples 3/5=9/15; 5/7=15/21; 59/61=177/183. The only even and all-composite contact is 2/3=4/6. Negative and reciprocal transforms preserve exact equality bijectively. Raw fractions remain distinct expressions, not distinct rational numbers.

Proof: consecutive odd composites at/above 9 have gap 2,4,6, since every odd multiple of 3 at/above 9 is composite. If reduced endpoints are consecutive odd primes p,q, their raw odd scale d is odd and at least 3 (raw endpoints composite). Thus d(q-p)<=6, hence d=3 and q-p=2. The two intervening odd integers must be prime, necessarily a twin pair. Conversely these twin conditions make 3p,3q consecutive odd composites. A ratio with prime 2 or unit 1/2 cannot be reduced from two odd numbers. Consecutive even composites have gap 2, and all composites have gap at most 2 because of the even composites; equality therefore requires scale 2 and prime gap 1, uniquely 2/3. Starting at composite 4 excludes the seed. This is an exact classification, not extrapolation or a proof of infinitely many twin primes. These shared-value junctions are independent of PDC layout.

## 2. Layout factorial

Lane codes are normalized by 6; sign is left/right, magnitude distinguishes outer and inner lanes. Four fraction options maintain the original index: O1=seed and all ratios, O2=all without seed, O3=seed and even-indexed ratios, O4=odd-indexed ratios (first is 2/3). Fractions are tagged by numerator/denominator source classes, not as prime/composite rational numbers in the usual sense. Independent parity counts, prime-gap direction from preceding primes, and sequential alternation used as specified below. Six inherited layouts verified against all 128 reference rows, including different initial orientations of A and PB6.

| ID | Prime-source lane | Composite-source lanes |
|---|---|---|
| O | center | same outer side across each prime gap, first gap left; toggles at every prime |
| A | legacy 2 & 3 left then alternating | shared center |
| B | left-first alternating outer | shared center |
| S | center | even left, odd right |
| PC5 | center | independently alternating even/odd with even outer, odd inner |
| PB6 | right-first alternating outer | even/odd independently alternating in separate interior bands; legacy unit left |
| C_seq | center | sequential outer alternating |
| C_parity_alt | center | parity-specific alternating outer |
| C_gap_band | center | gap-dependent side, even outer, odd inner |
| B_parity | left-first alternating outer | fixed parity-separated inner |
| B_seq | left-first alternating outer | sequential alternating inner |
| B_gap | left-first alternating outer | prime-gap-side inner |
| B_parity_alt | left-first alternating outer | independent even/odd alternating inner |
| neutral | center | shared center (control) |

The whole and fraction models are selected independently, so every requested pairing and reverse pairing is included: 14 x 14=196 ordered pairs. Within fraction placement, source-global = original prime ratio index; selected = re-index only retained prime events; numeric = sort exact fractional values (ties P, even, odd; unit treated separately). For source-order meshes, composite fractions enter the event register by their own source order, with ties P before even before odd. This is an explicit experimental convention, not an inherent shared clock. Integer 1 normally centered; retain legacy PB6 exception. Fraction mesh has endpoint zero and 1 centered for interpolation. Raw ties retained in static registry, then both prime-first and composite-first single-valued interpolation sheets tested in transport.

Static count: K=128,512,4096 source lengths for P, even, odd; four options, three order policies, two endpoint choices. 216 contexts, 42,336 rows, 61,226,088 base event comparisons, 144 exact shared-ratio events summed across repeated settings. Compare same, opposite, both-center, one-record cyclic shift and marginal expected equality for each category (not a statistical independence assumption for the actual data). Three independent sign rules (whole reflection on negation, fraction reflection on negation, fraction reflection on reciprocation), plus three view switches, yield 64 cases. Their counts reduce to identical-side or opposite-side columns by relative sign; 3,918,469,632 logically covered placements, not individually materialized. Arbitrary independent proper/reciprocal role assignments are additionally tested in section 5.

Representative P-source result at K=4096 O1, B/B numerator: source-global 4095/4095 same side vs 1/4095 after circular shift; numeric order 2049/4095. Center-to-center matching is automatic, even after shift; prime center/boundary never coincides by chosen lane identity. Alternating O3/O4 under original parity occupy only one side each; re-indexing retained fractions alternates sides again. Parity-alternating PC5/PB6 same layout E/D matches are also exact under source indexing (4095/4095 and shift 1), whereas fixed parity layouts match even shifted. Distinguish indexing identities from predictive prime laws.

## 3. Frame synchronization

For positive a<c<b, affine event time t=(c-a)/(b-a). Compare four raw mappings x/b, b/x, a/x, x/a (raw endpoints preserved). Affine scaling x/b and x/a has t_F=t. Reciprocals have t_F=b(c-a)/[c(b-a)]>t, independent of prime identity. Log event coordinate log(c/a)/log(b/a) is identical under all four mappings: ratios either remain c/a,b/a, or both are inverted. Example 3->4->5: t=1/2, reciprocal t_F=5/8; common log coordinate about 0.5631707946.

All 1,124,898 dyadic overlapping prime frames, stride h=1,2,4,...,32768 across the sieve, plus 1,124,898 each +1 and +2 shifted marker controls, pass (3,374,694 exact frame contexts). Separate direct raw-fraction cross-product check verifies scale and reciprocal identities across whole census; 284 explicit sampled Fraction mappings. The claim is log-coordinate equality, not 3.3M floating-point log evaluations or a proof of a prime-only clock. For mixed signs, no single real log chart across zero; use signed ordered endpoints and separate sign crossing. The earlier global prime rank clock and source vs numeric-order crossing distinction remain useful as separate marker registers; a shared marker label does not imply physical contact or an independent timing law.

## 4. Reversible arithmetic and side symmetry

For directed x->y all four standard operand constructions reach y exactly: x+(y-x), x-(x-y), x*(y/x), x/(x/y) (nonzero multiplicative vertices). Retain inherited lifted phase h(q)=1/[2(1+|q|)]+1/4 if q<0 and no negative offset if positive; add lane(q)/4, with normalized lane in [-1,1]. Zero operand identity. Antisymmetrize A(x,y)=[T(x,y)-T(y,x)]/2 with lifted phases, never already reduced mod1. + and - are negatives, * and / identical under same endpoint pair. Compare direct vs subdivided well residue R=A(a,b)-A(a,c)-A(c,b) modulo 1. Retracing an identical edge cancels. Numeric residue is always zero. This conditional phase definition is inherited experimental, not unique.

Let sigma encode keeping (1) versus reflecting (-1) on negative operands, and rho keeping versus reflecting on reciprocal operands. When sigma=1, additive antisymmetric lane contribution vanishes; sign-reflection leaves (1-sigma)*sign(y-x)*lane(|y-x|)/8. Multiplicative antisymmetric baseline=(|x|-|y|)/[4(|x|+|y|)]. With rho=1 and the same proper/reciprocal lane field, the lane term cancels; with rho=-1, it may remain, scaled by sign and magnitude orientation. All fraction magnitudes folded to min(|q|,1/|q|) for interpolation on each mesh; this fold is separated from physical side reflection. Scaling preserves multiplicative baseline; reciprocal negates it. Direction-aligned equality means compare mapped phase with direction correction (not raw equality).

48 meshes: K=128/512, O1–O4, three ordering policies, two collision-priority rules. 75 routes comprise low, prime-gap with shifts, nested scale, hierarchical dyadic, and four mixed-sign crossings. Four mappings per route. 4,500 exact checks of arithmetic endpoints (four ops, direct and elementary); 67,737,600 exact phase comparisons across 4,608 configurations, 34,098,542 orientation-aligned matches, 18,794,064 raw matches (do not interpret aggregate as probability or model quality). Compare all 196 whole/fraction placements independently; multiplication uses the corresponding fractional operand field even when vertices are integers. Full per-configuration CSV and pair-level totals included. Independently reconstructed all four actual phase formulas on signed, inversely mapped and reversed routes: 225,792 phase checks; 677,376 lane-involution checks. No extra gate fitted to align wells.

Both layers keeping reciprocal side: all 11,289,600 orientation-aligned multiplicative comparisons equal, including mixed-sign routes, independent of layouts. Both layers keeping negative side: 5,494,272 of 5,644,800 aligned additive comparisons equal over full sample (all same-sign monotone routes; some crossing paths fail direction alignment). Hence non-inversion can yield universal synchronization, but erase lane-specific info; geometric reflection preserves possible differences at same numeric result. Legacy G/B mesh control: 18,176 comparisons; 9,088 keep-side cases yielded zero lane-dependent residue, 8,320 out of 9,088 reflected cases had nonzero lane contribution. All mapped phase equality under the same field holds after alignment in that legacy multiplication control.

## 5. Independent reciprocal placement and modular reunion

A crucial extra test: let proper ratio layout i and reciprocal ratio layout j differ independently. 150,528 trials on 8 representative histories across 48 meshes, every ordered pair with and without side reflection. For keep-side but different layouts, 59,092 of 69,888 nonzero lane residue, even though reciprocal reflection is absent. All same-layout keep-side cases cancel. On all reflected choices 66,654/75,264 nonzero lane residues. Thus canceling the reflection does not destroy role-specific information if independent role layouts are preserved; it cancels only when the two fields actually match. Example 3->4->5, O proper and B reciprocal, keep-side residual 127/1008 turns (baseline 1/1008, lane term 1/8), versus O/O 1/1008. Swapping O and B reverses the lane term, not the baseline (-125/1008). This is model-dependent; not a claim of altered rational arithmetic.

Repeat identical modeled loop phase; first relative reunion r=denom((R_I-R_F) mod 1); first joint return to zero c=lcm(denom(R_I),denom(R_F)). Always r divides c. Sample 10 unit/twin/nested/gap/shift intervals, K512, 24 meshes, four mappings, 196 pairs and two operation families with two reflection rules =752,640 comparisons. Orientation-aligned.

| Operation | Side rule | Trials | Equal phase | Same individual period | Earlier relative reunion than reset |
|---|---|---:|---:|---:|---:|
| Add/sub | keep | 188160 | 188160 | 188160 | 188160 |
| Add/sub | reflect | 188160 | 30234 | 127038 | 186144 |
| Mul/div | keep | 188160 | 188160 | 188160 | 188160 |
| Mul/div | reflect | 188160 | 35152 | 94232 | 188160 |

Example mapped 3->4->5, reflected multiplication phase O/B =1/1008 vs 757/1008; both individual periods 1008; relative reunion after 4 repeats while joint zero reset after 1008. Example add/sub reflected B/O=7/8 vs 1/8: reunion after 4 vs joint reset 8. A relative phase reunion is not an actual numerical cycle, nor the decimal repeating period of the fraction. These are finite exact rational modular clocks, modeled repeated residue, not new natural forces. Tests across matched-width shifts stop us from classifying every phase effect as prime-specific.

## 6. Decision and next controlled experiment

Retain separate side-preserving and side-reflecting charts; assign proper and reciprocal layouts independently instead of fixing their symmetry by convention. Keep the source sequence, value-order clock, whole/fraction raw identity, arithmetic operation mode, and relative phase as separate state coordinates. Use the exact shared-value junctions (nested twin wells + unique even 2/3 contact) as candidate synchronization markers; test phase contact and return at the *same rational junction* without forcing equal clocks. For each of the 54 nested contacts compare prime-source, raw threefold composite-source, width-matched shifted controls and a noncontact control across scale levels. Keep the even-family arithmetic apart as a control, not an assertion of prime generation. Measure whether raw-scale, independent role placement and prior route history provide real distinctions beyond numeric equality, source index, and imposed phase formula. Geometry may adapt by operator, but must not silently change value, provenance, or inverse rule.

No new conclusion about Riemann, prime generation, infinity arithmetic, topology of the final cylinder, or physical attraction. Zero fractions 0/1 and 0/-1 remain distinct orientation tags with numerical zero; 1/0 and -1/0 are formal directions, undefined as ordinary rational numbers. No arithmetic through poles, no claim of globally synchronized complex loops. Neither the complete continuous parameter space nor all earlier nonlinear/mixed-operator/cylindrical geometries were re-run. The tested family explicitly includes 14 independent layout choices, both sign/reciprocal side rules and independent proper/reciprocal role exchanges. No external paid computation used.

## Reproduction

Python 3 with NumPy; in an extracted copy of this archive run sequentially:
- python synchrony.py
- python layouts.py
- python transport.py
- python independent_checks.py
- python return_clocks.py
- python verify.py

Data CSVs and run JSON/logs included, plus the inherited snapshots. All arithmetic counts use exact rational or integer operations; example log value only is approximate. Source hash manifest covers archived files (excluding manifest itself). Do not rerun directly in earlier fork directories.
