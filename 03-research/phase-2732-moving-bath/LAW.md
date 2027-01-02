# A moving bath defeats marginal coherence
## Record check
[Screen](bibliography/), [LD2731](../phase-2731-labelled-drift/LAW.md), [SC2724](../phase-2724-sector-calibration/LAW.md). Reopen 2731-6. Vary blocking before the private label, not in response to it.

## MB2732A · CONDITIONAL · Contract
Keep the delayed square and two captured modes per input. In each round the latent occupation F may change within SC2724A. It is shared by two conditionally independent accepted preparations of the same label. Both undergo the same hidden phase rotation. No timing, herald, bath or phase side record. The label is either the target or a known standard, never a target and standard in the same pair. Count N accepted additions. LD2731's marginal harmonic is now conditional on the past before seeing the fresh latent bath.

## MB2732B · PROVED · Polynomial structure
Use white occupations F=1−l with vacancy l in [0.4,0.7]. For H=P*U as in LD2731C and incident density ρ, set D=HρH. The selected covariance is (1−l)I+lD. The double probability is (1−l)²+(1−l)l tr D by averaging pure rank-one updates. The single block is covariance minus double probability times identity, and vacuum is fixed by normalization. Thus all diagonal entries are polynomials of degree at most two in l. The only coherence is the single-block entry lD₁₂, multiplied by a unit phase.

Take the LD2731C reflected pair 0.08u ±0.04v. Since H(v·σ)H=det(H)v·σ, both D matrices have the same diagonals and equal off-diagonal modulus: their planar vectors are a common component along u and opposite perpendicular components. This remains true for the actual finite truncation.

## MB2732C · NO-GO · Identical output with positive marginal harmonic
Use four vacancies (16,19,25,28)/40. Let a=(3325,−5600,4256,−1900)/81 and S=sum |a_i|=5027/27. The weights evaluate cubics at zero by Lagrange interpolation. Choose i independently each round with probability |a_i|/S. Given i draw φ with density (1+sign(a_i) cos φ)/(2π). Use perfect gains and no label offsets. The conditional first harmonic is sign(a_i)/2 and second harmonic zero. The marginal first harmonic is 1/(2S)=27/10054>0.

In the two-input product state, entries of harmonic order one contain l times a diagonal polynomial of degree at most two. Averaging annihilates each by interpolation. Order two vanishes by phase averaging. Order zero depends only on diagonals and squared coherence modulus, identical under reflection. Thus even the complete captured pair densities coincide after the channel. Independent resampling preserves equality through adaptive choices of same-label standards and arbitrary downstream quantum processing. The worst squared error is at least 0.04² by the midpoint identity, for all N. This is a sufficient counterexample at small positive marginal floor, not a threshold for larger floors or mixed-label pairs.

## MB2732D · PROVED · Uniform response slope
For recovery strengthen the channel condition: given past and current F, the mean ηg exp(iφ) is real and at least γ>0 in known axes before any label shift. Allow offsets bounded by δ as in LD2731. Baseline channel randomness and F cannot depend on the fresh private label. Use signed port differences as in PC2729B. Before detector gain the response f_F(x) has derivative within 0.001 of lI on the whole square, now l=1−∫F|f|². Indeed for a unit planar direction the density derivative B has trace norm one and trace zero. With A,d as in SC2724C, |d'|≤4e and ||ABA*−l²B||₁≤10e+25e². The derivative of AρA*/d differs from lB by at most (10e+25e²+4le+4e)/(l−4e), using tr R≤1 for the quotient term. The background is constant in x. Pauli duality gives the assertion. Therefore every such response is strongly monotone with coefficient 0.399.

## MB2732E · PROVED · Paid feedback
Permit trusted incident standards at arbitrary points of the square. At round k choose by independent fair coin the target or the current estimate x_k as standard, starting at zero. Multiply the signed port vector by +2 on targets and −2 on standards to obtain Z_k, of norm squared at most eight. Before offsets its conditional mean is the bath average of the corresponding response difference times conditional gain. Thus with κ=0.399γ,

    (x_k−θ)·E[Z_k | past] ≤ −κ||x_k−θ||² + 4δ||x_k−θ||.

The last term bounds two phase chord errors on vectors of norm ≤2. Project x_k+2Z_k/[κ(k+2)] onto the square. For k starting at one and mean squared error R_k before update, Young's inequality yields

    R_{k+1} ≤ (1−2/(k+2))R_k + 32δ²/[κ²(k+2)] + 32/[κ²(k+2)²].

Induction gives R_k≤16δ²/κ²+32/[κ²(k+1)] since the constant part cancels and 1/(k+2)²≤1/[(k+1)(k+2)]. Both labels cost two accepted additions. No stationarity across rounds or knowledge of F is used.

## MB2732F · PROVED · Sharp order under alignment
The lower experiments in LD2731D–E have real conditional baseline harmonic γ for γ≤1/4, or one above that range, and a fixed white bath. Their indistinguishability and angle simulation hold also with arbitrary adaptive standards: at any common history the prescribed standard has the same law in both worlds. Thus minimax squared error with aligned response is Θ(min{1,(1/N+δ²)/γ²}). C proves marginal coherence alone cannot replace alignment under bath drift. The upper protocol changes the standard menu. No impossibility for all adaptive hardware, thermal-only baths or within-pair references follows.

## MB2732G · NUMERICAL · Arithmetic
[Checks](checks/) verify all moment cancellations, slope margin and induction constants. B–F DERIVED, physical drift prior and priority open.
