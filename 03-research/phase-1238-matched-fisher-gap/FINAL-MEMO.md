# CLOSED · An obstruction at fixed one-body density

## Record check

[Design](DESIGN.md), [screen](bibliography/), [matched hull](../phase-1212-matched-slater-reduction/FINAL-MEMO.md), [fringe law](../phase-1237-pentagon-fisher-ceiling/FINAL-MEMO.md), [capture model](../phase-1219-pentagon-phase-transfer/FINAL-MEMO.md). Use precisely PF1237A's uniform continuous phase, fixed passive network and two ancillary electrons. Require active one-body matrix I/2 and no side information identifying preparation. All information values are per test in rad⁻². The rank screen motivated the compressed diagonal projection below. No numerical rank assertion is needed.

## MF1238A · PROVED · Matched convex Gaussian information ≤ 0.4999

By MR1212B and convexity of classical Fisher information it suffices to bound an equal hidden mixture of a normalized Slater z and its complementary y=Jz. Work in V, the complexified zero-sum hyperplane of five coordinates with real orientation, Q its projector, q_i=Qe_i. Let P be the occupied plane of z and set H=P−Q/2 (identifying planes with projections). Thus H²=Q/4, Tr H=0 and its Hilbert-Schmidt norm is one. On the exterior square of V,

    dΓ(H)=|z⟩⟨z|−|y⟩⟨y|,

by counting occupied directions in a basis adapted to P.

For j<k and singleton l let b=q_j∧q_k and a=(q_k−q_j)∧q_l. Form the two rows of amplitudes (⟨a,z⟩,⟨a,y⟩) and similarly for b. Denote their unscaled determinant by D, half their squared norms by A,B respectively and half their inner product by C. Then AB−|C|²=|D|²/4. From PF1237A including both sectors the information summand is

    [(A+B)/2 − √((A−B)²/4+|D|²/4)]/10.

The ceiling sums B/10 to 1/2. Subtracting and rationalizing gives deficit ≥ |D|²/(40A) when A>0 since the rationalized denominator before the factor 10 is at most A. For A=0 the determinant vanishes. Also A≤||a||²/2≤4/5 by orthogonality of z,y. Thus total deficit ≥ Σ|D|²/32.

### Disjoint differences

Because J is conjugated Hodge star and Jy=z, |D| equals |⟨b,dΓ(H) Ja⟩|. For distinct j,k,l this is the absolute oriented four-volume pairing of dΓ(H)b with a (complex multilinear volume in a real oriented basis, up to conjugation). Expanding the two wedges leaves

    (H(q_j−q_k)) ∧ q_j ∧ q_k ∧ q_l.

If m,n are the remaining indices, its modulus is |(e_m−e_n)* H (e_j−e_k)|/√5. Indeed the last three vectors have Gram determinant 2/5 and their unit normal in V is (e_m−e_n)/√2. Repeated singleton indices contribute zero. Each ordered pair of disjoint unoriented edges occurs once.

Put h_i=H_ii, h²=Σ h_i² and W=||Im H||² in Hilbert-Schmidt norm. For v=H(e_j−e_k) the sum over disjoint second edges is

    3||v||²−3(|v_j|²+|v_k|²)−|v_j+v_k|².

Summing the three quantities without coefficients over j<k yields 5, 1+5h² and 5h²+2W respectively. These follow from the complete graph Laplacian 5Q, expanding Σ_{j≠k}|h_j−H_jk|² using zero row sums, and v_j+v_k=h_j−h_k−2i Im H_jk. Hence

    5 Σ|D|² = 12−20h²−2W.

### The four-dimensional kernel misses the orbit

Set c=5h/3 componentwise and K=Q diag(c) Q. Since Σ c_i=0, diag K=h. The residual H−K is orthogonal to K by its zero diagonal and zero row sums. Write r=||H−K|| in Hilbert-Schmidt norm. Then r²=1−5h²/3, W≤r² and Σ|D|²≥2r².

Suppose r≤1/25. The operator norm of K²−H² is at most r(1+r) by telescoping and ||H||op=1/2. Both annihilate the constant vector, so each diagonal difference is at most (4/5)r(1+r). But

    (K²)_ii = (2/5)c_i² + (1−r²)/15,

by expanding Q diag(c²) Q−ccᵀ/5 and using Σ c_i²=5(1−r²)/3. Since (H²)_ii=1/5 this puts every c_i² between 469/1875 and 521/1250. Three times the minimum possible modulus exceeds twice the maximum. Five such real numbers cannot sum to zero. Therefore r>1/25 and the deficit exceeds 1/10000. The matched cyclic state reaches 1/2 by PF1237A. The argument would fail with a revealed label because it takes the fringe of the mixture before computing information.

## MF1238B · PROVED · Strict finite-aperture separation in the independent chiral model

Keep PT1219C's independent identical sharp-sea channels, passive mixing and perfect downstream counting. Replace the envelope in [EP1207B](../phase-1207-exchange-phase-transfer/FINAL-MEMO.md) by normalized sin⁴(πt/T₀) on (0,T₀), extended by zero, with carrier exp(iΩt), ΩT₀=200π. Use normalized positive-band projections onto (0,2Ω) as the ten packet modes. The envelope and its first three derivatives vanish at both ends, so its weak fourth derivative is the ordinary interior derivative extended by zero. Its norm is at most (4π/T₀)⁴ by orthogonality of the finite Fourier series on the interval. Plancherel therefore bounds squared projection loss by (4π/(ΩT₀))⁸. The gate RMS angular frequency is at most √(Ω²+(4π/T₀)²) by the same argument for the first derivative and real envelope.

The resulting bit channel has total variation error ≤δ=10/50⁸ by PT1219C. The coherent information exceeds 1/2−0.000004 by PF1237C since both square-root terms are below 0.000002. For every matched Gaussian control information cannot increase under the phase-independent bit channel by conditional score averaging and Jensen. Thus the gap exceeds 0.000096. A known uniform independent recorded phase offset converts this to a pointwise comparison as in PF1237B. No offset is needed for the prior average.

[Exact checks](checks/gap.py) verify the frame polynomial by polarization on real symmetric edge Laplacians and imaginary triangle flows (they span by fixing off-diagonals among the first four vertices for the flows and all off-diagonals for the Laplacians). They also verify the rational bounds in the [receipt](experiments/gap.txt).

## OPEN

This is a lower bound on the gap, not its optimum. The comparison fixes the network, hidden preparation, background independence, calibrated response and ideal downstream counters. It does not imply a detectable gap in 100000 launches, a hard spectral cutoff on the gate, superiority to other networks or a universal uncertainty principle. Next bound the matched optimum tightly enough to evaluate the experimental scale, including losses and phase reference cost.
