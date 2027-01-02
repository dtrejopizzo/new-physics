# Joint phase and disk risk with adaptive reference allocation
## Record check
[Design](DESIGN.md), [screen](bibliography/), [adaptive branches](../phase-2920-adaptive-triple/LAW.md), [physical assumptions](../phase-2919-finite-pair-risk/LAW.md). Reopen 2920-7 by charging the unknown angle on both sides. The numerical margin is narrow and the design was chosen after exploring analytic bounds.

## PB2921A · CONDITIONAL · Matched experiment
Keep FR2919A–C, including the full unknown common angle, fixed unknown efficiencies, R=.12, at most one emitted pair per attempt and N=100000. Each side now chooses between reference and target at each attempt based on past classical outcomes. References are logical +X with the same unknown rotation. No angle oracle. The rival has the AT2920A first destructive count followed by conditional selection of two further modes in the same span, with the same loss cap, and may know emission flags and all nuisance parameters except the phase and target. No partial first tap, pre-loss encoding, extra reference in parallel, or quantum memory across attempts.

## PB2921B · PROVED · A sharper off-center trace
Use the difficult submodel p=.9, η=.5, λ=0. Set a=pη²=.225 and k=η/(2−η)=1/3. For any qubit family with Bloch vector s=(v x,v y,z), v²+z²≤1, the measurement Fisher trace on x,y at radius r is at most v²/(1−r²). Indeed for effects as in SF2918B the full Cartesian Bloch information F satisfies tr[(I−ssᵀ)F]≤Σ w(1−n·s)=1 by |n|≤1. The transverse projector is bounded above by (I−ssᵀ)/(1−r²): taking the Schur complement in the z direction leaves I₂−v² θθᵀ/(1−z²)≥(1−r²)I₂ for θ=(x,y). Constant degenerate families are immediate.

Use AT2920B–C at radius r. The click qubit contributes at most a/[2(1−r²)]. In the empty branch the baseline with fictitious noise on every pulled-back effect is a qubit of weight a/(2k) with Bloch vector k s, so contributes at most a k/[2(1−k²r²)]. Removing noise from the one double effect adds at most its center increment bound times 1/[(1−r)(1−kr)]. Indeed the difference of reciprocal probabilities has constant numerator and two affine denominators. Their fractional excursions are at most r and kr since v√(1−u²)≤1+zu and also ≤1+kzu by AT2920C. Thus the target conditional trace is bounded by aH(r), where

    H(r)=1/[2(1−r²)]+k/[2(1−k²r²)]+(1−k)/[4(1−r)(1−kr)].

The reference angle Fisher information is at most a even with all four modes. Only two survivors carry phase. For a pure equatorial state the squared derivative of each Bloch term is bounded by 1−(n·s)² since the tangent is unit perpendicular. Summing as above gives one. Isolated zero probabilities can be omitted in the integrated bound.

## PB2921C · PROVED · Charge either type of attempt
Parametrize by rotated disk y and angle φ with true target θ=O y, O the rotation by −φ. Put the FO2917C prior on y, independent uniform circular φ. Write J for rotation through π/2, r=|y|, α=.91. Use the two-row test matrix

    M=[O, −α O J y/r].

The value at r=0 is immaterial. For joint prior-data density f let S=M grad log f + div M, divergence by rows. Integration by parts gives E[(estimate−θ)·S]=2+α E r. Indeed the first two columns pair with O and the last with −O Jy. The prior vanishes on the disk rim and angle terms are periodic. No derivative of y/r in y enters the divergence because it is in the angle column only. Equivalently integrate the angle column first. Restrict estimators to the disk by projection.

The prior and divergence part of S is −O(y/r)[4r/(R²−r²)+α], of expected squared norm 24/R²+α²+32α/(5R) by radial integration. Conditional likelihood scores are centered, so orthogonal to this term and to earlier increments. At a fixed history a target depends only on y, a reference only on φ. Each increment therefore costs at most aH(r), since α²≤H(0). This covers an adaptive allocation without spending the entire budget on both tasks. All scores are for finite-dimensional smooth state probabilities, with continuous POVMs dominated by their trace measures. The above bounds ensure integrability.

