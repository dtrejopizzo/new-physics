# Continuum optimum of the reflected exterior exchange
## Record check
[Screen](bibliography/), [exterior experiment](../phase-2801-exterior-score/LAW.md), [moment convention](../../04-papers/02-optimal-capture-modes/main.tex). Reopen 2801-7 by optimizing over the full exterior instead of the two-column span. Grid and numerical margins chosen after exploration. This prices a proof operator, not a detector setting.

## ER2802A · CONDITIONAL · Scope
Use EX2801A. Write E=I−Q for the exterior projection, X=EAE on its range, f=Ef₊, h=Ef₋, where A is the sharp sea. Let J be conjugate reflection. Optimize the centered operator formed from g and Jg as in EX2801C, first with no leakage. Allow arbitrary square-integrable exterior g. Since the sea and the two orbitals are mutually orthogonal projections before compression, X+ff*+hh*≤I. Discard zero transition amplitude and scale to f*g=1. The phase of the exchange is free.

## ER2802B · PROVED · Scalar reduction
The transition magnitude is now one. The two factors of its common squared norm are

    a=1+g*Xg,  b=g*(I−X−hh*)g.

Both are at least one. The ideal information multiplier is 1−1/(ab). Since ab=min over t>0 of (ta+b)²/(4t), interchange the two infima. For each t minimize the positive form t+g*K_t g where K_t=I+(t−1)X−hh*. It dominates min(1,t)(I−hh*) and ||h||²<1 by nonzero interior mass. Thus the unique constrained minimizer is g=K_t⁻¹f/S, S=f*K_t⁻¹f. The minimum F(t)=t+1/S is concave as an infimum of affine functions. A witness below 1.12 for the product suffices to restrict the search to [.89,1.12] since every competitive g has t=b/a in [1/1.12,1.12]. Continuity on this compact interval gives attainment.

## ER2802C · PROVED · Resolvent and residual
Set R=(I+(t−1)X)⁻¹, d=h*Rh=f*Rf by reflection, c=h*Rf. Rank-one inversion gives S=d+|c|²/(1−d) and g=R(f+h c/(1−d))/S. The denominator is positive by coercivity. For t≥1, ||g||²≤1/S+|c|²/[(1−d)²S²] by taking the quadratic form of I+(t−1)X. The norm error of replacing R by powers 0 through 17 of (1−t)X is at most (1/8)^18·8/7<10⁻¹⁶ throughout the interval. This controls omitted modes without a spectral gap.

## ER2802D · PROVED · Exterior moments from the aperture
Write L=EF for the original two columns, and H=QAQ on the window. For k≥1,

    L*X^k L = (QF)* H(I−H)^(k−1) (QF).

For k=1 use AF=0. More generally move the outer A factors onto EF, obtaining −AQF on both sides, and expand the k−1 intervening factors E=I−Q using A²=A. The zeroth Gram is I−F*QF. In Paper 02's uniform λ representation the moment generator for λ(1−λ)^(k−1) is

    (πt/sin πt)(1+t) ∏_{j=1}^{k−1}(1−t/j) / [k(k+1)],

where t here is a dummy Taylor variable. This follows by beta integration with arguments 2+t,k−t. The degree-70 transformed profiles give products of degree at most 140, so no higher Taylor coefficients are needed. Their real two-column moment matrix has circular diagonal half its trace and squared cross magnitude equal to squared half-difference of diagonals plus squared off-diagonal.

## ER2802E · NUMERICAL · Global certificate
The [replay](checks/control.py) uses outward 105-decimal integer intervals, SG2777C's raw profile error below 10⁻¹⁹ and 10⁻¹⁸ padding per weighted entry by contraction. It pads the series by 10⁻¹⁶ before inversion. The independent variable grid has spacing .0001. On each interval the chord through lower endpoint bounds lies below F by concavity. For chord mt+c with m,c positive, minimize (mt+c)²/(4t) at c/m clipped to the interval. No assumption that a sampled local minimum is global. For the upper bound evaluate at t=1.0756; the product of its minimizing vector is no larger than the balanced expression there.

The [enclosure](experiments/control.txt) for the ideal optimum multiplier is (.100524818,.100524819). This is a global result for the specified reflected rank-one family only.

## ER2802F · NO-GO · Paid consequence
The certified witness has ||g||²<1.366126. Projecting off the retained rows as in EX2801D costs operator norm δ≤2l||g||². The transition is at least 1−δ and the common squared-norm upper bound increases by at most 2·1.06δ+δ². With the same nuisance path and prior this gives risk above .0004056. Even the ideal optimum cannot raise this specific prior certificate to .000406, far below .002035. This upper limit on a lower-bound method is not an upper limit on minimax risk.

## ER2802G · OPEN · Decision
Do not refine this scalar optimization further without changing the proof family. The earlier ideal clamped design already achieves risk below .002035 when the static control restriction is removed. A nominal static exclusion must use a constraint absent from this exterior-only relaxation. Next combine complementary probes with the stationary interior transfer, or construct a static benchmark-beating receiver. No experimental or priority conclusion follows.
