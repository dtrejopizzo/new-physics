# A signed-readout minimax obstruction
## Record check
[Screen](bibliography/), [carrier analysis](../phase-2805-carrier-envelope/LAW.md), [paid law](../phase-2778-paid-visibility/LAW.md). Reopen 2805-2 and change 2805-7 from the clipping guarantee to all estimators. Exploration near carrier 11.5 motivated explicit sea integration. Grid, rounded bounds and risk threshold are post-exploration choices.

## SS2806A · CONDITIONAL · Scope
Take CE2805A with only the first two Dirichlet sines under a common arbitrary angular carrier. Retain PV2778B's circular count record per independent trial. Permit carriers, bases related by real orthogonal changes before circular analysis, and standard levels to depend on classical history. Fix 39600 target, 50400 standard and 10000 uninformative monitor shots, possibly interleaved. The sharp temperature is admissible for any uniform guarantee. No quantum memory between shots. No alternative analyzer, off-window component or extra preparation information.

## SS2806B · PROVED · Sea penalty
Write t=tr WW*, d=|det W|, s=tr A for the sea compression. Expanding FP2774B in an orthonormal basis cancels the pure signal determinant. Using det A≤s²/4 and tr(adj A WW*)≤st gives single mass

    p₁ ≥ .4t+.8s(1−.8t−.4s).

For any lower bounds T≤t, 0≤l≤min(s,.25) use instead .4T+.8l(1−.8T−.4l). Indeed when s>.25 scale A down to trace .25. If midpoint eigenvalues are below .5 this reduces single mass by CE2805B. Otherwise original mass is at least .32, above the proposed expression for T≤.25. The expression increases in both arguments up to .25. The replay additionally subtracts .0064l for slack.

## SS2806C · PROVED · Leakage
Conjugate the second sine by a constant phase to make the frame reflection-real. The circular single probabilities are (p₁±.8dy)/2 by FP2774B. Other records have zero derivative. Thus classical information is

    .64d² p₁/(p₁²−.64d² y²),

increasing in d and decreasing in p₁. For carrier ω the sea trace integrates from ω to infinity the sum over k=1,2 of

    2(kπ)²(1−(−1)^k cos u)/(π((kπ)²−u²)²).

This follows by integrating √2 sin(kπt) exp(iut) on [0,1], taking squared modulus divided by 2π and using evenness. For an interval ending at w, retain only [max(w,0),40]. In the double integral for each squared modulus the second derivative introduces (t−r)²≤1. Each sine has L¹ norm at most one. Hence combined second derivative ≤1/π. Midpoint cells .01 cost at most 40·.01²/(24π)<.0000067. The replay subtracts .0000125. Degree 180 cosine error below 10⁻³⁰ plus fixed-point recursion error ≤exp(40)·10⁻⁴⁸, and π error below 10⁻³⁸, affect each density by less than 10⁻¹⁸ using checked denominator separation .001 before squaring and u≤40. Flooring two contributions per cell costs at most 8000·10⁻¹⁵.

## SS2806D · NUMERICAL · Continuous enclosure
Use CE2805D's endpoint overlaps on spacing .02 in [−40,40]. With phases removed the two rows are real up to fixed row phases. The true overlap matrix has Frobenius norm ≤.5 and second derivative norm ≤.125 by contraction on the centered profiles. Linear interpolation error ≤.125·.02²/8 plus endpoint errors is below .00000626. Therefore squared norm and absolute determinant errors are below .00001 and .000005 respectively (determinant gradient norm equals matrix norm). Along a segment with squared endpoint difference Δ the squared norm falls at most Δ/4 below the smaller endpoint. The absolute determinant exceeds the larger endpoint by at most Δ/8 since |det difference matrix|≤Δ/2. Integer floors contribute under 10⁻¹⁴ within the stated slack. Outside the grid use CE2805D with h≤.09875 (strict slack from derivative norm below √19) and CE2805F. The [replay](checks/control.py) bounds information by .026242 at zero, .026627 for |y|≤.17 and .037 for |y|≤.76.

## SS2806E · PROVED · Bias differential test
On v=.8, z=−.32x the target slope is .48 and pilot slope −.32 at fixed history. Absolute coordinates are ≤.168 and .752. Scores add orthogonally by conditional centering, hence path information is below J=434 by D. Clip any estimator to the allowed interval. Its bias b is differentiable since each conditional law is affine at fixed history and the finite product can be integrated over independent randomization (bounded slopes and finite horizon). Structural zeros have zero derivative. If uniform squared risk is at most R with JR<1, differentiating the mean and applying Cauchy to its centered score gives

    b' ≤ −1+√(J(R−b²)) < 0.

Since |b|≤√R, integrating the reciprocal speed from one extreme to the other requires, for a=√(JR),

    .35 ≤ ∫₀^√R db/(1−√(J(R−b²)))
        = ((π/2+arcsin a)/√(1−a²)−π/2)/√J.

Substitute b=√R sin θ, then tan(θ/2) to integrate 1/(1−a cos θ) on [0,π/2]. The expression is continuous at the chosen R.

## SS2806F · NO-GO · Paid decision
At R=.002060 the right side is strictly below .35 by [rational checks](experiments/control.txt), using arccos a≥√(2(1−a)) from cos u≥1−u²/2. By continuity even a slightly larger R fails. Thus minimax risk exceeds .002060, above the .002028031 comparison target. This eliminates the specified signed experiment with any estimator. It does not order the two unknown true minimax risks.

## SS2806G · OPEN · Remaining measurement freedom
The circular readout need not attain quantum information at nonzero pilot coherence. Replace the classical denominator by the exact single-block determinant before extending the obstruction. Other planes, allocations and approximate synthesis also remain outside F.
