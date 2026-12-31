# A rotation-orbit converse without an energy partition
## Record check
[Protocol](DESIGN.md), [1965](../phase-1965-modular-inversion/LAW.md), [1966](../phase-1966-shannon-price/LAW.md), [1968](../phase-1968-cutoff-converse/LAW.md), [screen](bibliography/). The argument bounds arbitrary normal encoders with d levels and free classical labels. It does not use deleted matrix entries.

Use 1966 notation. Let p=(1−b)/2, R=(1−p)/p, λ=uc>0 and assume λ/p≤1/8 and 12Rλ≤1, a smaller signal range than 1966. Write Δ_d for the optimal mean Shannon loss to unrestricted input retention. Below log₂ denotes base two. We prove, for 1<z<2 satisfying the two-step test in C,

    limsup_{d→∞} −log₂ Δ_d / log₂ d ≤ 2 log₂(2/(z√p)).

At p=1/4096, c=1/65536, u=1, one can take z=147/100, giving a strict improvement from 13 to 12+2 log₂(200/147). The equal-signal trace comparison remains admissible. This example has smaller c than the numerical witness in 1967.

## OC1969A · PROVED · Intertwining in the original thermal state
Let s be the thermal product, W the storage isometry in its GNS input representation, and ||D||_s²=s(D*D) for dilation columns with input-algebra square. For an input operator A write r(A) for a right multiplier bound ||DA||_s≤r(A)||D||_s. A modular word of ratio r has bound √r times its norm by moving the word across the thermal state, since its product with its adjoint is in the centralizer. Equivalently check on local densities and extend by normality. Thus for U=λΣ 2^(−j) e_{01,j}, both U and U* have right bounds ≤λ√R. For T_P the 1965 posterior, r(T_P)≤1/5 by the weighted absolute series in 1965B: each word evaluated at U,U* costs at most its total grade weight times λ to its length, by expanding site indices and summing their positive dyadic weights. Norm convergence permits passage to the limit. Our assumption implies 2√R λ≤1/6 since 2√(p(1−p))≤1.

Given a strategy with mean regret g, use B_P the stored first posterior moments from 1966A. For each P the positive integral there on 0≤t≤1 gives some sign and t with

    ||(B_P W−W T_P) R_T||_s ≤ √(30g/4),

since the individual regret is at most 2g. Multiplying on the right by (1+t)I±T_P costs at most 11/5. Hence each posterior error is ≤7√g.

Let B=(B_X+iB_Y)/2, T=(T_X+iT_Y)/2. Then ||B||≤λ/√(1−b²), so 2√R ||B||≤λ/p≤1/8. Use the iteration V₀=0, V_{l+1}=B−G(V_l,V_l*) from 1965D, with the stored B in place of T. The ball of radius ρ=1/(12√R) is invariant since 1/8+11/360<1/6. The limit V exists in the stored algebra by operator norm contraction. For the maximum of the two errors ||V W−W U||_s and ||V* W−W U*||_s the nonlinear difference costs at most γ=419/517 times that maximum. Indeed telescope each word with left stored factors bounded by ρ and right input factors bounded as multipliers by λ√R≤ρ. Use the absolute derivative sum of 1965C for G and its adjoint. Thus the maximum error is at most 7√g/(1−γ).

Taking V+V* and (V−V*)/i divided by λ produces stored self-adjoint L_P with

    ||L_P W−W S_P||_s ≤ 14√g/(λ(1−γ)) =: e.

## OC1969B · PROVED · Transport on a complete orbit
Fix P=X or Y and N=2^n. Let S_n be its n-site prefix. The orbit of the all-zero energy word under exp(iπk S_n), 0≤k<N, is an orthonormal basis of the prefix: each P word has overlap modulus N^(−1/2) with the initial word and the midpoint eigenvalues have spacing 2/N. This is the discrete Fourier orthogonality identity. Use the tail thermal state throughout. In the GNS representation take an initial unit vector ξ implementing the pure zero prefix times that tail (the finite prefix representation has multiplicity, which can be held fixed). The uniform mixture of the orbit vector states restricts to the trace prefix times thermal tail, denoted t_n.

