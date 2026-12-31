# CLOSED · Exponential resolution is necessary in the free-line model

## Record check

[Robust lower bound](../phase-211-logarithmic-apertures/FINAL-MEMO.md), [thermal kernel](../phase-209-reflection-memory/FINAL-MEMO.md), [comparison](../phase-210-approximate-reference/FINAL-MEMO.md), [sources](bibliography/). Route 211-1 reopens for arbitrary waveforms. Priority OPEN.

## RSC1 · PROVED · Cross trace budget at contact

At a single time cut take at most n orthonormal modes on each side, each supported within distance R on its side, with zero extensions in H¹ and derivative norms at most Ω. Frequencies are angular relative to the chemical potential. Allow overlap on the same side, arbitrary complex envelopes, no reflection assumption and no positive gap. Write C for the cross covariance of the free gauge-invariant chiral Fermi state at any temperature including zero. Then, for 0<a≤R,

    ||C||₁ ≤ [n Ω² a² + log(R/a)]/(2π).

Use the positive Hankel kernel k(x+y) of RFM1 on distances, ignoring the common phase. It factors by Laplace features v(x) with inner product k(x+y) and ||v(x)||²=k(2x)≤1/(4πx). For positive temperature the features are the weighted exponential sequence in RFM1 and at zero they are the functions exp(−sx)/√(2π) on s>0. This representation extends to touching supports: cut off at positive distance and pass to the limit by boundedness of the original Fermi multiplier and the near-zero estimate below.

Each side gives a column operator with columns ∫ v(x) f_j(x) dx. Below a the zero trace at the cut and Cauchy–Schwarz imply |f_j(x)|≤√x Ω. Hence the squared Hilbert–Schmidt norm of this part is at most n Ω² a²/(4π). Above a, Bessel's inequality applied componentwise bounds it by ∫_a^R k(2x) dx≤log(R/a)/(4π). Add the two estimates with factor two for the squared sum. The cross matrix is the product of the adjoint of one column operator with the other. Its trace norm is bounded by the product of their Hilbert–Schmidt norms by singular-vector expansion and Cauchy–Schwarz. This proves the claim.

Take a=1/(Ω√n), admissible for nonempty normalized windows since RΩ≥1 by the same zero-trace inequality. Thus ||C||₁≤[1+log(RΩ√n)]/(2π). Only the sum of squared derivative norms on each side was needed.

## RSC2 · PROVED · A finite-memory substitute

Let K be the total selected covariance of size m≤2n, K₀ its block diagonal part and τ=||C||₁. On the modes and a copy of them form the isometry J with block rows √K and √(I−K), and similarly J₀. Fill all m columns of J as a Slater state. Its restriction to the original modes has covariance K and the required quasifree law. Place each copied mode on the same side of the cut as its original. Then J₀ maps the early and late column spaces to their respective sides.

We have ||J−J₀||²_HS≤4τ. Indeed for positive A,B put X=√A−√B. Pair A−B=√A X+X √B with sign(X) under trace to get tr |X|(√A+√B)≤||A−B||₁. In the eigenbasis of X each diagonal of √A+√B dominates the corresponding absolute eigenvalue, so the left side dominates tr X². Apply twice with ||K−K₀||₁=2τ.

Let P project onto all early modes including their copies. Diagonalize J*P J with eigenvalues p_j. Rotating occupied columns accordingly gives orthogonal early components and orthogonal late components. Expanding their exterior product in a fixed early-before-late order gives a Schmidt decomposition, up to signs, with squared coefficients the product Bernoulli probabilities with parameters p_j. Zero components are omitted. The sum of minority probabilities min(p_j,1−p_j) is at most 4τ: in the original column basis the sum of wrong-side squared norms is bounded by ||J−J₀||²_HS, while assigning each eigenvector to its more likely side minimizes this sum over all projections on column space. Explicitly each diagonal projection weight w in the eigenbasis contributes (1−p_j)w+p_j(1−w).

For fixed 0<ε<1 retain only terms with at most

    r = min(m, ceil(4τ/ε²))

minority choices. Discarded squared mass is at most ε² by Markov. The normalized truncation has pure-state half trace distance at most ε by diagonalizing the rank-two difference. Its Schmidt rank is at most Σ_{j=0}^r binomial(m,j). A sequential simulator prepares the early side and the Schmidt index coherently, then expands that index isometrically into the late side. The index can carry complementary charge sectors, since every retained term has the same total charge. This is an unrestricted quantum simulator, not a Gaussian-only circuit. It counts only memory crossing the specified cut; within-side workspace is free. Restricting to the selected modes and making local even measurements cannot increase distance. Equivalently represent the occupations in early-before-late order and apply the local even operations directly with the auxiliary modes ignored. No statement about measuring odd operators across a fermionic tensor cut is needed.

## RSC3 · PROVED · Consequence and limits

If log(RΩ)=o(n), then r=o(n) at any fixed ε and the log of the dimension bound is o(n): for r≥1 use Σ_{j≤r} binomial(2n,j)≤(r+1)(2en/r)^r for sufficiently large n. At r=0 the dimension is one. Conversely a uniform exponential lower bound exp(γn) at fixed tolerance forces log(RΩ)=Ω(n) in asymptotic notation, by applying the upper bound to any subsequence with vanishing ratio. Together with LAP2–3 this determines the exponential order of the necessary time-bandwidth product, not the optimal exponent. For the construction there, ||f_a'||₂≤(π/L+1/2)/a by differentiating the log envelope, so exponential range also suffices.

This is a restriction on information in selected modes of a free line with no external link across the cut. The bound concerns quantum memory dimension, not classical bit count, finite-sample power, interacting incoming fields or a detector that carries its own quantum register across the cut. The product RΩ uses an RMS spectral scale, not a waveform-generator pole. Next sharpen the operational implication for a physically bounded detector without assuming a bound on the collected modes by fiat.
