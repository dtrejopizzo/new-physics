# Feedback after balanced reversals
## Record check
[Design](DESIGN.md), [screen](bibliography/), [FA2619](../phase-2619-finite-alignment/LAW.md). Change the last axis, keeping all flags, cost and previous settings. Priority open.

## TS2620A · CONDITIONAL · Access
Use the uniform-offset experiment of FA2619 with q=96/625, v=2/5. A private uniform common phase shift also realizes this offset law for fixed exogenous offsets if the shift is discarded. Allow instantaneous sign feedback. First consider an untrained attempt with uniform d. The criterion is Fisher information about d averaged over d, with the common offset integrated out before differentiation.

## TS2620B · PROVED · Last-action law
Given the observed prefix let m(d) be v times the conditional mean of the latent unit vector in reverse coordinates and g its derivative in d (holding the settings fixed). A hit measured along unit u has sign mean uᵀm. With H=Id−mmᵀ positive definite since v<1, the information increment including misses is q(uᵀg)²/(uᵀHu). Cauchy–Schwarz gives the pointwise maximum q gᵀH⁻¹g at u parallel to H⁻¹g, all directions equivalent for g=0. This is an oracle bound. For actual posterior π maximize the integral of the quotient over π using one u outside the integral. Continuity and compactness give attainment. The score chain rule separates this optimization at each observed prefix because cost and prefix law are unchanged.

## TS2620C · PROVED · Implementable optimum on balanced prefixes
After a forward hit and four reverse uses along x, take the event of exactly two reverse hits with opposite signs. Its conditional probability p=6q²(1−q)²D/2, D=1−v²/2, is independent of d. Indeed the reverse factors multiply to 1−v²x² on the unit circle (x,y), and the linear term of the forward factor 1+s v(x cos t+y sin t) integrates to zero. Here s is its sign and t=2d plus a programmed constant. Even the full specified prefix has constant likelihood. The latent mean scaled by v becomes

    m=s(a cos t,b sin t),   a=v²(1/2−3v²/8)/D,   b=v²(1/2−v²/8)/D.

This uses E x⁴=3/8 and E x²y²=1/8 under uniform angle. For uniform d the hit mean along u is sinusoidal with squared amplitude R²=a²u₁²+b²u₂². Its averaged information is
F(R)=4(1−√(1−R²)): integrate 4R² sin² t/(1−R² cos² t) using the average of (1−R² cos² t)⁻¹ equal to (1−R²)^(-1/2) by tangent substitution on each quadrant. Thus the unique optimal axis modulo sign is y since b>a>0. No knowledge of d is used.

## TS2620D · NUMERICAL · Full attempt
The gain per expected preparation is q²p[F(b)−F(a)]/(1+5q). The uniform common-axis reference is q Σw F(B)/(1+5q) by FA2619B. [Control](checks/control.py) uses exact fractions and outward square roots of width 10⁻¹⁵. [Output](experiments/control.txt) bounds gain below by 886 millionths of the price q/98 and the modified ratio above by 523881 millionths.

## TS2620E · NO-GO · Untrained reset
Repeating only this modification with fresh independent uniform orientation per attempt cannot cross price. Conditional on the known random orientation use the preceding likelihood and then average its information over orientations. This gives the same uniform calculation for each fixed d. Predictable starts multiply information and expected cost by the same expected attempt count. This does not bound other feedback.

## TS2620F · PROVED · Calibration can reverse the preference
For any posterior let L=E cos² t. On this prefix the y and x averaged hit increments divided by four lie respectively in [b²L,b²L/(1−b²)] and [a²(1−L),a²(1−L)/(1−a²)] by bounding denominators. Hence y beats x when L>a²/[a²+b²(1−a²)], while x beats y when L<a²(1−b²)/[b²+a²(1−b²)]. The latter includes precise quadrature locking. Neither comparison excludes an oblique optimum for a general posterior. The untrained gain cannot simply be added to the aligned bound.