Put D=L_P W−W S_P. On the continuous orbit at time t the product state is bounded in order by s times

    p^(−n) ∏_{j=1}^n [sin²(t/2^j)+ε² cos²(t/2^j)],    ε=√(p/(1−p)).

This follows from the inverse-density expectation of each rotated rank-one projection. Thus ||D exp(it S_n)ξ|| is at most e times the square root of that expression. By differentiating the unitary intertwining path, for every starting orbit vector at πk and duration πl, 0≤l≤N, the norm error between exp(iπl L_P) W and W exp(iπl S_n) on that vector is bounded by

    e π N p^(−n/2) I_n + πl/N,
    I_n = ∫₀¹ ∏_{j=0}^{n−1} f(2^j x) dx,
    f(x)=√(sin²(πx)+ε²cos²(πx)).

Indeed integrate the square-root cost over at most one full period πN, and use ||S_P−S_n||≤1/N for the replacement. The same bound holds for the root mean squared column error in t_n by averaging the orthonormal orbit. No orbit needs to be physically prepared by the encoder.

## OC1969C · PROVED · A strict gain from dyadic frequencies
On periodic bounded functions let L_f h(x) be the average of f(y)h(y) over the two preimages of x under doubling modulo one. Then I_n=∫ L_f^n 1.
Set v=ε². Direct squaring on the two preimages gives

    (L_f 1(x))² = [1+v+√(4v+(1−v)²sin²(πx))]/4.

Cauchy–Schwarz over the two preimages bounds (L_f² 1)² by the product of the mean of f², namely (1+v)/2, and the mean of (L_f 1)². In the latter use concavity of the square root and mean squared sine 1/2. By positivity the operator norm is tested on 1. Thus a sufficient test for ||L_f²||∞≤z^(−2) is

    (1+v)(1+v+√(4v+(1−v)²/2))/8 ≤ z^(−4).

It implies I_n≤z·z^(−n) by positivity and ||L_f||≤1. The strict gain over 1966 requires z>√2. At p=1/4096, ε<1/63 and z=147/100 passes by [rational checks](checks/control.py). A discarded shortcut attempted to telescope the sine product. The double-angle telescoping formula applies to cosine, so the argument above instead uses the two-preimage estimate.

## OC1969D · PROVED · From phases to words
Write A=2/(z√p)>1. Suppose along an unbounded sequence of n the strategy has g≤A^(−2n)/n⁴. By B and C the bound on the root mean square for any l≤M=floor(N/n²) is O(n^(−2)), with constants independent of the strategy at fixed signal. Consider the maximally entangled prefix test of 1966D. For each P let x be the uniform midpoint from the reference measurement and y the spectral readout of L_P. Then

    E |exp(iπl y)−exp(iπl x)|² = ||exp(iπl L_P)W−W exp(iπl S_n)||²_{t_n}.

Expand both sides and condition on each midpoint using the conjugate reference basis. Average over l=1,…,M. If the circular distance between x and y modulo 2 is at least 2/M, the modulus of the averaged exponential of their difference is at most 1/(M |sin(π(y−x)/2)|)≤1/2 by the geometric sum. Hence failure of this proximity has probability O(n^(−4)). On success the word lies in a list of at most 2N/M+2 midpoints. Therefore conditional word entropy in bits given the spectral readout is at most 1+log₂(2N/M+2)+O(n^(−4)) n=O(log n) by including the success indicator. This holds separately for both questions.

The mutually unbiased memory inequality of [1960 C](../phase-1960-factor-memory/LAW.md) now forces n−log₂ d≤O(log n) including free classical labels. For any fixed δ>0 choose n=ceil((1+δ)log₂ d). For all sufficiently large d such a small regret is impossible. Thus Δ_d≥A^(−2n)/n⁴ eventually, and taking δ down to zero gives the asserted limsup. No assertion about the loss prefactor follows.

## OC1969E · NUMERICAL · Scope and checks
[Exact tests](checks/control.py) verify the signal restrictions, the two-step margin and dyadic grid identities. The bound still exceeds the achievable exponent from 1967. It is a strict improvement in a restricted parameter range for unrestricted channels, not an extension of the partition bound to arbitrary channels. At p near 1/2 the sufficient two-step estimate can be vacuous.
