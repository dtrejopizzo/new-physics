# Exact support versus statistical resolution
## Record check
[Design](DESIGN.md), [screen](bibliography/), [passive model](../phase-2024-passive-delay/LAW.md), [two ports](../phase-2026-span-frontier/LAW.md), [nuisances](../phase-2027-calibrated-clocks/LAW.md), [exact obstruction](../phase-2043-channel-obstruction/LAW.md). The adaptive extension and smaller supports were added after design. Priority open.

## BC2044A · PROVED · Positive nodes
Let D be multiplication by delay in [0,1] in units T/2, ψ the unit splitter column and μ its delay probability. For n≥1 retain μ if supported on at most n points. Otherwise project dⁿ off lower polynomials in real L²(μ). The monic residual has n simple roots inside the convex hull: multiplying by the product over interior sign changes would otherwise give constant sign with positive absolute integral (more than n support points), contradicting orthogonality. Integrate the cardinal Lagrange polynomials at these nodes to get weights. Division by the residual proves exact integration through degree 2n−1 since the quotient has degree below n. Applying exactness to squared cardinal polynomials proves strict positivity. Denote nodes and weights by d_j,p_j.

## BC2044B · PROVED · One passive device for all inputs
The map taking samples (√p_j q(d_j)) to q(D)ψ for complex polynomials of degree below n preserves inner products by A and is defined on the entire node space by interpolation. Compose this isometry with the original two recombiner rows R to get a contraction S. Append the two columns of √(I−SS*) to obtain orthonormal rows, extend to a unitary, and split into amplitudes √p_j with zero signal on the appended arms. All arms carry identical independent stationary background so frequency-wise unitarity preserves it. Carrier phases are absorbed into rows. This construction depends only on the original apparatus.

## BC2044C · PROVED · Uniform amplitude
For dimensionless detuning |x|≤B interpolate exp(ixd) at the zeros of T_n(2d−1), where T_n(cos u)=cos(nu). Its monic version has supremum 2/4ⁿ by the cosine recurrence. At each evaluation point rotate the complex error to the real axis and take real parts. The real remainder follows by subtracting a multiple of the monic polynomial to force one extra zero and applying Rolle n times (node errors vanish). The nth derivative is bounded by |x|ⁿ. Thus both devices differ from their common polynomial output by at most 2(B/4)ⁿ/n! in vector norm. Set ε=4(B/4)ⁿ/n!. Multiplication by any normalized band packet and projection onto normalized gates on distinct ports are contractive in combination, even with different clocks. Including capture scale γ gives ‖w−w'‖≤√γ ε and both norms ≤√γ. This prices delay span times spectral radius, not a hard Fourier cutoff on the gates.

## BC2044D · PROVED · Common state preparation
For the gauge invariant quasifree pair with covariance bI+gww*, write t=g‖w‖². Diagonalizing into bright and dark modes gives independent probabilities b+t,b. Hence vacuum, single and double blocks are
    (1−b)(1−b−t), b(1−b−t)I+gww*, b(b+t).
Assume 0≤b<1, g≥0, gγ<1−b. Put z=√(g/(1−b))w. Prepare the unit vector a=(z,√(1−‖z‖²)). Measure which summand it occupies. Replace the scalar outcome by the thermal product with parameter b. On the two-dimensional outcome retain the single particle with probability 1−b and otherwise output double occupation. Substitution gives exactly the three blocks. This comparison channel is common at each nuisance value and requires no nuisance knowledge in the hardware. The graph map has real derivative norm at most 1/√(1−‖z‖²) by Cauchy–Schwarz. Integrating along the segment gives
    ‖a−a'‖≤κ ε,   κ²=gγ/(1−b−gγ).

## BC2044E · PROVED · Adaptive records
Use N fresh captures, settings chosen by finite classical histories, arbitrary retained quantum memory and joint final readout. Purify each common operation by storing its Kraus index (the sum of adjoint products is identity, hence an isometry), copying classical history to inaccessible flags. In branch h append the respective vectors from D with relative phase chosen to give overlap c_h real nonnegative. Flags make this phase immaterial. Then 1−c_h≤κ²ε²/2 using the worst branch constants. For current purified branch vectors u_h,v_h the change of overlap is bounded by
    Σ_h (1−c_h)|〈u_h,v_h〉| ≤ κ²ε²/2
by normalization and Cauchy–Schwarz. Common isometries preserve overlap. Off trials have zero increment. Thus final real overlap is at least 1−Nκ²ε²/2. For any terminal POVM the classical affinity dominates absolute overlap by Cauchy–Schwarz on each effect. Applying the same inequality to sums and differences of square roots yields
    TV ≤ min(1,√N κ ε).
This covers finite-dimensional memories of arbitrary size and classical finite branching, excluding coherent queries to the network or correlated injections.

## BC2044F · NO-GO · Marginal value of extra arms
Every policy has a parameter-independent replacement preserving clocks and readout. Expectations of any payoff in [0,1] differ by at most TV by integration of level sets. Taking worst nuisance then supremum over policies preserves the bound. With γ=.72, g≤1 and b≤.054, κ²≤720/226. At B=1 and N≤100000 the seven-active-delay loss is below 0.000027342. Even five suffice within 0.018373455. This allows two extra background-only arms. It bounds the gain over optimized smaller networks, not over direct capture or a prescribed bad setting. Exact non-simulation in CO2043F is compatible with this bound.

## BC2044G · PROVED · Necessary resource
Ten points over seven require B>3 under the same uniform capture bounds since 3⁷ times the unit-radius bound is below .1. At B=1 distinguishing the device from its constructed simulator with equal-prior success ≥.75 requires TV≥.5 (integrate the decision event), hence at least 33442360197120 shots. Neither necessity assures attainability. Fisher ratios, interacting inputs, nonstationary noise and physical switching costs remain open.

## BC2044H · NUMERICAL · Rational audit
[Control](checks/control.py) and [output](experiments/control.txt) compare exact moments of eight uniform nodes with multiplication projected to degree six, then bound square roots by integer rounding. The compression has the quadrature moments because in the sample isometry the compressed multiplication form integrates products of degree at most 13. Degree 14 fails as a negative control.
