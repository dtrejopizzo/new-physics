# CLOSED · A fixed global interferometer cannot saturate

## Record check

Reopen [1163-1](../phase-1163-message-basis-law/FINAL-MEMO.md) with physical bank mixing. Use the wedge resource model of [1104](../phase-1104-occupied-aperture-bound/FINAL-MEMO.md), the [1160 disk](../phase-1160-traceless-disk-source/FINAL-MEMO.md) and [1162A](../phase-1162-one-way-disk-optimum/FINAL-MEMO.md). Unlike the [1161 construction](../phase-1161-crossed-passive-disk/FINAL-MEMO.md) the bound allows all global isometries. [Checks](checks/) and [screen](bibliography/).

## FAF1164A · PROVED · Output marginal obstruction

Condition on both transmissions under equal vacuum attenuation p. Add r orthogonal filled auxiliary orbitals in a fixed Slater determinant and arbitrary vacuum ports. Apply one global one-body isometry then count occupations, without conditional mixing. Refine all counts including ignored ports. For each (r+2)-subset S write H_S,V_S for the rows on the D-dimensional register from the two logical embeddings, with the auxiliary wedge appended. Both families resolve identity by isometry.

For one output i denote its input row components by head scalar h_i, tail row z_i, Bob row y_i and auxiliary row u_i. Set T_i=Σ_j z_ij U_j/√M, M=D²−1. Write G_i(H)=Σ_{S containing i} H_S*H_S and similarly for V. These are compressions of the number operator at i. Exactly,

    G_i(H) = (|h_i|²+||u_i||²)I + y_i* y_i,
    G_i(V) = T_i* T_i + ||u_i||² I + (D||y_i||² I − y_i* y_i)/M.

Indeed removing an electron in each distinct input bank leaves orthogonal occupation sectors. Removing an auxiliary leaves the common squared norm contribution. Removing Alice gives the head or T_i term. Removing Bob in V averages U_j* y_i* y_i U_j over nonidentity Weyl matrices. Adding the identity gives the full sum D||y_i||² I by phase cancellation and cyclic shift averaging.

Choose P_i rank D−1 projecting into ker y_i, arbitrary of that rank if y_i=0. Positivity and column normalization give

    Σ_i Tr P_i [G_i(V)−G_i(H)]
    ≥ (D−1)(D²/M−1) = 1/(D+1).

In particular even though the mixed register marginal hides phase, the logical head and tail maps cannot have identical register Gram matrices for every complete count. This statement uses the unaveraged register operators.

## FAF1164B · PROVED · Quantitative deficit

Set d=||H_S||²/D, e=||V_S||²/D, f=V_S H_S*/D, w=ad+be, and Δ_S=(V_S*V_S−H_S*H_S)/D. The trace norm squared of the difference of these two rank-one matrices is (d−e)²+4(de−|f|²), by diagonalizing on their span. By 1162A the normalized central Fisher deficit is

    δ = 1 − Σ_S |f|²/w
      = Σ_S [ab(d−e)²+de−|f|²]/w ≥ ab Σ_S ||Δ_S||₁²/w,

omitting zero weights. Thus Σ||Δ_S||₁ ≤ √(δ/ab) by Cauchy–Schwarz. Replace P_i by P_i−I/2 in the preceding aggregate without changing it, since both families resolve identity and every pattern has r+2 counts. Each centered projection has norm 1/2. Therefore

    1/[D(D+1)] ≤ Σ_S Tr [(Σ_{i in S}(P_i−I/2)) Δ_S]
                 ≤ (r+2) √(δ/ab)/2.

The Fisher trace per copy at zero is consequently bounded above by

    4p²t² (1−γ_r),     γ_r = 4ab / [(r+2)² D² (D+1)²].

Other transmission flags carry no disk information. Forgetting outcomes cannot increase Fisher information. Absolute convergence follows from the trace norm sum and fixed count multiplicity, covering countably many ports. Independent random settings or between-shot classical adaptation obey the same conditional bound. For randomized Slater supplies with mean ≤R, disclose r and use convexity to retain γ_R. This does not give a uniform gap at unlimited supply, nor cover non-Slater ancillas, conditional gates during a shot or coherent joint processing of copies.

## FAF1164C · PROVED · Six-mode consequences

For D=2, a=3/4, r=0 the normalized trace fraction is at most 191/192. The explicit β=2/3 fixed array of 1161 achieves 16/39 of the unrestricted trace (its 32/39 comparison used a half-efficient exchange). This interval is not an exact optimum. One-way local control attains unity in the vacuum model. The shrinking-prior argument of 1162C also gives liminf N R_N ≥ 1/[p²t²(1−γ_r)] for worst disk risk in the fixed-array class. No finite-shot risk ordering follows from this small gap alone.

Even the sharp-sea aperture of 1162D retains a local trace separation at D=2, p=1/2 and r=0 if readout after capture is ideal. Let ε≤10⁻¹² be residual nonvacuum probability. Granting its flag, the fixed receiver has normalized trace (relative to vacuum optimum) ≤1−γ₀+ε/p², since a contaminated copy cannot exceed the unattenuated input trace by pullback. For the one-way protocol use its bounded complex score Z, zero on invalid counts. Its two real mean derivatives on the vacuum component are p²t I. On the other component each diagonal derivative has magnitude ≤2t, the trace norm of the input derivative by the repeated qubit block. At zero, E|Z|²≤p²+ε. Pair the two-component classical likelihood score with Z in real coordinates and apply Cauchy–Schwarz. The normalized Fisher trace is at least

    [p²(1−ε)−2ε]² / [p²(p²+ε)].

This strictly exceeds the fixed upper. The flag argument needs the vacuum mixture of the independent gauge-invariant residual, and access only to the prescribed captured outputs. The result does not price feedforward delay or control uncertainty.

## Next decision · OPEN

Can the register obstruction be strengthened to locate the optimum for six modes or give a gap independent of the number of occupied auxiliaries? Quantify the timing and calibration error at which one-way control loses the separation. Independent priority remains open.
