# CLOSED · Sharp passive gain across neutral directions

## Record check

[646-1](../phase-646-passive-record-criterion/FINAL-MEMO.md) left complex planes open for the specific [645](../phase-645-conditional-counter-gain/FINAL-MEMO.md) source. Here we vary the neutral direction, holding it identical across receivers. [Search limits](bibliography/README.md). Two-mode rigidity and the continuous extension were added after design. [Arithmetic](checks/passive.py), [receipt](experiments/passive.txt). The grid illustrates identities proved below; no source norm is numerically certified.

## PAM1 · PROVED · A sharp comparison problem

Use the sharp chiral sea Ω and local time aperture of [643](../phase-643-filled-sea-diameter/FINAL-MEMO.md). Let Φ be a unit one-electron one-hole vector. In particular its frequencies may be restricted to prescribed nonempty bounded open intervals strictly on the respective sides of zero. Consider the continuous pure family

    ψ(t)=cos(t) Ω + sin(t) Φ.

All states have net charge zero. With bands inside |x|≤B the mean excitation energy is ≤2B sin²(t) in ℏ/T units. Define response as the absolute derivative at zero of an event probability. Write M for the supremum over individual local occupations and M_k for the supremum over k orthogonal local modes fixed before the trial, with arbitrary binary processing of the simultaneous counts. Then for every finite k≥1,

    sup over Φ with M>0 of M_k/M = k.

This also holds if the numerator permits all POVMs on the k-mode subalgebra. For the equal-prior alternatives ψ(±t), every probability difference is exactly sin(2t) times its derivative at zero. Thus the ratio holds at each fixed 0<t<π/2, with no energy or signal change between receivers. This compares contrasts, not Fisher information or success probabilities.

### Upper bound

The local covariance derivative R is the compression of the particle-hole off-diagonal matrix plus adjoint associated with Φ. Indeed the expectation derivative is twice the real sea-to-pair matrix element for self-adjoint observables. Consequently M=||R||. On any finite plane the full density derivative is the Wick derivative in direction R compressed to the plane, by CCG2's Slater rotation argument (the generator here creates Φ rather than Φ/2). Approximation in pair norm justifies arbitrary Φ. This assertion is only first order; the symmetric difference identity above is exact by expansion.

For a unit rank-one covariance increment choose its vector as first mode. In the split into this occupation and all remaining modes, the density derivative is diag(−ρ_rest,+ρ_rest) with zero off-diagonal blocks. To verify, test normally ordered monomials. Without both first indices the determinant derivative vanishes; with both it is the corresponding remaining minor after moving both indices first. Unequal creation and annihilation degrees vanish by charge. Thus the rank-one derivative has half trace norm one even when this direction alone is not physically feasible. By spectral decomposition, every k-plane response is bounded by the trace norm of the compressed R, hence by kM. This includes joint effects since the density derivative is traceless.

### Matching construction

Fix k orthonormal time-window modes u_j with compressed sea covariance 0≤C≤δI. Such a plane exists for every δ>0: modulate any fixed finite orthonormal family by a common positive carrier. Each negative-frequency tail tends to zero by translation, and the sum controls the operator norm. The plane need not admit a real basis.

Restriction to the window of waveforms from either prescribed frequency interval is dense in local L². A vector orthogonal to the range has zero-extended Fourier transform vanishing throughout the interval by continuity, hence identically by entire continuation of the compact-time transform. Thus choose particle packets p_j and occupied packets h_j in the two bands whose time restrictions approximate the same u_j to error ≤r each. A constructive sequence uses nested step-function subspaces dense on each band and least-squares fits to the local targets. Every finite Gram matrix for independent packets is invertible by the converse entire continuation for compact frequency. No packet norm bound is assumed.

Set Ξ=Σ a†(p_j)a(h_j)Ω, Z=||Ξ|| and Φ=Ξ/Z. By the CAR its local derivative is the sum of restricted cross outer products and adjoints divided by Z (using covariance convention or its transpose throughout). For P the target plane projection,

    ||(Z/2) R − P|| ≤ η = k(2r+r²).

This follows by expanding each product before normalization, and η<1 ensures Ξ≠0. In the target plane read the single event that at least one counter clicks. The probability derivative is tr(adj(I−C) R_plane), by differentiation of the vacuum determinant. The adjugate is positive with eigenvalues ≥(1−δ)^(k−1). Thus

    M_k/M ≥ k(1−δ)^(k−1)(1−η)/(1+η).

Let r,δ decrease to zero. The two-counter example δ=1/200 and r=1/800 already certifies existence of a ratio above 1.97018. These are approximation tolerances, not device efficiencies. In this construction the ratio is bought at an absolute cost: for every target rail |R_jj|≤2√δ from the centered count variance, so Z≥(1−η)/√δ and M≤2(1+η)√δ/(1−η). Counting additional rails also costs receiver resources.

## PAM2 · PROVED · Two-counter rigidity

In fact approaching the twofold bound forces vanishing absolute response for **any** such sequence, even with arbitrary joint readout on two modes. Normalize the compressed derivative by M and diagonalize it with entries x,y in [−1,1]. In that basis put c,d for the diagonal occupations of C. The normalized density derivative has diagonal entries

    j−x−y, x−j, y−j, j,    j=xd+yc.

The one-particle off-diagonal derivative vanishes in this basis. Its half trace norm is bounded by |x|+|y|, so convergence to two requires both magnitudes to tend to one. On a converging subsequence with limiting equal signs the limiting half norm is 1+|c+d−1|, and with opposite signs it is 1+|c−d|. Equality forces c and d each to be zero or one in the limit. But |x| M≤2√(c(1−c)) by Cauchy–Schwarz against Φ for the centered occupation. Therefore M tends to zero on every such subsequence and so does M₂ for near-optimal planes. Nonattainment for M>0 follows, including optimization by sequences of planes.

## PAM3 · PROVED · Continuous local readout

Fix a constructed event with derivative m>M, choosing positive sign. For any effect the second derivative of its probability in this family has magnitude ≤2: on the two-state span its oscillating component has frequency two and amplitude at most half the eigenvalue range. Hence on |t|≤a<(m−M)/4 the joint event has slope ≥m−2a>M+2a, whereas all single occupations have absolute slope ≤M+2a. Integration gives strict contrast advantage for every distinct parameter pair in this interval. The event probability is injective there and inversion after clipping an empirical frequency to the image yields mean squared error ≤1/(4n(m−2a)²) on n independent shots. No comparison of optimized statistical risks follows from slope alone. The interval may shrink and calibration is not charged.

## OPEN

This settles existence and the relative supremum across neutral sources. It does not decide PRC2 for the particular low-energy maximizing source of 645, a gain at fixed absolute signal, or hardware feasibility. Quantify resource costs and the absolute Pareto frontier before interpreting any near-twofold contrast as macroscopic.
