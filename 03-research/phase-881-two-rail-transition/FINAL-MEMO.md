# CLOSED · The two-rail transition without a supplied clock

## Record check

[880](../phase-880-kinetic-clock-conversion/FINAL-MEMO.md) KCCV1–4 concern pure clock conversion and a separate measurement converse. [879](../phase-879-kinetic-reference-activation/FINAL-MEMO.md) permits arbitrary invariant effects. Here specialize to D=2 and match a direct measurement to a stronger converse. [Search limits](bibliography/). All limits are analytic. A [finite check](checks/moments.py) and [receipt](experiments/moments.txt) test the atom and regression identities only. The virtual spin state below is a representation of the error law, not an additional freely prepared resource.

## TRKT1 · PROVED · Statement

Use N distinct occupied ports, each with independent uniform phase on (|0>+exp(iθ)|1>)/√2, threshold spacing one and an independent copy of a known pure positive kinetic packet with bounded compact energy density f, width less than one, mean μ and variance v>0. Take arbitrary deferred measurements commuting with total free energy, with no external asymmetric resource. Angles φ_i are reported. Put e_i=φ_i−θ_i modulo 2π and s_i=|E exp(i e_i)|. Require TV of the joint error law from the product of its own marginals to tend to zero. Then

    limsup_N (sum_i s_i)/N ≤ √(v/(1+4v)).

Every strictly smaller positive score is attainable uniformly across the coordinates for all sufficiently large N. There is also a sequence approaching the endpoint with vanishing TV. This is an asymptotic supremum, not finite-N independence. All preparations and effects below obey the above resource convention.

## TRKT2 · PROVED · Representation of arbitrary invariant measurements

Offset each reported angle by a fixed bias so its mean phasor is nonnegative real. Write x for a bit string, k(x) for its Hamming weight, g_N for the density of the sum of N kinetic energies. In total-energy fiber E the incident state has one normalized direction per populated x, with coefficient

    2^(−N/2) exp(i x·θ) √g_N(E−k(x)).

Indeed resolve the continuous energy coordinate by replacing the last kinetic energy with the sum, of unit Jacobian. Distinct strings are orthogonal and all relative kinetic coordinates are included in the normalized direction. Invariant effects restrict to a measurable POVM M_E on this span. Missing columns may be completed by a trivial diagonal POVM. Include all reports in its outcome φ.

Let D_E be diagonal with entries 2^(−N/2)√g_N(E−k(x)). Define a positive subnormalized matrix density τ_E by integrating D_E U_φ* M_E(dφ) U_φ D_E where U_φ has entries exp(i x·φ). Its diagonal is D_E². Averaging θ and setting θ=φ−e shows that the error law is exactly the product canonical phase POVM on τ=∫τ_E dE. Here the local effect relative to normalized Haar measure has entries F_ab(e)=exp(i(b−a)e). This identity uses only a change of variables inside the uniform prior and holds for singular report laws as well. Conversely every measurable positive τ_E with this diagonal is realized by the normalized covariant POVM density U_φ D_E^−1 τ_E D_E^−1 U_φ* on the occupied support. Integration kills all off-diagonals. The resulting errors have the same law for every phase vector.

## TRKT3 · PROVED · Removing readout noise before the uncertainty bound

Write X=∫cos(e) F(e) de and Y=∫sin(e) F(e) de with Haar normalization. Thus X has off-diagonals 1/2, Y has upper off-diagonal i/2 and lower −i/2, and both square to I/4. For J=diag(0,1), [J,Y]=−iX. Let Y_N=sum_i Y_i/√N and X̄=sum_i X_i/N. Then tr τ X̄ is the mean score. Each observed sine has mean zero and second moment 1/2 since the second harmonic vanishes.

For any fixed real t the characteristic function of sum_i sin(e_i)/√N tends to exp(−t²/4): for the product of marginals multiply the bounded Taylor expansions 1−t²/(4N)+O_t(N^−3/2), then use TV convergence. On the other hand the local characteristic effect equals

    ∫ exp(i t sin(e)/√N) F(e) de
       = exp(−t²/(8N)) exp(i t Y/√N) + O_t(N^−3/2)

in operator norm, by the same expansion and Y²=I/4. Both leading and exact effects are contractions (the exact one is a compression of scalar multiplication on the circle via the two orthonormal Fourier modes). Telescoping tensor products gives tr τ exp(i t Y_N) → exp(−t²/8). This avoids assuming convergence of variances from TV on an expanding range.

Keep the classical fiber label E and use the centered observable

    A_N = [sum J_i − N/2 − (E−Nμ−N/2)/(1+4v)] / √N.

