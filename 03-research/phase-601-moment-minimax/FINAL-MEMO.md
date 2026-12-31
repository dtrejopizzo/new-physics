# CLOSED · A moment threshold and a matching reconstruction rate

## Record check

[600-1](../phase-600-finite-rank-packet/FINAL-MEMO.md) reopens for bounded rms duration. [304](../phase-304-noisy-scan/FINAL-MEMO.md) already obtains the log-log over log scale for a different diagonal occupation inverse problem. Here the unknown is an arbitrary one-electron density matrix, including pure states, with trace-distance loss. [Search limits](bibliography/README.md). Constants, fixed bin deconvolution and numerical stress point chosen after design. No priority assertion.

## MMR1 · PROVED · Class and converse for any aperture measurement

Use unitary angular Fourier convention, remove a known carrier and scale time by the incident angular half-bandwidth. On the envelope band [−1,1] take all trace-one positive trace-class ρ with second time moment about the known origin ≤M². Equivalently for a spectral mixture of normalized orbitals g_j of weights p_j,

    Σ p_j ‖g_j'‖² ≤ M²,   g_j in H¹₀([−1,1])

for positive weights. This follows by Plancherel on the zero extensions: a boundary jump gives a distributional delta outside L². In the normalized Dirichlet sine basis on the interval the form has eigenvalues (jπ/2)², j≥1, by odd Fourier extension. Hence the class is empty below M=π/2 and a single pure state at equality.

Fix M>π/2 and a>0. Each copy is restricted to [−a,a] by projection Q in time. The observed state is QρQ plus an orthogonal vacuum flag of mass 1−Tr(Qρ). Grant arbitrary joint measurements of N such states, including ancillary systems independent of the unknown. The loss is half trace norm on the original band. For any fixed rank cap ≥1, or no cap, the worst-case expected loss of every estimator is at least order log log N/log N as N tends to infinity.

Indeed let u be the first sine mode and choose a normalized v in modes 2 through n+2 cancelling the n moments ∫ω^j v(ω)dω for j=0,…,n−1. There are n+1 unknown coefficients. In time the imaginary exponential Taylor remainder bounds ‖Qv‖≤√(2a/π) a^n/n! = b_n. The pure packets √(1−p)u ± √p v obey the moment bound whenever (π/2)²[1+p(n+2)²]≤M² by form orthogonality. Their input distance is 2√(p(1−p)) by diagonalizing in u,v. On the aperture only the cross terms differ. Triangle inequality on the two rank-one terms and the vacuum trace difference gives distance ≤4√p b_n. Tensor telescoping multiplies this bound by at most N. Integrating the triangle inequality against the common part of any two outcome laws gives worst expected loss at least

    √(p(1−p)) (1−4N√p b_n)₊.

Take n=ceil(2 log N/log log N) and p a sufficiently small fixed positive constant divided by (n+2)². Since n!≥(n/e)^n by integrating log, N b_n tends to zero. At a=1, M=4, n=10, p=1/30 and N=100000 the [rational check](checks/moment.py) gives a [lower bound above 0.175](experiments/moment.txt). This is worst-case expected distance, not a failure probability.

## MMR2 · PROVED · Fixed-width observations and calibration

Use only the FRP2 ideal calibrated quadrature experiment inside the aperture, allowing one unknown constant phase offset β shared by every setting. A new delay and bin center may be selected between copies. At a grid pair t,s in [−a/2,a/2] measure the two matched time bins centered there of common half-width w=min(a/2,1/4), interfering the two arms with relative delay |t−s|. Route earlier amplitudes to the later time. The two outputs give scores ±1 and no click scores zero. From FRP2 their mean difference divided by 2w gives one quadrature of

    exp(iβ) K̄(t,s),    K̄(t,s)=(2w)⁻¹ ∫_{−w}^w K(t+z,s+z) dz,

using later time first and conjugating only after phase correction. Two settings recover the complex number. Cauchy–Schwarz on the two equal-weight arms ensures that the summed bin effect is at most identity, also for overlapping input bins. At t=s=0 the mean complex reference is exp(iβ) times a strictly positive real number. It has a uniform positive lower bound for fixed M,a: the state class is trace-norm compact because projection onto the first l sine modes has tail ≤4M²/(π²(l+1)²), and the class is closed by finite form truncations. A projection of tail p costs ≤2√p in trace norm by expanding ρ−PρP=(1−P)ρ+Pρ(1−P) and using Hilbert-Schmidt Cauchy–Schwarz. The bin mass is continuous and cannot vanish since a nonzero band orbital cannot vanish on an interval.

