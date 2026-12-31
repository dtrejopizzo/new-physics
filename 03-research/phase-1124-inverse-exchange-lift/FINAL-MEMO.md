# CLOSED · An inverse exchange lift for every fixed orientation

## Record check

Reopen [1123-2](../phase-1123-adverse-bin-boundary/FINAL-MEMO.md). Use the physical generator of [1122B](../phase-1122-broken-level-orientations/FINAL-MEMO.md) before spectral rounding. The test no longer separates close swap partners. [Checks](checks/) cover finite identities. [Priority screen](bibliography/) incomplete.

## IEL1124A · PROVED · Low-dominated case (see E for removal of the cutoff assumption)

Use the equalized collector of 1122 with M=D², scalar head and register odds block 4λI, diagonal tail A of maximum λ, and coupling YA where Y stacks Y_H and Y_B. Assume

    YAY* ≤ 2λI,   ||Y||_HS = O(D),   Tr G=o(1),
    min spec A ≥ 4D³λ²,   #{i : A_ii > λ/D⁴} = o(M).

No count of occupied scales is required. For every isometry V with the two [FTS5](../phase-1084-flat-tail-separation/FINAL-MEMO.md) partial traces, positive linear optimal source coherence contrast requires S=Ω(M) and R=Ω(log(1/δ)). There is no randomization assumption. This includes every orientation in 1122E: only O(D log D) tail coordinates exceed the relative cutoff, the column norms are bounded, the relative register coupling of every coordinate is at least 3/8, and the leading group gives all D singular strengths at least 9λ/32. The condition concerns the distribution of absolute occupations, not a small relative leakage budget.

## IEL1124B · PROVED · Solve before filtering