All expectations here integrate τ_E. Its diagonal law is the sum of independent fair bits and independent kinetic energies as in TRKT2. Hence E A_N=0 and E A_N²=v/(1+4v) by direct variance expansion. All operators are bounded on the compact occupied support for each N. With V=exp(i t Y_N), centered Cauchy–Schwarz on both terms of the commutator gives

    |E[A_N,V]| ≤ 2√(v/(1+4v)) √(1−|E V|²).

By differentiating the exponential the commutator divided by t is the average of exp(i(1−u)tY_N) X̄ exp(iu tY_N) over u in [0,1]. Its distance from X̄ V in norm is O_t(N^−1/2) since ‖[Y_N,X̄]‖≤1/(2√N). Also |E X̄(V−I)|≤√(2−2 Re E V)/2. Take the limsup at fixed nonzero t then let t tend to zero. The latter error vanishes and 2√(1−exp(−t²/4))/|t| tends to one. This proves TRKT1's upper bound without postselection or a rate assumption on TV.

## TRKT4 · PROVED · Attainment via an energy-fiber measurement

Fix 0<w<v. Introduce two mathematical probability densities q_0,q_1 with means μ,μ+1 and equal variance v. Before smoothing, use atoms μ+1/2±a where a=√(1/4+w). Give the high atom probabilities (1∓1/(2a))/2 for bits zero and one respectively. Their variances are w. Convolve both with the same centered uniform density of variance v−w. Their affinity H=∫√(q_0 q_1) is at least the discrete affinity 2√(w/(1+4w)) by pointwise Cauchy–Schwarz under convolution. These are auxiliary functions on the real line, not input packet energies.

For each string x use a virtual wavefunction ψ_x(y)=product_i √q_(x_i)(y_i). Resolve by E=sum y_i, obtaining a conditional unit vector b_x(E) and sum density h_x(E). Where h_x vanishes choose any measurable unit vector in the same auxiliary fiber. Define the positive matrix

    (τ_E)_xy = (D_E)_xx (D_E)_yy 〈b_y(E), b_x(E)〉.

Choose all vectors real. This defines an invariant measurement by TRKT2, including for physical energies outside auxiliary support. No fictitious energy distribution is supplied to the receiver. If g_N(E−k(x)) in D_E were replaced by h_x(E), the integrated virtual spin state would be a tensor power with local diagonal 1/2 and off-diagonal H/2, hence score H/2.

The two purifications obtained by summing |x> times the corresponding weighted b_x(E) have squared vector distance

    2^(−N) sum_x ∫ (√g_N(E−k(x))−√h_x(E))² dE = O(1/N).

Indeed each sum has the same mean and variance. The continuous comparison in KCCV2 extends uniformly to these independent nonidentical sums: after centering and scaling each summand the two possible characteristic functions have a common small-frequency Taylor remainder, and their averaged logarithmic coefficients remain bounded. Away from zero take the larger of the two strict modulus bounds and retain two factors for the integrable tail by L² Cauchy–Schwarz. The bounded-sum tail estimate uses the larger support width. Thus both standardized sums have squared root distance O(1/N) to the same Gaussian, uniformly in x. The translation and dilation back to E preserve the distance.

Symmetrize over port permutations by randomly permuting the seed matrix and undoing the relabeling consistently with the signal assignments (equivalently average the conjugates of τ_E by permutation matrices before forming the POVM). D_E commutes with permutations. The ideal spin state is product. As in KCCV3 the variance of a site-averaged norm-one Hermitian test is at most 1/N in the ideal purification. Its expectation changes by O(1/N) by centering and expanding the vector difference. Thus the symmetrized actual one-site states are O(1/N) in trace norm from ideal. The ideal output density 1+H cos e has strictly positive floor since the two means differ, hence H<1. Local effect norm is two. Tensorizing square-root distances as in [878](../phase-878-approximate-independent-errors/FINAL-MEMO.md) gives O(N^−1/2) TV from the actual product of marginals, including the O(N^−1/2) joint trace error. The score tends to H/2. Letting w approach v and choosing increasing N thresholds for each fixed w gives the endpoint by a diagonal sequence, without asserting uniform rates in w.

## TRKT5 · PROVED · Separation and limits

The independent pure-token route of 880 followed by the single-token Fourier receiver with a two-level token has limiting score at most √v/2 for D=2, since a token with excited probability p has score √(p(1−p))/2. The direct threshold is strictly larger for 0<v<1/4. This comparison does not bound all possible intermediate encodings. For v→0 the threshold tends to zero with ratio to √v tending to one. For v below 1/4 it stays below 1/√8. A design demanding nearly perfect phase estimates cannot be inferred from this two-rail result.

## OPEN

For larger rail counts the canonical sine-effect square is no longer scalar. Determine the correct matrix fluctuation bound and corresponding measurement construction. Price finite energy resolution, synchronization, locality and the effect of an occupied sea. All four gates and priority remain open.
