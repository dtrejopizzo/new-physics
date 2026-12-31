# CLOSED · Hidden dephasing and the conversion crossover

## Record check

[800](../phase-800-conversion-order/FINAL-MEMO.md) CVO1 cuts every path. Here some paths escape. [787](../phase-787-harmonic-information/FINAL-MEMO.md) HIN1 gives the information norm. [Search limits](bibliography/README.md), [check](checks/residual.py), [receipt](experiments/residual.txt). The two-sided comparison below was developed during analysis. Priority OPEN.

## RCH1 · PROVED · What the clock record costs

Retain CVO1 including the common offset average and no early access. Use a deadline D with x=νD≥1 and γD≤1. Write s=exp(−4γD), p=exp(−4x). Conditional on no removal, p is the probability of no rail projection. At D mix identity with full bit dephasing with weights λ and 1−λ, hiding the choice. Allow unrestricted downstream measurements, known parameters and observable vacancies. No subsequent loss.

With zero drive the only signal block in the surviving sector has diagonal s/4 on each of u=0011 and v=1100 and off-diagonal magnitude sλp/4 rotating with θ. Any removal traces over differing bits. HIN2 therefore gives directional harmonic energy sλ²p²/2 in every direction. Revealing whether a projection occurred on surviving shots gives sλ²p/2 by conditioning. Substituting the latter for the former overestimates information by 1/p when λ>0.

## RCH2 · PROVED · Uniform order over controls

For a=min(1,Ω/ν,S/ν²) the supremal directional energy B over allowed programs and directions satisfies

    B ≍ b = a² + λ²p²

with absolute comparison constants. For the lower bound use RCH1 or CVO2 parallel conversion during the first 1/ν followed by idle storage. Subsequent dephasing preserves the odd statistic and survival is still at least exp(−4). CVO4 supplies order a².

Fix a program and direction. In HIN1 take an optimal Hermitian score H with norm at most one and E=m(H²)=z(H) the directional energy. Indeed the finite midpoint Sylvester solution exists on its support by HIN2 and each eigenvalue of H there equals the ratio of signal to midpoint on its eigenvector, bounded by positivity. Extend by zero. The signal is half a rotated real part of the propagated u,v cross element. The midpoint weights each input by 1/4, so averaged squared output norms of H on either input are at most 4E, also in an isometric dilation.

Put A(t)=min(2,Ωt,St²/2). On paths with a first projection or removal at t before D, use CVO1's environment copy of the first affected bit. Each input has wrong-bit amplitude at most A(t). Split the cross element on that bit. In each term one wrong amplitude multiplies the opposite output H norm since the copied bit commutes with H. Integrated Cauchy–Schwarz bounds this part by O(a√E), using the exponential first-event second moment of A from CVO1.

The remaining paths have weight sp. Represent terminal dephasing by random diagonal signs (independent uniform signs per bit for complete dephasing). For each realization driven vectors ξu,ξv differ from the undriven basis vectors with their known phases by at most A=A(D) by Duhamel. Expand the undriven cross element about the driven vectors. The absolute difference is bounded by

    A (||Hξu||+||Hξv||) + A².

Averaged with weight sp this costs O(√p A√E+pA²). The bare contribution has magnitude at most spλ times |〈u,Hv〉| after averaging signs.

To control this last matrix element use **all** surviving paths for the midpoint. Represent every intermediate projection channel too by random bit signs. These diagonal unitaries preserve the same Duhamel estimate pathwise by telescoping the driven intervals. The same expansion and |〈ξu,Hξv〉|≤||Hξv|| give

    |〈u,Hv〉| ≤ (1+2A) 2√(E/s) + A².

Here phases drop out before averaging. This step uses a different dilation only to bound the midpoint. No clock flag is delivered. Since A≤2 and pA²≤4a² (use exp(4x)≥(4x)^k/k! for k=2,4 according to the limiting control), we obtain

    E ≤ C [(a+λp)√E + a²].

Absorbing half of E proves the upper bound uniformly, including zero budget.

## RCH3 · PROVED · Continuous consequence

Under [779](../phase-779-local-pair-minimax/FINAL-MEMO.md) LPM2–4 assumptions the minimax order is min(1,(Nb)^(−2β/(2β+1))+1/(Nbh²)), interpreted as constant at b=0. For the residual strategy measure a uniformly chosen equatorial X or Y on the surviving block, zero elsewhere. Double the signed result with the appropriate real or imaginary unit and divide by sλp/2 to estimate exp(iθ) unbiasedly with second moment O(1/(λp)²) for s bounded below. Choose the larger scale against CVO4. For the converse HIN2 applies RCH2 to each classical program after independent offset averaging, giving the adaptive overlap bound for LPM3–4.

The crossover a comparable to λp concerns orders only. The receipt checks the block formula and polynomial constants. A free terminal coherent measurement remains a resource assumption. Next price the transfer to that readout during continued noise. No hardware or universal ceiling claim.
