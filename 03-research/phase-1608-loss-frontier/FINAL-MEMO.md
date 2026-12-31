# CLOSED · A phase frontier under independent erasure and dephasing
## Record check
[Screen](bibliography/). Reopen [1607 E](../phase-1607-repeated-clocks/FINAL-MEMO.md) with loss inside each interrogation. The control constants and finite cap are post-design. No novelty claim. Separate the ideal elementary query accounting of A–C from the occupied-channel slot accounting of D.

## LF1608A · PROVED · Converse with arbitrary memory
One query rotates a dual-rail qubit by φ with generator Z/2, independently erases it to an orthogonal flag with probability 1−η and otherwise dephases off-diagonals by r. The erasure is independent of the input and discards it. The bath is inaccessible. Write q=ηr², known, 0<q<1. Use at most B elementary calls, arbitrary controls without φ and any ancillas. Loss is squared chord error for direction g=(cos φ,sin φ). Then minimax risk obeys

    R_B ≥ 1/[1+min(B²,Bq/(1−q))].

To prove it, dilate on Z eigenstates z=±1 by attaching the phase exp(i z φ/2) to

    √η |z⟩ |e_z⟩ + √(1−η) |lost⟩ |f_z⟩.

The two bath sectors are orthogonal, f_z orthonormal, and e_z=(√((1+r)/2),z√((1−r)/2)). Tracing the bath gives the stated channel. Set A=√(1−r²) X on the first bath and A f_z=z f_z on the second. Its mean on either output is z(1−q), second moment 1−q. Off-diagonal matrix elements between the two outputs vanish for A and A² by the system labels and diagonal action on the lost sector. Postcompose with the unobserved rotation exp(−iφ A/[2(1−q)]). The resulting isometry V has

    V*V'=0,   V' * V'=q I/[4(1−q)].

Purify the initial state and defer records into orthogonal registers, with unused calls padded by sending a dummy qubit and discarding its output. Fresh bath factors are never controlled again. Differentiating sequentially, the cross term between the entering derivative and each fresh derivative vanishes by V*V'=0. The final squared derivative norm is bounded by Bq/[4(1−q)]. Alternatively omit the bath rotation and use the triangle bound B/2 on the derivative norm. For any measurement, Cauchy–Schwarz on each square-root effect bounds Fisher information by four times the squared norm. This also works for densities with respect to a dominating measure on the finite span of query harmonics. With a uniform prior apply periodic integration by parts to (estimate−g)·g' times likelihood as in 1605 A. The joint score s gives expected error dotted with s g'+g'' equal to one. The squared second factor has expectation 1+E s². This proves the claim, including biased estimation.

## LF1608B · PROVED · Sharp fixed-noise constants and the price of serial probes
At fixed 0<q<1,

    lim B R_B = (1−q)/q.

Here and below the limit is as B tends to infinity. For sufficiency spend order B^(4/5) calls on independent equatorial plus probes measured along X and Y, coding loss as zero. The mean vector is ηr g. Its angle gives residual δ with E|δ|^k=O(B^(−2k/5)) for k=2,6: normalization incurs chord error at most twice the mean error divided by ηr, angular error at most π/2 times chord, and expansion of centered even moments leaves only index tuples with each index repeated at least twice. Zero mean estimates may be assigned any angle.

Use the remaining even n=B−o(B) qubits in the symmetric spin J=n/2 representation, J_a the sum of Pauli a divided by two. In the J_y eigenbasis choose phases so J_x has positive nearest-neighbor entries √((J−m)(J+m+1))/2 (from the spin ladder action, equivalently counting single flips in normalized uniform weight states). Prepare the normalized positive sine vector on integers |m|≤floor(n^(1/4)), zero elsewhere. Then E J_y=0, Var J_y=O(√n), and μ=E J_x=J−O(√n): the adjacent amplitude sum is cos(π/(2 floor(n^(1/4))+2)) and each used doubled entry differs from J by O(1). Hence Var J_x≤J²−μ²=O(n^(3/2)).

After compensating the coarse angle, measure each Y/2 with zero for loss, choosing orientation so the rotated expectation is positive μ sin δ before noise. The sum divided by ηr μ estimates the residual. Conditional mean is sin δ. Distinct-site second moments scale by (ηr)², while each second moment becomes η/4. Thus conditional variance is

    [Var(J_y cos δ+J_x sin δ) + n(1/q−1)/4]/μ².

The first term in the numerator averages to o(n) by the two variance bounds, the residual second moment and Cauchy–Schwarz. Mean squared sine bias is O(E δ⁶)=o(1/n). Add the estimate to the coarse angle, using chord ≤ absolute angular difference. This matches A uniformly. This construction allows growing entangled preparations and does not price their synthesis.

For comparison restrict to independent fresh qubits, each given a chosen integer length w without intermediate controls except stopping on erasure. No quantum state carries between attempts. Lengths and measurements may depend on earlier classical data. If reserved slots are charged in full put c_w=w. If a flag frees the remaining slots immediately put c_w=Σ_{i=0}^{w−1}η^i. In either convention the exact analogous limit is

    1 / max_{w≥1} [w² q^w / c_w].

