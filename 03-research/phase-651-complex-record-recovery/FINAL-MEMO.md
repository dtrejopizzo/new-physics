# CLOSED · Reconstructing complex amplitudes with k resettable counters

## Record check

[650-1](../phase-650-complete-compatible-record/FINAL-MEMO.md) reopens with unknown phases. [Search limits](bibliography/README.md). The original two-mode bound, carrier redesign and noisy allocation were added during analysis. [Exact arithmetic](checks/complex.py), [receipt](experiments/complex.txt). No priority claim.

## CRR1 · PROVED · A local companion for each code bit

Use CCR1's sharp chiral sea and its k real even local gates g_j, normalized on I=[−1/2,1/2]. Allow any density matrix ρ on the one-electron-per-block code, including arbitrary complex amplitudes; the orthogonal modes retain their sea state. Write F for the global negative frequency projection, Q for restriction to I and D=2F−1. The logical orbitals are g_j (plus) and d_j=Dg_j (minus). The latter are odd, generally nonlocal. Let T map the jth coordinate to Qd_j.

The compressed sign QDQ on the interval is unitarily equivalent to multiplication by tanh(πs) by the [Paper 02](../../04-papers/02-optimal-capture-modes/main.tex) Appendix A logarithmic coordinate x=log((1+2u)/(1−2u)) followed by unitary Fourier transform. In particular T is injective. For any 0<α<σ_min(T), choose orthonormal local odd w_j such that ⟨d_i,w_j⟩=αδ_ij. Indeed the columns of αT(T* T)⁻¹ have Gram α²(T* T)⁻¹<I. Add columns in its infinite-dimensional odd orthogonal complement with the missing Gram matrix. Even smooth compactly supported choices exist: project T first into sufficiently large nested spans of smooth odd test functions dense in the odd space. The finite Gram converges in norm, and dimension at least 2k leaves room for padding within the span. This existence proof does not bound derivative cost.

Write w_j=αd_j+√(1−α²)r_j. The residuals are orthonormal odd orbitals orthogonal to all active blocks. Their sea covariance is I/2 because D reverses parity. The sea factors across the active complement since F preserves the active span. On the residuals its gauge-invariant quasifree restriction therefore gives independent fair occupations (all minors factor). This statement is about the bath alone, without a Wick assumption on ρ.

## CRR2 · PROVED · Measurement, inverse and minimal depth

In the ordered plus/minus basis write X,Y,Z for the Pauli matrices with Z positive on plus. For Z count g_j and report twice the click minus one. For X or Y count (g_j+z w_j)/√2 where z=τ or iτ respectively and τ is an independent fair sign. The ideal conditional sign observable on the logical block is

    (1−α²) Z/2 + τα P,     P=X or Y.

Indeed the number expectation for w is α² n_d+(1−α²)/2 after residual averaging, and the off-diagonal coefficient is attenuated by α. The phase convention uses the usual column projector onto (1,i)/√2 for positive Y. Multiplying the readout by τ/α removes the Z offset on averaging. One gate per block is selected before the shot. All selected modes are orthogonal and their counts commute. Each effect is even on its block plus residual; averaging over the product residual and compressing to one electron per block therefore gives tensor-product effects even for entangled ρ.

Choose axes independently and uniformly. For any Pauli string of weight j, on an axis match on its support multiply the corrected signs there by 3^j (one overall factor), otherwise return zero. Its mean is the string expectation. Pauli inversion reconstructs ρ; the only pure-vector ambiguity is global phase. Compatibility holds within each shot. The complete schedule uses different settings on fresh copies, not a single common sharp measurement of X,Y,Z.

Conversely let H and P denote the all-h and all-p determinants of CCR1. The orthogonal vectors (H±iP)/√2 have identical uniform original count probabilities. Every restriction to fewer than k arbitrary one-particle modes loses their cross term by the excitation-degree argument of CCR3. Even arbitrary adaptive sequences of such restrictions on fresh copies have identical transcripts. Thus k is necessary in this class. Squared Hilbert–Schmidt minimax risk for any smaller-plane receiver is at least 1/2 by the midpoint identity for two states at squared distance two.

