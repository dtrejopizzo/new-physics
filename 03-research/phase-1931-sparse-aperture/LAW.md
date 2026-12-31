# Polynomial-size aperture readout with a certified one-copy margin
## Record check
[Design](DESIGN.md), [screen](bibliography/), [FW1930A–C](../phase-1930-finite-window-gain/LAW.md). Use the same unit time interval and positive-energy Fourier channel K. Keep α=1−10⁻¹⁰ but change x=ET/ℏ to πd for d=16384. Write S=d/2. All errors are worst expected trace distances over the full constrained state class. No efficiency, finite-temperature or electronic coupling model is inferred.

## SA1931A · PROVED · Prior benchmark by tail cancellation
Use the normalized flat waves on [0,2πd] with factors exp(iju/d), integers −d/2<j<d/2. They are orthonormal. Every real unit coefficient vector yields mean πd by energy reflection symmetry. In time the jth wave is a common factor exp(−iπdt) sin(πdt) times 1/[π√d(t−j/d)], by direct integration.

On the right exterior put v=d(t−1/2)≥0 and l=d/2−j. Up to a common sign and bounded sine factor the tail in the rescaled measure dv is 1/[π(v+l)]. On the left use l=d/2+j. For each side partition l by 2^k≤l<2^(k+1), k=0,…,13. In each group impose zero coefficient moments of degrees 0 through 11 about the midpoint b=3·2^k/2. At most 336 real linear conditions leave at least D=d−1−336 orthonormal real combinations. Expanding the denominator at b to 12 terms leaves remainder ((b−l)/(v+b))^12/(v+l), bounded by 3^(−12)/(v+l). Schwarz on the coefficient vector, integration and Σ 1/l≤14 give combined leakage ≤28·3^(−24)/π²<10⁻¹⁰. Thus every basis member is admissible. The prior radius is at least 1−1/D by the projector test of FW1930A.

## SA1931B · PROVED · Mode count and readout
Set R=6d=98304. In the time window take the span of exp(−iπdt) times polynomials of degree below R times a common taper which equals one except for linear ramps from zero at the endpoints over width 10⁻¹⁴. Write P for its orthogonal projection. Each mode has a square-integrable weak derivative after zero extension. This gives finite RMS frequency in the fixed span, not a practical slew-rate guarantee.

For energies 0≤u≤2πd approximate the residual exponential by its Taylor polynomial through degree R−1. The uniform error before tapering is ≤(πd/2)^R/R!≤(eπ/12)^R≤(4/5)^R by the integral remainder, the log-integral factorial bound and e<3, π<22/7. For any unit input on that band the untapered time wave has supremum ≤√d by Schwarz. Thus the L² approximation error is at most √d[(4/5)^R+√(2·10⁻¹⁴)]<3·10⁻⁵. With w(u)=(1−u/(2πd))_+, W=P K w(H) K* P and M=K* W K, the FW1930A contraction argument gives

    p=Tr ρM ≥ 1/2−2√(1−α)−6·10⁻⁵ ≥ p₀=4999/10000,
    D p₀ ≤ Tr M ≤ Tr W ≤ S.

The lower trace bound sums over A's orthonormal packets. Use σ=M/Tr M as baseline with ‖σ‖≤1.03/S.

In an eigenbasis of W on the R modes let z_j=exp(2πi(aj+bj²)/P₀), j=0,…,R−1, for independent uniform residues a,b modulo the prime P₀=131071. With probability S/(S+1) use the window POVM with effects |√W z⟩⟨√W z|/P₀² indexed by the two residues. Otherwise use the coordinate effects |√W e_j⟩⟨√W e_j|. Each branch sums to W by phase orthogonality or completeness. The remaining effect I−W and aperture misses return σ. In either branch write v for z or e_j and return on a click

    τ=(1−t)σ+t U_v,     t=1/5,

where U_v projects onto K*√W v normalized (zero responses can be discarded). There are at most P₀²+R+1 recorded labels. The phase vectors specify effects of a common POVM, not separate copies of the state.

Put B=√W KρK*√W and C=√W KK*√W. Let J be the probability-weighted sum over clicks of Tr ρ U_v. Then

    J ≥ (p²+Tr B²)/(S+1).

Indeed the phase contribution before branch weighting is the uniform average of (z*Bz)²/(z*Cz). The denominator is ≤z*Wz=Tr W≤S. A zero denominator also gives zero numerator. Equal sums and sums of squares modulo the odd prime imply equal unordered pairs by recovering their product and quadratic polynomial. Hence phase averaging gives p²+Tr B²−Σ B_jj² for the numerator. The coordinate branch gives Σ B_jj²/C_jj≥Σ B_jj². Its weight exactly restores the missing diagonal lower bound.

## SA1931C · PROVED · Mixed-state guarantee
Write λ=‖ρ‖. For b≥λ apply FW1930C's trace-distance bound using τ/b−τ²/b². With probability p of a click the baseline coefficient drops from one to 1−t. For each click, τ²≤11σ²+(11/10)t² U_v by the operator square inequality. The miss satisfies the same bound without the last term. Therefore S times the mean reward (one minus expected trace distance) is at least

    p(1−tp)/b − 11·1.03²/(Sb²)
      + [t/b−(11/10)t²/b²] S J.

For λ≥47/50 take b=1 and use Tr B²≥(p−3/50)² from the leading pure component as in FW1930C. Otherwise use b=47/50 and Tr B²≥0. In both cases the coefficient of J is positive and the bounds increase with p. [Rational checks](checks/control.py) give scaled reward above 0.516 in both cases. The one-copy worst expected distance is therefore at most 1−0.516/S. The gain over every constant strategy exceeds 0.516/S−1/D > 6·10⁻⁷ (the scalar inequalities have strict slack). This also bounds the gain for distance to the mean by Jensen.

## SA1931D · NUMERICAL · Scale and limitations
[Output](experiments/control.txt) checks the prime, error budgets, resource count and both scalar inequalities. It does not instantiate the POVM. Compared with 1930 the parameters and prior benchmark change. There is no inference of the optimal gain or viability of the sharp ramps, high energy, extremely concentrated packets, output synthesis or the large joint readout.
