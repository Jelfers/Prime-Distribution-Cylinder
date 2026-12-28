# PDC zero geometry fork
Independent exploratory record. No existing PDC model or research file is changed.
Open PDC-zero-orientation-lab.html in a regular browser. It is self-contained and has seven representation modes, four boundary presets plus the singular origin, reciprocal/reflection/rotation controls, a prime limit overlay, and a finite-fraction cancellation test.

## Exact rules and limitations
Represent the expression a/b by the ordered pair (a,b), not by an evaluated quotient. Except for (0,0), positive rescaling identifies a ray; negative rescaling is deliberately not identified. Reduce by the positive gcd, retaining component signs. Ordinary finite equality also identifies antipodal rays, so this extra orientation is a representational choice, not new values of ordinary zero. For b=0 division is undefined in ordinary arithmetic, even though the pair is a valid geometric direction. The pair (0,0) has no direction and no quotient.
 
Normalize by Euclidean length, the sum of absolute components, or their maximum to obtain a circle, diamond, or square. These shapes are consequences of the norms and were not inferred from the numerics. The raw plane has no normalization. Standard projective identification folds antipodes together; the two zero representatives merge and the two pole representatives merge. The UI represents that quotient by doubling the direction angle.

Reciprocal swap (a,b)->(b,a), numerator flip (-a,b), denominator flip (a,-b), half-turn (-a,-b), clockwise quarter-turn (b,-a). Half-turn preserves a/b for b!=0, unlike original PDC negation. A quarter-turn sends nonzero finite q to -1/q, not multiplication by i. Reflection, scaling and reciprocal results are exact pair transformations.

## Prime limits
For a prime p, the four pairs (p,1), (1,p), (-p,1), (1,-p) approach the directions (1,0), (0,1), (-1,0), (0,-1), respectively, after each of the three normalizations. Euclidean angular error equals atan(1/p). The directions and symmetries are independent of these three norm choices, not evidence that a circle is intrinsically selected by primes. The limit also holds for all positive magnitudes increasing without bound.

## Separate compactified PDC ridge experiment
Keep the centered prime ridges of the upright PDC; map positive magnitude q into height h(q)=q/(1+q) or h(q)=2 atan(q)/pi. Both compress 0 to 0, magnitude 1 to 1/2, and unbounded magnitude to height 1. Both satisfy h(q)+h(1/q)=1 for q>0. For positive/negative primes and their centered reciprocal anchors, negation is the original cross-sectional half-turn and reciprocal becomes a vertical reflection at height 1/2. The four boundary limits are bottom positive 0/1, top positive 1/0, bottom negative 0/-1, top negative -1/0. This is a separate signed-magnitude projection and not a continuous, injective identification of the entire oriented pair plane. It is limited to the centered ridges; composite/fractional-gate variants need further rules. No ordinary numeric value is assigned to a pole or other undefined expression.

## Formal arithmetic experiments
For finite fractions, cross-add (a,b)+(c,d)=(ad+bc,bd) and multiply (ac,bd), then reduce by positive gcd. Retaining a negative denominator means a new orientation state; after forgetting it the finite operations give ordinary rational arithmetic. Numerator-opposite cancellation gives 0/1; denominator-opposite cancellation gives 0/-1. Adding 0/-1 flips both components and preserves the quotient, while 0/1 leaves the pair unchanged. The same arithmetic zero has two representative directions.

The orientation-retaining formal operations do not preserve every ordinary arithmetic law as pair equalities. For example (1/-1)*(1/1+1/1) gives 2/-1, whereas distributing first gives -2/1. Both ordinary quotients equal -2. Formal application to poles is only a symbolic test: pole+pole and zero*pole give (0,0), no direction. Neither operation is evaluated as ordinary division. These outcomes do not define arithmetic on infinities.

The prior exact PDC contact input file is a read-only copied dataset from the All-Variant Geometry Experiment. The 14 distinct prior collision magnitudes remain nonzero, even when opposite signs coincide spatially; their ordinary sums are zero. The oriented cancellation choices were checked at all 14.

## Reproduce
In this directory, run Python 3 with NumPy: python verify.py
Run Node.js: node verify-ui.js
The first checks the raw ordered pair grid, ray/antipode counts, exact transformations, finite arithmetic and positive rescaling, primes and reciprocal approaches through 10 million, two compactified heights, and prior axis contact sums. It writes CSV/JSON outputs. The UI test checks logic with mocked DOM; a functioning local browser executable was unavailable. Static diagrams were generated and visually inspected. No actual PDC connecting-line relation, imaginary-number rule, or definitive zero/pole embedding has been selected.