Normalize the noisy reference to unit modulus (use one at zero). Its phase-factor error is at most twice the complex error divided by the true modulus by the triangle inequality. Reserve a fixed fraction of N for these two settings. With O(n²) nodes, split the remainder evenly among node quadratures. The expected maximum complex node error after correction is O_{a,M}(n²/√N) by variance of bounded scores and bounding a maximum by the Euclidean norm over all nodes. Here |K̄|≤1/π by band evaluation. The calibration cost is included and its constant need not be small.

In the band, smoothing is a channel C averaging conjugations by exp(i z ω). On trace class ‖C−Id‖≤(2w)⁻¹∫ 2|z| dz=w by the unit bandwidth bound. Thus its inverse exists by the geometric series with norm ≤1/(1−w). The smoothed state has rms time ≤M+w by the triangle inequality in the mixture. No shrinking detector bin is needed.

## MMR3 · PROVED · Two-variable reconstruction and trace loss

Use total degree n and the triangle of nodes t=−a/2+ia/n, s=−a/2+ja/n for i,j≥0, i+j≤n. These require n positive lags plus zero. With λ₁=t/a+1/2, λ₂=s/a+1/2, λ₃=1−λ₁−λ₂, the cardinal polynomial for (i,j,n−i−j)=k is

    Π_l binom(n λ_l,k_l)

using falling factorials. On a different node at least one factor vanishes, and the node count equals the dimension. On [−R,R]² for R≥a each falling factor is bounded by 4nR/a in magnitude. Summing the absolute cardinal polynomials gives at most (12nR/a)^n/n!≤(36R/a)^n by the multinomial theorem.

The angular-frequency kernel of Cρ has L² norm at most one and L¹ norm at most two on the band square. Taylor expansion of its Fourier exponential in the single real argument ωt−νs gives a polynomial of total degree n with uniform remainder at most (2R)^(n+1)/(π(n+1)!) on the large square and a^(n+1)/(π(n+1)!) at the nodes. Therefore the expected uniform error of the interpolant there is at most

    (2R)^(n+1)/(π(n+1)!) + (36R/a)^n [a^(n+1)/(π(n+1)!) + O_{a,M}(n²/√N)].

Take n=floor(log N/(4 log log N)), R=n/432 for sufficiently large N. Both deterministic errors decay exponentially in n by e<3 and 108/432=1/4. The stochastic term is N^(−1/4+o(1)). In particular any fixed polynomial in n times this error tends to zero.

Extend the polynomial kernel by zero outside the large square. Its expected Hilbert-Schmidt error against the corresponding time compression of Cρ is at most 2R times the uniform error. To avoid any rank assumption, compress both operators further onto the first n band sine modes viewed as time functions. The compressed difference has trace norm at most √n times its Hilbert-Schmidt norm. In returning to Cρ the two truncation prices are at most 2(M+w)/R in trace norm for the time square and 4(M+w)/(π(n+1)) for the sine projection of the original smoothed state, by MMR2 and contractivity of compression. Apply the bounded inverse C⁻¹ on the band. If necessary replace the result by a state within 1/n of the minimum trace-norm distance to the class, costing at most twice the error plus 1/n. A countable dense subset and the first qualifying index give a measurable choice.

Combining MMR1–3, the minimax expected trace distance is Θ_{a,M}(log log N/log N) for both the best aperture measurement and this two-counter reconfigurable experiment. The lower bound already holds for pure states. On the upper side the unknown is a general mixed packet. For the unrestricted rank class this is not a fixed finite setting result.

## CONDITIONAL · Boundaries

This matches statistical orders for a fixed known band, time origin and aperture, stable independent copies, known response and a stationary shared phase. The electronics interpretation assumes ideal excess filtering before gating, known relative delay slopes and no unpriced dark or loss channel. Effective delays become more closely spaced as n grows. The asymptotic proof gives no useful small upper constant at 100000 attempts. Arbitrary affine phase drift still admits the FRP2 carrier ambiguity. No conclusion about universal uncertainty, novelty or a macroscopic hardware advantage follows.

## OPEN

Does the minimal fixed r-delay receiver attain this rate for rank ≤r, or does its sliding Gram inversion add a further statistical penalty? Decide first for a pure packet with one nonzero delay and the same paid phase control.
