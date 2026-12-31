# A scalar transform for the projected receiver
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PR2130](../phase-2130-projected-replacement/LAW.md), [FR2128](../phase-2128-finite-risk/LAW.md), [FR2111C](../phase-2111-fourier-registers/LAW.md). Period, count cutoff and frequency budget were selected during analysis. Priority open.

## PT2131A · CONDITIONAL · Setting
Use the PR2130 experiment before final record contamination. Work conditional on the known common rotation with target s in rotated coordinates, |s|≤R=100000^(−1/4). Let y be the raw three-vector and Π its Euclidean projection onto that ball. There are B=83 independent batches of m=1200, N=Bm. For batch i write X_i for the pointer positions before division by m, d_i for its tag count and V_i for the sum of its signed loader axes weighted by the binary tags. With total count d,

    y = Σ_i [(α+k(d−d_i)/(N−m)) X_i − λ V_i]/N.

The exact identities below apply also to discrete observations. The numerical truncation uses the four fits per capture from UB2127F and RR2129F, with stationary nuisance throughout the box, diffusion variance from zero to 1/4 and no paired masks until G.

## PT2131B · PROVED · Spherical inversion
Take a uniform unit direction n, independent of the experiment. Define even f and odd g by

    f(t)=3t², g(t)=3t                    for |t|<R,
    f(t)=R²,  g(t)=2R sign(t)            for |t|>R.

At jumps use midpoint values. Then the conditional angular expectation of

    |s|² + f(n·y) − 2(s·n)g(n·y)

is exactly |Πy−s|². For r=|y|>0 the slice n·y is uniform on [−r,r], with conditional mean direction (n·y)y/r². The scalar average is the integral of f from zero to r divided by r. The length along y of the vector average of ng is the integral of t g(t) divided by r². Splitting at R gives min(r,R)² and min(r,R), respectively. Zero follows directly. This handles an atom at the sphere, and retains angular dependence even for anisotropic laws. The integrands are forced almost everywhere among locally integrable even and odd functions by differentiation of these two integral identities.

## PT2131C · PROVED · Shared calibration without false independence
For a fixed total d, frequency t and direction n, form one polynomial per batch

    P_i(z)=Σ_j z^j E[1_{d_i=j} exp(it n·[(α+k(d−j)/(N−m))X_i−λV_i]/N)].

The coefficient of z^d in the product is E[1_{total=d} exp(it n·y)]. Expand and use independence before conditioning on total. For identical batches the product is one Bth power. Negative or impossible leave-out counts inside individual terms do not contribute to the extracted coefficient. No division by a small count probability is required. Equal readout laws are not needed.

For clarity the line-polynomial entries can be built from local matrices. At candidate j put ξ=t n(α+k(d−j)/(N−m))/N. Let U_a(p) be the ordered local three-score unitary at site a, ρ_a its input and D_a the dark projector. For a batch integrate against the initial momentum wavefunction product φ(p)φ(p−ξ) over three-dimensional p, multiplying by the diffusion characteristic function at ξ. The integrand's remaining factor is the coefficient of w^j in

    ∏_a tr[ρ_a U_a(p)† (I−D_a+w exp(−itλ n·r_a/N) D_a) U_a(p−ξ)].

Here r_a is the signed longitudinal axis. This follows because exp(iξ·X) shifts a momentum wavefunction to p−ξ and controlled gates at fixed p factor over sites. Repeated local settings can be grouped into powers. This expression retains the noncommuting gate order. For finite readout the first polynomial identity applies directly with the actual finite probabilities.

## PT2131D · PROVED · Gaussian damping after marking
Condition on any positive-probability tag pattern. The projectors commute with every controlled score, so the normalized conditional momentum amplitude has pointwise norm |φ(p)|, using a purification if necessary. The modulus of a shift expectation is bounded by the overlap of the two Gaussian envelopes, exp(−(25/4)|ξ|²/2). Independent diffusion cannot increase it. Multiplying over batches shows that the transform restricted to d/N≤.07 has modulus at most

    exp(−σ²t²/2),    σ²=(25/4)·4²/(m²B).

