# Thermal orbit curvature and the weak-polarization law
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1978 A–E](../phase-1978-dual-vacuum/LAW.md), [1980 B–D](../phase-1980-recursive-exchange/LAW.md), [1981 A–C](../phase-1981-compressed-exchange/LAW.md). This changes the step length and the error estimate of the recursive construction. The admissible storage and decoding resources are unchanged.

## EC1982A · PROVED · Statement
Use the infinite dyadic thermal pair at fixed 0<p<1/2, b=1−2p, s=√((1−p)/p), λ>0 with λ/p≤1/8 and 12s²λ≤1. Let β₋ and β₊ be the lower and upper powers of optimal mean Shannon regret with d coherent levels and free labels, as in 1981. For integer g≥0 define

    c=2p(1+s)²=2+2√(1−b²),   M=1+c 4^(−g),
    η=1−b²/M,    a_g=2−log₂(η)/(g+1).

Then β₋≥F(a_g), where F(a)=a/h(q_a) from 1981, q_a maximal in [p,1/2] with binary relative entropy to p at most a. In particular as b decreases to zero, after taking the memory limits,

    1/4 ≤ liminf (β₋−2) ln(2)/b² ≤ limsup (β₊−2) ln(2)/b² ≤ 1.

Thus both optimal exponent gains have exact quadratic order. Neither a limiting coefficient nor equality of the two powers at fixed polarization is asserted.

## EC1982B · PROVED · Orthogonal tangent components
At one step use the notation of 1980B. A fresh spin has weight w and lowering matrix a=e01. The next g sites are spacers. Beyond them W is the transformed lowering sum and L the bare retained target, both lowering with norms ≤w 2^(−g). Put J=W−L, r=||J*||_ρ and

    K=(J* a−a* J)/w,   X=w a*+W*,   Y=w a*+L*.

Here ρ is the thermal product. K is skew-adjoint and preserves excitation count. In the thermal inner product Tr ρ A*B, the map D(A)=[A,K] is skew-adjoint because K commutes with ρ. By the fresh-spin calculation of 1980B with coefficient one, ||K||_ρ=√(2p) r/w. Moreover

    DX=−Z J*+[W*,K],       DY=−Z J*+[L*,K].

In both sums the first term is diagonal on the fresh spin and the second is off-diagonal there. They are orthogonal even for a correlated operator J on the suffix. The product reference across the fresh spin is essential. Right multiplication by either raising operator W*,L* costs at most s times its norm by 1980B. Consequently both tangent norms squared are bounded by

    r² + (1+s)² w² 4^(−g) ||K||_ρ² = M r².

Also Re〈X−Y,DX〉_ρ=−b r² by the same orthogonality and the thermal mean of Z.

## EC1982C · PROVED · Global step certificate
Let f(t)=||exp(tD)X−Y||_ρ². The exponential acts by conjugation with exp(tK) on the right and is unitary in this inner product. Therefore f(0)=r², f'(0)=−2b r² and, differentiating the cross term and moving one derivative,

    f''(t)=2 Re〈exp(tD)DX,DY〉_ρ ≤ 2 M r².

The estimate holds at every real t, including for large operator norm relative to thermal residual. Integrating twice for t≥0 gives f(t)≤(1−2bt+Mt²)r². Choose t=b/M to get f(t)≤η r². At r=0 the update is identity. At b=0 the certificate gives no contraction. The argument does not discard a higher-order term.

## EC1982D · PROVED · Iteration and weak limit
Apply C at each of floor(n/(g+1)) steps of 1980D. The rotation still commutes with total excitation. Spacers are unchanged and the next suffix is a conjugate of the original sum, so the same norm hypotheses recur. The adjoint error after retaining n spins is ≤2^(−n) η^(floor(n/(g+1))/2). The lowering error is smaller by s. Truncate the input at ceil((1+a_g/2)n) as in 1980D. The squared error for either spin is O(2^(−a_g n)). Applying the cutoff and flag accounting of 1981B–C gives the stated F(a_g) bound.

Choose g=1. Since M≤2 and h≤1,

    β₋−2 ≥ −(1/2)log₂(1−b²/2) ≥ b²/(4 ln 2).

For b²<3/4, [1978](../phase-1978-dual-vacuum/LAW.md) gives β₊−2≤−log₂(1−b²). Divide and use x≤−ln(1−x)≤x/(1−x) for 0≤x<1. These bounds apply separately at every allowed signal. They do not control finite-memory prefactors uniformly as the signal approaches zero. Near zero polarization the diagonal power is exactly two by 1970A.

## EC1982E · PROVED · Fixed comparisons
At p=1/5, λ=1/128, g=1, one has η=77/95. Thus β₋≥2+(1/2)log₂(95/77)>2.15 since 95^10>8·77^10. The cap is log₂(25/4).

At p=1/4096, λ=1/65536, g=6, one has 1−b²<1/1024 and c<33/16. Hence η<(1/1024)+(33/16)/4096<1/660. Since 660³>2^28, a_g>10/3. Take q=9/25. The integer test 25^100<2^95 9^36 16^64 gives h(q)<19/20. Thus K(q)≥12q−h(q)>10/3. Applying 1981B–C with this trial cutoff yields

    β₋ > (10/3)/(19/20)=200/57.

The upper power remains below 25/6 by 1973E. The previous achievable bound of 670/207 was weaker. No fixed-size experimental gain follows.

## EC1982F · NUMERICAL · Controls
[Exact checks](checks/control.py) and [output](experiments/control.txt) test independent graded suffix matrices, thermal orthogonality, the curvature identity at zero and scalar comparisons. The global certificate uses unitarity, not time sampling.