Write A'=A ⊗ I on the tail-register sector, N(x ⊗ y)=Y_B A x wedge y, and K as in 1122B on the direct sum with the two-register sector. Use I₀ for the inclusion of the first sector, and H=[Y_H A ⊗ I,0]. Set

    B=Y_B A Y_B*,   U=Y_H A Y_B*/λ,   C=B/(2λ),
    S_c=8λI−N(A')⁻¹N*.

Here ||C||≤1 and ||U||≤2. Applying N(A')⁻¹N* to u wedge v gives Bu wedge v + u wedge Bv. Thus S_c≥4λI. Define the lift L=K⁻¹ I₀ A'. Direct block multiplication gives

    L = [ I+(A')⁻¹N* S_c⁻¹ N ]
        [          −S_c⁻¹ N   ],       K L=I₀ A'.

Restrict the domain to the low tail indices A_ii≤λ/D⁴ times the full register. There ||N||≤√2 ||Y_B|| λ/D⁴=O(λ/D³), while ||(A')⁻¹N*||=O(D) by adjunction and the wedge norm. Hence ||L−I₀||=O(D^(−2)) on this domain. This keeps the informative vectors close even though K itself need not respect the low sector.

On the full domain H L = F A', with

    F(x ⊗ y)=Y_H x ⊗ y + (U ⊗ I) J_w* λ S_c⁻¹ (Y_B x wedge y),

where J_w is the normalized exterior multiplication u ⊗ v ↦ u wedge v and J_w*(u wedge v)=u ⊗ v−v ⊗ u. This follows by inserting the upper block of L. No small absolute remainder was substituted for the second term.

## IEL1124C · PROVED · Reduce exchange to few head maps

Expand λ S_c⁻¹ as (1/8) times the Neumann series of (C⊗I+I⊗C)/4 restricted to antisymmetric pairs, whose norm is ≤1/2. Through degree n*=ceil(5 log₂ D) the second term in F is the sum over p+q≤n* with weights binom(p+q,p)/(8·4^(p+q)) of

    U C^p Y_B x ⊗ C^q y − U C^q y ⊗ C^p Y_B x.

The two orders follow by interchanging the indices in the second half of the antisymmetric expansion. The total absolute weight is ≤1/4. The omitted operator has norm O(D 2^(−n*)) by the wedge norms. Keep y in the simultaneous kernel of U C^q for 0≤q≤n*, discarding O(log D) register dimensions. The entire reversed term now vanishes. This is a choice of test range, not postselection of trials.

Stack the first-factor maps Y_H and U C^p Y_B into one matrix Z_r on the low tail. Its rank is O(log D) and squared Hilbert–Schmidt norm O(M log D). As in [1115B–C](../phase-1115-ordered-leakage-cancellation/FINAL-MEMO.md), order by decreasing occupation. Use blocks of weight cap μ=√D with heavy singleton deletion and project onto each block kernel of Z_r. This loses O(log D (1+M log D/√D))=o(M) dimensions. With the low cutoff and the retained register projection, call the resulting projection of V by the name V₁. The two partial traces give ||V₁−V||_HS²=o(D).

Set a=min spec A and define Z=2a∫₀^∞ exp(−sA')V₁V₁*exp(−sA') ds. It is a positive contraction supported in the low sector and retained register (not necessarily in the block kernels). We have

    ||(Z_r ⊗ I) A' Z||₁ / (2aD) ≤ √(rank(Z_r) D μ/M)=o(1).

Indeed every threshold mask selects a prefix per column. Each prefix after the block projections has squared transverse norm at most μ, so the proof of 1115C applies, padding deleted tail coordinates by zero. Each retained first-order tensor term in C costs at most this trace norm before normalization since ||C^q||≤1. The series remainder costs o(aD) by [1113D](../phase-1113-multiscale-odds-filter/FINAL-MEMO.md), which gives ||A'Z||₁=O(aD log(2+D)). Thus ||H L Z||₁=o(aD).

## IEL1124D · PROVED · Physical decision

On the physical sum put Z₀=L Z L*/4. It is a positive contraction eventually by B, and Tr Z₀≤D. Using K L=I₀ A' and replacing the outer L by I₀ only after that identity gives

    {K,Z₀} = (a/2) I₀ V₁V₁* I₀* + o₁(aD),

where o₁ denotes trace norm. Indeed the replacement costs O(D^(−2)||A'Z||₁) and {A',Z}=2aV₁V₁*. Also ||H Z₀||₁=o(aD) by C. For the physical inclusion J, Z'=J Z₀ J* and Π=J I₀ V₁V₁* I₀* J*, the 1122B column estimates imply

    ||{W,Z'}−a_W a Π/(2D)||₁ + Σ_i ||D_i Z'||₁=o(a),

since the absolute error O(Dλ²) is o(a). The same argument as 1122D now works uniformly. With q=Tr ΠQ/D, attenuation I−sZ' and zero on failure improve dephased payoff by at least s a_W a q/2−s o(a)−O(s²a), using Tr W Z'²≤Tr W Z'. Choose s a small constant times q. The deficit is ≥c a q²−o(a). The coherent increment is O(t√q)+o(t) by dilution, bounded moments and the o(√D) retained-column error. Thus linear contrast forces a=O(δ). The interpolation bound of [1109B](../phase-1109-false-tail-floor/FINAL-MEMO.md) and Fourier bound of [1107 MAC2](../phase-1107-matched-aperture-contrast/FINAL-MEMO.md) give the two necessities.

## IEL1124E · PROVED · Post-design strengthening to arbitrary occupation counts

Remove the hypothesis on the number of indices above λ/D⁴ in A. All other hypotheses there remain. The same necessity holds. The key is to test the very same report POVM twice, without actually measuring which sector the input occupies.

Split V=V_low+V_high by the first tail factor at λ/D⁴. If a part is empty set its test moment to zero. In B–D apply the lift only to V_low. Although its total weight need not be close to D, the internal block and register trims still discard squared mass o(D) relative to the original V. All partial trace upper bounds and the estimates in B–D are unchanged. Thus with the retained low column map V_l and q_l=Tr(V_l* I₀* J* Q J I₀ V_l)/D, the truncated dephased deficit is at least c a q_l²−o(a). This conclusion uses no estimate on the coherent term yet.

On the high tail take the original inclusion J I₀. In 1122B the off-sector terms on a column x tensor y here are the wedge of Y_B A x with y and a bounded image of Y_H A x tensor y. Split the high eigenvalues into dyadic intervals, each subdivided into ceil(log²(2+D)) pieces of equal width. There are O(log³(2+D)) pieces total. On each piece retain the kernel of the stacked map Y restricted to that piece. This costs at most (D+3) times the piece count, hence o(M). To handle the fact that A is not constant inside a piece, take the kernel of **YA** there as well, increasing this cost at most twofold. This ensures the actual off-sector terms vanish exactly on the retained range. Call the projected column map V_h. Then ||V_h−V_high||_HS²=o(D). Let A₀ round the high eigenvalues down to their piece left endpoints. Its minimum a_h≥a/2, and the relative error is O(1/log²(2+D)). Its action preserves the piece kernels.

Form Z_h by the same positive integral as in C with A₀ tensor I, V_h and a_h. Now YA kills the first factor on its range. The longitudinal replacement error in the anticommutator is O(||(A₀ tensor I)Z_h||₁/log²(2+D))=o(a_h D) by 1113D. The physical O(Dλ²) trace remainder is o(a_h). Thus the attenuation proof of D with Z_h directly on the high sector gives a second lower bound c' a_h q_h²−o(a_h) on the same dephased deficit, where q_h is defined like q_l with V_h. There is no assertion that both improvements are simultaneously realizable.

For any POVM the coherent increment is bounded by C t(√q_l+√q_h)+o(t): the cross functional is linear in V and its adjoint, each retained part pairs by moment Cauchy–Schwarz, and the two discarded parts have total trace cost o(t) by rank at most D each. All selected diagonal effects, including between the parts, were already charged uniformly at O(δ²). A linear advantage therefore forces at least one q bounded below. Taking the larger of the two available deficit bounds on that very record yields a=O(δ), including sequences that switch the larger moment. The aperture conclusions follow as in D. In fact the high-sector test needs only the YA kernel, since that is the exact first variation.

## Next decision · OPEN

The number of large tail occupations is no longer a restriction. The next obstruction is the absolute second-order covariance remainder when min spec A is comparable with or smaller than Dλ². Test the exact two-occupation density without truncating the odds expansion. Scalar register noise, the relative head and register norm budget, physical implementation and independent priority remain limitations.
