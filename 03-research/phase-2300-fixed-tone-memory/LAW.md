# A fixed-size detector with a tunable capture alphabet

## Record check
[2299](../phase-2299-causal-split-loader/LAW.md) used growing rank and slew. [926](../phase-926-slew-aperture-loader/FINAL-MEMO.md) priced a growing register. Here only one terminal occupation per rail is visible. [Screen](bibliography/) is preliminary. The sine-to-cosine stability step was added to handle nonzero traces.

## FT2300A · CONDITIONAL · Contract
Keep 2295A's positive-frequency pair with B≥200 and p≥1/2, and 2296A's two independent negative-frequency gauge-invariant quasifree backgrounds with fresh matched blanks. Fix B and known terminal efficiency η>0. In each of n blocks (two windows) choose both rails' settings before observing that block, possibly from previous records. Each empty one-level register captures a row with analysis vector

    v(t) = [a u_x(t)+b u_y(t)]/4,   u_x(t)=√2 sin(πt) exp(ixt),

on the unit aperture with x,y in [0,1] and complex |a|,|b|≤1. Read only terminal occupations, with independent thinning. This bounds tone range, not Fourier support of compact gates. Since ||v||≤1/2, the scalar inverse of 2299B gives physical coupling conj(v)/√(1−∫_t^1 |v|²) in dimensionless time. Its peak and slew are uniformly bounded by the denominator floor √(3/4) and the uniform bounds on v,v'. Both endpoints vanish and action is at most log(4/3) per rail per window. Physical peak and slew scale as T^(−1/2) and T^(−3/2). Precision of synthesis, initial reset and occupation readout are trusted. The discarded line is unavailable.

## FT2300B · PROVED · Sharp order for this receiver
For expected half trace norm loss of the normalized transmitted orbital density τ, the minimax risk over A is comparable as n tends to infinity to

    log log n / log n.

Constants may depend on B and η. This is uniform over allowed independent rail backgrounds including the full sea. It does not lower bound arbitrary bounded-slew instruments. Throughout, increasing the sample budget permits finer tone choices.

## FT2300C · PROVED · A finite matrix of observed moments
Write R=QρQ* as in 2295. For each rail take the injected bit minus the matched blank bit. By the compression proof of 2296B the product divided by η² has mean ⟨v₁⊗v₂,R v₁⊗v₂⟩ and absolute value at most η^−2. The two local blank means cancel even when occupation varies between blocks subject to the matching contract. Use the grid l/m for l=0,...,m. With ζ ranging over fourth roots of unity, summing ζ times the projector onto (u_x+ζu_y)/4 (unnormalized outer product) gives |u_x><u_y|/4 by expansion. Applying this separately on both rails gives every grid matrix element with absolute coefficient sum at most 256. Allocate blocks evenly to the 16(m+1)^4 ordered settings, ignoring leftover data but charging them. For n at least twice this count the entry root mean square error is ≤Cη^−2(m+1)²/√n by bounded variance and triangle inequality. No independence across reconstructed entries is needed.

## FT2300D · PROVED · Extrapolate then undo the boundary weight
Let K grow, J=128K, m=ceil(32πJ). Interpolate u_x in x on the grid of C. For |x|≤πJ each real and imaginary component of exp(ixt) has derivative of order m+1 bounded by one for 0≤t≤1. The real interpolation remainder (subtract the interpolant and a multiple of the nodal polynomial vanishing also at the target, then apply repeated Rolle) gives L² error ≤2(πJ+1)^(m+1)/(m+1)! ≤2·2^(−m) using k!≥(k/e)^k by integration of log. The sum of absolute Lagrange weights is at most

    (πJ+1)^m m^m 2^m/m! ≤ [2e(πJ+1)]^m

by the grid denominators. The first J normalized sines are sums of at most J such modulations by the finite geometric identity sin(jθ)/sin θ=Σ_{l=0}^{j−1} exp(i(j−1−2l)θ). Therefore their substitution error is ≤2J·2^−m per vector. In each two-rail matrix entry telescope four factors using ||R||≤1 and the approximants' norms ≤2. The deterministic error is O(J 2^−m), while the root mean square statistical term is ≤exp(C K log(K+1))/√n by C and the fourth power of the coefficient bound. A J² by J² error matrix costs at most J³ times the uniform entry root mean square bound in expected trace norm, by Hilbert-Schmidt summation and square root of rank.

