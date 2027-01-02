# Classical preparation memory can support a paid exchange gap
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PE2572](../phase-2572-paid-exchange/LAW.md), [RA2571](../phase-2571-rail-audit/LAW.md). Reopen the source cost by varying the decomposition of hidden blocks. Use source separability in the fixed one-electron-per-input sector, respecting antisymmetry.

## SS2573A · CONDITIONAL · Access
Keep PE2572 with no source flags at the receiver. The source may use common classical randomness. In K=L²((0,∞),dE) choose normalized smooth f,h supported inside (1,2) and (3,4) respectively in fixed positive energy units (normalize any nonzero smooth bumps). Both inputs have two orthogonal rails and the same label space. Require number-preserving coherent rail operations, energy-independent mixers and unresolved label counters as in OC2570. These are continuum packets with no compact time gate. Each pure source term is one occupied spinor per input, a Slater determinant because A and B are orthogonal. No assumption of independently randomized source choices is made.

## SS2573B · PROVED · Original strong point
Prepare in each source a balanced spinor (|0〉f_0+exp(iλ)|1〉f_1)/√2 with its own unit labels. Add a common uniform random quarter-turn to both phases and discard it. Offset the A phase by β for signal only. This removes all rail coherences except the odd pair because the total rail-one occupations differ by at most two. All four populations are 1/4. Write a,b for A's labels at 0,1 and c,d for B's. At relative preparation phase λ_A−λ_B=γ before encoding, the contributions to (x,y) are

    exp(iγ)/2 (〈a|b〉〈d|c〉, 〈a|c〉〈d|b〉).

This follows by tracing |b,c〉〈a,d| with identity and swap. With probability .2 take (f,f,h,h), γ=0. Otherwise take (f,h,f,h), γ=θ. Thus p=.5, x=.10, y=.40 exp(iθ). Even label populations are independent of θ. This realizes the strong point of PE2572D with no entanglement between sources. The second term does use local rail-label coherence. Its label marginal after tracing rails is separable. Standards use the identical mixture without β.

## SS2573C · PROVED · Fully separable frontier at p=1/2
Now require mixtures of products over all four factors A rail, A label, B rail, B label. Each product contributes a complex contrast z of modulus at most 1/2 (twice the product of two local off-diagonal entries bounded by 1/2 each). Its exchange contrast is kz with k in [0,1] by the product swap identity. Triangle inequalities give

    |y| + |x−y| ≤ 1/2.

Conversely choose balanced rail products with common phase randomization as in B. Use identical labels (f,f) across sources with weight 2|y| and relative phase arg y, orthogonal labels (f,h) with weight 2|x−y| and phase arg(x−y), and dephase remaining mass independently to give zero contrasts. Omit zero weights. This proves sufficiency for the contrast region with balanced populations. The point B violates the bound even at θ=0. Thus inter-source separability and full four-factor separability have distinct costs.

## SS2573D · NUMERICAL · Fixed weights and finite risk
Choose x=.04, y=.20 exp(iθ). To keep even counts independent of θ use fixed weights .4 identical and .6 orthogonal. The former uses γ=θ. In the latter set γ to arg(x−y) or that angle plus π with probabilities (1±|x−y|/.30)/2 respectively. Validity follows from |x−y|≤.24. This is a single family with an unrestricted unknown θ. The preparation law must be stable between standards and signals. It is an existence model, not a way to program a compensating phase using an unknown θ. Equivalently split the orthogonal mass into .4 with phase θ+π, .08 with phase zero and .12 independently dephased, so only the same unknown phase element and a fixed π shift are needed.

Apply PE2572C to this fully separable family with 50000 decoded pairs including 25000 standards, n=12500 per quadrature per source type, δ=.25. The uniform squared chord risk upper bound for β is below .007114. Every adaptive rail-only pair-separable strategy has worst-case risk at least 1/81. The minimax ratio is below .577. The controller's hidden classical mixture is a resource. This is neither a non-Gaussianity witness nor a comparison against all label-aware measurements.

## SS2573E · NO-GO · Label access
In D, a local B measurement distinguishing the disjoint energy bands reveals the identical-label flag without disturbing the rails. On that flag the conditional rail contrast is .5 exp(iθ) before encoding. Local rail quadrature gives Fisher information .25 for its angle. Using only this .4 fraction and equal matched standards gives local efficient rate .4·.25/4=.025 per input pair for β, exceeding the four-port-only paid rate .20²/(4·.5)=.02. Unknown θ is priced in both rates by the PE2572B projection. This is a local comparison, not a finite-risk ordering. Hence the gain cannot be attributed to an intrinsically entangled source or claimed against arbitrary local inspection of the labels.

## SS2573F · NUMERICAL · Replay
[Control](checks/control.py) checks weights, overlap products, risk and rates. No finite-duration preparation or device verification.
