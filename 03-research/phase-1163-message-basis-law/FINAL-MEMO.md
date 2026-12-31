# CLOSED · A communication law for a hidden complex amplitude

## Record check

Reopen [1162-1](../phase-1162-one-way-disk-optimum/FINAL-MEMO.md). The [1161 global network](../phase-1161-crossed-passive-disk/FINAL-MEMO.md) physically mixes the banks and is outside this theorem. [Checks](checks/) and [screen](bibliography/). Priority unresolved throughout.

## MBL1163A · PROVED · Arbitrary local measurements

Use [1160A](../phase-1160-traceless-disk-source/FINAL-MEMO.md), D≥2, M=D²−1, and the independent vacuum transmission p of 1162. Alice completes her measurement and sends one of m symbols to choose Bob's measurement. Both full classical records are then available for inference. Allow local ancillas and shared classical randomness but no shared entangled ancilla, return message, cross-bank operation or quantum memory between copies. Grant transmission flags since only double arrivals matter. At x=0 the Fisher trace divided by the unrestricted single-copy optimum 4p²t² is at most

    R_m = c/(a+bc),     c=min(1,m/(D+1)).

Condition on shared randomness. Refine Alice to rank-one rows (h,z) on head and tail, retaining the original message. Refine Bob for each message to rows √w ⟨y| with unit y and Σ w yy*=I. Refinement can only increase Fisher information by Cauchy–Schwarz. Sums also denote integrals using trace densities and spectral refinement. Put T=Σ z_j U_j/√M using row coefficients. Then T is traceless, and squared Hilbert–Schmidt norm is D||z||²/M. Each joint outcome has logical diagonals and squared off-diagonal modulus

    d=w|h|²/D,    e=w||T* y||²/D,    |f|²=d r,    r=w|⟨y,Ty⟩|²/D ≤ e.

These follow by applying the rows to H,V and averaging over the register. In particular Σd=Σe=1. For each fixed message, Alice's tail rows form a subframe with frame operator ≤I. Hence at each y the sum of |⟨y,Ty⟩|² over its Alice rows is ≤(D−1)/M by Parseval in the full Weyl basis applied to yy*, removing the identity coefficient. Bob's weights sum to D, so Σr≤c.

The normalized trace is Σ dr/(ad+be) ≤ Σ dr/(ad+br) ≤ c/(a+bc). Indeed on positive d use Jensen with weights d and increasing concave function u/(a+bu) at u=r/d. Zero d contributes nothing. This bound includes arbitrary simultaneous local measurements at m=1.

## MBL1163B · PROVED · Geometry forced by exact saturation

With m=D+1 the unrestricted trace is attained if and only if D+1 pairwise mutually unbiased orthonormal bases exist in dimension D, meaning all cross squared overlaps equal 1/D.

Necessity. Trace equality forces Σr=1, hence r=e almost everywhere. For each message, almost every Bob vector y is consequently an eigenvector of T* for almost every corresponding Alice row. It is also an eigenvector of T since the integral of ||Ty||²−|⟨y,Ty⟩|² against Bob weights equals that for T* by the frame identity, hence vanishes. Simultaneously impose these conditions on a finite spanning list from the essential span of the T matrices (one can choose a basis from the full-measure good set). Bob's good vectors span by completeness. Two such vectors with different eigenvalue tuples must be orthogonal by the adjoint identity. Orthonormalizing within tuple classes thus makes every T diagonal in one basis per message.

Identify the tail row space unitarily with traceless matrices by scaling T by √(M/D). The positive frame operators of the message groups sum to identity on dimension M. Each is ≤I and supported on the corresponding traceless diagonal subspace of dimension D−1. Since (D+1)(D−1)=M, each must be the full orthogonal projector there, and these projectors are mutually orthogonal (test the sum on each range). The inner product of two centered basis projectors from different groups is |⟨y,y'⟩|²−1/D, proving necessity. Randomization cannot restore equality unless almost every component attains it.

## MBL1163C · PROVED · Achievability and continuous risk

Given m≤D+1 mutually unbiased bases, take in each the D−1 traceless diagonal unitaries with entries exp(2πi k j/D), j=0,…,D−1 and k=1,…,D−1. They are orthogonal within and across groups by the geometric sum and centered-projector calculation. Change Alice's tail basis accordingly using the unitary identification above. For each of the L=m(D−1) selected coordinates j and fourth root τ use the row

    h₀/(2√L) + τ z_j/2

on Alice input (h₀,z). Count other tail coordinates separately. This is an isometry by phase summation. Send only the basis index, using any existing symbol on unused rows. Bob measures that basis. The selected logical row ratio is √c τλ with unit eigenvalue λ. Thus r=e=cd there, all head weight is selected, and Jensen is tight. This proves sufficiency in B and isotropic attainment in A. For m>D+1 one can ignore surplus symbols when a complete set exists. One basis always works. For prime D a complete set follows by grouping shift-clock powers into the D+1 lines through zero over integers modulo D. Each line gives D−1 commuting orthogonal traceless unitaries by the Weyl relation, so simultaneous diagonalization gives full traceless diagonal spaces, mutually orthogonal as required. No assertion of existence in every dimension is needed.

Report Z=conj(τλ) on selected coincidences and zero otherwise. As in 1162, summing four phases gives E Z=p²t√c x and E|Z|²=p²(a+bc). Projection of the rescaled sample mean therefore has worst disk risk ≤1/(Np²t²R_m). The shrinking-square integration in 1162C applies with the Fisher term multiplied by R_m since the probability domination there holds for every chosen protocol. Thus the asymptotic minimax constant is exactly 1/(p²t²R_m) whenever the construction applies, even allowing classical adaptation between trials.

## MBL1163D · PROVED · Six-mode separation

For D=2, a=3/4 and p=1/2 the alphabet sizes 1,2,3 give exact trace fractions 2/5, 8/11, 1. Three messages are necessary and sufficient for saturation. A single bit is insufficient. These are fractions at the disk center, not success probabilities.

At N=100000 take the same aperture as 1162D. The no-message lower bound from 1162C with h=1/10, R₁=2/5 and its residual correction exceeds 0.000370. The three-message upper is below 0.000214. In the latter case a projective implementation can use the six Alice/Bob input modes plus empty extensions for the row isometry. Readout calibration is assumed. The bounds compare full disk risks with matched source and capture but differing allowed classical control.

## Next decision · OPEN

Does a strictly positive gap survive arbitrary fixed global passive mixing, where the product-row argument fails? Determine whether the saturation obstruction admits a quantitative stability version. Hardware and independent priority remain open.
