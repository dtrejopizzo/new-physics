# CLOSED · Contact transport above a spectral quantile

## Record check

Reopen [1143-2](../phase-1143-unstable-cyclic-split/FINAL-MEMO.md) at fixed relative pair splitting. The change is to estimate projected distances in the dual metric, with variable expansion order. [Checks](checks/) cover scalar controls. [Search](bibliography/) incomplete.

## QCT1144A · PROVED · Quantile test

Use 1143A with M=D², G₀ the two-bank pinching, ξ=||G−G₀||₁, Tr G=o(1). Replace the minimum-occupation hypothesis by existence of a threshold u>0 with

    rank 1_{[0,u)}(G₀)=o(M),    ξ=o(u),
    log(1/u)=o(M log(u/ξ)).

Interpret the last condition as automatic at ξ=0. We may raise u to the minimum if smaller. In particular log(1/u)=O(M) and ξ=o(u) suffice under the rank condition. No aligned source basis is required.

Assume linear matched contrast with upper edge o(log(1/δ)) along a subsequence. Then M=O(R_edge), u≥exp(−C max(1,R_edge)) by 1143A, and u=o(1/M). By 1143B the truncated reference deficit h is O(δ+ξ). Set s=√((δ+ξ)/u). Then s→0 and log(1/u)/log(1/s)=o(M), since log(u/δ) dominates log(1/u) and the sum costs at most a factor two against its larger term. As in 1143B it suffices to control the two joint-capture second moments. Write P_A,P_B for the bank projections onto occupations at least u, and N_B=(I−G_B)⁻¹.

## QCT1144B · PROVED · Register bank

Use the B two-particle sector of 1143C. If J is exterior multiplication and I_reg includes the register into B, put L=J(P_B tensor N_B I_reg). Its mean dominates c u LL*/D. This follows directly from the rank-one odds update with the base odds bounded below by u P_B. In particular no commutation between P_B and the dressed register projection is needed.

Write V_B for the ordered B-tail portion of the informative isometry. Then LV_B differs from the physical embedded column by o(√D) in HS norm. Indeed N_B−I=o(1) in operator norm and the normalized squared loss on the first leg is at most rank(I_B−P_B)/M by the first marginal. Since V_B is contractive, the centered report moment on the modified column divided by D is O(h/u) by constant-report completion as in 1143C. The true second moment vanishes by bounded reports and vanishing centering.

## QCT1144C · PROVED · Projected transport

Use the reference one-one dual of [1138](../phase-1138-tetrahedral-dual-rigidity/FINAL-MEMO.md). Write P' for the range projection of N_B I_reg. The B factor dominates c P'/D. At centered squared radius z≥ε for fixed sufficiently small ε>0 write A_z=Λ+zW and S(x) for first-space slack. Then A_z≥c_ε u P_A. Away from the four contact neighborhoods where the reduced minimum eigenvalue is ≤s, S(x)≥c_ε s A_z. The integrated effect trace against P_A tensor P' there is O_ε(Dh/(su))=o(D).

Inside these neighborhoods write y for the nearest center squared radius, |z−y|≤C_ε√s. For any vector v decompose v=v₀+v₁ orthogonally in the A_z metric with v₀ in ran(A_z⁻¹U) and v₁ perpendicular to this range in that metric. Normalized slack is identity on the latter complement, so ||v₁||²_{A_z}≤⟨v,S(x)v⟩. Let L_n be the span over all four centers of the projected columns

    P_A (A_y⁻¹ W)^j A_y⁻¹ U,    0≤j<n.

The exact expansion of 1143D approximates P_A v₀ in L_n. Before projection the remainder in A_y norm is at most (C_ε√s)^n ||v₀||_{A_y}. Since A_y and A_z are uniformly comparable on the annulus and A_y≥c_ε u P_A, for the projection R_n onto ran P_A minus L_n we obtain

    ||R_n v||² ≤ C_ε/u [⟨v,S(x)v⟩ + (C_ε² s)^n ⟨v,A_z v⟩].

This applies to every vector and so integrates against effects with spectator P'. The integral of the last quadratic form before its coefficient is O(D), because A_z≤Λ+6W has bounded trace and rank P'=D. Thus the perpendicular trace is O_ε(D(h+(C_ε² s)^n)/u). Choose n=ceil(4 log(1/u)/log(1/s))+1. Eventually C_ε² s≤√s, giving (C_ε² s)^n≤u² and n=o(M). The trace is o(D).

The omitted first directions have dimension at most rank(I_A−P_A)+12n=o(M). Their normalized informative mass vanishes by the first marginal. Projecting the register onto P' costs o(√D) in HS norm. The two trace bounds, contraction of the informative column and bounded reports now give a centered second moment at most ε+o(1). Let ε decrease to zero and undo the vanishing translation. Both branches therefore contradict linear contrast, proving S=Ω(M), R_edge=Ω(log(1/δ)) as in 1143.

## QCT1144D · PROVED · Fixed relative coupling on more than D pairs

Use the Fourier banks of 1143E, m=(D²+D+4)/2, odd D sufficiently large, f_j=2^(−D−j). Set q=floor(D√D), u=f_{m−q}. On matched pairs j≤m−q use off-diagonal u²/m. On every remaining matched pair use f_j/4. The extra A coordinate is unchanged. There are q−1 strongly split pairs, with (q−1)/D→∞ but q/M→0. The eigenvalues f_j±coupling remain positive and distinct since adjacent bands [3f_j/4,5f_j/4] are disjoint. Every paired eigenvector still has equal bank weights. The pinched minimum is f_m, while only 2q−1 directions are below u.

**Failed first choice.** This prescription gives ξ≥u/4 from the first strongly split pair alone and therefore does not pass A. Move the start of strong splitting to j>m−q+b with b=ceil(log₂ D), retaining u²/m on all earlier pairs. The count becomes q−b−1, still superlinear in D. Now ξ≤2u²+u 2^(−b)/2=o(u) and log(1/u)=O(M). Also ξ≥u 2^(−b)/4≫f_m. Thus the minimum-floor test fails while A applies. The active head and register weights and exponential inverse-weight obstruction of 1143E persist. The interval realization uses the same leakage comparison with actual minimum f_m. The example tests necessary-condition hypotheses only.

## Next decision · OPEN

The trace budget still excludes fixed relative splitting across a positive fraction of a geometric ladder. Can an exact decision comparison replace the trace bound on those levels? Non-dilute irreducible mixing, hardware and priority remain open.
