# Joint angular bound and a limit of the separate-axis tests

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [BQ–BS](HIGH-RATE.md) with the principal angles retained in the off-diagonal estimate, and [BL](COMPLEMENT.md) with both spectral tilts active. The line, interpolation and stress spectrum were chosen after exploration. [Rational replay](checks/angle_cost.py), [transcript](experiments/angle_cost.txt). Priority OPEN.

## AP1827BT · PROVED · The angular cost
Keep the disk origin, equal vacuum transmission η=4/5, and the coupled relaxation and symbols of BQ. For the top spectral plane use C weights 1±d, and in its orthogonal complement use weights h,th where t=0 or 1. Require zero weight on kernel directions. Assume x≥y>0 for the two leading eigenvalues. Write v=(1−t)/2, u=1−v, and

    A = 1−uh,    D = d+vh,    0≤h,d,    h+d≤1,
    0≤g≤2(1−h−d)/3.

Use BQ's signed D,V correction of amplitude g. For X=(1−x)/x, Y=(1−y)/y, a=(X+Y)/2 and B as in BL, the imaginary bound is Z/(1+Z), where

    Z(1+uh)² = α[X(1+d)²+Y(1−d)²]/2 + B h²
                + Ka g² + (5/2)[(A−g)²+D²].

When h=0 omit B entirely. In particular the 5d² term of BQ becomes (5/2)d² at zero complementary weight.

### Proof
In the real principal frames of BI and BL let the top and bottom Hermitian weight matrices have diagonals 1±b and uh±c respectively. Their off-diagonal moduli are √(d²−b²) and √((vh)²−c²). Write r=b−c. The sum of the moduli is at most √(D²−r²) by the triangle inequality on real two-vectors with first coordinates b and −c. The total diagonal nuisance multipliers before correction are A±r by the sign reversal in BL.

Write H_i=p_i²−s_i², so X_i in BI is 1−H_i². In the original orbital basis each off-diagonal top entry has opposite-branch factors p₁s₂ and s₁p₂, interchanged up to sign for the bottom entry. By the triangle inequality for these two components and their adjoints the total opposite-branch squared mass is bounded by

    2(p₁²s₂²+s₁²p₂²)(D²−r²) = (1−H₁H₂)(D²−r²).

These rows have zero branch traces and odd index-flip parity. Their price is thus at most five times this mass by PD1815B, orthogonal to the diagonal nuisance. The signed D,V correction remains in the diagonal sector.

Set U=A−g. By the diagonal calculation in BL, before division by two the price of that sector is at most

    5(U²+r²) − (5/2) Σ_i H_i² [(U±r)²−g²/5],

using Σ X_i(1−X_j) ≤ Σ H_i². Both brackets are nonnegative since U−D≥g/√5. Their product is at least (D²−r²)²: subtract the latter from the product to obtain an affine function of r² with slope −2(U²+g²/5−D²)≤0, nonnegative at r²=D². Thus the subtracted quantity is at least 5|H₁H₂|(D²−r²) by arithmetic-geometric means. Adding the off-diagonal price gives at most 5(U²+D²). This is sharp for the nuisance calculation at equal principal mixing with b=d and c=−vh, where only diagonal coefficients occur and the two single terms combine on the same imaginary entry. This is not sharpness of the physical information bound.

The signal is 2(1+uh) times the imaginary swap amplitude. The derivative prices follow from orthogonality of the two spectral subspaces and the signed matrix of BQ. Dividing by 2(1+uh)² proves the result.

## AP1827BU · PROVED · Rank comparison
For N copies, k retained modes, passive mixing with empty extensions and arbitrary decoding in BS,

    J ≤ min{36k/(125N), (2+k/N)/6}.

For the first line it suffices to majorize each local mean by (36/125)(4−Tr Q). Start at h=0 with d₀=α(Y−X)/(5+2αa) and g₀=min(2(1−d₀)/3,5/(5+2Ka)). Call the resulting Z value L. For each available complementary trial follow d=(1−h)d₀ and g=(1−h)g₀. This remains feasible throughout. The normalized square is quadratic in λ=h(1+u)/(1+uh), with values

    Z=(1−λ)²L + 2λ(1−λ)M + λ²H,
    M=[α(X(1+d₀)+Y(1−d₀))/2 + (5/2)v(1−g₀+d₀)]/(1+u),
    H=[αa+B+5v²]/(1+u)².

This follows by expanding the sum of squares in BT. If M<min(L,H) its minimum is (LH−M²)/(L+H−2M), otherwise take the cheaper endpoint. Freeze the chosen coefficients at the lower spectral corner as in BM. At fixed coefficients the price decreases weakly in every eigenvalue. The real axis still uses E from BJ. The ordered cover, with endpoints in units 1/131072 and the BE cut at trace 570/199, passes on 81588 terminal boxes. Average over sites as in BS. The second line is unchanged. At k=2N the resulting ceiling is 72/125.

## AP1827BV · NO-GO · Independent tuning of this pair of estimates
Take spectrum (1,1/2,0,0). There is no complementary derivative available. Even optimizing the entire BT formula at h=0 cannot prove the target rank line 5/18 per retained mode. Indeed the two unconstrained minimizers d=α/(5+α) and g=5/(5+K) are simultaneously feasible by the replay. The imaginary estimate becomes 646105/952201 and the real E is 1055/1391. Their mean divided by the retained trace 5/2 is 380660822/1324511591, strictly above 5/18.

This obstruction occurs on physical matched compressions. On two sites miss the first local plus orbital on each site and the normalized sum of their two second plus orbitals. The missed rank is three, retained rank five and both spectra are as stated. Repeat twice and omit an entire fifth copy for the half budget. [AW](MIXED-EDGES.md) already excludes a gain there. The separate estimates miss a constraint that uses the local flag. This failure concerns the orientation-independent formula, not all choices of dual rows. Next require a bound sensitive to the real-axis single and vacuum transitions when a leading eigenvalue is one. Further refinement of these scalar trial coefficients alone cannot settle the phase.
