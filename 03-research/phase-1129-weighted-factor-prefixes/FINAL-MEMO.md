# CLOSED · Dense spectra by separate prefix budgets

## Record check

Reopen [1128-2](../phase-1128-two-factor-trimming/FINAL-MEMO.md) by using [1115B–C](../phase-1115-ordered-leakage-cancellation/FINAL-MEMO.md) twice with unequal budgets. [Checks](checks/) cover a finite threshold identity. [Search](bibliography/) incomplete.

## WFP1129A · PROVED · Alternative to the scale count

Keep 1128A, write N=I+F, l=log(2+D), M=D². Allow deletion of o(M) eigenvectors of F and call the remaining spectral coordinate space E (choose any eigenbasis in ties). Replace the scale hypothesis by

    Y_H=P_H N F⁻¹|E,    Y_B=P_B N F⁻¹|E,
    ||Y_H||_HS² + ||Y_B||_HS² = O(M).

For all FTS5 orientations the same linear contrast requires S=Ω(M), R=Ω(log(1/δ)). Large inverse overlaps can violate this assumption.

Use the unscaled register average L₀=Σ_b w_b (F+p b'b'*/t_b) of 1128A and write L₀=wF+T, w=Σ_b w_b bounded above and below. Here T=(1/D)N B₁ P_B N where B₁ acts on B with bounded norm. For y perpendicular to NH and arbitrary x in E the exact mean column is

    Fx wedge L₀y + Tx wedge Fy + N H₁ P_H N x wedge L₀y.

Indeed expansion of the conditional exterior power cancels the repeated register update, while the head update acts only on x. The head and register weights factor because the head mixture is independent of b and its vacuum factor separates. H₁ is the bounded weighted head update divided by the total scalar head vacuum weight. Signed columns contain only the last term with possibly different bounded H₁. Thus the two first-factor errors act through Y_H F and D⁻¹Y_B F respectively.

## WFP1129B · PROVED · Marginal costs

Discard the spectrum of L₀ below 1/(Dl). As in 1128B the discarded projection has norm O(1/√l)+o(1) on B. The high space has dimension O(Dl) by Tr L₀=O(1). Split each high dyadic interval into ceil(l²) pieces at equal distances, cutting also at the threshold. On each piece retain the kernel of P_H N. Call the sum projection R₂ and round L₀ to left endpoints L_r on that domain. This costs O(l³) extra dimensions. We have

    ||L₀ L_r⁻¹−inclusion||≤l⁻²,   ||F L_r⁻¹||=O(l)

on the retained domain by wF=L₀−T and ||T||=O(1/D).

Order E by decreasing eigenvalue. For each i=H,B independently use 1115B blocks of squared column weight with caps μ_H=√D and μ_B=D^(3/2). Let P project onto the intersection of both sets of block kernel constraints in E. Its total codimension in the port space is at most

    o(M)+O(3(1+M/μ_H)+D(1+M/μ_B))=o(M).

For either map and any prefix C, ||Y_i C P||_HS²≤μ_i. The partitions need not be nested since all complete blocks of the relevant partition vanish on the intersection. Set V₁=(P tensor R₂)V. The partial densities P_T/D and P_B give ||V−V₁||_HS²=o(D).

## WFP1129C · PROVED · Moving second-factor thresholds

On E tensor ran R₂ use K=F|E tensor L_r and a=min spec K≥g/(Dl), with g=min spec G. Form Z as in 1128C with K and V₁. For any bounded second-factor map U from ran R₂,

    ||(Y_i tensor U)KZ||₁/(2aD)
       ≤ O(||U|| l² √(r_i D μ_i/M)),    r_H=3, r_B=D.

To see this, use the uniform threshold integral of 1115C for KZ/(2a). Split rows by rounded second eigenvalue j and columns by rounded second eigenvalue k and first eigenvector t. For a fixed threshold and j,k,t the allowed first rows form a prefix C. Before applying U the output block is

    [(Y_i C P tensor R_j)V] [(⟨t|P tensor R_k)V]*,

where R_j,R_k are the retained piece projections. The first bracket has squared HS norm ≤Dμ_i/M by the first marginal. For each t the sum over k of squared operator norms of the second brackets is at most their total squared HS norm ≤D/M. Summing over at most K_ports=O(M) values of t and O(l³) orthogonal j gives squared HS norm O(l³D²μ_i/M). The output rank is O(r_i Dl) before U. Trace norm conversion proves the estimate.

For H use U=L₀ L_r⁻¹, giving O(l² D^(−1/4)). For B use U=F L_r⁻¹ and the extra 1/D, giving O(l³ D^(−1/4)). Both vanish. The main rounding costs O(l⁻²)||KZ||₁=o(aD) by [1113D](../phase-1113-multiscale-odds-filter/FINAL-MEMO.md). Consequently for Z'=JZJ*/2,

    ||{W,Z'}−a JV₁V₁*J*||₁ + Σ_i ||D_i Z'||₁=o(aD).

The signed terms add only o(aD) to the linear variation and quadratic coefficient by bounded reports and contraction. The 1128C argument forces aD=O(δ), hence g=O(lδ), giving the stated orders by its interpolation and dimension bounds.

## WFP1129D · PROVED · Dense test

Take M distinct low eigenvalues f_j=2^(−D−j), j=1,...,M and D+3 high eigenvalues λ=1/(D√l). In the eigenbasis partition the low indices among the three heads and D register vectors with nonempty disjoint groups and equal sizes for the three heads (one each suffices). For each physical head or register vector prescribe components f_j on its group and complete its norm with its own high coordinate. Take the orthogonal complement as tails. Disjoint supports give zero head-register block and identical head compressions when the three head groups are singletons with different f_j **only after** the following adjustment. Scale each head component f_j by √(u/((λ−f_j)f_j²)) where u is the smallest of the three (λ−f_j)f_j², completing the norm again. Then each compression is λ−u. All low overlaps are nonzero and bounded by f_j, so deleting the high coordinates verifies A. Trace dilution holds, whereas 1128 counts at least M scales. The interval construction of [1112D](../phase-1112-extensive-noise-filter/FINAL-MEMO.md) applies since g≥2^(−D−M−1) exceeds its initial leakage. This tests the replacement condition, without claiming separation from every previous theorem.

## Next decision · OPEN

Can large inverse overlaps be removed by a change of first-factor coordinates while preserving both marginal estimates? The argument leaves that regime, nonzero head-register mixing, hardware and priority open.
