# CLOSED · The kinetic clock conversion threshold

## Record check

[879](../phase-879-kinetic-reference-activation/FINAL-MEMO.md) KIRA2 extracts a random supply by matching fractional gaps. Replace independent group filtering by collective energy-fiber processing. [878](../phase-878-approximate-independent-errors/FINAL-MEMO.md) requires closeness to the product of actual marginals. [Search limits](bibliography/). No priority claim for asymmetry conversion. The statements below distinguish preparing a specified pure product from simulating its measurement statistics.

## KCCV1 · PROVED · Product-token threshold

Use the ideal deferred invariant experiment of 879, with a known pure kinetic packet in each distinct port. In gap-one units let the kinetic energy density |f|² be bounded, compactly supported on positive energies and have mean μ and variance v>0. Let the desired token be any fixed pure state on finitely many integer energies with mean m and variance w. Require N output tokens from N input packets with trace distance to the pure tensor power tending to zero. Allow arbitrary time-translation covariant channels, continuous positive-energy disposal ports and an invariant eigenenergy supply to shift the energy origin. No external asymmetric resource is allowed. Then conversion is possible iff w≤v.

For necessity compare input and its time translate by t/√N. For a pure product the trace distance tends to √(1−exp(−v t²)) by expanding the single-copy characteristic function through second order and taking its squared modulus to power N. Covariance, trace contraction and the triangle inequality at both outputs require the analogous limit for w to be no larger. This argument does not infer variance continuity from norm convergence.

For strict sufficiency choose a continuous residual energy density per token uniform on an interval with half-width √(3(v−w)), centered at μ+B−m. Choose a fixed supply energy B large enough to make the interval strictly positive. Its square root defines a target pure residual. The input energy including B and the desired joint token-plus-residual energy now have bounded compact densities with identical means and variances. The energy shift costs NB in eigenenergy. The residual is an output target, not supplied coherence.

In each total-energy fiber map the normalized input vector to the normalized projection of the target, whenever both exist. These are measurable sections by taking the spectral density in the last continuous coordinate with the other coordinates as multiplicity. On input-only energies use an orthogonal failure sector carrying the same energy, e.g. a flagged copy of the input space. This partial isometry on the input cyclic space extends by sending its orthogonal complement to another copy. The resulting isometry intertwines energy, so tracing residual and flags gives a covariant channel. Its pure output overlap with the desired joint state is the integral of the square root of the product of their total energy densities. By KCCV2 their vector distance is O(N^−1/2). No successful branch is selected.

At equality w=v, use a single residual because the variance budget per token has vanished. For a lattice with maximal span h use a single uniform residual of width h centered at N(μ+B−m), choosing B large enough for positivity. Here h is the gcd of occupied energy differences. For normalized centered lattice characteristic function ψ (variance one), |ψ|<1 on the fundamental frequency interval away from zero by maximal span. Lattice inversion after scaling gives the standardized mass divided by grid spacing as the integral of ψ(t/√N)^N exp(−itx)/(2π) over |t|≤π√(Nv)/h at grid center x. The Taylor and tail estimates of KCCV2 give a uniform O(N^−1/2) difference from the standard Gaussian there. The cell density differs from its center approximation by another O(N^−1/2) by bounded Gaussian derivative. Thus it converges in L¹ by restriction to any fixed compact interval followed by the uniform variance tail bound. This suffices for vanishing Hellinger distance and proves equality without a rate. The zero-variance token already falls under strict sufficiency.

## KCCV2 · PROVED · Rate for the continuous comparison

For a bounded compact density standardized to mean zero and variance one let φ(t)=E exp(itX). For N independent copies standardized by √N the density g_N satisfies

    ∫ (√g_N−√g)² = O(1/N),

where g is standard Gaussian. To verify, near zero use log φ(u)=−u²/2+A u³+B u⁴+O(|u|⁵), with constants from Taylor expansion of the analytic logarithm at one. For |t|≤N^(1/16) expand the exponential:

    φ(t/√N)^N = exp(−t²/2)[1+A t³/√N+(B t⁴+A² t⁶/2)/N]
                    + O(N^−3/2 exp(−t²/2)(1+|t|^12)).

