# CLOSED · A sharp audit without calibrated detector axes

## Record check

[936](../phase-936-orbital-side-information/) assumes trusted Pauli measurements. [935](../phase-935-localized-monitor-echo/) requires a midpoint test because terminal data can be misleading. Here the trusted resources are varied explicitly. [Search](bibliography/), [control](checks/audit.py), [receipt](experiments/audit.txt). The weights and numerical thresholds were chosen in analysis.

## BAXR1 · NO-GO · A physical tensor factor cannot be inferred from phase controls alone

Keep the [932](../phase-932-correlated-monitor-contrast/) encoding and cosine score. Put C=√η/(2√2). Assume trusted local phase shifts diagonal in the physical rails, arbitrary unknown local analyzers and unrestricted orbital multiplicities. Even exhaustive statistics of this kind cannot certify S_rail>0 for the physical rails.

On each side encode |j⟩ as |j⟩|f_j⟩ with orthogonal orbital labels. This isometry intertwines every diagonal rail gate. Encode G this way. Lift every unknown analyzer by conjugating with the isometry and complete arbitrarily on the orthogonal complement. The code is local to each group, so even local Bell settings and all phase scans have the same outcome probabilities. For sequential instruments lift each Kraus operator and preserve the code, adding a trace-preserving completion on its complement. Yet tracing out the labels dephases G to I/4, with S_rail=0. The complete score remains C since the isometry has a left inverse on its range. Smooth orthogonal finite-energy orbital labels suffice. In particular an abstract entangled logical pair does not identify entanglement of the specified physical rails.

## BAXR2 · PROVED · A fixed uncalibrated detector suffices with trusted preprocessing

Allow trusted local rail rotations acting as identity on all hidden systems, private choices independent of preparation and no setting leakage except through the rotated state. Use one fixed arbitrary binary score observable D, a self-adjoint contraction on the two rails and all hidden systems, including any detector memory already correlated with the input. A product of two local reported signs suffices; the bound even permits joint readout. No discarded events. The common preparation is before all these choices. The independent pilot and uniform phases of the score task are as in 936, with the hidden systems unaffected by encoding.

Choose one of A=X⊗Z, B=Z⊗X, J=Y⊗Y with probabilities 1/4,1/4,1/2. Apply local rotations R with R* ZZ R equal to the chosen operator. Next apply independent uniform local Paulis P,Q and multiply the reported sign by the product of their conjugation signs on Z. All choices are made inside the trusted controller, not supplied to the detector. Expanding D in the two-qubit Pauli basis shows that the signed average conjugation selects exactly ZZ⊗K where K=Tr_rails[(ZZ⊗I)D]/4. Indeed the four local conjugation characters are orthogonal. The average is a contraction by the triangle inequality, so K is a self-adjoint contraction. The expected corrected sign is therefore

    m = ⟨W⊗K⟩,     W=(A+B+2J)/4.

Here AB=BA=J. On the joint eigenspaces (++,+−,−+,−−), W has values (1,−1/2,−1/2,0). Thus

    |W| = I/2 + (A+B)/4,
    |m| ≤ ⟨|W|⟩ = 1/2 + (⟨A⟩+⟨B⟩)/4.

The inequality holds for arbitrary hidden dimension by the spectral projections of W. By the fixed graph receiver of [933](../phase-933-quadratic-rail-collision/) and the universal upper bound of 936,

    S_rail ≥ C max(0, 2|m|−1),
    S_full−S_rail ≤ C min(1, 2−2|m|).

These are bounds on optimal scores for the specified physical subsystems. They do not say the unknown detector implements the optimal angle measurement. Since any separable rail reduction has ⟨A⟩+⟨B⟩≤1, |m|>3/4 certifies entanglement of that reduction within the trusted-control model. This is not a device-independent Bell test.

## BAXR3 · PROVED · Sharpness and the missing third setting

For any m in [1/2,1], mix G with probability m and Z⊗Z applied to G otherwise. Store an orthogonal orbital flag. Take D=ZZ ignoring the flag. The two branches have W values 1 and 0. The rail contrasts are real and equal to 2m−1 with blind marginals, so 932 gives exactly the lower score. Flag-controlled correction restores C. For 0≤m<1/2 use the equal mixture and D=2m ZZ. Negative m follows by reversing the output sign. Hence neither bound can improve using this one statistic. The separability threshold is also sharp: mix the A,B joint eigenstates (++,+−) equally, giving (I+A)/4, separable in local X,Z bases. Let a flag select the sign of ZZ to match W. Then m=3/4.

If only A and B are queried by this signed procedure, the equal mixture of ++ and −− with a local flag controlling the detector sign gives both corrected means one, yet the rail-only score is zero. The third setting tests the product of the two stabilizers, which cannot acquire the same sign flip. This counterexample concerns these two means, not every possible protocol with two settings.

## BAXR4 · PROVED · Paid statistical version

For 20000 independent audit preparations, suppose systematic mean errors in the signed statistic are bounded by 0.008. For example, an actual preprocessing channel producing a trace distance ≤0.004 from its intended state on every branch, including hidden systems, suffices by contraction. With empirical signed mean at least 0.97 the ideal m is at least 0.922 except on a one-sided failure event of probability ≤exp(−16), by the bounded-score argument of 933 with deviation 0.04. Then S_rail≥0.844 C and additional orbital access can increase the score by at most 0.156 C. The audit can replace 20000 preparations in 935. Its soundness needs no calibrated detector axes, but it cannot force a bad detector to pass. These are prospective thresholds. The earlier 935 dispersion estimate on a prescribed envelope is not a uniform control guarantee for arbitrary hidden orbital states.

Next quantify what trust in spatially localized rotations can be obtained from independent tests of orbital support. Leakage of the private setting or a gate-dependent detector is outside the proof.
