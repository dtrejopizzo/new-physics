# CLOSED · Time-balanced composite control

## Record check

[391-1](../phase-391-composite-exchange/FINAL-MEMO.md) reopens for differential drift. [Search](bibliography/). Priority OPEN. Retain ECX1 ideal orientation, number tracking and flips, ECX2 aggregate wire faults and PFX1 refined readout. [Arithmetic](checks/).

## BDR1 · PROVED · Exact balance and residual rotation

Use 4m equally spaced conditional slots with m=3 or 9. Assume integrated pulse offset δ_j=a+b x_j in radians, x_j=j+1/2−2m for j=0,...,4m−1. Parameters can differ between bursts but are fixed independently of private randomization. Use the middle 2m slots on wire one for ECX1 with one or two recursion levels respectively. Use the outer m slots on each side on wire zero, pairing consecutive active slots in chronological order along opposite axes. Wire flips route the two outer blocks. Both slot sets are reflection symmetric, hence their angle sums coincide. The scalar on occupation n is exactly exp(−im(π+a)n) on both branches and drops out as in ECX1. This cancellation applies even to double occupancy.

On wire one the sum of absolute centered times is m² by summing the two half-integer progressions. The rotation generator has norm 1/2, hence telescoping around constant offset a gives error at most 4(|a|/2)^m + m²|b|/2 including ECX1. On wire zero the paired rotations commute within each pair. There are m−1 unit separations and one separation 2m+1, giving error at most 3m|b|/2. Let e be the larger bound. These are uniform operator norm errors on the single sector. Vacuum and double have zero residual. The affine hypothesis matters: a quadratic term c x² gives unequal sums since every outer absolute time exceeds every inner one.

## BDR2 · PROVED · Private rotations and timing

For each burst independently conjugate all orbital pulses by the same uniformly sampled one-body Pauli P from I,X,Y,Z. The intended special unitary on branch one becomes ±(−iZ). Remove the extra minus by the known wire-one phase (−1)^n if needed alongside ECX1 correction. This delayed correction commutes with all complete bursts. Thus in the ideal output frame the residual on either branch is P E P* for E in SU(2) within e of identity, acting trivially on empty and double sectors. The statement follows by conjugating both actual and target products, with the same scalar correction on both. The wire faults commute up to sign as before.

Write the full residual as I+D. Averaging each two-dimensional block kills its traceless part by the four Pauli signs. Since E+E*=(tr E)I and (E−I)*(E−I)=2I−E−E*, the averaged D has norm at most e²/2 even across the controlled direct sum. On any joint density operator with reference, the linear terms in the averaged channel difference therefore have combined trace norm at most e² and the quadratic term at most e². Half trace distance costs at most e². Fresh hidden draws and contraction allow summing over G=203616 bursts. This controls coherences between branches as well as populations.

The clipped risk upper bound is 0.000656585 + 0.49 [8 binom(9,5)(1414·0.00001)^5 + G e²]. Exact upward rounding gives

| m | max absolute a | max absolute b per slot | phases per copy | risk upper |
|---|---|---|---|---|
|9|0.08|2·10⁻⁸|5184|0.000656929653|
|3|0.01|8·10⁻⁸|1728|0.000656937984|

Both beat the CMP3 lower bound 0.000657 in this model. For an affine offset changing at at most L radians per second and serial slots of duration τ including routing, require Lτ at most the tabulated slope. With usable block lifetime B seconds after other overhead, also require 576m τ ≤ B. Thus a sufficient slot rate is max(L/b_max,576m/B) Hz under these assumptions. B is storage time, not necessarily aperture duration. This prices conditional slot throughput only. No drift data, minimum pulse widths or experimental feasibility are assumed. Next test curvature and the simultaneous lower bound on slot width from bounded coupling.