## CRR3 · PROVED · Conditioning for the original and redesigned gates

For normalized v in the g span let Uv(x)=√(du/dx)v(u). Then

    ||QDv||² = 1−∫ sech²(πs)|Fourier(Uv)(s)|²ds ≥1−||Uv||₁²/π².

For all k, ||Uv||₁=∫_I |v(u)|/√(.25−u²) du ≤π√(2k). Consequently spectral mass in |s|≤1/(4πk) is at most 1/2 by the pointwise Fourier bound. Thus σ_min(T)≥tanh(1/(4k))/√2.

For the original k=2 gates a stronger bound is available. Split at distance 1/16 from either endpoint. The interior contribution to ||Uv||₁ is at most √(2 log 15) by Cauchy–Schwarz. At distance r from either boundary |v|≤π√20 r by differentiating the two gates. The two tails contribute at most (4/3)π√20 (1/16)^(3/2)/√(15/16). The receipt shows the squared sum below 3π²/4. Hence α=.5 works for the unchanged source.

For a distinct higher-bandwidth design replace every gate by √2 cos(2πm u) g_j with m=12k. These are still orthonormal by cosine product orthogonality and balanced by parity. For a unit original combination v, ||v′||≤(2k−1)π. Each of its two carrier shifts has wrong-frequency norm at most (2k−1)/(2m) by the second moment. Applying D differs from replacing the shifts by their respective signs by at most 2√2(2k−1)/(2m), since the sign difference is two. The ideal signed sum is window supported. Thus leakage squared is at most 1/18 by this triangle bound. In fact the two wrong tails lie on disjoint frequency half-lines, so the squared error is at most 4((2k−1)/(2m))²≤1/36<1/32. The preliminary choice m=8k only guaranteed 1/16 by this method, insufficient to certify α=.98. The arithmetic uses the weaker 1/32. This is a change of source orbitals, not a free improvement for CCR1. The new gates have finite weak derivative and the pair energy argument of CCR1 applies with the increased RMS frequencies.

## CRR4 · PROVED · Calibration and finite risk

Use CCR4's independent conditional click model, η_i in [.90,1] on occupied and f_i in [0,.01] on empty, shared across all settings and standards. Spend K=15000 shots each on all-one and all-zero standards, clip each empirical rate to its interval, and use n=70000 fresh live trials. Substitute the corrected sign (2B−ηhat−fhat)/(ηhat−fhat) for the raw sign above, with B the recorded bit. Assume trusted mode and α synthesis. Conditional on calibration, an ideal sign observable O is replaced in expectation by (1+v)O+uI with v,u as in CCR4, each of RMS ≤.4/(.89√K). Random polarity removes u for transverse axes. Thus the conditional effective Pauli operator differs from the target in operator norm with RMS ≤ε=.8/(.89√K). These errors are independent across ports. Expanding tensor products gives RMS bias ≤(1+ε)^j−1 for a weight-j string. The absolute corrected sign including polarity scaling is bounded by W=1.1/(.89α). The axis match has probability 3^(−j), so per-shot second moment is ≤(3W²)^j.

Project linear inversion onto the density matrices in Hilbert–Schmidt norm. By Pauli orthogonality and projection contraction the mean squared Hilbert–Schmidt error is at most

    2^(−k) Σ_{j=1}^k binom(k,j) 3^j [(3W²)^j/n + ((1+ε)^j−1)²].

For k=2 this is below .011768 on the original gates and .001408 on the redesign. These are worst-case upper bounds, not observed errors. The lower bound .5 applies even to perfect single-mode measurements. Recovery at charged calibration cost does not imply full quantum Fisher saturation for complex states.

## OPEN

Price the companion bandwidth and errors in routing, phases and α. Establish attainable multiparameter precision beyond real amplitudes. The code and exterior sea are promised; generic interacting Pauli reconstruction remains open.
