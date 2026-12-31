# CLOSED · An angular threshold for pairwise orbital memory
## Record check
[Coverage](bibliography/). Reopen [1589 B](../phase-1589-drift-trine/FINAL-MEMO.md). Character averaging, constants and the finite design are local derivations. Priority OPEN.

## DC1590A · PROVED · Threshold and model
Use B independent fresh disk pairs with hidden exogenous mixer trajectory. In each pair the two SO(6) orbital images O₁,O₂ of the unknown SU(4) mixer satisfy

    max_j |θ_j| ≤ α,    spec(O₁ᵀO₂)={exp(±iθ_j): j=1,2,3},    0≤α≤π.

Use independent passive source rotations of fresh copies (classical coordination and feedback allowed), no transmitter reference crossing the mixer, invariant independent spectators and the selectable parity readout of [1588](../phase-1588-preset-reciprocity/FINAL-MEMO.md). Each trial's offset and gain .81≤q≤1 may vary exogenously independent of all hidden choices. No setting error. The minimax squared disk risk R over all allowed trajectories satisfies, for α below α*=arccos(1/√6),

    λ=(6 cos² α−1)/5,
    min(1/8,1/(16 B λ²)) ≤ R ≤ min(1,10400²/(B (.81² λ)²)).

For α≥α* the risk equals one. The angle refers to a specified lift on real exterior-square coordinates. Since opposite matrices act identically on densities, the same conclusions hold if one may choose the closer sign per pair. This is a worst-case threshold. A known large rotation can instead be compensated.

On V, the real symmetric traceless six-by-six matrices, write R(D)X=DXDᵀ. Its normalized trace is

    χ(D)=[((tr D)²+tr(D²))/2−1]/20
         =[2(Σ c_j)²+2Σ c_j²−4]/20,    c_j=cos θ_j.

The trace on the symmetric square is the sum of eigenvalue products over unordered indices including repeats, then remove the invariant scalar. For α≤α* every cosine is positive and the expression increases in each, giving the exact minimum λ at three equal angles. At equality χ vanishes.

## DC1590B · PROVED · Finite private averaging
For a common private rotation G inserted after the two prescribed source frames but before their mixers we require E[R(G)ᵀ X R(G)]=tr(X)I/20 for every endomorphism X of V. This is achieved without continuous randomness. Take G=S₁ H S₂ with independent uniform orientation-preserving signed permutations S_i. Set H=I with probability 1/16 and otherwise take the block diagonal normalized Walsh matrices of orders four and two, flipping a row if necessary for positive determinant.

Indeed signed permutation averaging makes X scalar separately on the traceless diagonal (dimension five) and off-diagonal (dimension fifteen). Even sign characters distinguish all off-diagonal lines and permutations act transitively on them. On the diagonal, extend by zero on constants and use that commuting with permutations gives equal diagonal and equal off-diagonal entries. Between these two averages the trace overlap of the diagonal projector with its H conjugate is Σ H_ij⁴−1: the diagonal-to-diagonal matrix has entries H_ij² and the constant line contributes one. The two overlaps are 5 and 1, giving mean 5/4. Thus the averaged diagonal projector has eigenvalues (5/4)/5 and (5−5/4)/15, both 1/4. Linearity gives the claim. All these rotations lift by [1581 A](../phase-1581-orbital-visibility/FINAL-MEMO.md). This enlarges the preparation alphabet beyond the three base frames. It requires one common random rotation per pair, not a measured mixer trajectory.

## DC1590C · PROVED · Uniform recovery
Use the source frames and detector-plane sign statistic Y=30σ(bit₁−1/2)(bit₂−1/2) of 1589 B, |Y|=7.5. Choose a self pair uniformly with total probability 1/5 and a distinct trine edge uniformly with total probability 4/5. For each choice the detector averaging extracts the tensor inner product, canceling both offsets. Averaging G by B with X=R(O₁ᵀO₂) multiplies the ideal unit-gain Gram entry by Q_i=q₁q₂χ(O₁ᵀO₂). This scalar does not depend on the selected edge and is at least .81² λ. Independence from the exogenous trajectory matters here.

Estimate Q_i by (512/3)(5/4)Y with positive sign for self and negative otherwise. Estimate W_i by zero for self and (5/2)n_e Y for edge e. These have the desired expectations by 1589 A and bounds 1600 and 18.75 in norm. The target averages satisfy 32W=Q f(z), f(z)=z+conjugate(z)²/4. Clip the sample mean gain to [.81²λ,1]. The root mean square error of the ratio 32 What/Qhat is at most

    (32·18.75+1.25·1600)/(√B .81² λ),

by conditional independence, |f|≤1.25 and the triangle inequality. Minimize distance to f over the closed disk. The inverse bound of 1589 A costs a factor four including the residual. Use zero when this bound exceeds one. This is a rate certificate with a large constant, not a useful 100000-shot guarantee. At most two source and two detector presets are needed per pair, with the stored-control assumptions of 1582 C.

## DC1590D · PROVED · Matching obstruction even with classical feedback
Draw a fresh Haar O₁ per pair. Set O₂=O₁ D where D is an independent uniform conjugate of the equal-angle rotation at min(α,α*). Put λ=0 above threshold. By 1581 A the conjugate average of R(D) is λI. For any fixed two preparation rotations let S,T be the two input densities minus I/6 after their respective controls. The averaged pair density is

    I₃₆/36 + λ ⟨S,T⟩ K/20,    K=Σ_j E_j ⊗ E_j,

for a Frobenius orthonormal basis of V. This follows by averaging D first and using the second moment in 1581 A on O₁. The first moments vanish. The identity holds separately for each fixed branch of a classical feedback tree: freeze the selected rotations on that branch and evaluate its positive outcome functional on the pair density. This is valid because inputs are fresh, with no signal returned to the preparation stage. Allow any joint output measurement within a pair and classical history between pairs. With continuous outcomes the same inequalities integrate against the branch POVM. At λ=0 every branch is independent of z and the opposite-unit-point lower bound gives risk one.

For opposite real disk points ±r, r≤1/2, both tensors have squared norm ≤5/96 by 1581 A. The difference of their two inner products is at most 4r/√384 by expanding the opposite signs and retaining only pilot-signal cross terms. The symmetric matrix projector gives K=(swap+|Ω⟩⟨Ω|)/2−I/6 with Ω=Σ e_j⊗e_j (unnormalized), hence norm 10/3. Each averaged pair density is at least (1/36−5/576)I=11I/576. Their difference has norm at most 4λr/(6√384), less than 2λr times that floor. Thus every conditional outcome law differs from its partner by at most 2λr times the partner pointwise. The conditional KL is bounded by chi-square ≤4λ²r² via log x≤x−1. Summing over pairs yields ≤4Bλ²r². Choose r=min(1/2,1/√(8Bλ²)). Total variation is at most 1/2 by grouping the positive difference event and using the Bernoulli curvature bound of 1585 B. Integrating squared loss against common probability mass gives risk at least r²/2. Averaging over admissible trajectories lower bounds worst deterministic risk. Combining both directions, consistency for a sequence of subcritical caps holds exactly when Bλ² diverges.

## DC1590E · NUMERICAL · Checks and limits
[Exact controls](checks/local.py) verify trace formulas, mixing weights and constants. [Output](experiments/local.txt). The arbitrary path model excludes a shared calibration beam, correlations with source settings, and extra coherent input ancillas. Next determine if the same obstruction and upper rate survive when only the original three fixed preparations are allowed. All gates OPEN.
