# CLOSED · The same loop can carry vanishing weight

## Record check

[591-1](../phase-591-simultaneous-visibility/FINAL-MEMO.md) reopens for continuous labels and gap-free stability. [Search limits](bibliography/README.md). The test-state penalty, example and constants follow design. No priority claim. A scalar loop means a multiple of the identity, including for algebras with center.

## WLD1 · PROVED · Edge cost without a trace

Use SVI2 with a unital record algebra N on H and M=N'. Each normalized branch vector ξ_i is cyclic for both. Put φ_ij(X)=⟨ξ_i,Xξ_j⟩ on M, T_ij its unique real maximizing contraction, F_ij=φ_ij(T_ij). Then

    ω_ij(X)=φ_ij(T_ij X)

is normal, positive and faithful with mass F_ij. Indeed its norm is its value at I. Differentiating the real part on exp(itA) at zero for self-adjoint A gives reality on A, and for 0≤A≤I the contraction I−A gives positivity. If a positive contraction A has zero value, T_ij(I−A) is another maximizer, so A=0.

For any record-preserving isometric columns V_i as in SVI2 write C_ij=V_i*V_j and ℓ_ij=F_ij−|φ_ij(C_ij)|. Choose |z_ij|=1 with conjugate(z_ij) φ_ij(C_ij) real nonnegative. Then

    D_ij=V_j−z_ij V_i T_ij,     ω_ij(D_ij*D_ij)=2ℓ_ij.

This is expansion using ω_ij(T_ij* C_ij)=φ_ij(C_ij). In particular 0≤D_ij*D_ij≤4I in M. Only normal functionals are used.

## WLD2 · PROVED · A quantitative triangle inequality

Let H₀=T_01 T_12 T_20. Fix a normal state ψ on M. For edges 20,12,01 respectively put B_e=I,T_20,T_12 T_20 and ψ_e(X)=ψ(B_e* X B_e). Define for positive integers m

    p_e(m)=sup_{0≤E≤I in M} [ψ_e(E)−m ω_e(E)],
    Lψ = sup_m [2−2|ψ(H₀)|−12 Σ_e p_e(m)]₊/(6m).

These inputs involve the three individual pair optimizers and binary effect optimizations only. Then every joint repair satisfies

    ℓ_01+ℓ_12+ℓ_20 ≥ Lψ.

Indeed V_0−z_20 z_12 z_01 V_0 H₀ telescopes into D_20, z_20 D_12 T_20 and z_20 z_12 D_01 T_12 T_20. Apply ψ to its squared modulus. The result is at least 2−2|ψ(H₀)| and at most three times the sum of the individual squared seminorms by the operator sum-of-squares inequality. Each is at most 2mℓ_e+4p_e(m) by testing E=D_e*D_e/4. Rearranging proves the bound.

For each edge p_e(m) decreases to zero. Otherwise the nested ultraweakly closed sets of effects with ψ_e(E)−mω_e(E)≥ε for some fixed ε>0 are nonempty for all m. Compactness of the effect interval gives a common member with ω_e(E)=0 and ψ_e(E)≥ε, contradicting faithfulness. Thus for faithful ψ the bound is strictly positive exactly for nonscalar H₀: |ψ(H₀)|=1 would give zero expectation of the squared difference from a scalar phase, forcing equality. No domination by a single finite multiple, trace or spectral gap is assumed. This proof applies in particular to type III records in cyclic separating representations.

## WLD3 · PROVED · Continuous ensemble and two-sided certificate

Take a compact metric label space with Borel probability μ, separable H, and norm-continuous ξ_x satisfying WLD1 throughout. Define J as the infimum of the μ²-average loss over strongly measurable common repairs, allowing separable blank memory. This is a pair-sampled fringe objective, not the probability of one constructive port. Define

    U(a,x,y)=F_xy−|φ_xy(T_ax* T_ay)|.

For labels (0,1,2)=(a,x,y) and any fixed faithful normal ψ,

    (1/3) ∫ Lψ dμ³ ≤ J ≤ ∫ U dμ³.

The lower bound integrates WLD2. For the upper bound each anchor a gives the single admissible family V_x=T_ax, then take the average over anchors. Maximizers vary strongly continuously: φ varies in norm, so every weak-operator cluster point of maximizers is the unique maximizer at the limit by compactness. Weak convergence of unitaries to a unitary implies strong convergence on every vector by expanding squared differences, also for adjoints. The penalties are measurable as suprema of continuous functions over fixed effects (normal states are continuous on bounded strongly converging sequences, by vector-functional approximation). A faithful ψ exists, for example a branch vector state by cyclicity for N.

Consequently J=0 exactly when loops are scalar μ³-almost everywhere. In that case almost every anchor yields zero loss almost everywhere by the scalar loop identity and Fubini. For full support scalarity then holds everywhere by continuity. Nonzero J is forced by a single nonscalar loop on the support. Independent added spectators in a common vector leave J unchanged by the SVI3 compression argument: compress each column's input to the spectator vector, expanding the spectator output in a fixed basis to obtain new measurable columns intertwining N. The converse tensors the old repair with identity.

## WLD4 · PROVED · Loop geometry alone has no positive uniform scale

On [0,1] with uniform measure take positive Hilbert-Schmidt unit matrices S(t) equal to S_0,S_1,S_2 of SVI3 on [0,1/4], [3/8,5/8], [3/4,1] respectively. Join by linear interpolation followed by Hilbert-Schmidt normalization. In the full three-dimensional matrix factor with left record action use branch vectors

    ξ_t = diag(√(1−q), √q S(t)),     0<q<1.

These are invertible and cyclic for both actions. For every pair the product polar unitary is block diagonal with scalar 1 and the polar factor of S(t)S(s), independent of q. Thus the entire field of transports and loops is fixed, including its nonscalar triangles. Identity repair loses at most q on every pair: the common block contributes 1−q, and Tr(S(t)S(s)) is positive, while F≤1.

For a triangle meeting all three plateaus use the normalized trace state on the two-dimensional block of the right factor. It is invariant under all these transports and has loop modulus 4/√17 by SVI3. On each edge ω_e has density on that block with minimum eigenvalue ≥q/10 by the product singular value bound. The WLD2 proof works for any real m>0 separately, so take m=5/q to make every penalty zero. All six orders give the same modulus by cyclic permutation or reversal. The plateaus have combined ordered-triple event probability 6/64. Hence

    59·10⁻⁶ q < J ≤ q.

The [exact check](checks/weight.py) verifies the [lower coefficient](experiments/weight.txt). The trial state in this last bound need not be faithful since the modulus is known explicitly. This family excludes any strictly positive lower bound depending only on the loop field at that field. Even the pair maxima tend uniformly to one. The obstruction to exact simultaneous recovery and the size of experimentally visible loss are distinct questions.

## OPEN

Can a measured collection of record effects certify a lower bound on J without assuming full knowledge of the three pair optimizers? In particular the penalty in WLD2 requires an upper bound on a supremum. Merely sampling effects gives the wrong inequality direction.
