# Mean energy and the exact uniform reconstruction floor
## Record check
[Design](DESIGN.md), [screen](bibliography/), [ST1923A–D](../phase-1923-score-tail/LAW.md), [ECXR1](../phase-917-energy-counter-resolution/FINAL-MEMO.md). Part A retains fixed-reference recovery. Parts B–C price finite copies in the broader task of unrestricted classical estimation and re-preparation, without a center constraint. All errors here are trace distances (half the trace norm).

## ET1924A · PROVED · The fixed-reference distinction
For M=B(K) on a separable Hilbert space, the affine ball of ST1923 automatically has compact tangent map into trace class. Indeed all states s+ℓθ in that ball satisfy 0≤s+ℓθ≤2s. Finite-rank projections capturing all but ε of the trace of s therefore lose at most 2ε uniformly. A state ρ losing mass q<1 under projection P is within √q of PρP/(1−q): purify ρ by its eigenbasis expansion, project the first factor and normalize. The two purification vectors have overlap √(1−q), giving the bound by the two-dimensional pure-state calculation and trace-norm contraction under partial trace. Finite-dimensional state spaces are compact, hence these uniform approximations imply total boundedness. Translation gives compactness of ℓ.

Thus with injective scores and faithful conditional posteriors the decoder in ST1923 is strictly improvable for a nontrivial ball. The tail floor is zero and the residual is nonzero by the faithful cancellation argument in FP1921C applied to any nonzero direction (integrate the two signed score parts). This uses no physical energy cap. Also a finite mean energy of s for a positive Hamiltonian already bounds that entire affine ball by twice the mean, by bounded spectral truncation. The general energy set below need not admit such a common domination.

## ET1924B · PROVED · A finite-copy lower bound
Let h be a lower-bounded self-adjoint one-particle Hamiltonian on an infinite-dimensional separable space with spectral domain ∫ λ² dμ_ψ(λ)<∞. Put e₀=inf spec h, A=h−e₀ and fix excess budget E>0. Use all density matrices with Tr ρ A≤E defined by monotone spectral truncation. Define

    L=inf {t≥0 : rank spectral-projection(A, [0,t]) is infinite},    inf ∅=∞,
    q*=min(1,E/L),    with q*=1 for L=0 and 0 for L=∞.

For N≥1 allow any collective POVM on N identical copies and a state estimate based on its classical output. Let R_N denote the infimum of worst expected trace distance, and M_N the analogous risk using trace distance to the mean returned state. Then

    √q* ≤ M_N ≤ R_N ≤ 1,       lim M_N = lim R_N = √q*.

We prove the lower bound first. For finite L choose 0<q<q*, t>L with qt<E, and a unit vector g of excess energy small enough that (1−q)⟨A⟩_g+qt≤E. Take g in a bounded spectral slice at the bottom. Inside the infinite-rank projection up to t choose any d-dimensional space orthogonal to g and Ag. Then all unit vectors ψ therein yield allowed pure inputs

    φ_ψ=√(1−q) g + √q ψ.

The second orthogonality removes energy cross terms. For any fixed procedure let σ_ψ be its mean returned state. Averaged over uniform complex unit vectors ψ,

    E_ψ ⟨ψ,σ_ψ ψ⟩ ≤ (N+1)²/(d+N).

To see this, expand φ_ψ to tensor power N by the number k of ψ slots. The normalized symmetric insertion maps from the symmetric k-power of the d-space are isometries by orthogonality to g. The coefficients squared are binomial probabilities. The projector on the sum is bounded above by N+1 times the sum of the weighted projectors by Schwarz. Each branch gives an induced POVM on the symmetric k-power. Its average overlap with ψ is at most (k+1)/(d+k). Indeed the uniform average of the tensor projector of order j is the symmetric projector divided by D_j=binomial(d+j−1,j). For completeness, independent standard complex Gaussian coordinates have independent uniform phases and exponential squared moduli. Their normalized direction is uniform by unitary invariance and independent of the radius by polar integration. Phase averaging kills distinct occupation indices, while the moment of a squared-modulus monomial of multi-index α is Π α_i! before radial normalization. The radius squared has jth moment d(d+1)…(d+j−1) by expanding the sum of exponentials. Multiplication by the symmetric basis factor j!/Π α_i! gives 1/D_j. Pair the order k+1 average with each measurement effect tensored with its returned state compressed to the d-space. Bounding the symmetric projector by identity and summing gives D_k/D_{k+1}. Integrals use only finite-dimensional compressions, so scalar POVM densities relative to normalized trace suffice. This proves the displayed estimate.

Some ψ therefore has overlap mass b≤(N+1)²/(d+N). Let P be the positive spectral projection of the difference of the pure projectors of φ_ψ and g, supported on their two-dimensional span. Their expectation difference on P is √q. Positivity gives Tr P σ_ψ ≤ ⟨g,Pg⟩+b+2√b by the off-diagonal Schwarz bound. Hence M_N≥√q−b−2√b in the sense of the uniform bound obtained by replacing b with its displayed upper bound, independent of procedure. Send d to infinity at fixed N and then q up to q*. Jensen gives M_N≤R_N. The infinite L lower bound is trivial.

## ET1924C · PROVED · Matching limit and electron controls
When E<L choose E<t<L. The projection P up to t has finite rank and loses at most E/t by the spectral bound. Its normalized compression is within √(E/t) by A. This compression can be learned uniformly as N increases. Split copies among a fixed finite real basis of Hermitian matrix units supported on P, including a separate group for P. Measure each bounded observable on its own group. Expected absolute errors of sample means are bounded by its norm divided by the square root of group size. Linear inversion therefore gives a uniform vanishing expected trace-norm error in fixed dimension. Divide by the estimated mass clipped below at 1−E/t, a positive lower bound on true mass. This still gives vanishing error by the triangle inequality. Returning a nearest state in Hilbert–Schmidt norm is continuous by convex projection and preserves convergence by finite-dimensional norm equivalence. Thus limsup R_N≤√(E/t). Send t up to L, including infinity. For E≥L the trivial upper bound already matches B. This proves the limit without exchanging the sample and dimension limits.

For the ideal positive-energy chiral space L²((0,∞),dλ) take h multiplication by λ on its maximal square-integrability domain. Every nonzero energy band contains infinitely many orthogonal modes. Hence for every E>0 both risks are exactly one as suprema at every finite N, even if one restricts to a fixed nonempty interval strictly inside (0,E) by the k=N branch of B with q=1. This is not a claim about a known pulse family or an aperture-limited preparation. A discrete ladder with eigenvalues jΔ, j≥0, Δ>0 and finite multiplicities has L=∞. A single ground level plus a continuum beginning at Δ has L=Δ and limiting error √(E/Δ) for 0<E<Δ. These examples distinguish an energy constraint from a bound on the number of accessible modes.

## ET1924D · NUMERICAL · Controls
[Exact script](checks/control.py), [output](experiments/control.txt). Check moment dimension ratios and a finite witness for a ground level plus a continuum in units Δ=1. No Monte Carlo or device data. Priority OPEN.
