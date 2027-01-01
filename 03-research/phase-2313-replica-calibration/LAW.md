# Second-order weak calibration in a single drifting epoch

## Record check
[2312 C–G](../phase-2312-weak-calibration/LAW.md) supply the calibrated moment oracle and thermal allocation. [2280](../phase-2280-replicated-correction/LAW.md) treats a different replicated residual model. [Screen](bibliography/) is preliminary. The mesh and powers below were chosen by balancing the product variance against weak approximation.

## RC2313A · PROVED · Claim and scope
Under exactly the two-epoch Lipschitz experiment of 2312A, an upper risk bound up to powers of log n is

    n^(−min(1/10,4α/11)).

Thus the nominal power holds for α≥11/40 instead of the previous sufficient 3/10. This is not a necessity threshold. All order bounds below suppress fixed powers of log n. Work separately on each rail with the same G of 2312D (including its random epoch scalar). The notation weak norm means the dual of H¹₀(I).

## RC2313B · PROVED · Local moments
Use dyadic k from 4 through K comparable to n^(2/11). Let A_k be the averaging and endpoint-copy interpolant of 2302C. For Lipschitz G, A_k G has uniformly bounded slope and sup error O(1/k). Its weak error is O(k^−2). Indeed dropping the copied endpoint hats gives the self-adjoint kernel k Σ φ_l(t)φ_l(u) over interior hats. For g in H¹₀ the difference pairing with identity consists of half the integral of the product of the two function differences against this kernel plus the missing mass term on endpoint cells. The difference term is O(k^−2)||g'||₂ by Cauchy-Schwarz and the local difference estimate of 2302C. Combining endpoint copying with missing mass replaces G there by its difference from the nearest interior average, O(1/k), integrated on length O(1/k) against bounded g. Also ||(I−A_k*)g||₂≤C||g'||₂/k: the self-adjoint part has the same local difference bound, and the omitted or copied endpoint terms have norm O(||g'||₂/k) since |g|≤k^−1/2||g'||₂ in those cells.

## RC2313C · PROVED · Noise cancellation by exact refinement
A rejected design measured independently rotated coefficients of the output of A_k−A_{k/2}. Unstructured coefficient noise then loses low-frequency cancellation. A recursive sum of (I−A_{k/2})A_k also fails to telescope. Instead use the **same fine input averages** to synthesize both terms. Write φ_l for fine hats, ψ_j for coarse hats, bars for hats extended by adding the endpoint hat to the nearest interior hat. Then

    A_k−A_{k/2} = Σ_l |√k d_l><√k φ_l|,
    d_l = barred φ_l − (1/2) Σ_j ψ_j(l/k) barred ψ_j,

where l,j run over interior nodes. This follows by expanding the coarse input hats in the fine basis. Away from the outer four fine cells each d_l has integral zero by the coarse partition of unity and hat areas. More precisely this holds for 4≤l≤k−4. All d_l are bounded with slope O(k), supported within distance 4/k of their node and have bounded overlap. At the base k=4 take d_l=barred φ_l. The synthesis list √k d_l has bounded L² operator norm by overlap. Its adjoint acting on g in H¹₀ has coefficient norm ≤C||g'||₂/k by subtracting g(l/k) on zero-integral supports and using zero boundary values for remaining nodes, followed by local Cauchy-Schwarz and overlap. Constants cover the base. Rotate both lists by the same unitary discrete Fourier matrix. Individual input and output functions now have sup O(1), slope O(k), and input endpoints vanish. The synthesis and adjoint estimates are unchanged.

## RC2313D · PROVED · Replicas with predictable drift
In each calibration trial privately draw a uniform label 1 or 2, a uniform level and a uniform rotated index there. Measure the corresponding input coefficient by 2312C–D with M=k, synthesize the corresponding rotated output and multiply by inverse selection probability. For each label average these contributions (zero when unselected) over all m calibration trials, m comparable to n. Denote the estimates X,Y. The conditional means per label at trial t are B_t=A_K G_t plus an O(n^−3) uniform error, where G_t uses that trial's β in place of its epoch mean. The error follows by summing at most O(K) extrapolation remainders; the same bound holds for slopes after allowing K again. Thus the common average of B_t is A_K G. For either label the centered function increment ξ has, conditionally on the past, the bounds

    E |⟨ξ,v⟩|² ≤ C K³ ||v||₂²,
    E |⟨ξ,g⟩|² ≤ C K ||g'||₂²   (g in H¹₀),
    E |ξ(t')|² ≤ C K⁴   (all aperture points t').

Indeed inverse sampling leaves a k factor per level times k² from the bilinear measurement variance, then apply C or sum O(k) bounded point values. Centering only decreases variance. For the averaged centered errors U,V this gives expected squared weak norm ≤C K²/n: use the first bound above frequency K in the sine expansion, the second below K, with weights 1/l². A stronger bound needed for the linear error follows below. At fine nodes the increments are bounded by C K³ (Chebyshev weights cost only logs), hence with probability 1−O(n^−10) the two averaged errors have sup norm O(K²/√n) and slope O(K³/√n), by a union bound on nodes and linear interpolation. Here and below C absorbs polylogs. For the concentration step, bounded martingale differences with bound b and conditional variance v satisfy conditional exponential moment ≤exp(t²v) for |t|b≤1/2 by the exponential series. Iteration and optimizing t give deviations O(√(mv log n)+b log n) for sums, separately on both components.

The weak norm bound K/√n alone is insufficient. For linear terms use directional testing: for any *fixed* g in H¹₀ the root mean square pairing is ≤C√(K/n)||g'||₂. The same holds for Hilbert-valued tests by summing coordinates.

## RC2313E · PROVED · Quadratic term
For fixed bounded v the integral of v UV has root mean square O(K^(7/2)/n) apart from a diagonal term which we bound in expectation. For unequal time indices order the double sum by its later index. Given earlier increments, the first variance bound in D gives conditional variance ≤C K³ ||v||∞² times the squared L² norm of the earlier partial sum. Its expectation is at most C m K⁴ by D and martingale orthogonality. Sum over the later index, divide by m⁴ and use both orders. For equal indices the two raw contributions never coexist. The product of the centered increments is therefore a sum of terms with at most one raw contribution times bounded predictable means. Its expected integral against bounded v is O(K²)||v||∞ per index in absolute value by D. Thus the diagonal costs O(K²/n). Apply these bounds to normalized sine tests and sum squared weighted norms for the unequal part; for the diagonal use the L¹-to-weak embedding. This proves E||UV||_weak ≤C K^(7/2)/n. Complex conjugation of the entire product makes no difference.

## RC2313F · PROVED · Reciprocal command
Write X=G+e₁, Y=G+e₂, including common approximation error A_K G−G. The latter is O(1/K) uniformly, bounded in Lipschitz norm, and O(K^−2) weakly. Clip the procedure by returning an arbitrary density if either fitted modulus anywhere falls below half the known floor or the bounds on sup and slope from D plus the known mean bounds fail. This costs O(n^−10) by D. Use

    Z = (1/X+1/Y)/2 − (X−Y)²/(2 X³).

With ε=O(K²/√n+1/K) on the high probability event, direct Taylor expansion gives
    G Z = 1 − (e₁+e₂)/(2G) + e₁e₂/G² + O(ε³).

Thus same-replica squares cancel. The remainder is O(n^−9/22). The multiplier is uniformly bounded with slope O(n^(1/22)) up to logs. For a fixed Hilbert-valued H¹₀ test the linear terms have expected pairing norm O((√(K/n)+K^−2)||test||_{H¹}) by D and B. Although G contains the random βbar, each inverse power of G is a fixed Lipschitz function times a bounded random scalar, so this directional argument is valid. The product UV costs O(K^(7/2)/n) by E. In mixed products with A_K G−G, that approximation error is also a fixed Lipschitz function times a bounded scalar. Hence use the same directional bound on the centered factor and the weak bound of B on the deterministic square. All these terms are O(n^−4/11) for K comparable to n^(2/11). The O(n^−3) extrapolation remainders are negligible. For random tests where directional bounds are unavailable, the expected weak norm of GZ−1 is O(K/√n+K^−2) by D, E and bounded Lipschitz multiplication (use the uniform cubic remainder).

## RC2313G · PROVED · Thermal allocation
Use conjugate Z on each analysis leg. As in 2312F the common scalar G/F is removed by final normalization. Expand the four residual multipliers about identity. Single errors pair with fixed H¹₀ tests (probe times a filtered amplitude) of norm O(M) times the incident H¹ norm, M=max(i,j), using the notation of 2311E. For terms with two or more errors, take the weak bound on one leg with the other coordinate as spectator. Every additional error costs O(ε) in sup norm since it acts on another variable, never differentiated on the tested leg. For opposite bra and ket sides apply the same argument to one amplitude and bound the other by its L² norm times sup factors. Thus each such term costs O(M ε(K/√n+K^−2)), smaller than O(M n^−4/11). Average over the fixed pure-state decomposition by Cauchy-Schwarz. All bounds are in expected absolute value and the estimate on the good event uses unconditional moment upper bounds.

Rescale the signal couplings in 2312C by M times a polylog multiple of n^(1/22) instead of M to pay for the larger derivative. The stochastic error of 2312G is now bounded up to logs by exp((1−α)b) P⁴ n^(−9/22), where P=ij. This crude common rescaling would lose the high-temperature power. Instead use a scale proportional to M+n^(1/22) up to logs by the product rule. The stochastic trace terms are then bounded by
    exp((1−α)b) [P⁴ n^−1/2 + P² n^−9/22],
because the rank and entry count factor is P min(i,j)≤P². The calibration term is bounded by exp((1−α)b) P² n^−4/11 by the same entry multiplication as 2312G. Keep P⁵ exp b≤√n and P³ exp b≤n^(4/11). The latter controls both smaller-power terms. The omitted and retained sums give the claim by 2312G. No third epoch is used.

## RC2313H · OPEN · Next
[Checks](checks/control.py) cover replica centering and powers only. The quadratic noise cost K^(7/2)/n sets the current mesh. Determine whether targeted randomized sketches can improve it without violating the signal slope budget. The exponent below α=11/40 remains unresolved.
