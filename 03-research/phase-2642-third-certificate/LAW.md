# Third-mode contrast from the certified graph
## Record check
[Design](DESIGN.md), [source comparison](bibliography/), [TM2641](../phase-2641-third-mode/LAW.md), [Paper 02](../../04-papers/02-optimal-capture-modes/main.tex) raw graph equations and uniqueness corollary, [004 output](../phase-004-global-modes/experiments/certificate.txt). Reopen 2641-5 by recovering the residual Gram directly. Priority open.

## TC2642A · CONDITIONAL · Interface
Keep TM2641's optimal positive branch and η=4/5, ideal mode shapes including the maximizing spectator, equal independent loss before the controlled rotation and a fixed 10 decoder. No maximization over general three-mode controls. All numerical implications use the existing phase 004 input certificate, not a fresh spectral quadrature. Write p=ηd and F=V₂/p.

## TC2642B · PROVED · Residual Gram without a new field integral
Let G=I+M be the two-by-two graph Gram with M diagonals H,K and off-diagonal a+ib. Put L=det G, S=√((2+H+K)²−4(a²+b²)). In orthonormal graph coordinates the compressed signal projection is B=G⁻¹ and the compressed D is T=G^(−1/2) diag(1,−1) G^(−1/2). Its eigenvalues are t,−u with

    t=(S+K−H)/(2L),    u=(S+H−K)/(2L).

By the two-dimensional characteristic identity tr(BT)=tr(B)tr(T), since the sign matrix has zero trace. Thus in the eigenbasis of T, B_xx=tm and B_yy=um where m=tr(B)/(t+u)=(2+H+K)/S. Since det B=tu, |B_xy|²=tu(m²−1). As D² is the signal projection, the Gram of the two orthogonal-complement residuals in TM2641B is B−T². Hence the maximum conditional coherence is

    w=F [√(t(m−t)u(m−u))+√(tu(m²−1))]/(2tu).

With q=(t+u)/2 and A=√(q²+4w²), the optimum angle is θ*=atan(2w/q)/2. Its success is P=B₀+p(A−q)/2 with B₀=(1+pF)/2. This is the success of the specified decision, regardless of whether a different decoding rule does better.

## TC2642C · PROVED · Loss and phase law
Allow additional independent spectator transmission λ after the common loss, probability e of reversing the entire control sign independently of occupation, and an azimuthal error φ relative to the constructive hopping phase. The two opposite angles have the same magnitude θ. In the one-body off-diagonal difference the occupied spectator part is multiplied by λ (vacuum loss pulls n_z back to λ n_z). The unconditioned off-diagonal stays zero, so the empty part is its negative. Both diagonal contributions still sum as before. Thus the success increment is

    p/2 [q(cos(2θ)−1)+2w h sin(2θ)],    h=λ(1−2e)cos φ.

At θ* the exact threshold for positive gain is h>q/(A+q), by 4w²=A²−q². For known h>0 one may instead retune using hw in place of w, restoring strict gain for arbitrarily small positive h. If h=0 no angle gives a positive increment in this family.

## TC2642D · NUMERICAL · Enclosure
[Replay](checks/), [output](experiments/). The 004 trial H,K,a,b intervals are padded on both sides by 2·10⁻¹²: with graph error r<1.841·10⁻¹² the entry error is bounded by (2√(H+K)+r)r, below this pad since H+K<0.27. Use the free f and d intervals directly. Rational interval arithmetic, outward square roots and the alternating atan series through degree 45 give

    0.1078654934 ≤ θ* ≤ 0.1078654936 rad
    0.6687342123 ≤ B₀ ≤ 0.6687342124
    0.6719315786 ≤ P ≤ 0.6719315788
    0.0031973663 ≤ P−B₀ ≤ 0.0031973664
    0.4941370941 ≤ q/(A+q) ≤ 0.4941370943.

## TC2642E · PROVED · Simultaneous tolerance
For θ=0.108±0.020 rad, |φ|≤0.2 rad, e≤0.025 and λ≥0.9, we have |θ−θ*|≤0.021 and h≥0.9·0.95·0.98. Subtract the azimuth and transmission penalty from A cos(2(θ−θ*))−q. Using sin(2θ)≤0.256, the increment is at least

    p/2 [ A−q−2A(0.021)²−2w(1−0.9·0.95·0.98)0.256 ].

D's interval calculation bounds this above 0.00185 in probability. The tolerances are sufficient conditions, not device specifications measured on hardware. They require symmetry of the angle magnitudes and do not cover distorted input modes or arbitrary drift.

## TC2642F · NO-GO · Detection with correctness bits
Consider 100000 independent trials with fresh equal-prior labels and only one retained correctness bit per trial. Test success at most B₀ against ideal P. Even granting the exact null benchmark and no calibration overhead, a level 0.05 test cannot reach 80 percent power. Indeed likelihood ratio increases strictly with count, so moving rejection mass at fixed null cost from lower counts to higher ones increases power. The optimal test rejects above a threshold with possible boundary randomization. The event of at least 67119 successes has null probability between 0.0497523123 and 0.0497523193 and power between 0.6925632797 and 0.6925633272. Including all of 67118 exceeds the size limit and still has power below 0.695.

For reproducibility, the control starts at a binomial mode with relative mass one and propagates both ways by exact rational adjacent ratios rounded outward at 10⁻³². Divide lower tail sums by upper total mass and conversely. Evaluating at outward probability endpoints suffices by coupling with common uniform draws. This obstruction concerns only correctness records for this receiver. It does not rule out more informative raw outputs or a stronger three-mode design.
