# A power separation by exchanging the entire residual
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1979](../phase-1979-exchange-coding/LAW.md), [1970 A](../phase-1970-suffix-tilt/LAW.md), [1975 E](../phase-1975-thermal-roof/LAW.md), [1978 A](../phase-1978-dual-vacuum/LAW.md). The essential change from 1979 is to feed the transformed operator error, including all earlier remainders, into each successive rotation. The single-site coefficient below minimizes the leading mean square instead of imposing exact centering.

## RE1980A · PROVED · Statement
Fix 0<p<1/2, b=1−2p, s=√((1−p)/p), λ>0 with λ/p≤1/8 and 12s²λ≤1. Use the infinite dyadic thermal pair and mean sign Shannon regret of 1979. For any integer g≥0 set

    θ=√(1−b²)+2b(1+b)2^(−g).

Whenever θ<1, a common number-preserving encoding with d levels and no classical label achieves

    Δ(d) = O(d^(−α)),    α=2+2 log₂(1/θ)/(g+1).

Here Δ is the unrestricted infimum. For every fixed b>0 sufficiently large g exists. Therefore when p(1−p)≥1/64 the achievable power strictly exceeds the exact diagonal power two of 1970. Part E proves separation also at p=1/4096. No optimality of this power is claimed.

## RE1980B · PROVED · One exchange with a dressed suffix
Work on a finite product with weights w_i=2^(−i) and thermal norm ||X||_ρ²=Tr ρ X*X. A lowering operator maps each excitation sector to the one immediately below, without any locality assumption. For any lowering X,

    ||X*||_ρ=s ||X||_ρ.

Indeed thermal eigenvalues of output words are s² times those of input words. For lowering or raising X, right multiplication by X in this norm costs at most s||X|| by conjugation with ρ^(±1/2). Thus for either grade and any K,

    ||[X,K]||_ρ ≤ (1+s)||X|| ||K||_ρ.

Choose a fresh site i of weight w. The next g sites are untouched spacers. On sites strictly after i+g let W be the lowering sum conjugated by a number-preserving unitary there, and L its target, the bare lowering sum on the retained sites there. Then ||W||,||L||≤w 2^(−g). Put J=W−L and r=||J*||_ρ. Define, with a=e01 on site i,

    K=(b/w)(J* a−a* J),    U=exp K.

K is skew-adjoint of grade zero, so the rotation preserves ρ. Factorization on the fresh spin, orthogonality of the two flip directions and the grade identity give

    ||K||_ρ²=(b/w)² (p r²+(1−p) r²/s²)=2p(b/w)² r².

The small factor √(2p) matters at strong polarization. No bound on the internal complexity of J was used.

## RE1980C · PROVED · Relative contraction including the nonlinear remainder
Write F_t(X)=exp(−tK) X exp(tK). This preserves thermal norm. The fresh-site commutator is C=[w a,K]=−b Z_i J. Thus

    F_1(w a+W)−(w a+L)
      =(I−b Z_i)J + ∫₀¹ (F_t(C)−C) dt + ∫₀¹ F_t([W,K]) dt.

The spacers commute with K. Take adjoints and thermal norms. The first term has norm √(1−b²) r by independence and mean Z_i=b. More generally a real coefficient t instead of b gives squared multiplier 1−2bt+t², minimized at b. The second term is bounded by half the norm of [C*,K], integrating once more. The last is bounded by the norm of [W*,K]. Both use B, since C and W lower. With ||C||≤2b w 2^(−g), their sum costs at most

    (1+s)√(2p) b(1+b)2^(−g) r ≤ 2b(1+b)2^(−g) r,

using √p+√(1−p)≤√2. Therefore the updated adjoint error is at most θ r. The updated lowering error is smaller by s. The argument includes all rotation orders, even if the operator norm of the error is large compared with its thermal norm.

## RE1980D · PROVED · Iteration and passage to the source
Let n=floor(log₂ d), k=floor(n/(g+1)), and m=ceil((α/2+1)n) for n≥1. Retain sites 1 through n. Initially W is the lowering sum on n+1 through m and L=0, so r≤2^(−n). Process sites i=n−g, n−g−(g+1), ... for k steps. At each step the already processed unitary acts strictly after the spacers. Extend by identity and multiply it on the right by the current U, so conjugating the original lowering sum first applies the previous transformation and then F_1. Add the unchanged spacer sum to both target and transformed operator. This restores B's hypotheses for the next step, in particular its operator norm bound from the original geometric sum. Remaining earlier spins contribute no error.

For the resulting unitary V the adjoint difference between V* B V and the retained lowering sum has root error ≤2^(−n)θ^k. As in 1979C apply V* to the input and discard all but the retained sites. For either transverse spin the full intertwining error is at most 2·2^(−n)θ^k+2^(−m), including the unused infinite tail. By 1975E the mean regret is bounded by

    16(1+γ)² λ² (2·2^(−n)θ^k+2^(−m))²,    γ=419/517.

Rounding costs fixed factors, proving A. All generators are fixed by the experiment and independent of the sign and later question. Recursive design is classical specification of operators, with no access to an unknown input during design. The construction permits many-body controls on a growing finite prefix. It prices the retained dimension only.

## RE1980E · PROVED · Comparisons and failure tests
At p=1/4096, λ=1/65536 and g=8, √(1−b²)<1/32 and 2b(1+b)2^(−g)<1/64. Thus θ<3/64<1/16 and α>26/9. In 1970 notation h(1/5)=log₂ 5−8/5>7/10 since 5^10>2^23. Also log₂(4096/4095)<1/4, so K(1/5)<12/5−7/10+1/5<2. Hence the diagonal optimum power is at most 2/h(1/5)<20/7<26/9. This compares asymptotic powers at the same signal, not finite-size probabilities. The unrestricted upper exponent remains below 25/6 by [1973E](../phase-1973-lacunary-converse/LAW.md).

At p=1/5, λ=1/128 and g=5, θ=43/50 and α=2+log₂(50/43)/3. The upper exponent is at most log₂(25/4) by 1978. At b=0 the generator vanishes and θ=1. Keeping no spacers need not certify contraction. This prevents extrapolation to a uniform gain at zero polarization. The diagonal comparison concerns rank-limited energy label effects of 1970, not arbitrary measurements with classical data. No electron hardware implementation or general uncertainty principle follows.

## RE1980G · NO-GO · Local comparison
For K(1/2)<2 even subpower domination of the second-power local energy by the collective H fails on the 1976 feasible family. At d=2^n and m as in D, refine the discard and use 1975B and 1976B as in 1979E. A feasible canonical mixture has H energy O(2^(−αn)), while its local L₂ energy is Ω(4^(−n)) by 1979D on n+1 pairs. The ratio decays exponentially in m. Thus the second-power comparison proposed in 1977 cannot settle the unrestricted exponent.

## RE1980F · NUMERICAL · Controls
[Exact checks](checks/control.py) and [output](experiments/control.txt) test arbitrary dressed lowering entries, thermal factors and scalar comparisons. They do not simulate matrix exponentials. The integral estimate in C is analytic.
