# CLOSED · Three contrasts suffice for arbitrary unassisted code probes

## Record check

[267-1](../phase-267-axis-record/FINAL-MEMO.md) reopens with outer coherence. Use [SDF1](../phase-255-disturbance-frontier/FINAL-MEMO.md), [DFE2](../phase-262-late-erasure/FINAL-MEMO.md) and [CAT2](../phase-264-calibration-test/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN.

## OCR1 · PROVED · Exact early lift

Keep AXR1 and add code (|1⟩+iz|2⟩)/√2 with fair sign z, measuring −zY. Write the three signed means as (2P,2Q,K). All tests are on separate heralds. For early erasure at fixed link R the attainable quadruples including J are exactly these:

    M_a real symmetric positive semidefinite of order three, Σ M_a=I,
    (2P,2Q,K)=Σ (d_a M_a01, e_a M_a02, d_a e_a M_a12),
    J=Σ j_a M_a00.

In Pauli order I,X,Y,Z the signs (d,e) are (++,+−,−−,−+), the conjugation signs of X,Z. The weights j are ((1+R)/2,0,0,(1−R)/2). Absorb depolarization into the early channel.

Indeed put P₀=I,P₁=X,P₂=Z. Expand each Kraus column j in the basis σ_a P_j with complex coefficients indexed by Kraus label. Twirl by simultaneous input and output Pauli conjugation with compensating code signs. All contrasts and J survive (Y has sign de). Different a sectors vanish by character orthogonality. Within each sector take the real part of the coefficient Gram, preserving positivity and all tested quantities. Trace preservation gives Σ M_a=I since each cross product factors out P_i P_j. Conversely real Gram factors give exactly these Kraus columns using separate environments for each sector. The maximally mixed signal gives the three displayed terms by X Y Z=iI and Pauli conjugation. Bell overlap gives j by the central Pauli channel on the vacuum pass.

## OCR2 · PROVED · Completeness for setting-wise overlap

Take a late code channel averaged under the same Pauli symmetry and complex conjugation as in DFE1. On code density τ its signal output Bloch vector in X,Z,Y order is

    (2P · 2 Re τ01, 2Q · 2 Re τ02, K · 2 Im τ12).

Indeed distinct code labels carry distinct characters, each off-diagonal pair transforms as just one Pauli, and reality selects the indicated quadrature. The same holds for the symmetrized early lift. The three input factors have Euclidean norm at most one: for a pure vector rephase its zeroth component by i so the factors are up to signs twice the imaginary parts of all pair products with one conjugate. Their norm is twice the cross product norm of real and imaginary parts, bounded by their summed squared lengths. Extend by convexity.

Consequently the maximum output trace distance over unassisted code states equals half the largest absolute contrast difference, attained by a pair probe. In the PMX2 model with independent probability biases per binary setting, overlap for these three probes plus J and bypass is equivalent to overlap for every unassisted code input and binary signal effect plus those same calibrations. Necessity follows by inclusion. For sufficiency symmetrize the matching early receiver, preserving its tested means. Each contrast differs by at most 4ρ, so every binary probability differs by at most 2ρ and midpoint matching works. The signed probes can equally use fixed positive input sign for the symmetrized pair. This is an identification result, not a finite-sample sufficiency claim. No shared bias law, entangled test input or joint signal-reference tomography is covered.

## OCR3 · PROVED · Strict improvement at CAT2

Use the mirrored real polar receiver. In the observed branch let p,q and A,B,C,t be AXR2's weights, flip variances, covariance and determinant square root. Put f=(d−1+2x)/2, g=(e−1+2y)/2 on Pauli errors with probabilities (1−x,0,y,x−y). In the central dilation use amplitudes equal to square roots of these probabilities.

Group outer input columns by the rail after P_j acts. The residual columns in SDF1 then have common basis σ_a applied to that rail with environment label a, and multipliers 2f,2g on central amplitudes, by subtracting the two central gains. Different rails give orthogonal blocks. For respective incoming weights u,v, polar normalization gives multipliers

    [u f+v(B f−C g)/t]/s, [v g+u(A g−C f)/t]/s,
    s=√(Au²+Bv²+2uvt).

This follows by multiplying the weighted pair by the inverse square root of its Gram (for positive two by two H use √H=(H+√det(H) I)/√(tr H+2√det(H))). For a common incoming rail of weight u the X column uses the first multiplier at (u,v), the Z column the second at (v,u). Thus K is ξ times their product averaged with de over errors and with weights u over (p,q),(q,p). Mirroring preserves this observable. The [check](checks/coherent.py) bounds the numerator polynomial in 1/t termwise and denominators upward, obtaining K>.939889.

At ρ=.00516 any matching early link has R≤r=8/17+4ρ. Increase it to r after ensuring nonnegative Bell slope by output Z and compensating code signs, preserving K as well. For a real symmetric dual matrix with diagonal a,b,c and upper entries f,g,h subtract j from its first diagonal and (ud,ve,wde) from the upper entries and their transposes in each sector. If all resulting blocks are positive, pairing with OCR1 yields

    J+2(u·2P+v·2Q+wK) ≤ a+b+c.

The [receipt](experiments/coherent.txt) verifies strict positivity by leading minors and violation even after lowering CAT2's J by 2ρ and all three means by 4ρ, using AXR2 lower bounds. Dual coefficients were explored by log determinant optimization. The initial certificate tuned at .0051 failed a determinant at the larger radius. Raising a by .00012 restores feasibility. Only rational inequalities are used. Thus the axis-only overlap at .0051 disappears. The exact enlarged radius remains OPEN.

## OPEN

Can a coherent reference entangled with the code improve this worst-case separation?
