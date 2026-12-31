# CLOSED · Complete compatible records and a mode-depth obstruction

## Record check

[649-1](../phase-649-continuous-pair-risk/FINAL-MEMO.md) reopens with independent amplitudes and correlations. [Search limits](bibliography/README.md). The general k construction, interval and detector budget were chosen during analysis. [Exact checks](checks/record.py), [receipt](experiments/record.txt). Real-state compatibility and the many-body coherence mechanism have known antecedents. No priority claim.

## CCR1 · PROVED · A continuum realization for k compatible counts

Use the [643](../phase-643-filled-sea-diameter/FINAL-MEMO.md) sharp filled sea, time coordinate u in [−1/2,1/2], excitation energy in ℏ/T units. For k≥2 choose local modes

    g_j(u)=√2 cos((2j−1)πu),  j=1,…,k,

extended by zero outside. They are real even orthonormal functions. Their Fourier transforms are real even, so the negative and positive frequency projections each have Gram matrix I/2. Write h_j,p_j for these projections normalized by multiplying by √2. The sea has one h electron in each active block, all p modes empty. Leave all other degrees of freedom in their sea configuration. In each block use the orthonormal basis (h_j+s_j p_j)/√2, s_j=±1, with the plus orbital equal to g_j. Fix increasing block order in all Slater products |s⟩. Superpose with real positive amplitudes:

    ψ(q)=Σ_s √q_s |s⟩,    q_s>0, Σ q_s=1.

All states have fixed charge and exactly one electron per active block. This is a source assumption. It allows coherent superpositions of different numbers of neutral pairs. Counting only the k local g_j identifies the full word: a zero forces the minus orbital in that block. There is no exterior measurement. The global states occupy continuous-frequency orbitals. The accessible family is restricted, not the entire local CAR state space.

The zero extension has square-integrable weak derivative since the pulses vanish at the endpoints. Both normalized projections have frequency RMS (2j−1)π by parity and Plancherel. Mean excitation energy is at most 2Σ_j (2j−1)π b_j, where b_j is the probability of a promotion in block j. Cross-block one-body matrix entries vanish by the one-electron constraints, and H counts particles and holes separately. In particular energy ≤2πk². No hard spectral cutoff is assumed.

## CCR2 · PROVED · Full Fisher matrix, exact inverse and Holevo cost

For nonempty subsets J put χ_J(s)=Π_{j in J}s_j and θ_J=E_q χ_J. Orthogonality gives q_s=2^(−k)(1+Σ θ_J χ_J(s)). Thus the entire open simplex is identifiable with 2^k−1 independent parameters. Its classical Fisher quadratic form is Σ(dq_s)²/q_s. The pure-state derivative has components dq_s/(2√q_s) and zero overlap with ψ, so the quantum Fisher form is identical. Every tangent is measured by the same fixed apparatus. This equality uses the real amplitude promise. Independent unknown basis phases would be invisible to these counts.

The inverse Fisher matrix is V=Cov_q(χ). Indeed each score is a centered function and these 2^k−1 centered contrasts span that space; their pairing with the scores is identity by differentiating the means. The empirical contrasts are unbiased with covariance V/n. For any positive weight W the one-copy Holevo functional has minimum tr(WV): take centered diagonal operators X_J=χ_J−θ_J in the word basis, extended on its complement. They have zero means, local derivative pairing identity and real Gram V. Conversely for any feasible Hermitian operators, project the vectors X_J ψ onto the real span of twice the state derivatives. Their real pairings are fixed to identity by local unbiasedness, so the projected Gram is inverse quantum Fisher V. The remaining real Gram is positive and the imaginary trace-norm penalty is nonnegative. This proves the equality directly, including simultaneous saturation with ordinary counts.

## CCR3 · PROVED · Every smaller plane misses a sign

Restrict q to 2^(−k)(1+z Π s_j). In the h,p basis the vector has only the all-h and all-p components with coefficients (√(1+z)±√(1−z))/2 respectively, by summing characters. Reversing z reverses only their relative sign. The two configurations differ by k promotions. Any operator in a plane of at most k−1 modes is a linear combination of normally ordered words with at most k−1 creators and k−1 annihilators. No such word has a matrix element between the two configurations: in the occupied h subspace it cannot remove k electrons. Equivalently in excitation coordinates it cannot connect vacuum to 2k excitations. This includes arbitrary global mode choices, ancillary implementations of plane POVMs and arbitrary processing of the plane. Choosing a plane on each fresh copy from the past still gives identical transcripts by induction. There is no coherent pooling before the restriction or within-trial access to additional modes.

This establishes a depth threshold for identification on this family. It also makes the smaller-plane Fisher information for z at zero vanish. It is a statement about coherence of k promotions, not an uncertainty-product violation.

## CCR4 · PROVED · Two-port finite risk with false clicks

Take k=2, θ=(x,y,z) for the two means and their product mean, |x|,|y|,|z|≤a=.04. Each probability is ≥.22. For each block b_j=Σ_s(√q_s−√q_flip(j,s))²/4 by the minus projection in the sign basis. Each probability difference is at most a and each sum of square roots is at least √(1−3a), so b_j≤a²/(1−3a). Hence mean live energy <.046 ℏ/T. Here z is a correlation parameter, not necessarily the connected covariance z−xy.

Use N=100000 attempts and scaled risk N E||θhat−θ||². Every single-mode protocol in CCR3 has worst risk ≥Na²=160 by averaging the indistinguishable signs ±a at x=y=0. This grants perfect detection and all attempts live.

For the two-port protocol each ideal bit independently produces a click with probability η_i in [.90,1] on one and f_i in [0,.01] on zero. Rates are unknown constants, common to standards and live, with independent errors across trials and ports given inputs. Spend K=15000 all-one and K all-zero standards to estimate both rates per port by clipped sample means. The remaining n=70000 trials are live. Let G_i=ηhat_i−fhat_i≥g=.89. For reported bit B_i form

    W_i=(2 B_i−ηhat_i−fhat_i)/G_i.

Average W₁,W₂,W₁W₂ and project onto the cube. Conditional on calibration and true sign s_i, the mean is s_i+u_i+v_i s_i where u_i=(η_i−ηhat_i+f_i−fhat_i)/G_i and v_i=(η_i−ηhat_i−f_i+fhat_i)/G_i. Each coefficient has RMS ≤H=.4/(g√K) by clipping and binomial variance. Conditional marginal biases have RMS ≤(1+a)H. Expanding the product gives first-order terms u₁y+v₁z+u₂x+v₂z and second-order terms u₁u₂+v₁u₂x+u₁v₂y+v₁v₂z. Independence of calibration across ports bounds total RMS by 4aH+(1+3a)H².

The conditional second moment of each W_i is at most V₀=(1+.2/g)²+.36/g² since the conditional mean differs from the sign by at most .2/g and click variance ≤.09. The product second moment is bounded by V₀² by conditional independence given both signs. Projection contracts error. Consequently the scaled risk is at most

    N[(2V₀+V₀²)/n + 2(1+a)²H² + (4aH+(1+3a)H²)²] < 14.

The receipt checks constants and the cube vertices. This is an upper bound, not simulated data. The ideal Fisher equality is separate from the noisy risk guarantee. Standards are charged by count, not by energy.

## OPEN

Can the source be prepared with a finite-bandwidth interacting chiral device and verified without trusted phase control? Unknown relative phases break injectivity, and the count distribution alone has a classical simulation. This does not certify a beyond-Wick witness, a reconstruction of arbitrary unknown Pauli partners or all four program gates.