The remainder follows from the bounded exponential argument after removing the quadratic and the cubic Taylor remainder of exp. From that cutoff to a small fixed multiple of √N the modulus is at most exp(−t²/4). Beyond this range the integral is bounded by √N ρ^(N−2) ∫|φ|² for some ρ<1, since the density is square integrable, its transform vanishes at infinity and a nonzero frequency cannot have constant phase almost surely. Fourier inversion gives a uniform O(N^−3/2) error to g times 1+P₃(x)/√N+P₆(x)/N, for fixed real polynomials from Gaussian derivatives.

On |x|≤N^(1/16) the multiplier is positive for large N. Replacing g_N by the approximation costs O(N^(1/16−3/2)) in squared root distance by the absolute density error. The approximation differs from g by O(1/N) in squared root distance by squaring the polynomial correction and integrating against g. Outside the interval the two actual tail masses decay faster than any power by the bounded-sum exponential inequality and Gaussian tails. The triangle inequality completes the claim. Applying it twice to the matched densities proves the strict-case rate. For the lattice estimate above the same proof uses compactness away from zero on one fundamental interval instead of square integrability there.

## KCCV3 · PROVED · Independent measurement records at strict slack

Choose gap-one tokens √(1−p)|0>+√p|1> with p(1−p)=w<v. Keep the original D-rail sine signals separate and use the relative Fourier measurement of 868 on each signal and token. The ideal mean error phasor is C_D√w. Independently replace a small fixed fraction η of reports by uniform angles to keep all densities above η relative to normalized Haar measure.

The full output law is within O(N^−1/2) TV of the ideal product by KCCV1. To control its own marginals, permute the tokens uniformly before use. For any Hermitian single-token test of norm at most one its average over sites has variance at most 1/N in the target product, including the residual and flag. Write the actual joint vector as target plus error of norm O(N^−1/2). Subtract the target expectation from the averaged observable. The cross term is bounded by twice the error norm divided by √N and the quadratic term by twice the squared error norm. Hence every randomized token marginal differs from target by O(1/N) in trace norm. Failure sectors may be embedded with blank tokens and orthogonal residual flags before this comparison.

The Fourier effect densities have norm at most two on each token sector. Thus marginal density errors are uniformly O(1/N). The square-root-density tensorization of 878 using the floor η gives O(N^−1/2) TV between the products of actual and ideal marginals. This establishes TV to the actual product tending to zero without postselection for every fixed s<C_D√v in the width-below-one model (choose w and η with strict slack). This is a sufficient score, not an unrestricted optimum.

## KCCV4 · PROVED · An unrestricted variance obstruction

Suppose TV to the product of actual marginals tends to zero and each mean modulus is at least s. Use a common rotation h=t/√N. Let u be the variance of the single D-rail charge. Allocate a fraction a of the shift to all signals and the opposite fraction 1−a to the kinetic packets. Invariance makes this equivalent to shifting the signals by h. Compare the joint experiment including the original input angles as classical labels, computing errors relative to those angles. The classical affinity (integral of the geometric mean) between P and its common rotation is at least the absolute pure-state overlap by effect Cauchy–Schwarz and data processing. It is thus asymptotically at least exp(−[a²u+(1−a)²v]t²/2). The product comparison has the same limiting lower bound by TV convergence and the square-root inequality.

For a marginal distribution and its h-rotation use their complex mean midpoint as center. Factor the density difference into the difference and sum of square roots. If the mean separation is d and variance is b, Cauchy–Schwarz gives d²≤2(1−affinity)(4b+d²), since the squared sum of roots is bounded by twice the density sum. Here d≥2s|sin(h/2)| and b≤1−s². Multiplication over N marginals gives limiting upper bound exp(−s²t²/[8(1−s²)]). Minimizing the input variance over a yields the necessary inequality

    s²/(1−s²) ≤ 4uv/(u+v).

This bound concerns pure product packets and no external asymmetric supply. There remains a gap to KCCV3. For equal energy variance but imperfect coherence, partition the kinetic band into short intervals of length at most ε and dephase the interval label independently on each packet. The diagonal energy density and its variance are unchanged. Giving the labels to the observer can only help. Conditional pure packets now have variance at most ε²/4. The same overlap lower bound uses that variance upper bound uniformly by bounded third moments, averaging over labels. Thus arbitrarily small scores can be forced at unchanged energy variance by removing inter-interval coherence. No nonnormal energy-diagonal continuum density operator is assumed.

## OPEN

Determine the unrestricted operational transition between KCCV3 and KCCV4. Price local implementation, synchronization, finite buffering and occupied modes. The variance threshold in KCCV1 is for the specified pure product conversion task only. Priority and all gates remain open.
