# CLOSED · Invert the randomized witness before averaging

## Record check

[775](../phase-775-paid-switch-audit/FINAL-MEMO.md) pays for 20000 trusted singles per arm in parallel and 80000 test pairs. Keep signed pilot differences for known positive singles and retain every rotation, private setting and corrected difference on test trials. No extra shots. [Search limits](bibliography/README.md), [check](checks/frame.py), [receipt](experiments/frame.txt). Bounds chosen analytically after design. No priority or experimental claim.

## SFR1 · PROVED · Complete correlation frame

Use the [773](../phase-773-loss-witness/FINAL-MEMO.md) continuum modes and right basis, exact selection and rotations, and stationary isolated PSW1 maps. On joint singles put C_ij=E(σ_i ⊗ σ_j^T), extending the product by zero elsewhere, in XYZ coordinates. This is unnormalized in the full state. Transposition accounts for the conjugate right rotation. Write G=g_A g_B. Pilots identify each signed g by its corrected mean at population level.

Pull back the left axis to a signed coordinate i. After absorbing the CHSH sign the transposed right axis pulls back to the same signed coordinate plus a signed orthogonal coordinate j, divided by √2. Let ε be their relative sign. Indeed the two unrotated axes are Z,X and the right sums are Z±X. Changing x exchanges the leading and secondary axes, with the overall sign corrected by (−1)^(xy). Uniform proper signed permutations and private settings make all twelve ordered triples (i,j,ε) equiprobable. Thus for the PSW1 score

    E(√2 T | i,j,ε)=G(C_ii+ε C_ij).

Averaging over signs recovers every scaled diagonal and differencing recovers every scaled off-diagonal. For nonzero G this identifies the full correlation tensor even for arbitrary exterior occupations. On the promised joint singles sector, signed local averages for known axes also give the two local Bloch vectors divided out by the respective gains (the right sums span by adding and subtracting). Pauli tensor expansion then gives the entire two-qubit density matrix. This inference uses many preparations.

For a continuous family supported on |00⟩,|11⟩ let z=2ρ_{11,00}. Direct Pauli action gives C_XX=C_YY=Re z, C_YX=−C_XY=Im z and C_ZZ=1. In particular (|00⟩+exp(iθ)|11⟩)/√2 has z=exp(iθ). The single-particle reduced density is independent of θ since the determinants differ on both arms. Thus complete labelled laws have singleton phase fibres modulo 2π when G≠0. For the pure circle with rotations erased, local ideal signs are individually fair and their CHSH-corrected correlation is (1+2 cos θ)/(3√2) for each setting by averaging the formula above. This fixes their entire binary law and hence any subsequent fixed electronics law. Conversely the score detects that cosine for nonzero G. The exact fibres then pair θ and −θ.

## SFR2 · CONDITIONAL · Simultaneous finite guarantee

Take independent repeated pure-circle inputs, |g_j|≥.099 and single activities ≤.10. Estimate the sign of G by the product of pilot mean signs with ties arbitrary. Each pilot mean has variance ≤.10/20000 so a wrong product sign costs at most 2(.10)/(20000 × .099²) by Chebyshev. On test trials average the two variables

    X'= (3/2)√2 T 1{i transverse}
    Y'= 3√2 T ε (1{i=Y,j=X}−1{i=X,j=Y}).

Their means are G times cosine and sine by SFR1. Since conditional second score moment is h_A h_B≤.01, the second moments are ≤.03 and .06. Absolute centered bounds are 2.14 and 4.26 since |G|≤.01. For each sample mean the two-sided tail at t is at most 2 exp(−Nt²/(2(v+Bt/3))) for variance v and centered bound B. Indeed the centered exponential series uses absolute moments ≤v B^(k−2) for k≥2 and k!≥2·3^(k−2), giving log moment ≤vλ²/(2(1−λB/3)). Apply Markov with λ=t/(v+Bt/3) to both signs.

At t=.0024 and .0047 respectively both exponents exceed 4.5. Including pilot errors the union risk is below .048. Multiply the mean vector by the estimated sign and return its angle (arbitrary at zero). On success the error disk radius is below .54 times the true vector length. Tangency bounds circular error by arcsin(.54)<.58 radians uniformly on the full circle.

For the simultaneous witness require G positive and cos θ≥.98. Then E T≥.099²(1+2·.98)/(3√2). Repeat PSW2 with this lower mean, retaining its conservative null threshold including ζ=.0005. The receipt bounds the witness power above .989037 and by union bound the probability of both rejection and angular error below .58 above .941037. No independence between estimation and rejection is used. This is unconditional joint success, with no selective coverage assertion. On that short arc a constant guess already meets this angular tolerance. The informative estimation guarantee is the uniform full-circle one. Full-circle witness power has not been established.

## SFR3 · NO-GO · Phase reference

Allow each right pre-rotation to be U* D with D=diag(1,exp(−iδ)). Input θ+δ then produces exactly the same rotated state as θ under U*, including all labelled observations. Pilots bypass this transformation. Up to global phase the operator error is 2|sin(δ/4)| for small δ, so any positive SYA1 tolerance allows a nonzero ambiguity. This rules out exact absolute identification under those errors. Relative phases with a common stable offset remain possible.

Next bound the cost of a trusted phase reference and test uniform simultaneous certification across the circle. The two-rail family does not establish arbitrary packet tomography, a matched hardware advantage or general subalgebra saturation.
