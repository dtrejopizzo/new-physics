# CLOSED · Calibration, phase and a priced one-way bridge

## Record check

[217](../phase-217-causal-impurity/FINAL-MEMO.md) allows an initially correlated stream. Its simulation bound cannot simply be used as an unassisted message dimension. [Search](bibliography/). Priority OPEN.

## Experiment

In each fresh chiral lead above a sharp sea use two orthonormal smooth compact positive-frequency wave functions f,g, for example in disjoint bands. Inject one electron in (f+exp(ix)g)/√2. The two-mode restriction is exactly this pure logical qubit because the sea is empty there. Its coherence gives both quadratures of the off-diagonal wave-packet density, hence determines that packet up to global phase. Use N independent early electrons with x=θ+α and M independent late calibration electrons with phase α, all angles modulo 2π. The drift α is common and unknown. Only the late station estimates θ. Count N+M preparations. All early information travels in dimension d≥1, including classical labels. Initially no shared state or random key unless explicitly specified. Fix aligned logical basis operations, allowing arbitrary local collective POVMs on the codes. No active local oscillator is included. Whole-mode access is an ideal benchmark: the positive-frequency packets are not assumed time compact. The cut separates access to prepared leads, not literal support of their Fourier transforms.

Score cos(estimate−θ), loss one minus score. Use independent uniform θ,α for Bayes (equivalently independent uniform x,α). For minimax take the supremum of expected loss over both angles. Write

    c_j(n)=√[binom(n,j)/2^n],   A_n=Σ_{j=0}^{n−1} c_j(n)c_{j+1}(n).

The n-copy vector in symmetric number coordinates has amplitudes c_j exp(ijx). In particular A_0=0.

## CPF1 · PROVED · Exact Bayes law

Let ρ_x be the N-copy input and B=∫ exp(−ix)ρ_x dx/(2π). Then B is a one-step shift with positive weights c_j c_{j+1}. The optimal unassisted Bayes score for either a quantum d-level message or d classical symbols is

    A_M F_N(d),    F_N(d)=max_{E_l≥0, Σ E_l=I, l=1..d} Σ_l |tr(E_l B)|.

**Proof.** For any early encoding channel Φ, averaging the score gives the real trace pairing of the decoder first moment with Φ(B) tensor the adjoint pilot shift. Every POVM first moment is a contraction by scalar Cauchy-Schwarz on its matrix elements (or factoring through the isometry of square roots for finite outcomes and taking simple approximations). Conversely the optimum real pairing with a square matrix is its trace norm by SVD, achieved by a unitary whose spectral measurement reports eigenphases. Singular values multiply on tensor products. Thus calibration contributes exactly A_M and the remaining score is ‖Φ(B)‖₁. Diagonalize its optimizing unitary and pull the ≤d spectral effects back through Φ. The triangle inequality bounds this score by F_N(d), and the classical channel reporting any such POVM attains the sum by diagonal trace norm. Compactness gives a maximum. No shared random rotation was used.

For N≥1 and M≥1 full unrestricted score A_N A_M is reached exactly when d≥N+1. Indeed for each effect represent its entries as inner products of Gram vectors v_lj. Bounding the modulus of each weighted adjacent sum by the sum of products of lengths, then summing over l and using Cauchy-Schwarz, gives F≤A_N. Equality requires identical length profiles across all j since all weights are positive and each profile has norm one. For each nonzero effect all its vectors must then be collinear by equality on every edge. Hence each effect has rank one and at least N+1 are needed. The discrete Fourier basis of size N+1 gives equal moduli and aligned adjacent terms within each effect, attaining equality. If M=0 the score vanishes for every d.

## CPF2 · PROVED · Uniform minimax order

Let D=d without assistance and D=d² when a d-dimensional quantum link may also use arbitrary finite preshared entanglement independent of inputs. This latter resource is separate and explicitly supplied. Define sinc(u)=sin(u)/u. The optimal Bayes score in either case lies between

    A_M A_N sinc(π/D)   and   A_M min(A_N,sinc(π/D)).

For the lower bound use the continuous Fourier POVM with vector entries exp(ijy) and measure dy/(2π), estimating x by y. The error distribution is a translate with first moment A_N by integration. Round to the nearest of D equally spaced phases. Under the uniform prior the rounding error is uniform on a bin independently of the original error. Subtract the independent Fourier pilot estimate. With assistance convey D labels by preparing a maximally entangled pair of dimension d, shifting and phase rotating the sent half by the two indices modulo d. The d² output vectors are orthonormal by the trace orthogonality of cyclic shifts times diagonal Fourier phases. Logical fixed-charge encodings suffice. For d=1 the rounded angle is constant.

For the upper bound include the late ancillary system in the output of Φ. The same pilot factorization holds. The A_N bound follows by pulling the optimizing spectral measurement back to the input. For the other bound let σ_x be the pre-pilot output. Without assistance σ_x≤I_d. With assistance the ancillary marginal τ is independent of x by trace preservation, and σ_x≤d I_d⊗τ. Indeed positivity bounds the quadratic form on a block vector by the square of the sum of the square roots of diagonal contributions, hence by d times their sum, and each diagonal block is ≤τ. Thus σ_x≤D σ_* for a fixed density matrix σ_*. For any estimator of x the prior-averaged error law is bounded by D times uniform measure: replace σ_x by D σ_* and integrate over x. Its maximum cosine moment is obtained by filling [−π/D,π/D] at that density. Subtract cos(π/D) from the integrand to see optimality by signs. Apply this to the spectral measurement optimizing ‖Φ(B)‖₁.

The minimax risk R obeys

    max(1−A_N,1−A_M,1−sinc(π/D)) ≤ R
       ≤ 3[(1−A_N)+(1−A_M)+π²/(2D²)].

The lower bound uses Bayes. The same deterministic rounding construction gives the upper bound pointwise in parameters by the triangle inequality on unit-circle chords and squaring. In particular this step does not assume a free shared dither.

For completeness, extend c_j by zero. Then 2(1−A_n)=Σ(c_{j+1}−c_j)². For p_j=c_j² the sum of (j+1/2−n/2)(p_{j+1}−p_j) is −1 by telescoping. Cauchy-Schwarz and (c_{j+1}+c_j)²≤2(p_{j+1}+p_j) give 1≤2(1−A_n)(n+1) using binomial variance n/4. Conversely the squared difference is ≤(p_{j+1}−p_j)²/(p_{j+1}+p_j) on nonzero pairs. Their signed difference divided by sum is (n−2j−1)/(n+1), including boundaries. Summation with weights p_{j+1}+p_j gives 2/(n+1). Finally 1−sinc(π/D)≥2/(3D²) by averaging 1−cos u≥2u²/π² on the bin. Thus risk has order

    1/(N+1) + 1/(M+1) + 1/D².

With comparable signal and pilot costs, attaining inverse-total-shot order needs and suffices to have at least order √(N+M) unassisted symbols or order (N+M)^(1/4) transmitted levels with entanglement. This prices the latter link separately from the shared pair. For fixed d≥2 and sufficiently large N,M even the assisted Bayes lower score bound exceeds the unassisted upper score bound by strict monotonicity of sinc on (0,π). The equivalence in CPF1 therefore cannot be extended blindly to a correlated environment.

## Boundary and next test

These are single-harmonic results for a continuous electron family. No simultaneous sharp conjugate values or Pauli ambiguity resolution follows. The late station receives no signal copy, and unknown drift is learned from pilots. OPEN: replace ideal whole-mode access by passive finite-time cells on a common sea and control leakage, correlation and resource costs uniformly across the calibration experiment.
