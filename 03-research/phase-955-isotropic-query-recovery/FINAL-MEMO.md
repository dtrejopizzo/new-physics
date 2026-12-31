# CLOSED · Isotropic basis queries in dimension d

## Record check

[954-1](../phase-954-weighted-recovery-frontier/FINAL-MEMO.md) used the central angle of two signs. Here the [953 common channel](../phase-953-general-modular-recovery/FINAL-MEMO.md) is retained but the spectral test is different. [Design](DESIGN.md), [metadata](bibliography/). Priority and independent review of the upstream proof remain open.

## IQR1 · PROVED · Sharp law

Let the trusted system have finite dimension d≥2 and tracial marginal. Fix a faithful normal memory marginal on M across a family, with unital accessible von Neumann algebra N ⊂ M. For a finite list of orthonormal bases j with positive weights w_j summing to one, write P_ja for their rank-one projections and D_ja=P_ja−I/d. Require the following identity on the real Hilbert space of traceless Hermitian matrices with inner product Tr(HK):

    Σ_ja w_j |D_ja)(D_ja| = I_space/(d+1).

A query announces j and the holder of N guesses the trusted outcome with a d-outcome POVM. Let P be the optimal weighted success for a given state, and t=(dP−1)/(d−1). For families with t≥u, 0≤u≤1, put

    n=d²,   p=(1+(n−1)u)/n,   q=(1−u)/n,
    G_d(u)=p^(3/2)+(n−1)q^(3/2).

The infimum over instances of the best common worst-case squared fidelity for recovering the full joint state from the restricted one by acting on memory alone equals G_d(u)². One channel certifies the lower bound simultaneously for all such designs. The optimal guessing measurements may depend on the state. Recovery does not receive the actual measurement outcome or consume a measured copy.

## IQR2 · PROVED · Second moment without a joint angle

Choose optimal guessing effects M_ja in N, which exist by ultraweak compactness of finite POVMs and normality. The score operator

    S = d/(d−1) Σ_ja w_j D_ja tensor M_ja

has signal mean t and spectrum in [−1/(d−1),1] because each basis success effect is a direct sum of effects. Its reference mean for the product ω of trusted trace and fixed memory is zero.

Let H_l be a trace-orthonormal traceless Hermitian basis. Put C_ja=M_ja−I/d and B_l=Σ_ja w_j Tr(H_l D_ja) C_ja. The score equals d/(d−1) Σ_l H_l tensor B_l since each centered basis sums to zero. For every vector v the scalar coefficient matrix with entries √w_j Tr(H_l D_ja) has squared operator norm 1/(d+1) by the assumed identity. Applying it to the vector list √w_j C_ja v gives

    Σ_l B_l² ≤ (1/(d+1)) Σ_ja w_j C_ja² ≤ (d−1)/(d(d+1)) I.

The second inequality uses Σ_a M_ja²≤I. Taking normalized trusted trace of S² therefore gives at most I/(d²−1). No commutation among different guessing measurements is assumed.

## IQR3 · PROVED · Cubic bound and equality test

Let v=1/(n−1). The reference score distribution Q has mean zero, second moment at most v and support below or at one. Compare it to Q₀ on (1,−v) with masses (1/n,1−1/n). For g(s)=(a+bs)_+³ with b≥0,

    ∫ g dQ ≤ ∫ g dQ₀.

Indeed the quadratic matching g and its derivative at −v and g at one has leading coefficient

    ∫₀¹ (1−r) g''(−v+r(1+v)) dr ≥ 0.

It majorizes g to the left of one since the corresponding Taylor remainder quotient at s uses s+v in place of 1+v and g'' is nondecreasing. The two moment constraints give the claim.

Pauli domination generalizes to ρ≤nω by averaging the d² phase and shift conjugates on the trusted factor. The shifts cycle the diagonal and the phases kill off-diagonals. Thus GMR1 and the measurement comparison in GMR2 give root fidelity at least (1/d) Σ_i Q_i (P_i/Q_i)^(3/2) for every finite spectral partition, with P_i the signal masses. Use the scalar tangent

    x^(3/2) ≥ (3/2)x y − (1/2)(y_+)³

at x=P_i/(n Q_i), y=a+b s_i. Choose the affine function taking values √p at one and √q at −v. On refining spectral steps in norm the bound becomes

    f ≥ (3/2)(a+bt) − (n/2) ∫ g dQ
      ≥ (3/2)(a+bu) − (n/2) ∫ g dQ₀ = G_d(u).

The last equality uses p−(n−1)vq=u. In particular, for u>0 saturation requires t=u and maximal second moment since b>0 and the majorant has positive quadratic coefficient. It also requires Q supported on {−v,1} because the majorant is strict elsewhere below one (g'' strictly increases near one). These necessary conditions concern the certificate channel. They are not a full classification of optimal families.

## IQR4 · PROVED · Converse with no binary promise

Take a visible d-level memory and a uniform hidden classical slot. Assign a maximally entangled basis to the slots in proportions p,q,...,q, including all permutations. Use the basis obtained by applying the d² phase and shift unitaries on one half of the standard maximally entangled vector Φ. Orthogonality follows by trace orthogonality. Put Φ first. Every memory marginal is the same faithful product, and every restriction is

    u |Φ〉〈Φ| + (1−u) I/n.

For every basis the conditional visible states are the conjugate basis projectors mixed with uniform noise. The conjugate measurement achieves u+(1−u)/d, optimal since the noise component is independent. The normalized bias is exactly u.

For rational u the slot counts are exact. For any common channel the output is fixed across permutations. Test each output slot against its target projector. Averaging root affinity over permutations and using Cauchy–Schwarz over slots bounds worst root fidelity above by Σ_i p_i √r_i where p_i are the assigned proportions and r is the output Bell diagonal after ignoring slots. It equals a doubly stochastic matrix times the vector of proportions. Columns sum to one by trace preservation, rows by completeness and the fact that each maximally entangled test gives expectation Tr Λ(I)/d=1 on I tensor Λ(I) for the reduced output channel Λ. Thus Σ_i √p_i r_i ≤ Σ_i p_i^(3/2) by rearrangement. Cauchy–Schwarz as in CRF3 gives the upper bound G_d(u). Approximate irrational u from above. The endpoints are rational. Appending a fixed faithful type III spectator on both sides preserves the converse by simulation and discarding.

## IQR5 · PROVED · Geometry and limits

For each basis Σ_a |D_ja)(D_ja| is the orthogonal projection onto its traceless diagonal space, by taking diagonal entries. For d+1 pairwise mutually unbiased bases these spaces are orthogonal since Tr(P_ja P_kb)=1/d across bases. Their dimensions sum to d²−1, so equal weights satisfy the identity. In dimension two the condition is exactly Σ_j w_j n_j n_j^T=I/3 for unit Bloch directions. This includes equally likely X,Y,Z and the four equally weighted tetrahedral directions (even signs of (±1,±1,±1)/√3). At u=0 the squared value is 1/d² and at one it is one.

For a general basis ensemble replace 1/(d+1) in IQR2 by the largest frame eigenvalue κ. Then v=κ/(d−1) is a valid second moment bound. The same proof gives root fidelity at least

    [P_*^(3/2)/√r + (1−P_*)^(3/2)/√(1−r)]/d,
    r=v/(1+v),    P_*=(u+v)/(1+v).

Indeed choose tangent values √(P_*/(nr)) and √((1−P_*)/(n(1−r))) at 1 and −v. The isotropic converse still gives an upper bound G_d(u) but need not match. Next determine what additional geometric data are needed for anisotropic multi-query sharpness. These results assume a fixed known memory and do not provide a physical tomography protocol.
