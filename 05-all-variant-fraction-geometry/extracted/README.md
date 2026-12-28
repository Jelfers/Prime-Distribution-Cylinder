# PDC fraction-extension comparison, independent experiment

Open PDC-all-fraction-comparison.html in a regular browser (self-contained, no internet or third-party dependencies). The comparison has four geometric stages, the original interpolation baseline plus three new fraction placements, all four prime-ratio selections, reciprocal-prime anchors as an optional independent source, and surface, coordinate-chord and anchor-chord cylindrical models. The first prime count controls a finite anchor set, not a limit on the mathematical definition. All selected anchors appear even when their denominators exceed the ordinary-fraction sampling cap; repeated reduced fractions are merged. At high point counts the view thins ordinary marks only; its numerical counts include all sampled points. Use the exact rational lookup to inspect points outside the sampling cap. Zero is a boundary control used for interpolation, not an assigned number point.

## Definitions
Positive integer s(n)=0 for unit 1 and primes; for composite n, s(n)=(-1)^(pi(n)+1). The original positive planar point is (s(n),n). Negative equivalent has lateral position -s(n) and height |n|. For noninteger q>=1 all flat models retain the original linear interpolation between neighboring integer lanes. The baseline below 1 uses s(0)=s(1)=0.

For primes p_1=2,p_2=3,..., the ratio r_i=p_i/p_(i+1) for i>=1 has family -1 for even i (Option 3 / left gaps), +1 for odd i (Option 4 / right gaps). Set r_0=1/2 only as an optional unit seed (family 0). Option 1 includes all r_i, Option 2 excludes r_0, Option 3 selects even i including r_0, Option 4 selects odd i. Reciprocal primes 1/p are an independent anchor source, centered in split layout. The intersection 1/2 is merged, not duplicated.

* Centered: every proper fraction sits on center, selected anchors have categories.
* Split: selected genuine prime ratios go to their inherited side; all other proper fractions, reciprocal anchors, and unit seed remain centered.
* Gates: selected anchors at center; ordinary proper fractions alternate between left and right across numerically ordered selected anchors. Orient interval immediately above 1/2 left (even if 1/2 is not selected). Flip for each anchor crossed; if 1/2 is selected, orientation flips crossing the seed. This reference is a provisional convention; finite anchor sets can change the sides of intervals when their prime cutoff changes.

## Geometry
Unit radius R=1. Upright positive half-cylinder surface: (sin(pi*x/2),cos(pi*x/2),q). Joined negative half: negate first two coordinates, preserve height q. Longitudinal model: (epsilon*(-A+d*x), cos(2*pi*(q-1)/M), sin(2*pi*(q-1)/M)), with A=2.1,d=0.85, sign epsilon=+-1. Scale of the 3D illustration is schematic; radial values are calculated in exact model coordinates.

Surface wraps all points. Coordinate chords linearly interpolate the wrapping coordinate between its adjacent discrete positions (upright: lateral tracks -1,0,1; longitudinal: integer magnitudes), preserving the other flat coordinate. This coincides with original integer-endpoint chord interpolation on q>=1. Anchor chords interpolate directly in 3D between consecutive control anchors: integer anchors for q>=1, selected fraction anchors plus boundary 0 and unit 1 for q<1. For the gate variant, insert a control at each gate interval's numerical midpoint on the assigned side so the excursion is retained. This is a provisional extra interior construction, not the unique way to roll the flat geometry. Visible points are unconnected; cylinder outlines and analysis reference axes are guides only.

## Test
Run in this directory with Node.js:
    node verify.js
    node verify-ui.js

The first script checks 370 labeled parameter settings (including redundant parameter combinations) with first 32 primes, ordinary reduced denominator <=24, magnitude through 12, M=23. It checks integer positions, signed symmetry, anchor preservation in surface/anchor-chord models, gate alternation, finite coordinates/radius bounds and exact axis-contact midpoints over eight prime cutoffs. The separate longitudinal midpoint check tests five M values. The second script verifies controls and point lookup against mocked DOM/canvas APIs; the environment lacked a functioning browser executable, so live rendering was not independently exercised. The static comparison figure was rendered and inspected.

## Identified axis contacts
For split anchors and upright anchor chords, consecutive opposite-side anchors u<v give q=(u+v)/2 on the cylinder axis. Then the signed positions +q and -q coincide in 3D, though the numbers are not equal and q is not zero. In the first 32-prime ratio-plus-reciprocal set, Options 1 and 2 each have 14 such contacts; Options 3 and 4 have zero. Example between 7/11 and 2/3: q=43/66. Exact contacts are not necessarily included in the ordinary denominator sample, so the tool exposes them as explicit probes. Counts are for the finite selected sets only.

In the longitudinal model signed positions remain distinct because A>d. Pair midpoints lie in the central seam plane. Surface midpoint locus is a circle; chord interpolation above magnitude 1 gives a regular M-gon, not a spiral (M=2 gives a diameter). Chord minimum radius is cos(pi/M). The finite subunit anchor-chord model can subdivide the corresponding arc with fractional control points. These properties follow from the chosen geometry rather than an unexplained theorem of primes.
