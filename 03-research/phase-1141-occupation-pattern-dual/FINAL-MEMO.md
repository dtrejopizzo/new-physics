# CLOSED · Conditional dual localization across all register occupations

## Record check

Reopen [1139](../phase-1139-flagged-dual-stability/FINAL-MEMO.md) with non-dilute register noise and [1140](../phase-1140-mixed-bank-separation/FINAL-MEMO.md) with overlapping cyclic spaces. Combine exact conditional slack with a coherent spectator estimate. [Checks](checks/) and [search](bibliography/) are separate.

## OPD1141A · PROVED · Pattern weights

Use the matched 1139 experiment with B₀ a reducing pure register subspace of dimension D−k, k=o(D). Only on its complement A (heads, tails and k register directions) require Tr G_A=o(1). Allow arbitrary collected occupations g_j on B₀ consistent with the equalized collector. No additional ports are assumed. Diagonalize G on B₀ and rotate the register input accordingly. Write μ₀(n) for the output occupation pattern probability on B₀ with vacuum input and μ_j(n) for incident basis particle j. These are product Bernoulli laws with parameters g_i and g_i+p 1_{i=j} respectively by quasifree addition. Define

    w_n=Σ_j μ_j(n)/D,    v_n=μ₀(n)/D,    λ_n=k v_n/w_n.

Strict interval leakage gives positive denominators. For k>0 discard patterns with λ_n>√(k/D). Their w mass is at most √(k/D) since Σ w_n λ_n=k/D. Discard none for k=0. No estimate on a single pattern probability is required.

After selected-diagonal truncation the dephased experiment reduces by pattern and A particle number. Restricted to one A particle and pattern n, the conditional column for optional head h is exactly

    det(I−G_A) w_n [ K(h) + (v_n/w_n) Σ_b K(h,b) ],

with K and complementary register basis b as in 1139A. Indeed the register input mixture is diagonal, and each term has independent bank outputs. For retained patterns the bracket has 1139B's form with l_j replaced by 1 and f_j by v_n/w_n (omit that term when k=0). The coefficient of the head update tends uniformly to one since k v_n/w_n=o(1). Thus 1139B–C apply with κ=pa/3. Explicitly, the complementary register update has trace O(λ_n), its mixed terms remain O(Tr F_A) relative to the positive mean by the same two-factor inequality, and the scaled mean dominates c g I for g=min spec G_A. These are exact perturbed dual problems, not a replacement of their scores by limiting scores.

## OPD1141B · PROVED · Weighted contact estimate

Assume linear contrast along R_edge=o(log(1/δ)). As in 1139D, g=δ^{o(1)} since A has only equalized active ports, M=D²=O(R_edge), and coherent near optimizers have truncated dephased deficit h=O(δ). Let E_n be the compression of their measurement to one A particle and pattern n. The sum of retained scaled deficits weighted by w_n is ≤h/det(I−G_A). Each compression is normalized on A. For fixed small ε>0 and s=√δ, the normalized slack and transport bounds of 1139D yield projections P_n on A of rank at most twelve with

    Σ_ret w_n ∫_{||x||²≥ε} Tr [(I−P_n) E_n(dx)]
       ≤ C_ε [h/(gs)+h/g+s dim(A)/g²] = o(1).

Indeed each high-slack trace costs its own scaled deficit divided by c_ε gs. Near contacts use the four transported center ranges, with squared distance O_ε(s/g²) and total weighted trace ≤dim(A) since Σ w_n≤1. The constants are uniform by 1139C, independently of pattern count.

## OPD1141C · PROVED · Coherence across patterns

For the normalized coherent cross functional retain only register inputs in B₀ on both legs. The head and informative tail omissions each cost O(√(k/D)) by the uniform register marginals and Cauchy–Schwarz before collection. Replace only the A residual by vacuum at cost O(Tr G_A) as in 1140C. Loss of the first particle kills the cross by orthogonality. Conditional on capture the informative tail density is

    ρ=(id tensor Φ)(V₀ V₀*/D) ≤ I_A tensor diag(w_n),

where V₀ projects V on its output register to B₀ and Φ is the exact register channel. The inequality uses V₀V₀*≤I and Φ(I_{B₀}/D)=diag(w_n). This density need not be pattern diagonal. Its diagonal block is

    ρ_nn=Σ_j μ_j(n) Y_j,    Y_j=(I tensor ⟨j|)VV*(I tensor |j⟩)/D.

Independent phase covariance of the diagonalized register kills off-diagonal input matrix units on the output diagonal. The two marginals give Tr Y_j=1/D and 0≤Y_j≤Σ_all Y_j=P_T/M. In particular Tr ρ_nn=w_n, and

    Σ_ret Tr P_n ρ_nn ≤ (12/M) Σ_{n,j} μ_j(n) ≤ 12D/M.

Let P be the direct sum of retained I−P_n and zero on discarded patterns. Then Tr (I−P)ρ=o(1) by A and the last estimate. For the full effect E_high of reports with squared norm at least ε, B and domination give Tr E_high PρP=o(1). The triangle inequality on E_high^(1/2) ρ^(1/2), inserting P and its complement, yields Tr E_high ρ=o(1) even with off-diagonal pattern coherences. Letting ε decrease to zero gives Tr Qρ=o(1) for the second moment. The coherent increment is o(δ) by the channel Cauchy–Schwarz argument of 1140C, a contradiction.

Hence linear matched contrast requires S=Ω(M), R_edge=Ω(log(1/δ)). The proof does not measure register occupations in the coherent arm.

## OPD1141D · PROVED · Extensive register noise and shared eigenvectors

For D≥16 take k=floor(√D), G on B₀ equal to I/8, and distinct complementary eigenvalues 2^(−D−j), j=1,...,dim A, in the Fourier basis of all A coordinates. Then Tr G_{B₀} grows linearly, while each head and each exceptional register basis vector is cyclic on A. Every complementary eigenprojection has a nonzero head-register block. This violates 1140's separation and 1139's trace hypothesis. To realize the fixed 1/8 targets in the interval construction of [1112D](../phase-1112-extensive-noise-filter/FINAL-MEMO.md), use the available negative-frequency fillers with occupation above 1/2 and the same low-leakage bank, retaining positive-band mass ≥1/4. The smallest target exceeds the initial leakage eventually. No finite control cost is claimed.

## Next decision · OPEN

The k/D loss still excludes a positive fraction of shared register inputs. Can a nontrivial part of that omitted coherent functional be bounded in two-particle A sectors? Alternatively a register with noncommuting vacuum and incident outputs requires a replacement for the pattern reductions. Hardware and independent priority remain open.
