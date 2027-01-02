# A record-level obstruction from circular uncertainty
## Record check
[Sources](bibliography/), [fixed estimator](../phase-2707-tag-asymmetry/LAW.md), [angle factorization](../phase-2704-matched-reference/LAW.md), [private bases](../phase-2702-private-bases/LAW.md), [gate model](../phase-2698-eight-phases/LAW.md). Reopen TA2707F by allowing every estimator of the same observed data. Priority pending.

## TR2708A · CONDITIONAL · Scope
Use the TA2707 comparison with the joint availability bit, 100000 slots, the EP2698 signed dual ports, the original eight-phase circuit, radius b=.1 pilots and targets and no free orientation for I. Allow all classical estimators using the raw bits, flags and every setting label, and any preassigned split between targets and pilots. Include randomized schedules fixed independently of outcomes, with arbitrary input planar phase settings and passive storage bases inverted before the stored phase switch as in HC2703. No other readout, side channel or overlapping copies. Q retains free orientation. This is a worst-case theorem over the stated channel tolerances, not a pointwise comparison at perfect gates.

## TR2708B · PROVED · Circular inequality
For a smooth positive periodic probability density p relative to normalized circle measure, let M be the modulus of its first Fourier moment and F its location Fisher integral ∫(p')²/p. Then
M² ≤ F/(2+7F/32).
Indeed write f=√p with Fourier coefficients c_j. Replace each c_j by its modulus. The resulting real even function has the same derivative energy K=F/4 by Parseval, and the first cosine moment of its square is at least M by the triangle inequality on adjacent products. In the orthonormal basis 1,√2 cos(jθ) write the resulting coefficients as a_j≥0. Set w=Σ_{j≥1} a_j². The cosine moment is √2 a₀a₁+Σ_{j≥1}a_j a_{j+1}. The sum is at most √w √(K−a₁²)/2 by the weights j²≥4 on the tail. Cauchy–Schwarz gives M²≤K(2−7w/4). Also M≤√(2(1−w)w)+w≤√(3w)≤2√w. Thus M²≤K(2−7M²/16), giving the bound. All products converge by square summability. For a uniform angle prior, averaging posterior F gives the integrated experiment Fisher information since normalization is constant in the angle. Concavity of the displayed fraction therefore bounds the expected squared posterior moment by the same function of integrated information.

## TR2708C · PROVED · An admissible hard prior
Take independent uniform laboratory angles α for pilots and β for targets, with the desired target b exp(i(β−α)). Set drift about α to zero. Average the hidden dephasing axis independently and isotropically per slot. This prior is supported on allowed exogenous paths. Even conditional on all preassigned setting labels the decoded noise therefore has multiplier .4 on complementary directions by PR2702B. Use nominal finite loading, exact passive decoding and switches, no false clicks.

Choose one allowed static gate error. On each of the three complementary two-dimensional blocks write the ideal signed port observable as X, and the diagonal occupation difference in the ordered complementary basis as Z. They anticommute and square to identity. Precompose the ideal circuit with exp(θ XZ) on these blocks and identity elsewhere, with sin(θ/2)=.1 and θ small positive. Its distance to identity is .2. Conjugation rotates X to cos(2θ)X+sin(2θ)Z by expansion. The Z term has zero expectation on the disk even after the averaged twirl. Thus the amplitude factor is cos(2θ)=.9208. Both-survivor states still reach exactly one port in the ideal stored comparison, and lower sectors reach neither. This uses the aggregate static unitary error set, not a restriction to individual pulse-area errors.

## TR2708D · PROVED · Full tagged likelihood
Let h=.012, t=.912, e=.000121/2, A=t²/2−e and S=t²·.4·.9208/2+e. For the finite loader each pre-mask single-port marginal and each exclusive single-click probability has intercept ≥A and disk slope norm ≤S. Indeed the ideal values are t²/2 and t²·.4·.9208/2 respectively for the intercept and slope magnitude; PL2699C gives probability error ≤e throughout the unit disk, hence the slope error by antipodes. Pre-mask double occupation has intercept ≤e and slope no larger than its intercept by positivity. The empty word has intercept ≥1−t²−e and slope ≤e.

For an affine word of intercept a and slope norm s≤a, the angular information contribution averaged over the uniform angle is at most
B(s,a)=b²s²/[2a(1−(bs/a)²)].
Pair antipodal angles in the reciprocal likelihood denominator and average the squared sine derivative. Zero words contribute zero. B increases with s and decreases with a. When s≤a≤e use B(e,e) by homogeneity. With joint flag one all pre-mask words appear scaled by h². With flag zero each single click has probability h(1−h) times its pre-mask marginal. The remaining flag-zero null word has intercept ≥1−h²−2h(1−h)>.9 and slope ≤2he since the ideal marginal slopes cancel. Thus per-slot integrated information is bounded by
L=2h B(S,A)+h²[B(e,e)+B(e,1−t²−e)]+B(2he,.9).
All likelihoods retained are smooth and positive at radius b after removing identically zero outcomes.

## TR2708E · PROVED · Any estimator, fixed acquisition
For a schedule with k pilot slots and N−k target slots the two blocks are independent under C after conditioning on schedule randomness. Their integrated information is at most kL and (N−k)L by score orthogonality. Write g(x)=x/(2+7x/32). By B and posterior factorization, Bayes squared risk is at least
b²[1−g(kL)g((N−k)L)] ≥ b²[1−g(NL/2)²],
since log g is concave on positive arguments and the endpoint product is zero. The same lower bound holds after averaging schedule randomness, hence for worst risk. It exceeds .009732. This proof would need modification under feedback because realized block sizes then depend on previous observations.

## TR2708F · NO-GO · Consequence
[LT2706D](../phase-2706-loss-tags/LAW.md) gives a tagged free-orientation Q risk below .009716. Reprocessing the specified I record, even with a different fixed split and access to all setting labels, cannot restore worst-case dominance. This does not order all interacting circuits, resolve adaptive acquisition or remove the asymmetry in orientation resources. The circle inequality is a sufficient bound, not asserted sharp.

## TR2708G · NUMERICAL · Controls
[Arithmetic](checks/control.py), [output](experiments/control.txt). Rational constants and finite Fourier checks only.
