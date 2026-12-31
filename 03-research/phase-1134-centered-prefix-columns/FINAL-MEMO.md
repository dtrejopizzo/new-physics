# CLOSED · Centered columns across dense spectra

## Record check

Reopen [1133-2](../phase-1133-centered-odds-filter/FINAL-MEMO.md) with the moving masks of [1129C](../phase-1129-weighted-factor-prefixes/FINAL-MEMO.md). The second-factor window below uses trace dilution. [Checks](checks/) test the adjugate expansion. [Search](bibliography/) incomplete.

## CPC1134A · PROVED · Statement and full columns

Keep 1133A except the scale count. In the notation of 1129A suppose that after deleting o(M) eigenvectors of F, on the remaining coordinate space E,

    B_* = ||Y_H||_HS² + ||Y_B||_HS² = o(D³/l²),
    Y_j=P_j N F⁻¹|E,    l=log(2+D).

Then the same matched aperture necessity holds with arbitrary head and register mixing. Use all notation and the truncation of 1133B. For either weight s=1 or s=s_i−z_i put A_s=⟨s hh*⟩ (absent head contributes zero), T=N P_B N, H_s=N A_s N. For x in E and y perpendicular to NH and N P_B NH, the column of W or D_i−z_i W on x wedge y is the corresponding 1133B column plus

    d [(p t̄ H_s + p ⟨s t_h⟩ T/D
          + p² (H_s P_B N + N P_B H_s)/D)x wedge Fy
       + (p²/D) H_s x wedge T y].

Indeed det(T_pair) times the inverse in the update of 1133B is the two-by-two adjugate. Its diagonal entries give the first two single updates and its off-diagonals have positive sign after negating the entries −p⟨h,Nb⟩ and their conjugates. Averaging yields the two indicated mixed products. Terms updating y alone are included in 1133B. The double update has coefficient p² since det(T_pair) cancels the determinant of its inverse. Its reversed order vanishes by y perpendicular to NH. This accounts also for the single register update when h is absent.

## CPC1134B · PROVED · One register band

Write L from 1133B as β F + (γ/D) T with β,γ bounded above and away from zero. Then ||L−γ P_B/D||₁=o(1) by dilution and ||T−P_B||₁≤(2+||F||)Tr F. Let R be the spectral projection of L onto [γ/(2D),2γ/D]. It has rank O(D). Moreover Tr P_B(I−R)=o(D). Indeed, for each outside eigenvector u of eigenvalue λ,

    |λ−γ/D| ||P_B u||² = |⟨u,P_B(L−γ P_B/D)u⟩|.

Summing costs at most the trace norm above. Divide this band into n=ceil(l²) equal pieces. On each retain the kernel of the six constraints on y in A, losing O(n) further directions. Write R₂ for their sum projection and L_r for left-endpoint rounding on it. Then ||L L_r⁻¹−inclusion||=O(1/n), and both F L_r⁻¹ and T L_r⁻¹/D are uniformly bounded.

Set b=B_* l²/D³, ε=√b+1/l and choose caps μ_H=εD/l² and μ_B=εD²/l² in the two independent ordered partitions of 1129B. Their common kernel P inside E costs

    O(1+D+B_*/μ_H+D B_*/μ_B)=o(M)

additional dimensions. Every prefix C satisfies ||Y_j C P||_HS²≤μ_j. Thus V₁=(P tensor R₂)V loses squared HS mass o(D) by the two marginals.

## CPC1134C · PROVED · Decision

On E tensor ran R₂ take K=F|E tensor L_r, α=min spec K≥c g/D and Z as in 1129C. Its moving mask estimate now gives for any bounded U

    ||(Y_j tensor U)KZ||₁/(2αD) ≤ O(||U|| l √(r_j D μ_j/M)),

with r_H=3, r_B=D. Indeed there are n row pieces and output rank O(r_j D) before U, so the squared HS bound for each threshold mask is O(n D² μ_j/M) by exactly the column sum in 1129C. This gives O(√ε) for H and O(√ε) for B after the 1/D prefactor. In A the maps H_s and N P_B H_s act through Y_H F with bounded left factors. T and H_s P_B N act through Y_B F and always have the 1/D prefactor on the first factor. The final wedge term uses U=T L_r⁻¹/D. Thus every additional column costs o(αD) after filtering.

The main rounding and centered scalar residual cost O((1/n+||F||²/D)l) relative to αD by [1113D](../phase-1113-multiscale-odds-filter/FINAL-MEMO.md). For Z'=JZJ*/2 this gives

    ||{W,Z'}−α JV₁V₁*J*||₁ + Σ_i ||(D_i−z_i W)Z'||₁=o(αD).

Apply the centered failure report of 1133C. Positive linear contrast forces αD=O(δ), hence g=O(δ) and the stated S and upper-edge orders there.

## CPC1134D · PROVED · Stress beyond both sufficient tests

Take M simple odds f_j=2^(−D−j), j=1,...,M. Take D+3 further orthogonal eigenvectors at D⁻² except for one vector v at 2D⁻². Form a unit w with components D^(1/4) f_j in the low group and complete its norm on a single high coordinate orthogonal to v. Assign (w+v)/√2 to a head and (w−v)/√2 to a register vector. Use the remaining high coordinates for the other heads and register and take the orthogonal complement as tails. The head-register odds entry is (⟨w,Fw⟩−2D⁻²)/2≠0. Tr F=o(1). Deleting the high coordinates gives B_*=Θ(D^(5/2)), still at least this order after any o(M) deletions because every low coordinate contributes ≥√D. Thus neither the 1129 budget nor the 1133 scale count works. The minimum collected occupation exceeds the initial leakage of [1112D](../phase-1112-extensive-noise-filter/FINAL-MEMO.md) eventually, allowing its interval realization.

## Next decision · OPEN

The inverse weight remains unbounded for flat overlaps on a geometric ladder. Determine whether the prefix method itself fails there, or whether a decision estimate can avoid inverse weights. Non-dilute backgrounds, hardware and priority remain open.
