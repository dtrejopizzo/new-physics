# Optimal decoding on any two-mode plane and a failure of the opposite-port bound

> **2026-12-30 correction** [ED–EG](DISK-RISK.md). Multiply scaled traces by 2/3 to obtain Fisher information. DY is in physical units. DZ reports scaled trace. Historical replay outputs retain their original units.

## Record check
[Design](DESIGN.md), [screen](bibliography/), [DW–DX](TWO-OUTPUTS.md), [DT](FREE-FLAGS.md). The two-site counterexample and the switch on unequal bits were chosen after the determinant calculation. [Exact replay](checks/plane_readout.py), [output](experiments/plane_readout.txt). Priority OPEN.

## AP1827DY · PROVED · Elimination of the decoder
Use the disk experiment of DW. After the reference bits select any fixed two-dimensional retained partner subspace and grant an arbitrary POVM on its two-mode Fock space. At a specified regular point the optimal weighted Fisher trace is attained by a passive change of basis and both number counts. This is a pointwise assertion and the basis can depend on the point.

Let M and P be as in DW, and set t₂=P, t₀=1−Tr M+P, t₁=Tr M−2P. Gauge invariance makes the state block diagonal in particle number. In the single sector it is M−PI up to the common transpose convention, since a double contributes one occupation to each orbital. Write the normalized single sector as (I+b·σ)/2. Assume positive sector probabilities and |b|<1. For any positive semidefinite parameter weight W the optimum is

    Σ_k (∇t_k)ᵀ W ∇t_k / t_k
    + t₁ max_{|n|=1} nᵀ(Db) W (Db)ᵀn / [1−(b·n)²],

where Db has parameter derivatives as columns. Number refinement cannot reduce information by conditional expectation of scores. Number and within-sector scores are orthogonal by conditional centering. An effect of the single-sector POVM has form c(I+n·σ), |n|≤1, with Σc=1 and Σcn=0 (or integrals using half the trace measure). If the displayed maximum is λ, its conditional information contribution is at most cλ(1−b·n) by homogeneity and division by 1+b·n. Summation proves the bound. The two antipodal rank-one projectors at a maximizing axis attain it. A unitary on the two modes realizes any such basis and leaves the zero and double sectors distinguishable.

### Center functional
At θ=0 put d=Σ |det U_i|², t=p²(1−d), z=q²−p²d, u=p−t, g=∇Tr M. Define a real 3 by 2 matrix H by expanding each derivative of M as g_j I/2 + H_{:j}·σ. The unrestricted trace for W=I is

    Φ = ||g||² [p²/t + q²/z + (1−2p)²/(2u)] + 2 λ_max(H Hᵀ)/u.

Indeed ∇P=pg and the normalized single Bloch derivative is H/u. For both n=16 designs of DT every local retained partner block has largest eigenvalue 7/8. Thus U_i U_i* ≤ (7/8)I, so |det U_i|² ≤ (7/16) Tr(U_i* U_i) and d≤7/8. All denominators stay positive and the center single sector is maximally mixed.

For any fixed flagged components of the frame the derivatives g,H are fixed, as all other partner sites are insensitive. Only d can vary. The expression is convex in d by the reciprocals of positive affine functions. Consequently one need test only the minimum and maximum attainable d for those components, even if the attainable set has gaps. Both exist by compactness for any feasible components. The maximum over full frames exists as well. For two adaptive references DV reduces optimization to site trees by retaining the random seed. The resulting exact variational law takes the maximum over first sites, then the bit average of the maximum over distinct second sites, then the conditional second-bit average of max Φ. In this statement a fresh output plane is allowed for each flag path. It does not allow changing the plane after seeing the first partner bit.

## AP1827DZ · NO-GO · The restricted Jensen bound need not survive
Use original A at n=16 with flags 0 and 8. Keep the same pair throughout. In the opposite-port class of DX, the single-port trace for this pair is at most 7/16 by DP, so DX's Jensen proof gives two-port trace at most 28/39. The following single plane already gives 35/48 > 28/39.

Let K be the partner retention projection and set V_j=K v_j/√(10/16), G_j=K g_j/√(14/16). For j=0,8 these four vectors are orthonormal by the even-odd frequency cancellation. Count

    r=(V₀+exp(iφ)G₀)/√2,    s=(V₈+exp(iφ)G₈)/√2.

For each site k the local determinant is zero. To verify, use the Fourier kernel K_v(k,j)=Σ_{a=6}^{15} exp(2πia(k−j)/16)/16 and the analogous g kernel on 2,…,15. Apart from a common factor the Fourier coefficient at index l of the determinant is

    Σ_{a+b=l mod 16} [ (−1)^b − (−1)^a ]

on these two frequency sets. All sixteen integer sums vanish in the replay. Thus d=0. The compressed M is diagonal throughout the disk, since on each flagged site only one of r,s has nonzero amplitude and the unflagged part contributes no derivative. DW gives P=M₁₁ M₂₂. The two bits are conditionally independent, each with slope along the same chosen quadrature and signed magnitude (p/q)√L times its respective centered flag, L=35/64. Averaging their Fisher traces gives 2pL/q=35/48. Randomizing φ between perpendicular axes makes the trace isotropic. The same phase on both modes is essential to the determinant calculation.

### A stronger switched example
For equal bits keep this plane. For unequal bits use the normalized V_j,G_j at the occupied flag in a balanced splitter. Its determinant cost is 619/1120, since Parseval gives Σ_l c_l²/(16³L) with c_l the unsigned number of frequency pairs above. Thus the attained trace is

    4p²L + 4pqL/(1+pd/q) = 33733/45980.

This strictly improves the fixed plane. Equal flags exploit a change in total occupation, exactly the first term in DY, while the switched branch uses only contrast. Neither example beats DX's upper bound for freely chosen sites or its achieved B value. The unrestricted A versus B comparison and the global J question remain open.
