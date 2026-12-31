# Continuous phase, two clocks and a lost label
## Record check
[Design](DESIGN.md), [source limits](bibliography/), [endpoint amplitudes](../phase-2024-passive-delay/LAW.md), [joint capture](../phase-2025-two-ports/LAW.md), [span](../phase-2026-span-frontier/LAW.md). The nuisance box, confidence radius and numerical brackets were chosen after the algebraic reduction. This compares readout and allocation at one geometry. No global optimization over clock locations is assumed.

## CC2027A · PROVED · A commuting experiment after storage
Fix the two balanced arms and clocks 0,1 of TP2025D, so the observation span is 1.5T. Choose the combiner sign τ=±1 or an off trial. On signal trials the unknown packet phase is θ in [−π/2,π/2], with no binary promise. Let b be the unknown stationary off occupation and g a common gain relative to nominal excess. Take 0.028≤b≤0.054 and 0.9≤g≤1. This is an effective nuisance box for the captured covariance bI+g vv*, allowing independent stationary noise. It is not a claim that varying just the sea can realize every point. Such covariances are physical in the finite output algebra by the bounds below. The apparatus phases and spectral shape are assumed stable and known.

Both output amplitudes are proportional with ratio −iτ for every θ. Rotate to the unit vector (1,−iτ)/√2 and its orthogonal complement. The density becomes a product of two independent occupation bits X,Y with
    pτ=Pr(X=1)=b+g aτ(θ),     Pr(Y=1)=b,
    aτ=A+C cos θ+τ S sin θ.
