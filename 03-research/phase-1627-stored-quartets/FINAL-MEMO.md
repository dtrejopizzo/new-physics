# CLOSED · Arbitrary estimator bias and the price of coherent storage
## Record check
[Screen](bibliography/). Reopen [1626 A–B](../phase-1626-train-risk/FINAL-MEMO.md) for its b=4 schedule. The two-disk prior was chosen after an inconclusive five-phase bound. Priority OPEN.

## SQ1627A · PROVED · A direct four-slot measurement
Keep 1626 A, n=25000 trains of b=4, 100000 occupied slots. Each train has its own independent draw z from any law on the two complex unit disks and a hidden independent uniform affine intercept and slope. Estimate M=E[(z⊗z)(z⊗z)*] in squared Frobenius loss on the symmetric square. Known equal power t. Both classes may use arbitrary biased estimates. Keep the chronological passive Slater class of 1625 B with classical interslot history. Grant the other receiver coherent storage of one train after capture and an ideal joint number-conserving measurement. This changes the receiver resource relative to 1626. All comparisons below are for the same source redraw schedule.

First replace the occupied noise register by vacuum. Use the two-dimensional word blocks of [1602 A](../phase-1602-pooled-loading/FINAL-MEMO.md) as disk labels 0,1, with first and second words denoted + and −. Require both electrons to survive in each slot. Probability t⁸, independent of z. Measure the four disk labels i,j,k,l nondestructively, each fair and independent. Conditioned on them the four sign qubits before phase averaging have diagonals 1/2 and upper entries z_label exp(iφ_slot)/2. Retain the two-dimensional subspace spanned by +−−+ and −++−, probability 1/8. These two words have the same affine character. No phase reference is needed for their relative matrix element. On failures emit a zero matrix, counting every slot.

Write p=i+l, q=j+k and m=(1,2,1). In the orthonormal symmetric basis (z₀²,√2 z₀z₁,z₁²), the normalized surviving qubit has upper entry M_pq/(2√(m_p m_q)). An ordered cell p,q is accepted with probability t⁸ m_p m_q/128. For p=q measure the real Pauli quadrature and multiply its sign by m_p. For p<q pool both orientations, swapping sign words for the reversed cell. Choose either quadrature fairly and return 2√(m_p m_q) times the observed sign on the chosen real or imaginary axis, using the sign convention for the upper entry. Fill the adjoint too. Divide each report by its cell probability (twice the ordered probability off diagonal). Each has the correct unconditional expectation for its entries. All projectors act in definite total charge sectors. The sequential description can equally be a direct sum of two-word projectors with the other sectors assigned zero.

Each diagonal cell contributes 128/t⁸ to the second moment. Each unordered off-diagonal cell contributes 512/t⁸ including both entries. Averaging independent reports gives worst risk at most 1920/(nt⁸) before projection. Project onto the Frobenius ball of radius four since ||M||≤4. This gives bounded loss ≤64 and permits biased estimates.

## SQ1627B · PROVED · A four-dimensional physical prior
Restrict only the lower test to z=(1,w), |w|=1. Write a=E w and d=E w². All |a|≤2/5, |d|≤17/25 are simultaneously feasible. Indeed |d−a²|≤1−|a|². For any line through a in unit direction e choose the endpoints of its unit circle chord with probabilities giving mean a. The second centered complex moment is e²(1−|a|²), since the absolute centered second moment is 1−|a|². Mixing two opposite squared directions with suitable probabilities fills the disk. Thus no smooth selection of a microscopic phase density is required.

The diagonal entries of M are (1,2,1), the two adjacent lower entries are √2 a and the far lower entry is d. Distances in the real coordinates θ=(√8 a,√2 d) equal Frobenius distances. Projecting any matrix estimate to these four orthonormal coordinates only decreases loss. Use independent circular densities proportional to (1−|x|²/R²)² on the two coordinate disks of radii √8·2/5 and √2·17/25. The normalized squared radius y has density 3(1−y)², and the squared log gradient is 16y/[R²(1−y)²]. Integration gives 24/R², hence total prior trace J=51675/1156.

Initial attempt: on five equally spaced phases, probabilities are the inverse discrete Fourier transform of (1,a,d,conj d,conj a). A symmetric Dirichlet prior of shape three has trace 91. Indeed the sum of squared gradients of the probabilities in θ is (2/5)(2/8+2/2); the expected negative log Hessian weights these by 2E[1/p_i²]=14·13 from the Beta(3,12) marginal. That bound did not separate at .95. The independent disks improve it.

## SQ1627C · PROVED · A lower bound allowing all biases
Under vacuum and any fixed earlier history the full four-slot conditional likelihood divided by the tracial signal likelihood is exactly 1+⟨S,M⟩ with S the single quartet of [1625 A](../phase-1625-invariant-frame/FINAL-MEMO.md). This follows from phase averaging with distinct indices. Only the two opposite signed patterns survive. Feedback is included by fixing a complete branch before expanding. For each slot the complex score u obeys |u*z|≤1 on the two disks by positivity for every common phase. Hence |⟨S,M⟩|≤1/8 even at the extreme inputs. The derivative in θ is the orthogonal projection of S to the four directions in B. Its conditional Fisher trace is at most
    (8/7) · 9 · (25/32) · t⁸/2048
by the tracial trace bound in 1625 B, since one inverse likelihood factor enters the integral. No least-eigenvalue bound is being substituted for a trace bound. This comparison uses no derivatives of the microscopic chord distribution. The exact four-slot law depends only on M. Conditional scores have mean zero, so traces add even with classical learning across trains.

Project estimates onto the radius-four ball first. For the joint data and prior score G in θ, integration by parts gives E[(estimate_θ−θ)·G]=4 since the prior vanishes at the boundaries. Conditional score centering removes the prior cross term. Cauchy gives the Bayes and hence worst-case risk lower bound
    16 / [J + (8/7)·9·(25/32)·nt⁸/2048].
This does not require any response normalization at zero. Independent randomization and forgotten labels are allowed. Projection cannot increase risk, so the lower bound extends to any original estimate.

Use the entire incoming-register comparison of 1625 C at carrier 1024/T. For every policy the projected loss changes by at most 64·10^−13 in either direction. The same bound applies to the ideal stored measurement. The comparison is before processing and needs no bath reset.

## SQ1627D · NUMERICAL · Enclosures for the fixed schedule
[Exact checks](experiments/local.txt) enumerate the affine patterns and disk cells and propagate the fractions with outward rounding.

| Power | Stored upper | Passive lower |
|---|---:|---:|
| .85 | .281845 | .223993 |
| .90 | .178411 | .184062 |
| .95 | .115764 | .145748 |
| .98 | .090272 | .124849 |

At .95 the guaranteed reduction exceeds 20.5 percent relative to the passive minimax risk. This is a comparison of worst risks, not a statement for each ensemble. At .85 the bounds overlap. At .11 even the zero estimate beats the unprojected upper certificate. The calibrated high-power controls require the large peaks and slew of 1626 E. Storage loss, timing and synthesis of the charge-preserving projectors have not been priced. The comparison neither isolates the effect of storage from the analyzer nor rules out a passive interferometer mixing all retained time bins. The earlier eight-slot comparison with unrestricted bias and no quantum storage remains OPEN. Next test equal storage on both sides. All gates OPEN.
