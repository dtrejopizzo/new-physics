# A physical exclusion beyond the coupled relaxation
**Correction 2026-12-30** AP1827D omitted a local vacuum term. See [counterexample and replacement](CONCENTRATION.md). Original reasoning preserved below.

## Record check
[Design](DESIGN.md), [screen](bibliography/). [TRACE](TRACE.md) left intermediate traces. Reopen BM1826K with unequal spectra. The flag reduction was selected after the fractional stress test. Priority OPEN.

## AP1827C · NO-GO for the coupled local certificate
Write the orthonormal orbitals a,b,c,d with supported pairs ab,cd (ordered wedges), u=(a+c)/√2 and v=(a−c)/√2. Take missed block Q projecting on u plus ε times the b projection. In the [coupled variational upper bound](../phase-1826-balanced-compressions/FINAL-MEMO.md) take a Hermitian trial score T zero on vacuum, swapping b,d with amplitude 2/3 on singles and otherwise zero there. Set

    T ab = (5 cd − ad)/6,    T cd = (5 ab − cb)/6.

Complete by adjoints with zero remaining entries. These columns commute with u annihilation on support by direct contraction (both pair outputs contract to 2/3 times the swapped partner divided by √2). The other disk direction follows by rephasing d, which fixes Q. In units 2h the pairing with L and squared norm both equal 5/6, the latter from 26/36 + (1/4)(4/9). The commutator with b annihilation sends cd to (5a−c)/6 and d to −2/3 times vacuum, vanishing elsewhere on support. In units h this gives C amplitude 5/6 and D,V coordinates (1/6,−1/3) for removal of d since annihilating d on cd gives −c. Thus the relaxed optimum is at least

    5/6 − ε/(1−ε) [ (25/36)/(43/25) + wᵀ M⁻¹ w ]/2,
    w=(1/6,−1/3), M as in BM1826K.

The bracket divided by two is 638075/2540096. For ε=1/11 this trial strictly exceeds (3−ε)5/18 by cross multiplication. Eleven active copies missing their u modes and one normalized common b sum, with five wholly omitted copies, retain 32 modes in 16 copies. Thus even the summed relaxation exceeds 5/9 on realizable blocks. This statement concerns the upper certificate only.

## AP1827D · RETRACTED · Arbitrary partner mixing
In the [1825 experiment](../phase-1825-pooling-window/FINAL-MEMO.md), let n active copies each lose u and retain v. Additionally discard any complex rank r plane in the combined b,d orbitals. Other copies are wholly discarded. For either unit disk direction at center the retained quantum information in units η² is at most

    5n/6 − 25r/78.

Thus if 3n−r=2N then J≤5/9−(10/234)r/N. This covers the preceding failure and arbitrary mixing between both partners. Branch rotations can vary by site, with corresponding fixed score phases.

### Exact partial trace
Start with vacuum weight 1/25, each single 2/25 and each pair 8/25. The tangent swaps the two pair columns with coefficient 8/25 up to conjugate phases. Expand a,c in u,v and trace u. Occupation F of v is a classical flag. In units 1/25 the empty,b,d weights are (3,6,6) for F=0 and (2,4,4) for F=1. The tangent off-diagonal b,d entries are respectively +4 and −4 in these units up to the common phase, from the u and v pieces. In particular the center factors into independent flags with probabilities (3/5,2/5) and identical partner states with weights (1/5,2/5,2/5). There is no double occupation. Ordering flags first introduces no relative sign for these even swaps.

The symmetric score S is the sum of partner swaps with unit phases multiplied by λ(F)=2/3 or −1 respectively. These commute with the center. The multipliers have mean zero and second moment 2/3. Thus the starting squared norm is n(4/5)(2/3)=8n/15.

### Residual cost
Use the real state inner product and Hermitian even retained estimator T lifted before discarding the r modes. Even projection is harmless by parity invariance. The information lost is the infimum of ||X||² for X=S−T by the symmetric score variational formula. For missed annihilators the commutator with X equals that with S. Use [PD1815](../phase-1815-pooled-deficit/FINAL-MEMO.md) with partner indices i,j, missed projection P in annihilation coefficients and C_i=[S,a_i]. Each C_i is the opposite partner annihilator times a unit phase and −λ of that site. They are orthogonal with squared norm g=(2/5)(2/3)=4/15. Hence the real pairing of X with

    G = Σ P_ij (C_i ρ a_j* ρ⁺ − a_j* C_i)

is gr. Here ρ is the flagged product center. Partner annihilation preserves support, as required by trace cycling.

Project G onto Hermitian columns in the real inner product. Terms with different donor sites are orthogonal even after this projection. Indeed all coefficients apart from the donor λ are flag independent, and Hermitian projection acts separately within each fixed flag sector with identical partner weights. Cross products therefore average to zero. For one donor the local and external terms have different site charge changes. Locally the first term vanishes since creation into support requires an empty site and C_i kills vacuum. The second terms are matrix units on singles after swapping the input index, costing at most g per squared coefficient before projection.

For an external recipient, on empty input the two terms add with magnitude factor 1+2 by CAR and the recipient occupation ratio. Input and output have equal center weight by the opposite donor change. The reverse is absent within this donor, so Hermitian projection halves the squared cost. On the other single the created double is unsupported and only the second term contributes, without discount. On the same single both vanish. For fixed donor these transitions are distinct by input partner, recipient site and added orbital, with no reverse among them. The resulting factor multiplying g is

    (1/5)·9/2 + 2/5 = 13/10.

Consequently the projected cost is at most (13/10)g Tr(P²)=(13/10)gr. Cauchy–Schwarz forces loss at least 10gr/13 (trivial at r=0). Divide by η²=16/25 to obtain the claim. This argument grants collective decoding and does not require measuring the flags separately.

## Boundary
The independence argument need not survive discarding superpositions involving v. Nor does a general contraction have an exactly missed u. Next test joint flag and partner loss, preserving the full local center before applying the residual bound.
