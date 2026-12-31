# CLOSED · A folded recovery test for a quantum record

## Record check

[802](../phase-802-two-point-recovery/FINAL-MEMO.md) requires a classical record. [401 TAG1–3](../phase-401-tagged-recovery/FINAL-MEMO.md) supplies the tagged risk and modular integral. [071 RR1](../phase-071-recovery-risk/FINAL-MEMO.md) supplies common recovery. [402](../phase-402-shared-tags/FINAL-MEMO.md) concerns late disclosure. Here the scale is known before choosing a readout. [Search limits](bibliography/README.md), [checks](checks/quantum.py), [receipt](experiments/quantum.txt). The reciprocal test and dyadic quadrature were developed during analysis. Priority OPEN. The untagged four SLD tests for quantum output remain undecided.

## QRR1 · PROVED · A two-direction test

Use the normal disk ρ(u)=m+u₁z₁+u₂z₂ of TPR1 on M with faithful m and arbitrary accessible unital von Neumann subalgebra N. Let η be infimal worst full predual norm error of one normal recovery after restriction. Test r_j=m+z_j/2, j=1,2, against s=m. Thus both order ratios are at most two. These preparations are mixtures of physical opposite phase points. Define D as the maximum of the two directed entropy drops in nats. Then

    η ≤ 4√(2D).

Indeed RR1 fixes m and has error at most 2√D on each probe simultaneously. Expand the full disk around m and use |u₁|+|u₂|≤√2. At zero this gives exact normal recovery. Missing a spanning direction can fail even classically. Erase the fair bit with probabilities (1±u₂/2)/2. The first test vanishes but opposite vertical endpoints have norm distance one and the same output. Duplication of the same direction cannot fix this.

For ordered pair r,s let G_rs(t) denote the full minus restricted TAG1 resolvent. The exact reciprocity law is

    G_sr(1/t) = t³ G_rs(t).

Indeed in the quadratic norm q(x)=s(xx*)+t r(x*x) the real functional Re(s+t r) is represented by 1. Thus the difference of squared dual norms for Re s between full and restricted spaces is t² times that for Re r. To see this directly substitute x=1−t y in 2 Re s(x)−q(x), obtaining a constant plus t²[2 Re r(y)−q(y)]. Taking adjoints and rescaling in the exchanged problem adds the remaining factor t. This argument uses bounded tests only.

Consequently each drop is

    ∫₀¹ [G_rs(t)+t G_sr(t)] dt,
    G_ab(t)=(1+t)/(2t) [B_N(a,b,t)−B_M(a,b,t)].

Here B is the optimal squared sign error for the TAG3 two-level tag with K=2. The diagonal blocks before division by 1+t are b and t a, and the off-diagonal blocks are ±√(t/2) a. Thus the certificate reduces to a scalar preparation variance optimization per setting via TAG1. A tag and calibrated preparations on both sides of the restriction are extra resources. This does not require copying an unknown electron.

## QRR2 · PROVED · Finite certification and converse

Use L positive dyadic panels [2^j,2^(j+1)] for −L≤j<0 and n-point Gauss integration on each, for both orientations. Let Dhat be the larger estimated integral. With absolute error ≤δ per optimal risk on either algebra,

    |Dhat−D| ≤ 3·2^(−L) + 6L·3^(−2n) + (L+3)δ.

The omitted interval costs at most 2h+h² for h=2^(−L) by TAG3. On [a,2a] expand the spectral integrand 1/(λ+t) at c=3a/2 through degree 2n−1. The geometric ratio is at most 1/3, so error is at most 3^(−2n)/a. For t/(λ+t) expand 1−λ/(λ+t). The remainder for 1−λ'/(λ'+t) equals in absolute value

    λ'/(λ'+t) · (|t−c|/(λ'+c))^(2n)
    ≤ 3^(−2n).

Hence the combined error per algebra per panel is ≤2(1+a)3^(−2n), sufficient after subtraction. Spectral measures have mass one. Gaussian exactness follows by dividing by the monic degree n orthogonal polynomial for Lebesgue measure. It has n simple interior roots since otherwise multiplying by the product of its interior sign-change factors contradicts orthogonality. Integrate the remainder by interpolation there. Weights are positive by exactness on squared cardinal polynomials and sum to a. The total risk multipliers per direction are at most Σ a(1+a)/(2a)+∫₀¹ 1 dt ≤(L+3)/2, including the exchanged orientation. Taking the maximum preserves the error.

For any recovery with uniform norm error e, the norm error on either tagged state is at most 2e by summing diagonal and off-diagonal block errors and using √(2t)/(1+t)≤1. Clipped sign loss is in [0,4], so simulating any full readout costs at most 4e by the half norm bound. Thus integrating only [h,1] and taking infima gives

    D ≤ 3h + 2η [log(1/h)+3],    0<h≤1.

In particular vanishing errors are equivalent along arbitrary sequences of priced inclusions. The same two-sided estimates hold after taking infima over one common admissible menu, with both probes tested on the same inclusion. This bypasses the increasing-family obstruction RR2 by affine extrapolation. The setting count per direction is 2Ln paired comparisons, O(log²(1/tolerance)) for the integration error. This count excludes determining optimal risks, calibrating tags and implementing N. It is not a shot bound. Quadrature nodes here are mathematical prescriptions, not floating point certificates.

## QRR3 · PROVED · Stress tests

The square root in QRR1 cannot improve in general. Erase a bit with probabilities (1±b u₁)/2, 0<b≤1/2. Opposite endpoints and constant midpoint recovery give η=b. The first probe has divergence between b²/8 and b²/4 by integrating the second derivative 1/(1−x²) from zero to x=b/2. The second probe has zero drop.

Boundary probes can invalidate a linear converse. Take m=(1/4,d,3/4−d), r=(d²,d,1−d−d²), d≤1/16 positive. Use ρ=m+u₁(r−m), valid by 0<r<2m. Merge cells one and two. Splitting them in midpoint proportions fixes m and costs ≤2d uniformly. For the boundary probe r the entropy drop is

    d log(1/w) + d² log(4d²/w),   w=(d+d²)/(1/4+d).

Since w≤5d it is at least d log(1/(5d))+d² log(4d/5), of order at least d log(1/d). This tests a change of probe radius. Sharpness of the interior converse remains open.

The receipt checks panel budgets, a two-node moment rule and rational examples. A negative integer exponent initially generated a float in a Fraction denominator. Replacing the base by an exact fraction fixed the type error. Next determine whether a paid terminal transfer retains both directions with one common decoder. This result does not settle general non-affine recovery or hardware feasibility.
