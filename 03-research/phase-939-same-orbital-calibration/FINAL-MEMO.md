# CLOSED · Calibrate outcomes on the source environment

## Record check

[938](../phase-938-spatial-rotation-audit/) cannot certify a common frame from coverage. [936](../phase-936-orbital-side-information/) needs two rail correlations. Unlike [376](../phase-376-swapped-calibration/), this test allows an arbitrary quantum environment, including correlations with the detector. [Search](bibliography/), [check](checks/transfer.py), [receipt](experiments/transfer.txt). Prospective thresholds.

## SOAX1 · PROVED · Transfer on a von Neumann algebra

Let the accessible physical register be M_d and the hidden algebra any von Neumann algebra H. Let ρ be a normal state on M_d tensor H with marginal ω on H. A target binary observable has negative projection P on the register, 0<rank P<d. Its actual negative effect F in the combined algebra is arbitrary, 0≤F≤I. Write Q=I−P and omit identity tensor factors. The genuine and reported negative probabilities are q₀=ρ(P), q=ρ(F). A trusted replacement discards the register and prepares a uniformly chosen vector from an orthonormal eigenbasis of P without disturbing ω. Send no label to the detector. With normalized matrix trace tr, the calibration disagreement probability is

    p=(tr ⊗ ω)(P(I−F)P + QFQ).

Put r=max(rank P,rank Q). Then

    |√q₀−√q| ≤ √(dr p).

The same bound holds for complementary probabilities. It requires neither a trace on H nor a gap or a product source. Realize F as the compression to the first coordinate of the projection with blocks F, √(F(I−F)), √(F(I−F)), I−F. Denote it by E and extend P diagonally to both coordinates. In the extended state supported on the first coordinate, the triangle inequality for the state seminorm bounds the left side by the norm of P−E. Its square is the expectation of L=P(I−F)P+QFQ by multiplying the blocks.

For each positive block supported on k register basis elements the expectation is at most k times that of its diagonal pinching: in a vector representation sum the k vectors obtained by applying the block square root to the corresponding basis projections of the state vector, then apply Cauchy–Schwarz. Each positive diagonal entry |i⟩⟨i|⊗L_ii is bounded above by I⊗L_ii. Adding the two blocks gives ρ(L)≤rd p. If instead a reference marginal ν is prepared and ω≤κν as positive functionals, multiply the squared bound by κ. If trace distance between the two normal states is at most δ (supremum over effects), replace p by p+δ because the normalized partial trace of L is an effect.

This dependence is sharp for the single-projection inequality. Take the larger sign space to be P, choose H=M_r and a maximally entangled unit vector ψ on P and H, and F=P−|ψ⟩⟨ψ| on the composite. Then q₀=1, q=0, ω=I/r and p=1/(dr). For every smaller p add an orthogonal classical flag with a perfect detector and a source in Q on the additional branch, mixing in the preceding example with weight dr p. The same equality holds. Interchange outcomes for a larger Q. This does not assert joint saturation for incompatible settings.

## SOAX2 · PROVED · What the preparation must preserve

The replacement is a trusted local trace-and-prepare channel. On the abstract two-rail system a swap with an independently prepared pair of rail qubits followed by isolating the discarded qubits implements it exactly. The swap acts only on the rail labels. Swapping entire electrons including their orbital states need not work. For the source and calibration branches the same effect must apply for each given setting. It may differ between settings. The private replacement flag, supplied eigenvalues and the discarded qubits must remain inaccessible to the measuring system.

Without marginal coverage take orthogonal flags for calibration and data. Let F=P on the calibration flag and F=0 on the other. Every calibration test passes and the detector reports only positive outcomes even on a fully mixed physical register. The latter has zero rail score. The same attack works with the correct marginal if the branch label leaks. Thus independent trusted control has been moved to a specific preparation channel; it has not been eliminated.

## SOAX3 · PROVED · Two-setting orbital audit

Use the physical A=X⊗Z and B=Z⊗X of 936 with equal setting probabilities, chosen independently for both kinds of trial. In a calibration trial reset both rail labels to independent uniformly random local eigenstates of the two specified Paulis and compare the product sign. This supplies an eigenbasis of the target projection, with d=4,r=2. On an unmodified trial record the reported negative frequency. The direct-sum triangle inequality over the settings gives for the three corresponding average probabilities

    √q₀ ≤ √q + √(8p).

Thus the ideal mean of the two correlations is 1−2q₀. By OSAU3,

    S_rail/C ≥ max(0,1−2(√q+√(8p))²),
    (S_full−S_rail)/C ≤ min(1,2(√q+√(8p))²).

C=√η/(2√2) for η>0 and the independent pilot and phase model of 932. This also certifies an entangled rail reduction when the lower bound exceeds 1/2 by the separable correlation inequality. The apparent difference from the two-setting obstruction of 937 is explained by extra trusted input probes. It is not a Bell test or certification of an arbitrary later decoder.

## SOAX4 · PROVED · Paid schedule

Take 20000 independent replacement trials, 20000 independent unmodified sign trials and reserve 60000 angle trials. Use identical independent preparations and a private random split. Require at most 3 calibration disagreements and at most 20 reported negative signs. Count failures to report as adverse. More precisely use the same fixed binary fallback on both branches for missing outputs, then count a missing trial against its threshold regardless of this fallback. The threshold events can only shrink. No observed outcomes are claimed.

By the binomial lower-tail calculation of [938](../phase-938-spatial-rotation-audit/), the probability of passing while p≥0.0012 or q≥0.003 is at most 512 exp(−21)+3^20 exp(−40)<10^(−6). Otherwise √q+√(8p)<0.153. Hence a pass certifies S_rail>0.953 C, and additional orbital access can improve the score by less than 0.047 C, with the stated false-certification bound. This is relative to the universal optimum, not a measured success probability. The 60000 angle outcomes are not used for this assurance. For perfect target effects and the exact graph state both checks pass deterministically.

Open: realize or certify the replacement with a physical reference in the same orbital environment. Quantify the tradeoff between correlated preparation error and setting leakage. The fixed computational tensor factor and trusted local probe axes remain essential assumptions.
