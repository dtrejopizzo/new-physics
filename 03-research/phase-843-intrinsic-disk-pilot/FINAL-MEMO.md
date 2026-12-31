# CLOSED · No reference role, with explicit costs in source trust

## Record check

[821](../phase-821-same-source/FINAL-MEMO.md) uses field orientations. [841](../phase-841-private-disk-certificate/FINAL-MEMO.md) alternates references and unknowns. [842](../phase-842-private-source-release/FINAL-MEMO.md) prices common emission. Here one fixed population imbalance supplies both harmonics on every shot. [Priority limits](bibliography/). Thresholds and trust budget chosen analytically after design.

## IDP1 · PROVED · One source and two coded moments

Prepare only the unknown [836](../phase-836-edge-grating/FINAL-MEMO.md) disk state ρ(z) in three isolated levels. On each trial select independent private p uniform on fourth roots and q uniform on eighth roots. Apply diag(1,p,p²), then a real rotation in the ordered plane b=(|0>−|2>)/sqrt(2), |1>, with rows (c,s),(−s,c), c=21/25 and s=sqrt(1−c²), leaving d=(|0>+|2>)/sqrt(2) fixed. Finish with diag(1,q,q²). These are finite controls: for each unitary take the self-adjoint principal phase generator with eigenangles in (−π,π], using the sign appropriate to exp(−iH), times a unit-area sin² envelope of duration four. Each generator has peak at most π/2 and derivative at most π²/8 in the units of 842. The three gates add twelve time units before release. This assumes arbitrary coherent hopping in the source and isolates all classical drives.

Write w=pz. Before the real rotation the b,1 coherence is Re(w)/(2 sqrt(2)), the d,1 coherence is −i Im(w)/(2 sqrt(2)), and populations in b,1,d are 1/4,1/2,1/4. After rotation these coherences correspond to replacing w by

    u = k + m pz + n conjugate(pz),
    k = cs/sqrt(2),   m=(2c²−1+c)/2,   n=(2c²−1−c)/2.

Indeed b,1 gains cs/4 and its real part scales by 2c²−1, while d,1 scales by c. This assertion concerns adjacent coherences only. The new 0,2 coherence has absolute value at most sqrt(s⁴/64+s²/8)<0.20 from the rotated b population and b,d coherence. The final q multiplies lower adjacent entries by q and the second lower diagonal by q².

For any common conditional channel with bounded complex report |Y|≤1, denote by a the coefficient of z in the unrotated disk mean b₀+a z+a' conjugate(z). The channel and coefficients can depend on prior history. Linearity and the q average give E[conjugate(q)Y | p,past]=a u. Thus define per-shot scores

    A=conjugate(q)Y/k,    Z=conjugate(pq)Y/m.

Their conditional means are a and az. No reference input is selected or discarded. In particular the known diagonal populations are a structural assumption, not data estimated by these scores.

## IDP2 · PROVED · Finite-shot issue rule

Assume fresh states and a common conditional channel before the private draw as in PDC2. Allow deviations of the actual joint key/report law from that ideal in conditional total variation at most 1/20000 per trial. This stricter trust budget is not implied by PSR1. At N=100000 issue the disk projection of mean Z divided by mean A only if |mean A|≥0.305.

For any complex direction of modulus one, the ideal second moment of the real projection of conjugate(q)Y conditional on p and history is at most 0.60. Expand the real square as half the squared modulus plus half the real part of the phased square. The surviving second harmonic of E[Y²] is bounded by the modulus of the 2,0 coherence: the first moment operator for Y² is a contraction by POVM dilation, and only one matrix entry survives eighth-root averaging. This proves the bound even when the channel uses quantum memory independent of current keys.

Consequently the residual Z−zA has modulus at most 1/m+1/k<4.72 and ideal directional second moment ≤0.60(1/m²+1/k²)<7.34 by averaging p. Actual directional bias is at most 0.000472 and variance below 7.35 by the TV budget. Centered magnitude is below 4.73. For centered real increments bounded by B with conditional variance ≤V the upper tail of their average at t is bounded by exp(−Nt²/[2(V+Bt/3)]): expand the conditional exponential, use j!≥2·3^(j−2) for j≥2 and bound absolute moments by V B^(j−2), then iterate at λ=t/(V+Bt/3).

Issuing with squared error above 0.01 forces residual mean modulus above 0.0305. One of eight directions captures at least cos(π/8)>0.923 of this. Taking t=0.923·0.0305−0.000472, V=7.35, B=4.73 gives joint false-issue probability below 0.05 after the eight-direction union bound. This is not conditional coverage given issue.

## IDP3 · PROVED · Power for the nominal release and receiver

Use PSR2–3 with ideal source gates replacing the oscillator, so there is no oscillator dephasing. The unrotated nominal real gain is at least 0.85²(0.5−2(0.018+1/6000))>0.334. Each A has modulus below 3.11. TV reduces the real gain by at most 0.000311. For the real projection take centered bound 6.22 and variance 5.82 from 0.60/k² plus the TV correction. The preceding tail bound at t=0.334−0.000311−0.305 gives abstention probability below 0.001. The ideal complex residual second moment is bounded by 1/m²+1/k²; with TV it stays below 12.25. Martingale orthogonality and the predictable bias bound give worst expected squared error, scoring abstention by zero reporting, at most

    (sqrt(12.25/100000)+0.000472)²/0.305² + 0.001 < 0.0026.

## IDP4 · NO-GO · What the selector removal does not buy

The rotation changes the middle population to s²/4+c²/2−sc Re(pz)/sqrt(2). An energy measurement with subsequent key disclosure can therefore estimate the unknown quadratures. The original equal-marginal comparison does not transfer. Even for timing, the pilot produces adjacent coherence, so an issue is not evidence against all marginal readouts.

If the first key leaks, a receiver can apply the conjugated sign reversal when it also knows the postrotation frame: with both keys and gate U it can apply U diag(1,−1,1) U* before the common release, exchanging z and −z. In fact the first key commutes with the sign reversal, so the final key and access to the rotated source suffice. Thus external role selection is removed but control isolation remains essential. OPEN · Find a population-derived calibration preserving both marginal laws or prove a resource obstruction. No hardware or priority determination.
