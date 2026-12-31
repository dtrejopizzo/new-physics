# CLOSED · Recurrence replaces a finite invariant pairing
## Record check
[Coverage](bibliography/). DERIVED. Reopen [1438-3](../phase-1438-unbounded-recovery/FINAL-MEMO.md). Use its notation and finite affiliated algebra conventions. Keep a faithful normal tracial state τ on M. For each of the two score algebras let h denote the density of the restricted center state relative to τ. The four equalities of [1435](../phase-1435-reciprocal-scores/FINAL-MEMO.md) still characterize exact common disk recovery if for large λ

    τ(1_{h>λ}) ≤ C (1+log λ)/λ².

This includes weak L² and is strictly weaker than the previous second moment condition. We first prove a more intrinsic sufficient criterion. All norms and pairings here use τ.

## RR1439A · PROVED · Symmetric transfer and recurrence test
Fix one axis. From 1438 A we have U=J_A⁻¹ J_B⁻¹, Uh=h and 0≤Y≤h with UY≥Y, before any integrability cancellation. Set

    V=J_B^(−1/2), S=V J_A⁻¹ V, l=Vh, Z=V(h−Y).

Use V(X)=π^(−1/2) ∫₀^∞ t^(−1/2) exp(−tB/2) X exp(−tB/2) dt. Strict positivity of B gives norm convergence as maps on L¹, L² and M. Convolution gives V²=J_B⁻¹ since the inner beta integral is π. Thus V is injective, completely positive and self-adjoint on L². The map S is positive in the order sense and positive self-adjoint as a Hilbert operator on L² by the sandwich and positivity of J_A there. It acts boundedly on L¹ and M by the same kernels. Now S V=V U, so Sl=l and

    0≤Z≤l,    D=Z−SZ=V(UY−Y)≥0.

The density l is faithful by the integral and faithfulness of h. We will force D=0.

First S is a contraction on L². For bounded self-adjoint X supported in 1_{l≥1/n}, one has −c l≤X≤c l for some c. Thus |τ(X S^j X)|≤c ||X||∞ τ(l) for all j≥0 by positive order bounds and trace duality (split X into positive and negative parts). The spectral measure of S at X cannot charge (1,∞). These X span a dense subspace by faithfulness and finiteness of τ. This proves the claim.

Suppose bounded positive cutoffs F_n converge to l in L¹ and τ(F_n(I−S)F_n)→0, where this notation means the Hilbert form ⟨F_n,(I−S)F_n⟩. Were D nonzero, take a nonzero bounded spectral truncation 0≤d≤D. Then

    Σ_{j=0}^m S^j d ≤ Z−S^(m+1) Z ≤ Z.

Pairing with d bounds the series of scalar moments by ||d||∞ τ(Z). By the spectral theorem d lies in the domain of (I−S)^(−1/2) on the complement of the kernel, with no component at eigenvalue one. Thus |τ(d F_n)| is bounded by the product of this inverse norm on d and the square root of the cutoff energy. Its limit would be zero, contradicting τ(d l)>0. Hence UY=Y. The entire factorization and pair recovery of 1438 B now apply, followed by the common map of 1435 C. Necessity is unchanged.

## RR1439B · PROVED · Dyadic resistance and a critical tail
Let l₀=l 1_{l≤1}, and l_j its part on (2^(j−1),2^j] for j≥1. Define

    E_ij=τ(l_i S l_j),   c_k=Σ_{i≤k<j}(j−i) E_ij.

The E_ij are symmetric nonnegative with row sum τ(l_i²) by normal L¹ summation. Thus for a finitely supported real sequence f the energy of Σ f_i l_i is Σ_{i<j} E_ij(f_i−f_j)², at most Σ_k c_k(f_k−f_{k+1})² by Cauchy. A sufficient condition is

    Σ_{k≥0} 1/(1+c_k)=∞.

Indeed take f₀=1, decrease by the normalized weights 1/(1+c_k) for k=0 through n, then stay zero. The energy is at most the reciprocal partial sum and each fixed f_i tends to one, giving L¹ convergence. Infinite c_k may be skipped. This argument uses no moment of order two.

To verify the stated tail criterion let M₀ be a common bound on V in operator and L¹ norms. Split h at λ/(2M₀). The low part contributes at most λ/2 in operator norm. Compress the high part to the projection l>λ and take traces to obtain

    τ(1_{l>λ}) ≤ (2M₀/λ) τ(h 1_{h>λ/(2M₀)}).

Integrating the assumed distribution tail (including the endpoint mass term) shows that l has the same order of tail. Hence 2^j τ(l_j)≤C'(1+j). For i<j,

    E_ij ≤ ||S||_{1→1} 2^i τ(l_j) ≤ C'' 2^(i−j)(1+j).

Writing i=k−a, j=k+b gives a≥0, b≥1 and bounds c_k by a constant times Σ(a+b)2^(−a−b)(1+k+b)=O(1+k). This proves divergence. At the weak L² endpoint c_k is uniformly bounded. The numerical geometric check uses Σ_{b≥1}(b+1)2^(−b)=3, with the additional factor two from summing a. The logarithmic extension was added after design.

For example w_{1/2} of 1438 C has tail O(λ^−2) and infinite second moment. Use it as the visible weight of that example, leaving the hidden weight unchanged. The visible qubit eigenvalues aside from the weight are uniformly bounded above and below, so the test applies. The old second moment argument cannot cover it. This example also admits a separate fiber proof.

## RR1439C · NO-GO · Positivity and integrability alone do not give this lemma
Post-design stress test on a commutative finite tracial algebra with site masses proportional to 8^(−i), i≥0. Put a=1/8. Let S act on functions by an upper neighbor coefficient a/4, lower coefficient 2a off the root, and diagonal 1−3a/2 off the root or 1−a at the root. Detailed balance gives symmetry. Row sums are bounded, so S is bounded on L¹ and infinity, and diagonal dominance gives positive Hilbert form by twice-product Cauchy on every edge. It preserves order and is completely positive by commutativity. The function l_i=4^i is faithful integrable and fixed. Yet Z_i=2^i lies below it and Z−SZ is a/2 at zero and zero elsewhere by substitution. Its fixed majorant has tail of order λ^(−3/2). [Arithmetic](experiments/local.txt).

This refutes a proof using only those symmetric transfer properties for arbitrary L¹ data. The chain has not been realized as the inverse Jordan cycle of reciprocal quantum scores. No counterexample to four-test recovery follows. Next exploit the specific Jordan structure or construct an admissible transient cycle. General type III score algebras and all overall gates remain open.
