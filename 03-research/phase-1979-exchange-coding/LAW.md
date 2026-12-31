# A logarithmic separation by coherent exchange
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1970 A](../phase-1970-suffix-tilt/LAW.md), [1975 B–E](../phase-1975-thermal-roof/LAW.md), [1976 B](../phase-1976-schmidt-energy/LAW.md), [1977 D](../phase-1977-local-comparison/LAW.md), [1978](../phase-1978-dual-vacuum/LAW.md). The auxiliary two-copy comparison is needed only on the converse side. No second physical sample is supplied.

## EX1979A · PROVED · Separation
Fix 0<p<1/2, b=1−2p, R=(1−p)/p, λ>0 with λ/p≤1/8 and 12Rλ≤1. Use the infinite thermal pair, mean sign Shannon regret in nats and d coherent levels with free classical labels. Let Δ_diag denote the rank-limited diagonal label class of 1970A and Δ the unrestricted optimum. As d grows,

    Δ(d) ≤ C(p,λ)/(d² log₂ d).

If p(1−p)>1/64, then Δ_diag(d)≥c(p,λ)/d² with c>0. Thus the ratio of diagonal to unrestricted regret grows at least logarithmically. This is a loss ratio, not an unbounded information gain. Both losses tend to zero. The unrestricted power may still be two. Constants here are not uniform as b tends to zero.

## EX1979B · PROVED · Exchange identity
Take n=floor(log₂ d)≥1 and a longer prefix m. Write B=B₀+T for the weighted lowering sum of 1976 split after n, w_i=2^(−i), τ=2^(−n). Define

    A=Σ_{i≤n} e01_i/(n b w_i),   K=T* A−A* T,   U=exp K,
    Z̄=Σ_{i≤n} Z_i/(n b),         Z_T=Σ_{i>n} w_i² Z_i.

K is skew-adjoint and conserves total excitation, so U commutes with the thermal product ρ on m spins. The identities [B₀,A*]=Z̄ and [T,T*]=Z_T give

    [B,K]=−Z̄ T+Z_T A.

In particular ||T||≤τ, ||A||≤2/(n b τ), ||K||≤4/(n b), ||Z_T||≤τ² and ||[B,K]||≤3τ/b. Integrating the derivative of exp(−tK) B exp(tK) twice and using unitary invariance gives

    ||U* B U−B−[B,K]|| ≤ ||K|| ||[B,K]|| ≤12τ/(n b²).

Using the first commutator before estimating the remainder is essential to retain the small tail scale.

## EX1979C · PROVED · A single encoder for both questions
Set J=U* B U−B₀. In the norm ||F||_ρ²=Tr ρ F*F, both J and J* have norm at most

    r_n=τ(√(1−b²)/(b√n)+2/(n b)+12/(n b²)).

Indeed the leading term (I−Z̄)T has centered independent prefix factor with variance (1−b²)/(n b²), and the tail factor and its adjoint have norm ≤τ. The other terms are bounded in B. The same rotation therefore works for both X and Y.

Apply U* to the m-site input and retain the first n spins, discarding the rest. No label is necessary. For each question take the stored prefix spin (B₀+B₀* or (B₀−B₀*)/i). Its intertwining error against the m-site spin has root norm at most 2r_n by thermal invariance. Against the full spin this is at most 2r_n+2^(−m) by the tail norm. The stored spins have norm ≤1 so the forward series and spectral reports of 1975E apply with sum of squared errors ≤2(2r_n+2^(−m))². Hence

    Δ(d) ≤ 16(1+γ)² λ² (2r_n+2^(−m))²,    γ=419/517.

For example m=2n gives A by 2^n>d/2. The design initially allowed measuring discarded bits. The bound uses only the reduced state. Number conservation here refers to the model excitation count. No laboratory bandwidth or interaction cost is asserted.

## EX1979D · PROVED · A constant local lower bound
Use the local L₂ of 1977 on N=ceil(log₂ d)+1 pairs, input marginal ρ and Schmidt number ≤d. We prove Tr Ω L₂≥c₀ 4^(−N) with c₀>0 independent of N when K(1/2)=−log₂(4p(1−p))/2<2. Suppose otherwise. At fixed N zero is impossible by the unique product ground state and rank, so take a sequence with δ=4^N Tr Ω L₂→0.

Use the input suffix filters Ω_j of 1977D with q=1/2. For k=N−j the unfiltered probability of Q_j is ≤δ 4^(−k). Choose K(1/2)<a<2. Split the suffix likelihood at 2^(ak) δ^(−1/2). Since it commutes with Q_j, the filtered failure in Ω_{j+1} is at most

    √δ 2^(−(2−a)k) + Pr_q(log₂ likelihood > ak + (1/2)log₂(1/δ)).

For each fixed k the second term vanishes eventually. For k≥1 it is bounded by exp(−c k) by Hoeffding with c=2(a−K(1/2))²/(log₂ R)². For k=0 it is zero once δ<1. Hence the sum over k of square roots of these bounds tends to zero by geometric domination. The compression, one-site filtering and trace contraction argument of 1977D now gives trace norm convergence of Ω_1 to N maximally entangled pairs. Their overlap probability is at most d/2^N≤1/2 by Schmidt number, a contradiction.

## EX1979E · PROVED · Diagonal benchmark
For a strategy in 1970A pad to m≥N by reading otherwise unused spins in their energy basis as extra labels. Allow m arbitrarily large. Each original label branch can be replaced by a single map W with W*W equal to its effect and output dimension d, followed by the original conditional processing. Indeed take the square root into its support, identify that support isometrically with a subspace of the memory and compose the original Kraus operators with the inverse square root there. Their squares sum to the support projection, so extend the channel arbitrarily on its complement. Finite-dimensional spectral calculus and Gram–Schmidt on the projected coordinate vectors in order provide measurable choices. Thus the original decoding can be simulated, and each refined W*W remains diagonal of rank ≤d.

For such an encoder of regret g, 1969A as used in 1975D bounds the sum of optimal prefix residual squares by 392g/(λ²(1−γ)²). The ignored tail adds a centered term so dropping it is harmless. By 1975B this sum is the average f of the diagonal densities A proportional to √ρ W*W √ρ. Their canonical matrices √A give a feasible Schmidt mixture. By 1976B, R f(A)≥E(√A). On diagonal matrices the different flip outputs are orthogonal and each local diagonal pair (x,y) costs 2|x−√R y|². Thus E(√A)=2(1+R)〈√A,L₂ √A〉 exactly. Restrict to N pairs by partial trace, preserving the input marginal and Schmidt bound. Part D and 2^N≤4d prove A. This argument uses the label rank assumption. It excludes no encoder merely for having a single trivial classical label with identity effect of large rank.

Corollary (PROVED). In the interval of D there is no length-independent positive constant in H≥c L₂, even in expectation on the constrained mixtures. Indeed the m=2n encoder of C has finite-prefix sum of squared spin errors ≤8r_n². Refine the discarded tail in a basis and keep the same readouts. By 1975B and 1976B its canonical mixture has H energy ≤8R r_n², whereas D on the first n+1 pairs forces local energy at least c₀ 4^(−n−1) for d=2^n. The ratio tends to zero. A subpower comparison remains possible.

## EX1979F · NUMERICAL · Controls
[Exact checks](checks/control.py) verify the exchange sign, both commutator terms and thermal fluctuations on finite chains. [Output](experiments/control.txt). No asymptotic conclusion relies on finite tests.