Cauchy gives risk ≥(2+α·16R/35)² divided by the prior cost plus Na E H. Bound E H by H(0) plus

    R²/8 [1/(1−R²)+k³/(1−k²R²)] + (1−k)(16/35)[1/((1−R)(1−kR))−1]/4.

Use E r²=R²/4 for the first terms and convex chord interpolation for the last.

## PB2921D · PROVED · Stop on retained events, not clock time
First analyze the ideal P frame in FR2919B. The event of one observed count per arm has common probability A≥a independent of task, angle and axis. Equivalently draw the entire Bernoulli acceptance pattern first and then the marks conditional on acceptance. In particular total K is binomial and, given enough events, the following accepted-mark experiments have their usual law conditional on K. Rejections cost attempts. On an incomplete reference schedule or insufficient targets return zero.

Use the first n=100 retained references on X and the next n on Y. Their mean vector gives an initial direction, arbitrary at zero. If its signed angular error relative to truth is U (truth minus estimate), then for 0<t≤.8,

    Pr(|U|≥t) ≤ 2 exp(−n κ² sin²(t)/2) ≤ 2 exp(−.39 n t²).

The complement of the angular cone lies in a union of two half-spaces. Each unit normal sees a sum of independent bounded mean errors with squared coefficients summing to 1/n and gap κ sin t. Here κ≥g=a/(a+4h+4h²), h=.0002. Next take m=1250 retained references along the perpendicular direction with conditional mean κ sin U. Add the sample mean directly in radians to the initial estimate. Its variance is ≤1/m. Inside the cone the squared correction bias is at most 2U⁶/36+2(1−g)²U². Squared chord is bounded by squared angle, and outside the cone by four. With c=.39n, integration of the tail up to .8 bounds the second and sixth truncated moments by 2/c and 12/c³. Total expected squared chord error is bounded by

    D=1/m+24/(36c³)+4(1−g)²/c+8 exp(−.64c).

## PB2921E · PROVED · Targets and random sample size
Alternate X,Y for the remaining retained targets. Rotate the two means back, shrink by s=.99 and project onto the disk. Put L=2n+m and μ=NA. Conditional on K≥μ/2, variance contributes at most 4s²/(K−L−1), since each coordinate receives at least (K−L−1)/2 samples. The squared bias averaged over the reference marks is bounded by R²[(1−sg)²+sD] by the chord identity. This event is used only for analysis, not in the algorithm.

Put b=μ−L−1. Expand the reciprocal as 1/b−(K−μ)/b²+(K−μ)²/[b²(K−L−1)]. The first two terms together are positive on the omitted lower tail. Thus the good-event expectation is at most 1/b+μ/[b²(μ/2−L−1)] using binomial variance. Both terms decrease with μ, so substitute Na. The bad tail has probability ≤exp(−Na/8) by applying Markov to 2^(−K) and using log 2≤.75. Add 4R² times this tail and the 2Ne frame TV allowance of FR2919B. Only the reference schedule, estimator and analysis changed. The source and controls are unchanged.

## PB2921F · NUMERICAL · Narrow finite separation
[Exact arithmetic](checks/control.py) uses reciprocal positive exponential partial sums. [Output](experiments/control.txt) gives adaptive three-mode minimax risk above .000201798950 and four-mode worst-case risk below .000200524337. The certified gap is about 0.63 percent of the lower bound. These are bounds, not estimates of the actual risks. Both sides pay for the full unknown phase. No trial is dropped from the resource count.

## PB2921G · OPEN · Audit limits
The comparison applies to the AT2920 first instrument, a specified pair source, common time-stable response and a shared transmission cap. The gap could be sensitive to model error. A first passive partial measurement using an ancillary vacuum port can leave more than three signal directions alive. Determine whether it increases the adaptive information frontier. Separate that question from the feasibility and tolerances of the emitter.
