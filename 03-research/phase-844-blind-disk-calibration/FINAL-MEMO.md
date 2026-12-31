# CLOSED · The price of an invisible pilot

## Record check

[843](../phase-843-intrinsic-disk-pilot/FINAL-MEMO.md) IDP4 exposes energy information. Use [836](../phase-836-edge-grating/FINAL-MEMO.md) for the sine bins, [841](../phase-841-private-disk-certificate/FINAL-MEMO.md) for private demodulation and [842](../phase-842-private-source-release/FINAL-MEMO.md) for release. [Priority limitations](bibliography/). The comparison fixes the actual original marginal laws separately for each key. It is stronger than averaging over secret settings.

## BDC1 · PROVED · Exact fibre and a unital obstruction

Within the three-bin span, disjoint energy supports fix the diagonal at (1/4,1/2,1/4). The three position envelopes are one common function times 1, exp(ix), exp(2ix). Equality of their combined density to the incoherent density forces the two nonconstant Fourier coefficients to vanish: the common envelope is nonzero on an open interval and a trigonometric polynomial vanishing there vanishes identically. Thus the corner coherence vanishes and the adjacent coherences sum to zero. The remaining Hermitian matrix is exactly ρ(z) of EDG2. Its outer antisymmetric coupling to the middle has modulus sqrt(2)|z|/4, so positivity by the two-dimensional determinant is precisely |z|≤1 (the uncoupled outer combination has eigenvalue 1/4).

A unital trace-preserving completely positive map cannot increase purity: the positive block matrix with entries ρ²,ρ,ρ,I remains positive under the amplified map, giving Φ(ρ²)≥Φ(ρ)² by Schur complement. But tr ρ(z)²=3/8+|z|²/4. The unique least-pure member is the center. Therefore every such fibre-preserving channel fixes the center and acts on the disk by a real linear map. This includes unitary gates and their mixtures. More generally any centered family has the following ambiguity. Compare z=1 with a common receiver preceded by equal mixing with ρ(0), against z=1/2 with the original receiver. The entire incoming densities agree for each key. Repeating even with adaptive classical settings cannot distinguish them. Worst squared risk over these two worlds is at least 1/16 by the midpoint identity. This excludes uniform self-calibration against unrestricted unknown common response, not tomography with a known receiver.

## BDC2 · PROVED · A finite private dilation and balanced gain

Use independent uniform fourth roots p,q. Rotate the stored electron by diag(1,p,p²), apply the fixed channel

    Φ(X) = (X + tr(X) ρ(1))/2,

then rotate by diag(1,q,q²). Each keyed output is exactly ρ(q(1+pz)/2), in the original fibre. For an affine coding u+vz taking the entire disk into itself, |u|+|v|≤1 by phase alignment. The smaller of pilot and signal magnitudes is therefore at most 1/2, attained here. This is a geometric optimum within that scalar coding class only.

Write ρ(1) as the equal mixture of the two link vectors ψ₁=(|0>+|1>)/sqrt(2), ψ₂=(|1>−|2>)/sqrt(2). Kraus operators are I/sqrt(2) and |ψ_j><k|/2 for j=1,2 and k=0,1,2. Their adjoint squares sum to identity. Stack these seven operators against orthogonal private flags to obtain an isometry. Extend its three columns to a unitary on the one-electron qutrit times a seven-level neutral memory initially pure. This preserves particle number within the fixed sector. A self-adjoint logarithm with eigenangles bounded by π and unit-area sin² envelope over four time units implements each of the two gates and the dilation with peak ≤π/2 and slew ≤π²/8 per operation in 842 units. This prices abstract control norm, not synthesis in local hardware.

There is no external role selector or extra reference electron. The reset branch supplies a known phase standard internally and discards input information. The memory must be isolated and refreshed or replaced on every trial. In fact seven is minimal for this exact channel with a pure initial environment: the six outer-product Kraus operators span maps into a two-dimensional range and I is independent of them. The sum of outer products of their vectorizations has rank seven. Its entries are fixed by the channel on matrix units, and a pure d-dimensional environment gives at most d such vectors. No minimality is claimed for other channels.

## BDC3 · PROVED · One hundred thousand unknown copies

Let Y be the observed complex root report with modulus ≤1. Before each private choice assume a common conditional channel on the disk as in PDC1, with mean b+a w+c conjugate(w) on ρ(w). Require actual key/report laws within conditional TV 1/2000 per trial of this ideal, including errors of the dilation and unintended tags. This is an external premise. Define

    A=2 conjugate(q) Y,     Z=2 conjugate(pq) Y.

Conditional ideal means are a and az. For N=100000 issue only when |mean A|≥0.27, using disk projection of mean Z divided by mean A. In each direction the ideal second moment of conjugate(q)Y for fixed p is at most 1/2: the square of its real projection has a second-harmonic term whose q average vanishes because E[Y²] is affine on the disk and q is uniform on fourth roots. Thus R=Z−zA has directional second moment ≤2 E_p |conjugate(p)−z|²≤4 and complex second moment ≤8. Its modulus is ≤4. TV adds at most 0.004 bias, and at most 0.008 to either second moment. Centered directional magnitude is ≤4.004.

By the conditional Bernstein argument in IDP2, issuing with squared error above 0.01 has probability at most

    8 exp(−N t²/[2(4.008+4.004t/3)]) < 0.04,
    t=0.923·0.027−0.004.

Indeed one of eight directions captures at least 0.923 of the residual modulus. This is a joint probability, not conditional on issue.

For the nominal PSR2–3 contacts with the exact stored gates replacing oscillator dephasing, Re a>0.334 by IDP3. Each A has modulus ≤2, and actual mean bias ≤0.002. The centered average real projection has lower tail at 0.062 bounded by exp(−N·0.062²/8) by the tilted variance bound 4. Thus abstention probability is below 10^(−18). Martingale orthogonality and the predictable bias bound give expected squared loss, scoring abstention by zero reporting, at most

    (sqrt(8.008/N)+0.004)²/0.27² + 10^(−18) < 0.0024.

## BDC4 · PROVED · Marginal comparison and dump failure

Before emission the two marginals are exactly fixed for every key. For the PSR3 excess one-particle benchmark with a missing-mass flag, finite release costs an additional 2η/6000 in TV. Even with the 1/2000 allowance, an ideal marginal-only transcript has zero demodulated gain and actual directional bias below 0.004. The eight-direction range bound gives issue probability ≤8 exp(−N(0.923·0.27−0.004)²/8)<10^(−200). This addresses separate one-particle laws, not a full measurement of the outgoing sea or coherent mode analysis.

If the receiver sees only the distinction between the identity and replacement flags, it can flip the middle level on the identity branch alone after the final rotation. The resulting joint law of that binary flag and the emitted qutrit coincides with the honest law at −z for every key. Thus even a single leaked bit can recreate the role ambiguity of PDC4. This attack needs neither key. It lies outside the conditional TV allowance.

## OPEN

Determine whether other nonunital maps can retain both hidden marginals while reducing the need for a trusted reset or exposure of a branch flag. The preparation of the initial disk, calibration of the dilation and erasure cost are not inferred from the output test. No experimental or priority claim follows.
