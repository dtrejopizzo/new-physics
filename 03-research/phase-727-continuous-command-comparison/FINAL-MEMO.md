# CLOSED · A continuous adaptive menu and a shape-independent comparison

## Record check

[726-1](../phase-726-interleaved-drift/FINAL-MEMO.md) permits a broader menu. [723](../phase-723-mirror-detuning/FINAL-MEMO.md) proves strict conditional ordering. The route and context scan included pulse menus, trapezoids and mirror detuning. [Priority limits](bibliography/README.md). An exploratory binary64 [scan](checks/scan.py) used 400 midpoint cells and eleven mixtures, with [rounded outputs](experiments/scan.txt). The dual weights, mesh and envelopes were chosen after that inspection. The proof uses a separate [certificate](checks/menu.py) and [receipt](experiments/menu.txt). No priority claim.

## CCM1 · PROVED · Continuous resonant lower bound

Use the same 100000-trial drift and standard class as INT1. Allow both sides every command v_s=(1−s)v₁+s v₂ for 0≤s≤1 on every unknown trial, with v₁,v₂ the two LCD2 drives. This is physical interpolation before the filter, not a lottery over experiments. Slopes, amplitude and knot count remain within FSO2. The gain and intercept are fixed at 0.9 and 0.001 for the resonant lower bound, with perfect standards. We can reveal these constants. Even with adaptive choice of s and arbitrary inference, worst squared disk risk is at least 0.032233. On the shifted side the endpoint strategy in INT2 is still admissible and gives worst risk below 0.0315.

### A weighted score bound

Let p+X·z denote the conditional resonant click law, z a real two-vector in the disk. Use the orthonormal axes (7,−4)/√65 and (4,7)/√65 of ARB1. Let D have eigenvalues 0.024 and 0.008 respectively on these axes. The enclosure below gives, uniformly over history and s,

    p<0.028,    ||X/p||≤0.226,    ||X/p−(0.10,0.17)||≤0.121,
    100000 ||D X||²/[p(1−p)] ≤ 0.0222.

Use the prior 3(1−||z||²)²/π and the joint score S from [724](../phase-724-adaptive-resonance-bound/FINAL-MEMO.md). Integration by parts gives E[(estimate−z)·D S]=tr D. Nonnegativity of E||estimate−z−D S||² yields risk at least 2 tr D−E||D S||². The prior contributes 12 tr(D²). For y=X·z/p and r=||z|| the ratio of the center Bernoulli variance to the actual variance is bounded by

    1.007 [1−(0.10,0.17)·z+0.121 r+0.226² r²/(1−0.226)].

Indeed (1−p)/(1−p−py)≤1.007 and 1/(1+y)=1−y+y²/(1+y). The common envelope permits arbitrary dependence of the selected mixture on earlier outcomes. Its prior mean is below 1.085 by symmetry, E r≤1/2 and E r²=1/4. Conditional centering of score increments now gives

    risk ≥ 0.064−12(0.024²+0.008²)−0.0222·1.085 = 0.032233.

This improves the numerical lower certificate despite the enlarged menu because both directional information costs are bounded together before maximizing over the action.

### Why the grid proves the continuum statement

The [program](checks/menu.py) uses 65 equally spaced mixture parameters. At each, LCD2 midpoint integration with 2400 cells gives the rested load q and the two overlaps f,g. Corners fall on cell boundaries. The LCD2 bound (1+138/24)/2400², rounding and the initial filter residual give complex errors below 0.0000013 per overlap and the same bound for q. The integral bound is for the complex integrand in modulus. The 48-digit arithmetic and Taylor enclosures from LCD2 apply unchanged since the filter inputs are convex combinations and the smallest nonzero |t−0.6| at a midpoint is now larger. The initial filter value lies in [0,3·10⁻⁹] and is held fixed when interpolating.

Here are uniform bounds on derivatives with respect to s. Both endpoint couplings have L² norm ≤0.25 by the checked rested energies below 0.05 and the same midpoint error. Their difference has norm ≤√0.125 by nonnegativity. Write c for the interpolated coupling, d for its derivative and H(t)=∫_t^1 c²/2. Then |H'|≤0.25√0.125 and |H''|≤0.125. Differentiating w=c exp(−H) gives ||w'||₂≤√0.125(1+0.25²)<0.38 and ||w''||₂≤0.25·0.125(3+0.25²)<0.124. Both overlap derivatives obey these bounds by normalization. For q=1−exp(−2H(0)), |q''|≤2·0.125+4·0.25²·0.125<0.282.

Linear interpolation on a cell of width h=1/64 incurs error at most h² sup|second derivative|/8 by the integral interpolation remainder. Including node errors gives overlap error e<0.000006. Interpolating a product instead of multiplying interpolants costs at most (0.38h+2·0.0000013)²/4 by the exact two-endpoint cross term. Using node magnitudes |f|<0.12 and |g|<0.09 gives the checked errors

    ||X−X_linear||<0.000011,   |p−p_linear|<0.000016,

where X is 0.9 times the signed cross row and p=0.001+0.45(q+|f|²+|g|²).

Node tests give p in (0.023,0.027), both slope ball bounds with radii 0.225 and 0.12 and weighted information below 0.0218. The normalized linear interpolants lie in the same balls by convexity with p-weighted coefficients. Perturbing the ratio costs less than 0.001. Squared norm convexity and concavity of p(1−p) preserve the weighted test on linear interpolants. The numerator perturbation after taking the square root and dividing by the interpolated standard deviation costs below 0.0006. The denominator variance loses at most 0.000016. The final rational inequalities in the check establish the claimed uniform bounds.

## CCM2 · PROVED · General pulses at fixed readout

For any nonnegative capture magnitude w on [0,1] with q=∫w²≤0.30, let M=∫w. Compare detunings zero and ten with conjugate disk coordinates as in MIR1, at the same fixed readout constants. This includes the whole nonnegative FSO2 drive class after the LCD2 idle period since c≤t+3·10⁻⁹ implies q<0.30. For any unit disk direction let J be its single-shot resonant Fisher information and J' the reflected shifted information at an interior parameter. Then

    J' ≥ J (1+0.14 √J).

Indeed for 0≤ν≤π the real part of the Fourier integral after centering at 1/2 is at least M cos(ν/2) before unitary normalization. Thus the background drop in MIR1 is ≥M²/4 by integrating squared modulus to π. The two envelope sup norms are at most one by band lengths 6 and 4 and Fourier Cauchy–Schwarz. Hence any absolute directional click derivative b is at most η M². The click drop is at least b/4. Both probabilities are ≤0.301 since the occupation is bounded by q. Writing P for the resonant probability and V=P(1−P), the variance drop is ≥0.38 b/4. The derivatives have equal magnitude, so for b>0 the Fisher multiplier is at least 1+0.095 b/V≥1+0.14√J using V≤1/4. Zero derivative is trivial, with zero information assigned to a constant event.

This argument works for every fixed matched sequence of feasible magnitudes. Averaging and convexity of J^(3/2) give the same inequality for mean directional information. It does not compare adaptive trajectories with different histories, nor nuisance-adjusted losses. The quantitative multiplier may be small. The finite-risk theorem above remains confined to the convex command segment.

## Next dependency

Allow independent variation of pulse onset and duration, or test a fully shape-independent risk bound. The calibrated signal-plane comparison and all four program gates remain open.
