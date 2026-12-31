# CLOSED · Finite companions and the cost of a phase reference

## Record check

[651-1](../phase-651-complex-record-recovery/FINAL-MEMO.md) reopens for finite controls on the original two-block code. [Search limits](bibliography/README.md). The three-harmonic cutoff and reference allocation were selected in deriving the bounds. [Exact checks](checks/harmonics.py), [receipt](experiments/harmonics.txt). Priority open.

## FCC1 · PROVED · Sharp finite extension criterion

Keep CRR1–2, with two original g modes. Translate the window to [0,1]. Write e_m=√2 sin(mπu) extended by zero. Then g₁=e₁, g₂=−e₃. Restrict odd companions (odd about the midpoint) to V_N=span of e₂,e₄,…,e_(2N). With D twice the sea projection minus identity, let T have columns the projections of Dg_j onto V_N. We require orthonormal w₁,w₂ in V_N with T*W=αI, α>0. For full rank T, every solution is

    W=αT(T*T)⁻¹+Z,   T*Z=0,   Z*Z=I−α²(T*T)⁻¹.

Thus the last matrix must be positive of rank at most N−2, also sufficient by factoring it into the orthogonal complement. Rank-deficient T is impossible. For N=2 the Gram must be scalar. For N=3 the optimum is α=σ_min(T), the only admissible positive value if singular values differ. Explicitly take a unit null vector of T* times the square root of the nonzero eigenvalue of the last matrix times its unit eigenvector adjoint. This prices the common-overlap construction, not all possible tomography designs.

## FCC2 · PROVED · Window constants and control units

In the convention of Paper 02 Appendix A the compressed D kernel is i/π times principal value 1/(u−v). Up to this common i and the sign of column 2, the row n even and column m=1,3 entry is

    4 [n Si(mπ)+m Si(nπ)] / [π²(m²−n²)],   Si(x)=∫₀ˣ sin(t)/t dt.

Indeed split at u−v=±r. Reflection about the midpoint makes the two contributions add. The integral of sin(nπ(v+r)) sin(mπv) from 0 to 1−r equals [n sin(mπr)+m sin(nπr)]/[π(m²−n²)] by the boundary Wronskian. Normalization supplies the remaining factor two.

The receipt gives row entries scaled by 10¹², ignoring the common phase and column sign. Machin bounds put π within 10⁻²⁰ of the rational used. The integrated sine tail is bounded by the next alternating term after 80 terms, and |Si′|≤1. With n≤6, |Si(x)|≤x and π>3 the induced entry error before rounding is below 10⁻¹⁶. Including flooring, each error is below 2·10⁻¹². The matrix error has norm below 5·10⁻¹² by Frobenius; the exact matrix is a contraction. Thus the Gram operator error is below 10⁻¹⁰. The two-row off-diagonal is nonzero. Three-row determinant tests after shifting by this error give

    .650 < α < .651.

The device design uses the exact singular value, not the lower endpoint. All transverse waveforms (g_j+z w_j)/√2, |z|=1, have zero boundary values and dimensionless squared derivative norm ≤(9+36)π²/2 by Dirichlet orthogonality. Therefore all readouts need at most √(45/2)π/T angular-frequency RMS about zero in the envelope convention. Peak physical envelope derivative is at most π√(2Σ_{n=1}^6 n²)/T^(3/2) by Cauchy–Schwarz on normalized coefficients and the physical T^(−1/2) normalization. The pulse is Lipschitz across the gate edges. Neither quantity is a strict spectral cutoff or a circuit transfer specification.

## FCC3 · PROVED · Phase ambiguity and exact tolerance

Suppose the actual transverse coefficient z in port j is multiplied by exp(iφ_j), with a common offset across X,Y and randomized polarity, fixed throughout the run. Then CRR2 measures the ideal axes on a locally Z-rotated code density. The diagonal unitary multiplies the minus coordinate by exp(−iφ_j) in that representation. All settings in the protocol depend on the state and offsets only through this rotated density, including the diagonal offset of the raw unrandomized observable. Without known coherent references arbitrary offsets give identical records for orthogonal plus-X and minus-X states of one bit after a π shift, so worst squared Hilbert–Schmidt error is at least 1/2.

If residual wrapped offsets are bounded by b per port, 0≤b≤π/2, the largest squared state displacement is 2 sin² b. By convexity it suffices to consider pure states; their unitary expectation lies in an arc's convex hull of angular span ≤2b, hence has modulus ≥cos b. Equal weights on the extreme computational words give equality for two offsets b. Thus a sufficient RMS error budget adds √2 sin b to the statistical RMS. This geometric cost is separate from sampling.

## FCC4 · PROVED · Calibrated finite risk

Keep CRR4's independent detector model with unknown efficiencies ≥.90 and vacuum false-click rates ≤.01. Use 15000 double standards and 15000 empty standards, 10000 coherent reference copies, and 60000 unknown copies. The reference is the known product of logical plus-X eigenstates, which is the original filled configuration |hh⟩ in this encoding. It must share the unknown run's phase convention and port response. Its preparation is trusted.

Use 5000 references per transverse axis simultaneously on both ports. Average the raw sign times its independent random polarity, reversing the Y sign to form the second coordinate. The population vector is (η_j−f_j)α(cos φ_j,sin φ_j): polarity cancels the electronic offset and the Z term. Mean squared Euclidean vector error is ≤2/5000. Normalize to the circle with arbitrary fallback at zero. The chord error d_j is at most twice the original error divided by the true length by the triangle inequality. Thus E d_j²≤8/(5000(.89·.650)²). For one port alone the Hilbert–Schmidt displacement is ≤d_j/√2 by the pure-state formula. Telescoping gives squared displacement ≤d₁²+d₂² even without independent offsets.

Apply CRR4 to the rotated density with α lower bound .650, then undo the estimated rotation. The statistical squared risk is below .005257. Adding the reference RMS by the triangle inequality gives worst squared Hilbert–Schmidt risk **below .029** against the unchanged single-mode lower bound .5 from CRR2 (the references are state independent). These are finite model guarantees. There is no guarantee against phase changes between references and unknown copies, amplitude or basis mismatch, or setting-dependent detector loss.

## OPEN

Derive a causal capture law that realizes these envelopes with bounded coupler slew, imperfect storage and correlated phase drift. The harmonic budget is for the selected modes only. Neither the source nor the hardware has been experimentally validated.