Indeed the average realized gain is α+k d/N≥4 for each tested fit, so the sum of squared gains is at least 16B. This argument does not posit additive independent score noise. The excluded probability is ≤exp(−2N(.07−.05)²) by independent Bernoulli tags of average h<.05 from DR2122 and balance. For the exponential bound, a centered variable in an interval of width one has log moment generating function with second derivative at most 1/4 (tilted variance). Integrate twice and optimize the exponential Markov bound. No uniform damping is asserted over all coefficients: α=k=0 leaves a discrete tag statistic.

## PT2131E · PROVED · Periodization without isotropy
Periodize f,g on [−2,2]. A wrap can matter only for |y|≥2. At fixed earlier momenta each line coordinate has conditional mean bounded by 68 and variance proxy v=m(1.005001005)²+6.5 by FR2111C and the balanced long schedule. The exponential tail follows by the same tilted-variance argument as D on each independent bounded site, then Gaussian multiplication. For all batch coordinates divided by m to lie within .37 and all three coordinates of their average within .09, the failure probability is at most

    6B exp(−(.37m−68)²/(2v)) + 6 exp(−B(.09m−68)²/(2v)).

This uses unconditioned marginals, without assuming those tails persist after observing tags. On the good count event the common part α+k d/N has magnitude ≤7.1 and individual deviations at most 25/(B−1). Also |λ|≤9.1 and |ΣV_i|/N≤.07. Thus |y|≤√3(7.1·.09+25·.37/(B−1))+9.1·.07<2. Charge 18R² per possible wrap by boundedness of both slice terms and 4R² per excluded count using actual projected loss.

## PT2131F · PROVED · Finite frequency formula
Let Φ(t,n) be the sum in C over d/N≤.07, and p=Φ(0,n). With t_j=πj/2 put

    a_j=∫₀² f(x) cos(t_j x) dx,    b_j=∫₀² g(x) sin(t_j x) dx.

Average the following over n and the common frame:

    p(|s|²+R²) + Σ_{j=1}^{6000} [a_j Re Φ(t_j,n) − 2(s·n)b_j Im Φ(t_j,n)].

The constant follows by integration. Periodic total variations of f,g are 10R² and 12R respectively including the seam. Integration by parts bounds the absolute coefficient combination by 34R²/(πj). The Fourier expansion in expectation is justified by D: the retained slice measure has a continuous periodic density by absolute summability of its Fourier coefficients (uniqueness by trigonometric polynomial approximation). Hence jumps cost no mass. For J=6000, z=σ²(3J/2)²/2, the omitted sum is bounded by

    (34R²/3) exp(−z)/(2z).

Indeed integrate the decreasing Gaussian divided by index from J and use 1/x≤x/J². This is a frequency bound, not an angular quadrature certificate.

## PT2131G · PROVED · Finite and masked readout
The central purification and tail transfer of FR2128B costs at most 4R²(4B·10⁻¹⁸+6B exp(−97)) for projected loss. For midpoint offsets freeze the label inside each cell at its midpoint first. Nonexpansiveness of Π and the squared-loss Lipschitz constant 4R charge at most 4R·31·1152/(1024·2³¹ N) per axis read. The remaining offset dependence is unitary conjugation with generator norm ≤π and loss norm ≤4R². Thus its second derivative norm is ≤16π²R², with composite midpoint error obtained by division by 24·2⁶⁰. This avoids differentiating through the projection kink. Sum over 3B reads.

For the additional PD2115 masks retain the exact finite risk with only batch i masked, averaged over its marginal mask law, minus the finite no-mask risk. Add these B differences to the no-mask prediction. Conditional on drift, if K batches have nonidentity masks the expansion is exact for K≤1. Otherwise its error is bounded by 4R²K since all risks lie between zero and 4R². Bound K by K(K−1) there. Independent batches conditional on drift and the per-batch union bound 3q of FR2128 give remainder ≤4R² B(B−1)(3q)². This retains simultaneous flips within a batch and requires no independence across bits. The single-batch differences still have to be evaluated.

## PT2131H · NUMERICAL · Scope
[Check](checks/control.py) and [output](experiments/control.txt) bound line truncation below 2·10⁻¹⁸ and line plus finite transfer below 10⁻¹¹ for the eight displayed fits. The additional multi-batch remainder is below 4·10⁻¹¹. These numbers exclude error in evaluating retained transforms, angular integration and single-batch mask terms. They do not bound the actual projected gap. Next reduce the cost of the retained coefficient extraction and certify an actual boundary loss. Unbounded optimization and independent priority remain open.
