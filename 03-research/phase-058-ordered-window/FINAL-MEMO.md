# CLOSED · Ordered backgrounds on bounded time sets

## Record check

[Design](DESIGN.md), [search](bibliography/), [OFC1](../phase-057-ordered-filling/FINAL-MEMO.md), [MDA2](../phase-052-modular-access/FINAL-MEMO.md), [M1](../phase-003-fermionic-readout/TWO-MODE-SUFFICIENCY.md), [PA1–2](../phase-040-publication-audit/RECOVERY.md). Reopen 057-1 under time compression. The extension to disconnected sets and the finite grid certificate are post-design.

## OWC1 — PROVED · No eigenvectors

Let I be any bounded measurable time set of positive measure. On L²(I) let X multiply by time and A be the compression by zero extension of a line occupation multiplier m(E) in [0,1], nonincreasing and not essentially constant. Both operators are bounded self-adjoint on the entire space. Write λ=−dm for the nonzero finite positive Stieltjes measure of the drop. Use the zero-extended transform
$$
 F_z(E)=(2\pi\hbar)^{-1/2}\int_I e^{iEt/\hbar}z(t)dt .
$$
Then
$$
 K=i[A,X]/\hbar\succeq0,\qquad
 \langle z,Kz\rangle=\int |F_z(a)|^2 d\lambda(a).
$$
Indeed multiplying z by exp(−iδX/ℏ) shifts its transform to F_z(E−δ). The derivative at zero of the A expectation is the negative K expectation by norm differentiation. Write m as its limit at positive infinity plus the mixture of indicators E<a against λ, up to null sets. For each indicator the shifted integral ends at a−δ, giving derivative −|F_z(a)|². The difference quotients are dominated by |I| times the squared norm of z divided by 2πℏ, so differentiation through the mixture is valid even for singular measures.

Suppose Az=az with z nonzero. The commutator expectation vanishes, hence Kz=0 by positivity. Thus Xz is in the same eigenspace. Induction gives KXⁿz=0 for every nonnegative integer n. Choose one point in the intersection of the countably many full λ-measure sets where all F of Xⁿz vanish. Such a point exists since λ is nonzero. Bounded support gives an entire F_z by dominated differentiation on compact complex sets. Every derivative vanishes at that point, forcing F_z identically zero, impossible by Plancherel. No strict positivity of K was assumed. For a single edge it has rank one, and the first derivative alone can miss a mode.

## OWC2 — PROVED · Modular and operational consequences

Neither endpoint is an eigenvalue, so MDA2 applies to this quasifree background. The modular generator log((1−A)/A) has the maximal square-integrable spectral domain. Its sampled unitaries at any nonzero modular time have no eigenvectors because a phase preimage contains only countably many spectral values. Thus every nonzero finite-dimensional plane leaks under every nonzero sample. No geometric spacetime flow is needed for this statement.

Take any physical M1 binary quasifree pair, equal priors, rank-two traceless difference of amplitude d>0 before common vacuum transmission η>0, midpoint correction supported on its signal plane P relative to A. Then B=(1−P)AP is nonzero, because a finite invariant plane would contain an eigenvector. PA2 gives a two-counter TV increment at least η³d times the squared Hilbert–Schmidt norm of B divided by four. This includes compression of the admissible compact-band Pauli pair on I by the analyticity and equal-density argument of AL1. Scalar m gives zero B and zero gain. Hence among ordered backgrounds the only equality case for zero gain under these hypotheses is constant filling. This is a statement about binary access on a window, not a preparation inequality.

## OWC3 — PROVED · A uniform four-mode span

Fix I and P. Normalize the limiting occupations to one and zero, so λ is a probability. Assume a known first absolute moment ceiling M in energy units. By Tonelli this is exactly the integral of the absolute deviation of m from the sharp step at zero. For a unit step at a let B_a denote its residual block. In the real Hilbert space of Hilbert–Schmidt columns consider
$$
 \mathcal C_M=\left\{\int B_a\,d\lambda(a):\ \lambda\text{ probability},\ \int |a|d\lambda\le M\right\}.
$$
The map a to B_a has norm at most √2 and Lipschitz constant L=√2 |I|/(2πℏ). Indeed the compressed difference between ordered steps is positive up to sign and its norm is at most their separation times |I|/(2πℏ) by the Fourier amplitude bound. Restricting to two columns gives the stated constant.

This convex set is norm compact. For any sequence the moment bound gives uniform tail mass at most M/R outside [−R,R]. Extract a diagonal subsequence of distribution functions converging at rationals. The right-continuous envelope (infimum of rational limits strictly to the right) is a distribution function by tightness. Squeezing by rationals yields convergence at its continuity points. Approximating bounded continuous functions on compact intervals by steps with continuity endpoints and controlling tails gives weak convergence. Truncated absolute moments then give the same ceiling in the limit by monotone convergence. The same step approximation in Hilbert norm works for B_a by the Lipschitz estimate.

Every member is nonzero by OWC1. The minimum norm ρ is therefore positive. Its minimizer Bmin is unique by the parallelogram identity. Write D for this block divided by ρ. Differentiating the squared norm along each segment out of the minimizer gives
$$
 \operatorname{Re}\langle D,B\rangle_{HS}\ge\rho
 \quad(B\in\mathcal C_M).
$$
Equality holds precisely on the supporting face, including the minimizer. No unit test has a larger worst-case inner product, by testing on the minimizer. Thus R spanning P and the range of D has dimension at most four and the projected residual norm is at least ρ for every allowed filling. PA2 within R yields a TV gain at least η³dρ²/4. The span depends only on I, P and M. The final pair and decision rule may depend on the calibrated compression. Common d and physically admissible corrections are required for a common numerical floor. Enlarging the minimization to backgrounds incompatible with a particular source is conservative.

## OWC4 — PROVED · Finite approximation and failure without tightness

Use grid points of spacing h from −R to R including zero, with R an integer multiple of h. Round inward to zero on the grid and send exterior mass to zero. The moment cannot increase and the block error is at most
$$
 e=Lh+2\sqrt2 M/R.
$$
Let ρ_grid minimize norm over grid weights obeying the moment budget. Grid inclusion and rounding give ρ_grid−e≤ρ≤ρ_grid. The normalized grid minimizer itself certifies the supporting inequality with lower bound ρ_grid−e by rounding each test distribution. This becomes positive for sufficiently fine and wide grids. Computing a numerical margin requires independently enclosed inner products and optimization errors. None is asserted here.

Without a common budget, steps escaping to negative infinity tend strongly to zero by dominated convergence, so B tends to zero and PA1 forces the full increment to vanish. Each step individually admits the same positive-band incident pair with unit excess weight. This defeats a uniform floor while preserving strict gain at every finite location.

## Decision

058-1 and 058-2 establish a bounded-window mechanism independent of interval conformal symmetry. Next test whether the guaranteed span can yield a receiver fixed before calibration, or whether choosing the rotation from background data is essential.
