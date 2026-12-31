# CLOSED · First visibility versus full efficiency

## Record check

[608-1](../phase-608-dispersive-train/FINAL-MEMO.md) reopens with an interacting layer before dispersive hopping. [216](../phase-216-scattered-stream/FINAL-MEMO.md) bounds scattering costs. [Search limits](bibliography/README.md). General mask size, the top-degree rank obstruction and the taper were selected after design. [Exact check](checks/depth.py) and [receipt](experiments/depth.txt) verify parity cancellations and guard inequalities only.

## ICD1 · PROVED · Conditional sign transport

Take [607](../phase-607-local-gibbs-chain/FINAL-MEMO.md) with |r|<1 and the positive-band train of 608. After heralded addition on sites i,j apply commuting gates exp(iπ n_l n_h) on edges of a finite graph of train sites, then the known hopping of 608. Each gate is a bounded density interaction and the layer generally fails to commute with hopping. No simultaneous interacting Hamiltonian is assumed. The source-off mixture is unchanged by the layer. In the successful single-pair-particle branch of weight q=(1+r^|i−j|)/4 the two paths acquire relative sign

    χ(x)=Π_{l in M}(1−2x_l),

where M is the symmetric difference of the two neighbor sets after deleting i,j and m=|M|. Indeed common occupied neighbors give the same sign, and the mutual edge never sees two particles in this branch. All other sectors remain phase independent. Work in mode ordering with the pair first, undoing hopping in the readout coordinates. Fix a nominal phase and let X be the Pauli observable along the equatorial phase tangent there, realized by the difference of two rotated occupations. It vanishes on the double sector. The commuting score A=Xχ has variance q and derivative of mean q, so attains the full Fisher ceiling q by the [LGC2](../phase-607-local-gibbs-chain/FINAL-MEMO.md) branch bound. It uses m+2 fixed counters and classical multiplication.

For adjacent sites and three consecutive interaction edges centered on that pair, the two exterior bits conditional on vacant endpoints are independent with sign mean r by the chain transition rule. Tracing them out leaves an equatorial qubit with radius r². Pair-only optimal Fisher is q r⁴: its tangent derivative is the anticommutator of the state with r²X divided by two, so effectwise Cauchy–Schwarz gives the upper bound and measuring X with both counts attains it. This pair-only bound does not constrain arbitrary mixed gates.

## ICD2 · PROVED · First visible order

Here k counters mean one fixed joint occupation measurement of k orthonormal modes with all outcome processing allowed. Modes may mix the whole continuum and independent exterior. No interacting decoder or within-shot adaptive choice. Allow classical randomization with known setting. For r=0 every k≤m gives phase-independent data. A pattern effect expands into normally ordered terms with at most k creations and k annihilations. Contract the independent exterior outside pair and mask, leaving terms of at most that order. This contraction is exact by splitting each mode into its finite projection and orthogonal residual, then applying CAR. To contribute phase dependence requires a transfer between i and j and a diagonal mask expectation. This leaves at most k−1 distinct occupation factors in the mask. The uniform average against χ vanishes unless every bit occurs. Conversely one balanced output and all m mask counts suffice to detect phase: the signed single-port count has derivative q/2 at quadrature. Thus m+1 is sharp for first visibility in unrestricted access. In particular at m=2 no two arbitrary gates help, even in any time window.

## ICD3 · PROVED · Full efficiency needs another port

For every |r|<1 no k≤m+1 fixed counters attain q. To prove this, grant the initial classical configuration as side information for an upper bound. Its weights, including success branch selection, do not depend on phase. Conditional on mask and other exterior occupations in the single branch the state is a pure equatorial pair qubit times an independent exterior state. For any fixed remaining configuration contract that exterior in each outcome effect to get pair effects. Write ψ for the conditional qubit and choose phase gauge with derivative χXψ/2, with X along the nominal positive tangent. For an effect E the squared probability derivative divided by probability is at most ⟨Xψ,E Xψ⟩. At zero probability use zero contribution (ordinary pointwise score information). Equality in the sum requires

    E^(1/2) χXψ = s_y E^(1/2) ψ

for each outcome y, with s_y the common real logarithmic derivative. Indeed equality in averaging the scores requires coincident scores on every contributing branch and equality in the real Cauchy–Schwarz bound forces the displayed relation, including zero-probability null terms. A double branch gives s_y=0 whenever that outcome occurs there. Equivalently one may perform the same vector argument in a purification of the exterior before contraction.

Define B as the real score weighted sum of the original pattern projections (zero on null outcomes). In the uncontracted vector argument B maps ψ tensored with the exterior vector to χXψ tensored with it, by summing the orthogonal projections.

Fix a common outside occupation configuration, contracting B outside the pair and mask to an operator C. The conditional equations hold for almost every such configuration simultaneously for every mask pattern and both single and double branches since every finite conditional string has positive probability by strict positivity of the Markov transitions. The independent sea can be purified identically throughout. Thus C annihilates all double vectors, and sends ψ_χ⊗|x⟩ to χ Xψ_χ⊗|x⟩. The two by two single block at x is Hermitian with first column (0,z) in the basis starting with ψ_χ, |z|=1. Hence it is invertible even though its second diagonal element is unknown.

There is a unit vector v in the m+2 modes orthogonal to all k measured gates. B commutes with a(v) and so does C by even exterior contraction. Apply a(v) to any double vector. The mask terms remain doubles, hence C kills the remaining pair single vector too. Invertibility of its diagonal block forces the pair component of v to vanish. For any remaining nonzero mask coefficient take x with just that mask site occupied and compare C a(v) with a(v) C on ψ_−⊗|x⟩. This requires the empty-mask single block to map ψ_− to −Xψ_−. But it maps ψ_+ to Xψ_+, contradicting Hermiticity since ψ_± are orthogonal and |⟨ψ_+,Xψ_−⟩|=1. Fermion ordering signs coincide since the pair number stays one. This rules out attainment, without asserting a uniform gap to the supremum. A preliminary degree-only argument for saturation was discarded because the untested diagonal entry of each block is free.

## ICD4 · PROVED · Smooth finite-window realization for two neighbors

Use [DTR1](../phase-608-dispersive-train/FINAL-MEMO.md) with h=1/4 and g=512, including the two neighbors within the input string. Multiply the four ideal rotated columns V by a real C¹ taper T equal to one on the DTR1 window, zero beyond one extra period per end, using half cosine transitions. Then ‖(1−T)V‖≤ε=1/1024 by DTR1. Polar orthonormalization gives W within 2ε as in DTR3. For every unit combination the baseband derivative L² norm is at most (4π+π/2)/√(1−ε²) by spectral support, taper derivative and the least singular value. This prices RMS bandwidth relative to the lower carrier edge in angular units per period, not a hard cutoff or a capture Hamiltonian.

Changing each occupation costs at most 4ε in operator norm. Telescoping X and two signs costs at most 24ε for A. Its square is just X² and costs at most 8ε by DTR3. The derivative functional has norm q by conditional unitary invariance. Hence the information lower bound is q²(1−24ε)²/(q+8ε). At r=0 this exceeds 0.23 while every two-count record is blind. At r=1/2 it exceeds 0.35 against the independent unrestricted ceiling 0.25. The rounded inequalities follow by cross multiplication in the receipt. Neither prices preparation or unknown interaction calibration.

## OPEN

Can the count hierarchy certify a strict nonclassical witness across settings? A classical hidden sign suffices for the phase modulation at a single setting. Test robustness to detuning from π and simultaneous hopping before claiming hardware feasibility.