Let S project onto these J sines and C_K onto cosines 0 through K−1. For j>J and k<K the sine-cosine overlap has magnitude ≤4/j by product-to-sum integration, including k=0. Thus ||(I−S)C_K||²≤16K/J≤1/8. The map S on the cosine space has a left inverse D on the sine space of norm ≤2 (inverse on the image, zero on its orthogonal complement). Apply D⊗D on both sides of the estimated sine matrix with adjoint on the right. This multiplies trace error by at most 16. On the true doubly cosine-truncated R the procedure is exact. The mass outside C_K⊗C_K is ≤B/(πK)² by 2295B before normalization. The corresponding trace truncation error is at most twice its square root by factoring through √R. Hence the inverse adds at most O(√B/K) approximation error by triangle inequality, without assuming the gated wave vanishes at the boundary.

Hermitize, take positive part and normalize as in 2296D. Choose K=floor(c log n/log log n) for sufficiently small fixed c>0 so the statistical term including J³ is O(n^−1/4). This proves the upper order. The large extrapolation weights make this an asymptotic existence result only.

## FT2300E · PROVED · Positive-frequency adversaries
Use the baseline g of 2295D, of squared derivative norm 50 and aperture mass s>3/4. For integer m≥1 construct a unit positive-frequency h with

    ⟨g,h⟩=⟨Qg,Qh⟩=0,   ∫₀¹ t^j sin(πt) h(t) dt=0  (0≤j<m),

where here Q is single-rail restriction. Require ||Qh||²≥1/2 and ||h'||≤C₀m. Indeed take 4(m+2) disjoint consecutive positive frequency bands of width W=100 starting at zero. In each use the normalized constant spectrum times exp(−iω/2). Each packet has outside mass ≤8/(πW) by the pointwise amplitude bound 2/(√(2πW)|t−1/2|). The total outside trace on their span is ≤4(m+2)·8/(πW). Fewer than half the eigenvalues of the compressed outside projection exceed 1/2. The remaining subspace has dimension greater than m+2 and thus meets all m+2 complex linear constraints nontrivially. Normalize and use C₀=12W by spectral support. Taylor's integral remainder at zero gives |⟨u_x,Qh⟩|≤√2/m! uniformly in the tone interval.

Set a=1/(C₀m), f±=(g±a h)/√(1+a²). Use f± on the first rail and g on the second. Total squared frequency moment is ≤(√50+1)²+50<200, pair transmission ≥s²/(1+a²)>1/2. Their normalized gated targets have half trace separation 2a√s ||Qh||/(s+a²||Qh||²) ≥c/m by the pure-state formula. All first-rail bit probabilities differ by ≤C a/m! by the capture overlap bound and the common additive background. Second-rail and blank laws agree, and the two rails factor on this product input. This argument works even with a fixed filled negative half-line.

## FT2300F · PROVED · Adaptive converse
At identical pasts couple the common setting randomization. The one-step total variation bound of E then sums to ≤C n a/m! on the whole history by telescoping. For m=ceil(3 log n/log log n), log(m!)≥m log m−m eventually exceeds 2 log n. Thus variation is below half for large n. Integrating the triangle inequality over the common part of the two laws gives maximum expected loss at least a quarter of their separation. This proves B. A single source pair chosen once for each sample size suffices against all adaptive policies.

## FT2300G · NO-GO · Permanently finite alphabet
For L fixed tone values use m=max(1,L) in E and replace the polynomial constraints by exact orthogonality to the L modulated vectors. The dimension argument still holds and all records agree exactly for every n, even with arbitrary allowed mixtures of those tones. Thus worst-case risk is at least c/max(1,L). The upper schedule uses O(log n/log log n) distinct tones, order necessary for deterministic fixed menus at the target risk. A fixed interval is not a fixed finite menu.

## FT2300H · NUMERICAL · Checks
The [script](checks/control.py) checks interpolation on rational polynomial data, allocation and elementary source inequalities. It does not reproduce a hardware experiment.

## FT2300I · OPEN · Next
Does a causal controller with finite precision but a growing digital pulse alphabet achieve a faster rate under the same action and slew ceilings? The lower bound uses analytic dependence on a bounded tone range, not just the derivative bound.
