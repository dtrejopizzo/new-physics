# CLOSED · Can rotating the banks rescue extensive relative splitting?

## Record check

Reopen [1144-2](../phase-1144-quantile-contact-transport/FINAL-MEMO.md). Optimize over all tail rotations and over auxiliary covariances, keeping the incident ensemble and scalar capture fixed. [Checks](checks/) test finite spectral gaps. [Search](bibliography/) incomplete.

## USO1145A · PROVED · A basis-independent lower bound

Write H and B for the physical head and register subspaces. An admissible projection P contains H and annihilates B. For a normalized simple eigenvector e of G let Δ be its distance in eigenvalue to the remaining spectrum and p=||Pe||². Then

    ||[G,P]e|| = ||(G−λ)Pe|| ≥ Δ √(p(1−p))
               ≥ Δ min(||P_H e||,||P_B e||)/√2.

The first inequality removes the component p e. The second uses p≥||P_H e||² and 1−p≥||P_B e||² and the larger of p and 1−p is at least half. In block coordinates ||[G,P]||=||PG(I−P)||. Hence every separated auxiliary covariance C commuting with P satisfies

    ||G−C|| ≥ Δ min(||P_H e||,||P_B e||)/√2.

This includes the pinching but does not require preservation of its diagonal blocks.

## USO1145B · PROVED · Complete exponential-scale criterion

Use the Fourier banks of [1143E](../phase-1143-unstable-cyclic-split/FINAL-MEMO.md), 2m−1=M+D+3, f_j=2^(−D−j). Allow arbitrary pair couplings κ_j in [0,f_j/4] for j<m. The last A mode has occupation f_m. Put K=max κ_j, and log⁺₂(0)=0. The following are equivalent along any growing sequence.

1. Some admissible splits and thresholds satisfy 1144A.
2. Some separated C and thresholds u>0 have rank 1_{[0,u)}(C)=o(M) and ||G−C||=o(u).
3. log⁺₂(K/f_m)=o(M).

For K>0 take the upper eigenvector of a pair attaining K. The gap to its partner is 2K. The next lower band ends at most at 5f_j/8 and the preceding band starts at least at 3f_j/2. Thus Δ≥K. The Fourier pair has head and register projection norms at least 1/√(2m), giving ||G−C||≥K/(2√m) for every admissible split. Conversely the original split has pinching error exactly K in operator norm and at most 2mK in trace norm.

Condition 1 implies 2 by norm domination. For 2 let r be the number below u in C. The (r+1)st smallest eigenvalue of G is at least u−||G−C||≥u/2 eventually by the min-max principle. It is at most (5/4)2^r f_m by taking the last mode and one mode from each of the preceding r pairs (eventually r<m). Hence K/f_m≤5√m 2^r eventually, proving 3.

For 3 choose q=ceil(log⁺₂(K/f_m)+3 log₂ m), eventually q<m, and use the original pinching with u=2^q f_m. At most 2q directions are below u. Its trace error divided by u is at most 2/m². Since log(1/u)=O(M), 1144A holds. Thus the optimizing freedom does not change the exponential threshold.

## USO1145C · NO-GO · Positive spectral fraction

If at least αm pairs obey κ_j≥b f_j for fixed α,b>0, some such index j is ≤m−αm. Thus K/f_m≥b 2^(αm), contradicting B3. Even one strongly split pair at j≤(1−α)m suffices. Counting strong directions alone cannot characterize the method. In contrast, any fixed relative splitting confined to the last o(M) pairs with all earlier couplings zero passes B3. Under B3 the matched aperture necessity follows from 1144. When B3 fails this argument makes no claim that the aperture law fails.

## USO1145D · PROVED · Operational obstruction to uniform payoff transfer

For the same incident states and equalized attenuation, the output one-particle covariance of the normalized dephased mean changes by exactly G−C: the independently supplied sea contributes additively and the common captured input term cancels. This follows by expanding the quadratic occupation in signal and residual creation operators, whose cross expectations vanish by gauge invariance. Count the normalized eigenmode of G−C of largest absolute eigenvalue. Its click probability changes by ||G−C||. Report either plus or minus the first coordinate unit vector on click and zero otherwise. Averaging these two payoff differences cancels the signed term and leaves minus the click probability difference. At least one admissible rule therefore changes payoff by ≥||G−C|| in modulus. The same argument for the truncated family multiplies the bound by its common retained mass, bounded away from zero.

Consequently even a direct uniform comparison of the dephased payoff over all rules cannot have error o(u) under the rank condition in B2 if B3 fails. This does not lower bound the change of optimized value or the error restricted to near optimizers. The diagnostic uses just one ordinary occupation, with no assertion of hardware bandwidth.

## Next decision · OPEN

Can the transfer be restricted to near-optimal reports by subtracting a common dephased dual slack before comparing, so the diagnostic in D ceases to apply? The physical aperture question for extensive relative splitting remains open, as do non-dilute irreducible mixing, hardware and priority.