Here A,C,S are twice the single-port excess constant, cosine coefficient and sine coefficient of PD2024E. In the notation a,b',c,d of that integral calculation (b' is a moment, not an occupation), B=7b'−a and D=7d−c. With k=0.72·15/(32·2π),
    A=k(a²+c²+3(B²+D²)/4)/2,
    C=k√3(aB+cD)/2,    S=7k√3(b'c−ad)/2.
On off trials p=b. Section H gives 0.145<A<0.146, 0.069<C<0.070, 0.019<S<0.0193 and p<0.29. In particular all trials have full support. Call this labeled experiment L. The basis is parameter independent for each chosen setting. Any further joint instrument can be simulated by generating the eigenbits and supplying their known basis states to that instrument. Iterating the simulation covers a quantum memory and classical adaptive settings on fresh captures, not coherent queries to the setting. Thus L is sufficient for the retained modes.

Direct counts D lose the distinction between 10 and 01 in this basis. Indeed both one-particle eigenvectors give a fair split at the original ports. The total K=X+Y determines their entire record up to a parameter-independent coin. Its probabilities are (1−p)(1−b), p+b−2pb, pb in order 0,1,2. Counts in this section include no-click events.

## CC2027B · PROVED · Self-calibration and identifiability
For a signal setting the direct count mean is p+b and its double probability is pb. The two roots of the corresponding monic quadratic are sorted by p>b, with uniform gap at least 0.9(0.145−0.0193). Thus positive fractions of both settings identify b,p₊,p₋ even without off trials. Write
    U=(p₊−p₋)/2,    V=(p₊+p₋)/2−b,
    R(θ)=U/V=S sin θ/(A+C cos θ).
The derivative S(A cos θ+C)/(A+C cos θ)² is strictly positive with a uniform lower bound. Inverting this ratio identifies θ and g=V/(A+C cos θ). This also proves nonsingularity of the joint information for either readout with both signs present. The compact box extends to a slightly larger open neighborhood preserving all strict inequalities and invertibility. Without one sign, g can locally absorb an infinitesimal phase shift even with unlimited off data. No positive local phase information then remains at interior points.

## CC2027C · PROVED · Exact price of the missing label
For design weights w on (+,−,off) summing to one and a direction h=(1,u,v) in coordinates (θ,b,g), put
    dτ=g a′τ+u+v aτ,   d_off=u,   Lτ=dτ/[pτ(1−pτ)],   M=u/[b(1−b)].
The labeled directional score is Lτ(X−pτ)+M(Y−b). Its per-trial squared norm is
    q_Lτ=dτ²/[pτ(1−pτ)]+u²/[b(1−b)].
The direct directional score is its conditional expectation given K by differentiating the finite sums. Hence
    q_Dτ=q_Lτ−pτ(1−pτ)b(1−b)(Lτ−M)²/(pτ+b−2pτb).
Indeed only K=1 has two possible scores, differing by Lτ−M. The formula also holds off. Define
    J_E(w)=min_{u,v} Σ wτ q_Eτ,    J_E*=max_w J_E(w),     E=L,D.
These are the efficient informations per preparation with calibration charged. The inner minimum is ordinary least squares and the residual is orthogonal to both nuisance scores. The outer maximum exists by upper semicontinuity on the simplex. Both are positive by B. The weights are optimized separately for each readout.

For any design with both signs present, take the minimizing labeled direction. Equality after forgetting the label would require L₊=L₋=M by the displayed loss. Orthogonality to the gain score gives Σ_signal wτ aτ Lτ=0. Positivity of aτ forces M=0, hence u=0 and both signal derivatives vanish. That contradicts B. The direct objective evaluated at this same direction is therefore strictly smaller than J_L(w), and minimization can only lower it. Every maximizing direct design contains both signs, so J_L*>J_D* throughout the box. This is a strict loss even after the best allocation of reference and signal shots. It is a projection of scores onto a smaller classical record, not a demonstration of noncommuting optimal measurements.

## CC2027D · PROVED · Adaptive minimax constant
For E=L,D, allow any schedule of the three actions over N independent preparations, based on past observations. With squared phase error the exact asymptotic minimax statement is
    lim N inf_strategy sup_box E[(θhat−θ)²] = max_box 1/J_E*.
All constants refer to the fixed endpoint receiver. Here are proof details to specify the regularity and calibration cost.

First J_E is jointly continuous. On designs with both signs present this follows by inversion of the positive nuisance Gram matrix. Near a missing sign choose u=0 and v=−g a′τ/aτ for the more frequent sign. The remaining objective is bounded by a uniform constant times the smaller sign weight. This also covers off-only limits. Compactness gives continuous positive optima bounded away from zero. Optimizers keep both sign fractions uniformly positive, so their full Fisher matrices have uniformly bounded inverses. By C the positive continuous gap is uniform on the box and the maximum inverse for L is strictly smaller than for D.

For a lower bound fix any interior parameter ξ and an optimal design w*. Its minimizing direction h* is unique by positive nuisance information. Moving a small fraction of w* into any action j differentiates the minimized quadratic with derivative q_Ej(h*)−J_E*. This follows by differentiating the invertible normal equations and using stationarity in u,v. The derivative is nonpositive. Thus one common direction, with phase component one, bounds the information for every action by J_E* at ξ. Along ξ+t h* for small |t| continuity bounds all by J_E*+o(1) as the interval shrinks. Conditional scores have mean zero, so the information of any adaptive transcript is at most N times this bound. Independent strategy randomization contributes no score. The eigenbit simulation in A suffices also for collective readout.

Use a normalized smooth prior on that interval vanishing at both ends with finite prior information, for example proportional to the squared distance product to the endpoints. Integration by parts gives expectation one for the product of estimation error and joint data-plus-prior score, because the target derivative is one. Cauchy–Schwarz bounds Bayes squared error below by the reciprocal of the sum of expected data information and prior information. Clipping the estimate to the phase interval only improves risk. Take N to infinity then shrink the interval. Supremizing over interior points gives the full lower bound by continuity.

For attainment, spend an even m of order N^(2/3) balanced between signs. Estimate both direct probability tables (L can compute K). Use the sorted-root inversion in B with the two b estimates averaged, clipping the ratio to its allowed range before inversion and clipping all coordinates to the box. On defective discriminants or nonpositive V use a fixed fallback. Uniformly the inverse is Lipschitz near the model tables by B, including after clipping. Bounded empirical proportions have fourth central moments O(m^(−2)) by expansion of independent centered sums, and the probability of leaving a fixed neighborhood is of the same order by Markov. Thus the preliminary vector ξ₀ has fourth error moment O(m^(−2)) uniformly.

On the remaining n=N−m shots use a maximizing design at ξ₀ rounded to integer counts, or maximize on the finite weight grid of denominator n with deterministic tie breaking. The latter is measurable and uniformly near-optimal by continuity. The two sign fractions stay bounded below for large N. Let I₀ be the full information matrix per remaining shot at ξ₀ with the actual fractions, and update ξ₀ by I₀⁻¹ times the average remaining score evaluated at ξ₀. Keep the clipped phase component. Conditional on training, its unprojected bias is O(||ξ−ξ₀||²) by Taylor expansion of the true probabilities about ξ₀, using that the linear score mean is I₀(ξ−ξ₀). Its variance is [1/J_E(w,ξ₀)+O(||ξ−ξ₀||)]/n by the inverse block formula and smoothness. All constants are uniform by full support, bounded derivatives and the inverse bound. Multiplication by N makes squared bias negligible since N/m²→0, while the variance tends uniformly after averaging to 1/J_E*(ξ) in the scaled units. This proves the upper bound without oracle knowledge of b,g or the optimal design.

## CC2027E · PROVED · An explicit local ratio
At θ=0 both signals have p=b+g(A+C) and opposite derivatives ±gS. With known nuisance, per-signal information is the same for either sign and off shots give zero. Balanced signs and no off make phase orthogonal to nuisance for both readouts, attaining that upper bound. Therefore
    J_L*=(gS)²/[p(1−p)],
    J_L*/J_D*=1+b(1−b)/[b(1−b)+(1−2b)g(A+C)].
The ratio exceeds 598/535>1.11 by the box bounds and H. This is an information ratio, not a percentage-point increase in accuracy. The local nuisance-orthogonal schedule does not require the parameter to be known for the minimax protocol in D.

## CC2027F · CONDITIONAL · A finite continuous confidence guarantee
For the stationary ideal L model, take exactly N=100000 balanced signal trials and no off shots. Estimate U by the average of τX and V by the average of X−Y. If Vhat>0 invert Uhat/Vhat after clipping it to the image of R. Otherwise return zero. Then uniformly on the box
    Pr(|θhat−θ|>0.55 radians)<0.05.
This direct nonasymptotic check need not attain the optimal constant in D. It prices both captured modes and assumes ideal coherent storage, not unknown memory decoherence.

For a comparison t=θ±d inside the interval, d=0.55, a wrong crossing with Vhat positive entails a signed deviation of Uhat−R(t)Vhat of magnitude at least
    gS [A(1−cos d)+C sin d]/(A+C).
Indeed its mean is gS[A(sin θ−sin t)+C sin(θ−t)]/(A+C cos t), and the smallest sine increment for this spacing is at the interval endpoints. Outside the interval that side is impossible. The empirical contrast is an average of independent weighted bits with coefficients τ−R(t), R(t) per trial. By |R|<0.134, p<0.29 and balance, total variance divided by N is at most 0.21(1+0.134²)+0.054·0.134²<0.216. Each centered summand before averaging individual bits is bounded by 1.134. The exponential series argument of PD2024G gives exponent N m₀²/[2(0.216+1.134m₀/3)] for the lower margin m₀ in H. Both tails have exponent above four. Since V>0.13, Vhat≤0 has exponent at least N·0.13²/2 by the bounded-range inequality on X−Y. The sum of these three probabilities is below 0.05.

## CC2027G · NO-GO · Hardware extrapolation
A coherent rotation after capture need not beat an optimized direct interferometer. If all clocks coincide, any fixed two-mode unitary before occupation readout can instead rotate the recombiner rows. The common gate and identical converter and loss commute with this rotation on the retained covariance, and the scalar noise is unchanged. A fixed post-rotation thus gives no exclusive advantage in that synchronous class. At distinct centers the preceding argument fails because the row-dependent temporal phases cannot simply be moved through the rotation. This does not rule out different arms and clocks achieving equal or greater efficient information. Neither the sign optimum nor the fixed-receiver gap settles that comparison.

## CC2027H · NUMERICAL · Controls
[Script](checks/control.py), [output](experiments/control.txt). The rational integration and 10^(−8) padding use the bounds of [PD2024E](../phase-2024-passive-delay/LAW.md) for the same integrals, with the doubled coefficients still covered by that padding (each moment error below 10^(−12) and each linear combination error below 8·10^(−12)). The checks bracket A,C,S, the information ratio and the sine and cosine Taylor bounds used in F. The estimator proof uses no simulated data. No finite-budget separation from the best direct risk is claimed.
