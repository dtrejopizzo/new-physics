# CLOSED · Learning the downstream basis at changes of rank

## Record check

[787](../phase-787-harmonic-information/FINAL-MEMO.md) HIN2 optimizes a known downstream measurement. HIN3 learns only a specified finite classical menu. Here keep a fixed finite number of upstream programs but optimize over all downstream POVMs without knowing the output densities. [Search limits](bibliography/README.md), [checks](checks/readout.py), [receipt](experiments/readout.txt). The fixed two-copy comparison was developed during analysis. No hardware or priority claim.

## AHR1 · PROVED · No uniform blind single-copy record

Take an unknown qubit basis with rank-one dark projection P. Put m=eP+(1−e)(I−P), x=e(2P−I), y=0 for 0<e<1/2. The family m+x cos θ is positive even at the dark endpoint. HIN2 gives B=e/(1−e).

Fix any POVM independent of P, allowing a random basis label as part of the record. For finite effects refine spectrally to weights w times pure projectors. Refinement cannot decrease harmonic energy by weighted Cauchy–Schwarz. For general outcomes use the trace measure (total mass two), take the positive trace-one matrix density entrywise and apply the same pointwise bound. For uniform P the overlap t with each pure projector is uniform on [0,1] by uniform Bloch height. The expected energy is bounded by

    2 e² ∫₀¹ (2t−1)² / [e t+(1−e)(1−t)] dt
    ≤ 2 e² log((1−e)/e)/(1−2e).

Thus for some P the retained fraction tends to zero. Even a finite library of M predetermined POVMs with an oracle selecting the best loses uniformity, since the expected maximum is at most M times this bound. The estimate also holds if designs depend on e. It concerns independent single-copy readout without changing the available bases in response to observations. It is not an obstruction for a calibrated programmable analyzer.

## AHR2 · PROVED · Paid adaptive compression of the midpoint

Assume the HIN2 finite-output experiment, a fixed finite upstream menu, maximum dimension d and independent stationary repeated preparations. The unknown program outputs have midpoint m and harmonics x,y. Known relative shifts, common twirling, equal-endpoint pilots, and arbitrary downstream projective bases are available. Classical flags can be treated as orthogonal blocks with independent bases if coherences across flags are forbidden: apply the construction to each subnormalized block, recording its flag. The following constants may depend on dimension and menu size, never on the smallest eigenvalue.

Use a fixed fraction of N attempts to learn bases from m for all programs. Uniform quarter shifts of equal-endpoint pilots with the shift forgotten produce m. For one program, at each of at most d stages let Q be the complement of the vectors already chosen. In any basis of Q estimate A=QmQ directly, without dividing by its trace. Estimate diagonal probabilities and real and imaginary off-diagonals by projectors onto the two balanced sums with relative phases 0 or π/2, using the signed difference of the two outcomes divided by two for each coherence. Count the complement as zero. Choose a top unit eigenvector u of the estimated Hermitian matrix and remove it. Use fresh samples for each stage. All estimates use at least c_d N attempts per setting for large enough N, absorbing the menu size into the constant.

Write a=Tr A. Each scalar observation has second moment ≤a, so conditional expected squared operator error is ≤C_d a/N by the Frobenius bound. For any fixed δ>0, except with probability C_d/(Nδ) across all programs and stages, errors are at most √(δ a), by Markov and union bound (zero blocks are exact). The algorithm need not know δ. Write h_i=⟨u_i,m u_i⟩ in the resulting ordered basis. At stage i the top eigenvalue is at least a/d, hence

    h_i ≥ a/d−2√(δ a),     a ≤ 2d h_i+4d²δ.

The off-diagonal row to later vectors has Euclidean norm at most √(δ a), since the estimated matrix has zero such row. Consequently for the diagonal D of m in this basis,

    D ≤ 2m + C'_d δ I.

Indeed for a vector v the absolute off-diagonal form is at most the sum over i of 2|v_i| √(δ a_i) ||v||. Substitute the preceding bound on a_i and apply 2ab≤a²/2+2b² to the √h_i term. This gives at most half the D form plus C_d δ ||v||². No spectral gap or accurate individual small eigenvector was assumed.

## AHR3 · PROVED · Uniform continuum rate

For the maximizing program and direction of HIN2 take the bounded midpoint score L solving (mL+Lm)/2=z_v on the support, zero on its kernel. Its norm is at most one: test the equation on each eigenvector of L in the support and use −m≤z_v≤m. Thus Tr L²≤d, z_v(L)=Tr mL²=B. The preceding diagonal comparison gives Tr D L²≤2B+C'_d dδ. With δ a sufficiently small dimension-dependent multiple of B the variational score using D in the penalty is at least B/3 by optimizing the scalar multiple of L. Zero diagonals annihilate the corresponding signal rows. The diagonal-penalty score is exactly

    sum_i |z_ii|²/h_i + 4 sum_{i<j} |z_ij|²/(h_i+h_j),

where z=z_v. Read the learned basis and, for every pair of its vectors, the two balanced bases measuring real and imaginary coherence. The sum of the directional energies over these settings is at least that display. In fact the two signed signal probabilities differ by twice the corresponding coherence component and their midpoint probabilities sum to h_i+h_j. Weighted Cauchy–Schwarz gives the claim even when a cell vanishes. Thus some setting has harmonic energy at least B/[3(1+d(d−1))].

Use fresh attempts on this learned finite menu for HIN3 pilot fitting and continuum reconstruction. Given the first stage on its good event the best menu energy is comparable to B. The extra failure cost is at most C_d/(NB) by bounded diameter. For B=0 or tiny budgets use the diameter bound. Therefore the full HIN2 rate

    min(1, (NB)^(−2β/(2β+1)) + 1/(NB h²))

holds with unknown output matrices, including rank changes, at fixed finite upstream menu and dimension. The oracle converse of HIN2 is unchanged. This proves a bounded number of adaptively chosen settings, not a fixed finite list of laboratory orientations. It does not bound the programming precision or give a dimension-independent sample guarantee.

## AHR4 · PROVED · A fixed collective alternative for qubits

Write m=(I+s·σ)/2 and z_v=w·σ/2. For |s|<1 the HIN2 eigenbasis formula yields

    vᵀGv=|w|²+(s·w)²/(1−|s|²).

Three fixed Pauli measurements have summed directional energy at least |w|² by the binary formula w_i²/(1−s_i²). Prepare one independent midpoint copy by averaging shifts, and pair it with the signal. Project onto the antisymmetric subspace and its complement. The antisymmetric probability is (1−Tr(mρ_θ))/2 from the swap identity, whose matrix elements exchange tensor factors. Its midpoint is p=(1−|s|²)/4 and its directional coefficient is −s·w/4. The resulting energy is

    (s·w)²/[4(1−|s|²)(1−p)].

Thus the sum of the Pauli energies plus four times this binary energy dominates the full directional metric. At |s|=1 both harmonics vanish by support and trace. For the maximizing direction one of these four records has energy ≥B/7. Each uses at most two attempts. The midpoint copy is independent of the unknown field, so no higher harmonic enters. HIN3 learns the record weights at constant shot overhead. This bypasses AHR1 with a fixed joint measurement on two copies. It assumes the ability to store and interfere outputs or implement the joint projector. No electron device is inferred.

The receipt tests the qubit identities on rational examples and bounds the blind ratio using log 2<1. It does not simulate a physical detector.

Next isolate the remaining upstream problem. Determine whether a controlled finite family can approximate the optimum over continuously variable interactions for the hidden-mask rail model, or whether near-dark orientations require a growing control library.
