# A simultaneous obstruction on the same copy

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [CD](FULL-TRIPLES.md) with four-mode sites and [A](TRACE.md) with mixed recipients. Weights and spectral threshold chosen after inspection. Keeping the old off-diagonal weight at low trace failed subdivision with the increased exterior price. Trial norm cuts .57 and .55 failed the chosen cubic bounds. These are certificate failures only. [Replay](checks/hybrid_sites.py), [output](experiments/hybrid_sites.txt).

## AP1827CE · PROVED · Hybrid bound

Use A's disk center, η=4/5, N copies and rank 2N missed projection. Call a site full if its missed compression Q has norm below one. At every other site remove one fully missed orbital, leaving CD's triple. This splits off orthogonal summands of the projection. On full sites write t,b,z,c as in A. For any routing between both types,

    J ≤ 5/9 + (1/N) Σ_full [(5t−2)/18 − t²/(2c)],

with zero quotient at t=0.

Use A's scaled score commutator on full sites and the modified CD tests below on triples. Local tests are centered. External edges are separated by site charge. On a mixed edge the full donor changes an intact pair into a wrong-branch single, which a single creation cannot reverse. Thus the triple donor does not interfere with it. In the physical occupation basis different creation indices have different changed bits. Use [PW1825A](../phase-1825-pooling-window/FINAL-MEMO.md) for full-full edges and CD for triple-triple edges.

### Full donor to triple

For recipient endpoints of weights u,v the price is (u+v)²/(u+v/4) in A's units by the donor ratio 1/4. Extend by zero at zero mass. This quadratic perspective is convex by Cauchy, so the affine recipient weights need only be checked at signed imbalance ±1. For partner creation use [BZ](PARTNER-ODDS.md) with conditional u=1/5, v=2(1+λx)/5 and unsupported mass averaging 2/5. The endpoint sums are 59/35 and 94/55. For flag creation the endpoint pairs in units 1/25 are (3,2),(10,0),(2,8) up to permutation, giving 59/35. Both prices fit 43/25. Thus the entire A charge remains available to each full donor.

### Triple donor to full

The flag estimate of [CB](FLAG-ODDS.md) uses only the partition into creation pairs and still applies. For a partner donor use the same reciprocal calculation with recipient weights u,v and H=u/(u+v/2). At balance each term costs (u+v)²/(u+v/2) in CD units. At signed imbalance x its multiplier is

    (1−x²) R(Hx)/(1−H²x²),

since the actual denominator after factoring the balanced donor single weight is (1+λx)u+v/2. Here R is BZ's increasing function. With X=|x| this multiplier is bounded by

    (1+HX/3)(1−(1−H²)X²) ≤ 1+HX/3−(1−H²)X².

Use monotonicity, R(HX)≤1+HX/3 and the exact ratio of the squares. The three balanced costs and H values from PW1825A are (9/50,1/2), (2/3,1/3), (12/25,1). Their sum is below 1.33, weighted linear coefficient below 17/60 and weighted quadratic decrease above .35. Thus the total fits

    1.33(1−X²)+(17/60)X+.98X².

This also dominates CD's outgoing charge, whose difference from this expression is .03(1−X²)+.04X². Incoming surcharge on triple-triple edges stays .06X² per squared incoming coefficient.

### Modified triple certificate

Use CD's triple variables independently of full-site t. Replace 1.3t−.3h by 1.33t−.33h in A and B. Use partner multipliers sa,sb with (a,b)=(.6,.8) through t=.5, then CD's choices with b=1. Replace L₀ by 2bt−b²B and (1−a)² in D by (b−a)² since the modified swap is bH−(b−a)dZ. Replace 47/50 by 49/50. All contractions and the mixed flag pairing factor remain valid. The replay uses CD's exact tensor procedure on both w endpoints and both mean weights, certifying 66 boxes. Thus triples contribute at most 5/18 per retained diagonal trace unit after division by η². Full sites contribute at most 1−t²/(2c) by A. Summing retained trace 2N proves CE.

## AP1827CF · PROVED · Spectral localization

A strict improvement requires one and the same full site with

    .53 < ||Q|| < 1,    1 < t < 29/8,    (5t−2)c > 9t².

Indeed CE requires a positive summand and A supplies the trace interval. Suppose Q≤uI for u=.53. The off-diagonal block of Q−uI/2 has norm at most u/2, so z≤u² by rank two. Also z≤(4u−t)²/2 by applying A's sign argument to uI−Q. The two diagonal blocks have combined squared norm at least t²/4. Hence

    c ≤ .07t²+1.72t+3.28z.

Substitute u² through t=1.4 and (4u−t)²/2 thereafter up to 4u. For each cubic comparison 9t²−(5t−2)c with this upper cost the replay converts equally spaced samples into cubic Bernstein coefficients by solving the two interior evaluation equations. Minimum coefficients 7681/25000 and 8289/12500 are positive. This contradicts the required sign.

The norm is the maximal missed squared orbital amplitude. The threshold is sufficient for exclusion only. Next test the remaining full-site band with additional donor rows, checking reverse interference anew.
