# Correlated calibration and finite representation of a continuous prior

## Record check

[Chain](CHAIN.md), [field](FIELD.md) and [record](RECORD.md) motivate the fixed controls. This changes the law, retaining the [physical experiment](FOUR.md). See [search limitations](bibliography/README.md), [check](checks/strip.py) and [receipt](experiments/strip.txt). Parameters, witnesses and quadrature size are post-exploration. Floating point designs were used only for proposals. Priority OPEN.

## FBR40 · PROVED · Affine screen

In coordinates (d,η,ηz₁,ηz₂) draw C+sV+tU with independent fair sign s and t uniform on [−1,1], where

    C=(.0006,.9495,.55,−.1)
    V=(.00004,.04949,−.11,.035)
    U=(.00022,0,.05,.45).

The four endpoint checks suffice by convexity. Within a sign the target z and each probability p are affine. The following are lower bounds for integrated squared loss over all unprojected affine functions of independent sample fractions at the listed fixed counts.

| Detuning | Rows | Counts | Floor |
|---|---|---|---|
|−10|2|100000|.076512|
|−5.5|2,3|38808,61192|.062027|
|8.5|0,1,2|43000,44000,13000|.021061|
|8.5|0,1|48500,51500|.023917|

Indeed for any centered vector R of stripwise affine functions and weights W, minorize squared bias by twice its pairing with R (target minus mean estimate) less E||R||². Adding trace variance and minimizing each quadratic in W gives

    2 E R·z − E||R||² − Σ n_j ||E R p_j||² / E[p_j(1−p_j)].

Use centered nominal residuals from the displayed code weights. The endpoint product average exceeds the integrated product by the sum of within-sign endpoint difference products divided by 12, by E t²=1/3. With FBR7 coefficient allowance ε, enlarge each absolute correlation by 3ε times the component sup norm and decrease each denominator by 3ε by Lipschitz continuity. Arithmetic after nominal row generation is rational. Projection, nonlinear decisions and other schedules remain open.

## FBR41 · PROVED · Uniform compression across feedback trees

Replace each conditional uniform distribution by 161-point Gaussian quadrature. For every disk-valued decision rule, including adaptive switching, integrated risk changes by less than 10⁻⁸. The same holds after taking infima since the bound is simultaneous. Disk projection is harmless for those infima by convexity.

Proof. The [interpolation estimate](FOUR.md) on width .1 bounds every absolute probability slope b along U by .0085 (coefficient multiplier .05+.45). Continue t to (w+w⁻¹)/2 for |w|=ρ=6/5. Its distances to ±1 sum to 2a with a=(ρ+ρ⁻¹)/2. For a real affine probability p, split its Bernoulli vector into the componentwise minimum of endpoint vectors, of mass 1−2|b|, and the two disjoint residuals weighted by (1±t)/2. Its complex absolute sum is at most 1+2|b|(a−1). Induction over any tree bounds total absolute history mass by this ceiling to power 100000. Independent seeds preserve the bound. Complex polynomial loss uses squares without conjugation. Its modulus is at most (1+a)²<9 by endpoint interpolation of z. Thus risk has modulus at most M as in the check.

The resulting Laurent polynomial is invariant under inversion. Integrating on the circle bounds coefficient k≥0 by Mρ⁻ᵏ. Pair opposite powers, which yield polynomials of degree k in t by the two-term recurrence. On the unit circle dropping orders above 320 costs at most 2Mρ⁻³²⁰/(ρ−1). Both probability averages incur this error, giving the checked bound.

For completeness the monic degree 161 polynomial orthogonal to lower powers exists by positive definiteness of the uniform moment matrix. It has 161 interior sign changes, since otherwise multiplying by the product of its sign-change factors contradicts orthogonality. At these roots use integrated Lagrange basis weights. Division by the polynomial proves exactness through degree 321 by orthogonality and interpolation of the remainder. Applying exactness to squared basis functions proves positivity, and constants give unit mass.

This compresses the prior only. It does not enumerate histories or prove that this prior reaches .017022. Next try to falsify it with nonlinear sign inference near 8.75 before attempting a uniform lower certificate.
