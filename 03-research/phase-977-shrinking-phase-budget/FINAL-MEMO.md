# CLOSED · Cost of reducing the imaginary component of the capture row

## Record check

[976](../phase-976-local-coherence-rank/) obtained a qualitative divergence. [975](../phase-975-concentrated-slew-tomography/) supplies the stable blank model. [161](../phase-161-phase-spread-law/) concerns random shifts. [Design](DESIGN.md), [search](bibliography/), [checks](checks/budget.py), [output](experiments/budget.txt). Constants other than the design targets selected during analysis.

## SPB1 · PROVED · Uniform shrinking regime

Use LCR5, with two fixed nonnegative normalized pulses a,b on ordered disjoint time intervals, zero extended with bounded second weak derivatives. Use mixtures of admissible packets, one adaptive binary terminal count per copy, d=max(N^(−1/2),ε), and expected absolute error in Im〈a,K b〉. For each fixed 0<α<1 uniformly over d^α ≤ β ≤ 1 as d tends to zero the minimax risk is

    Θ(d/β).

Here β caps imaginary L² norm divided by total row norm after choice of global phase. The lower bound already holds for rank at most two near a strict pure point. This does not cover β=0 or β of order d.

For the upper bound use w±=√(q/2)(a+exp(±iθ)b) with θ in (0,π/2], sin(θ/2)=min(β,1/√2). Global rotation by half the angle meets the cap. A sufficiently small constant q>0 works uniformly by the complex inverse of LCR2 since derivatives are uniformly bounded. Subtract blank from signal at each phase and difference the two results (minus setting first). The ideal contrast is 2ηq sin θ times the target, with sin θ≥β. Balanced allocation gives the claimed order including drift.

## SPB2 · PROVED · Quantitative conjugate alternatives

Use inverse Fourier phase +iωt (reverse the construction sign for the opposite convention). For each n≥1 synthesize two band amplitudes approximating 1±it on the aperture. Prescribe their integrals against any real polynomial P of degree ≤n to be √(2π)(P(0)±P'(0)). These data reproduce the required Taylor terms through n.

Here are details controlling cost. Use weight W=(ω−1)(3−ω) on [1,3]. In the W-weighted polynomial norm both functionals cost at most exp(Cn): on [1.5,2.5] the weight is ≥3/4, so expansion in normalized Legendre polynomials there has coefficient norm bounded by twice the weighted norm. Under the map x=2(ω−2), the evaluation point is −4. The coefficient absolute sum of the jth ordinary Legendre polynomial is ≤3^j by its three-term recurrence. Thus evaluation and first derivative after rescaling are bounded by 2(j+1)√(2j+1)12^j, also uniformly for ω in [1,3]. Take the finite-dimensional weighted Riesz representative and multiply by W. The result has zero boundary values and H¹ norm ≤exp(C' n) by the same evaluation bounds and product rule.

Increase both L² norms to the same M≥1 bounded by exp(C'' n), for example one plus the larger norm. For each add a real multiple of a real unit vector among linear combinations of the first n+3 band Dirichlet sines orthogonal to that amplitude and all n+1 monomials. Its derivative norm is at most (n+3)π/2, so this preserves exponential H¹ cost. The Taylor remainder on |t|≤1/2 is bounded by exp(C''' n)/(n+1)! by Cauchy–Schwarz and |ωt|≤3/2.

Take n=ceil(3 log(1/d)/log log(1/d)) for small d. The remainder is ≤d by the factorial bound and all exponential costs are d^(−o(1)). Divide by M to obtain unit h±. The imaginary target gap is at least c₀/M² since the determinant of the two pulse integrals against 1,t is strictly positive by ordered supports. For rows with imaginary fraction ≤β the ideal probability difference is at most C(d+β)||w||²/M² by conjugacy of the leading waves and expansion as in LCR5.

For β≤1/4 mix either projector into the same strict pure point with weight λ=c d M²/β. Uniformly λ≤d^(1−α−o(1)) and √λ times either H¹ norm tends to zero. Thus the two-vector decomposition of LCR4 stays admissible. The probability differences are ≤C' c d ||w||². The sea lower bound and nonunit loading bound of LCR5 and LCR4 give total divergence O(c²) when sampling dominates, or identical midpoint laws when drift dominates. For sufficiently small fixed c the two-point lower bound is a constant times d/β. For larger β the pure lower scale LCR3 suffices. This proves SPB1 without assuming a stable inverse of global tomography.

## SPB3 · PROVED · Finite sufficient design, not an optimum

Take the two halves of I, on each using a pulse (4/√3) sin²(2πt) and zero elsewhere. They have unit norm and bounded weak second derivative. Use η=q=4/5, sin θ=3/5, cos θ=4/5. Thus θ is about 36.87 degrees relative between pulse coefficients in each setting and β=1/√10. The two settings reverse the sign. The global phase is immaterial.

In aperture units take first-order response τ=1/100. Put D=1−∫_t^(1/2)|w|², c=w/√D, v=c+τc'. Here D≥1/5, and bounds on |w|, |w'|, |w''| are W=3/2, 10, 120. The row has constant phase on each half and joins at zero with zero slope. With R=9/4 above √5 the bounds on |c|, |c'|, |c''| are respectively

    WR, 10R+W³R³/2, 120R+15W²R³+3W⁵R⁵/4.

These follow by differentiation on the two halves using D'=|w|². Hence |v|<4 and |v'|<60 almost everywhere, with zero endpoint drive. For physical aperture T, response time is T/100 and sufficient caps are 4/√T and 60/T^(3/2) in the Markov coupling convention.

Use 25000 trials per phase and source on/off combination. With ε≤1/10000 per conditional count probability the four signed averages have combined predictable error ≤4ε and combined martingale standard deviation ≤√(4/100000) by bounded Bernoulli variance and orthogonality of increments. Dividing their contrast by 2ηq sin θ gives expected absolute error below 673/76800 <0.0088. This is not a confidence radius. The efficiency and transfer are assumed known. No cost for learning them is included. No realistic slew, voltage conversion, relative error advantage or experimental certification follows. Next compare the bound with the actual attainable target range and real-only finite-shot risk.

## SPB4 · PROVED · Post-design scale check

For capture floor 0.19 the centered cosine packet from CST2 is admissible. Its wave is exp(2it) times a real even envelope bounded below by (4/π) cos(1/2)/√(2π) on I by symmetry and positivity. Therefore the absolute imaginary target is at least

    (8/π³)(7/8)² (sin 2) (1/2) (1/√3)² > 0.019.

Indeed for left and right times t,r the sine of 2(r−t) is at least (r−t) sin 2 by concavity. The pulse integrals are 1/√3 and the difference of their weighted mean times is 1/2. Use cos(1/2)≥7/8, π<22/7 and sin 2≥2−8/6+32/120−128/5040>0.9 by alternating series. This exhibits a signal above the error budget but does not compare optimal estimators.