Indeed the surviving qubit has transverse Bloch radius at most r^w. For Bloch vector b and derivative b' perpendicular to b, H=b'·σ solves ρ'=(Hρ+ρH)/2, giving Fisher at most ||b'||² by the effect argument of 1603 C. The flags carry no score. Thus each attempt costs conditional mean c_w and earns at most w²q^w. Sum conditional scores and costs over attempts (truncate announced lengths to remaining budget). Periodic integration gives the converse. This comparison excludes retained ancillary probes. The maximum exists by exponential decay.

For attainment use the same coarse stage, repeat a maximizing length and measure the surviving plus probes in phase quadrature at the coarse setting. Conditional on the survival pattern, divide their signed mean by w r^w, obtaining mean sin(wδ)/w and variance at most 1/(number surviving times w² r^(2w)). For a rigorous hard cap schedule floor((B−pilot−B^(4/5))/c_w) intended attempts. Abort to the coarse answer if they do not fit or if survivors fall more than B^(4/5) below their mean. Both exceptions have probability o(1/B) by the fourth moment bound O(B²) for sums of independent bounded centered variables divided by B^(16/5). Treat the attempts as pre-sampled for that argument. Survival is independent of quadrature conditional on success. The residual bias is negligible as above. This gives the stated limit.

At η=r=.999 the [enumeration](checks/local.py) gives optimal lengths 333 and 395 respectively. The ratios of asymptotic serial risk to unrestricted risk are in (2.714,2.715) and (2.277,2.278). For full cost compare adjacent w q^w. For early release the numerator decreases beyond 700 and the denominator increases. These are not finite disk gains.

## LF1608C · PROVED · Weak noise crossover with a hard traversal cap
Uniformly for η,r≥1/2 and B≥1 the order is

    R_B = Θ(B^−2 + (1−q)/B).

A gives the lower order. Here is a serial construction; constants need not be small. Write a=−log q. For large B choose W=2^m the largest dyadic integer ≤min(B/C,max(1,1/a)), with C a sufficiently large absolute constant. Use L=floor(B/(C W))≥1. At each scale w=2^i≤W estimate the angle wφ by plus-probe X and Y averages with zero on loss. Their vector magnitude in expectation is (ηr)^w≥q^w≥min(1/8,exp(−1)). Take n_i=ceil(A[m−i+1+log L]) attempts per axis, plus L extra per axis at W. By bounded-variable Hoeffding and the normalization bound in B, absolute wrapped error above π/6 has probability ≤4 exp(−c n_i) for some universal c>0 (each coordinate error ≤1/100 suffices). Choose A so cA≥4. The top mean squared wrapped error is O(1/L) by the variance bound. Total traversals ≤C W L by geometric summation and log L≤L, taking C large after A. Small B can be covered by the trivial loss bound.

Lift each new angle divided by w to the branch nearest the previous estimate. If previous scales were good, the correct branch at the next good scale is within (2+1)π/(6w) of the previous estimate, strictly below π/w. If first failure occurs at i, all subsequent corrections are ≤π/2^j at step j, giving final error O(2^−i) including i=0. Thus failure contribution is bounded by a constant times Σ 4^−i exp(−4(m−i+1)) / L, of order 1/(W² L). The successful contribution has the same bound by the top error moment. Since W is comparable to min(B,1/(1−q)) up to universal constants, this proves the order. The expression extends to q=1 by taking 1/a infinite. This removes the fixed multiplicity restriction of 1607, not the cap. Control layers are excluded here.

## LF1608D · NUMERICAL · Transfer to a filled electron receiver
Use exactly the [1607 C,E](../phase-1607-repeated-clocks/FINAL-MEMO.md) digital five-word protocol. Each attempt at bit i costs d_i=2^i+4+3·1_{i=0} slots even on failure, preserving 550 slots per clean word. A fresh independent work qubit succeeds with probability p_i=.999^d_i. Retain the earlier classical bits and retry only the failed bit with the same basis and offset. This requires a herald before accepting the bit and independent fresh phase noise. Conditional success probabilities are state independent. Consequently the uncapped time T is a sum of five independent copies of each scaled geometric waiting time, independent of the successful data. Its mean is Σ 5d_i/p_i<3264. Its variance is Σ 5d_i²(1−p_i)/p_i². For z=1.004 all denominators below are positive and

    Pr(T>8000) ≤ z^−8000 Π_i [p_i z^d_i/(1−(1−p_i)z^d_i)]^5 < 8·10^−8.

Abort before exceeding the cap and return zero on failure. For N=100000 expand the reciprocal on success to bound the unconditional successful inverse count by

    1/N + E T/N² + E T²/[N²(N−8000)].

Insert this and the 1607 digital chord upper .000457 into 1605 C with the same gain and one-percent symmetric label errors. [Exact output](experiments/local.txt) gives total risk <.011077. The previous .011234 was an upper certificate, so their difference is not a measured gain. The lower .012277 for any one noisy binary word still separates the experiments. The oracle separable .01006 comparison remains unresolved here. Next test whether pricing the signal and phase jointly changes the optimal allocation when the standards share the signal channel. All four gates and priority OPEN.
