# Redundant quantum frames separate two loss calibrations
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1938 A,C](../phase-1938-optimized-modulus/LAW.md), [1937 F](../phase-1937-minimax-envelope/LAW.md). Reopen 1938-3 and 1938-4. Post-design additions include the tensor limit and continuous neighborhoods.

## FS1939A · PROVED · Full receiver reduction
Take n distinct unit rays u_i in dimension d with projectors P_i satisfying ΣP_i=I/p, p=d/n, and c=max_{i≠j}|⟨u_i,u_j⟩|<1. Let K=(1+c)/(1−c). The target normal states are orthogonally flagged |i⟩⟨i| ⊗ P_i ⊗ τ, with a common normal spectator τ. Only the last two factors are accessible. The spectator algebra can be type III. Full capture, one classical output record, fixed fallback with no retained side information, no postselection. Use half predual norm loss and worst expected risk over inputs and attacks. Compare unknown uniform deletion up to e, local D≤eG setwise, and total D≤G with D(Ω)≤eI. The attacks below use only label thinning and each passes the specified test on every input.

Every state estimate induces guess probabilities by measuring its flag. The resulting error is at most the distance by the correct flag effect. Conversely reporting a mixture of the targets achieves exactly the guess error by disjoint support. Thus one minus optimal risk is optimal worst success. This is reconstruction of the full flagged state under restriction. The same success formulas apply directly to discrimination of the accessible rays. They are not formulas for estimating just the unflagged ray in trace distance.

Slice any record G by τ to a matrix POVM M. Relative to the finite measure μ=Tr M write M(dy)=T(y)μ(dy) by entrywise densities. T is positive of trace one almost everywhere by a countable dense vector test. Set r_i=Tr P_i T. For private guess probabilities x_i(y) and fallback q_i define

    t_i=∫x_i dμ,   p_i=∫x_i r_i dμ,   D₀=Σ(t_i−p_i)=d−Σp_i,
    J_i=∫x_i(1−x_i)r_i dμ.

Then ΣJ_i≤K D₀. Indeed r_i+r_j≤1+c by the two-projector norm (diagonalize on their span). Hence r_i+r_j≤K(2−r_i−r_j). Sum over unordered pairs with weights x_i x_j to obtain the bound after dropping factors 1−x_i from the nonnegative right side. This prices private mixing without merging outcomes.

## FS1939B · PROVED · Exact small-loss optima
Assume 0≤e≤p/(K+2). The optimal successes for the matrix receiver without accessible spectator are as follows. The first two also hold with any fixed spectator.

    S_uniform = (1−e)p+e/n,
    S_local   = p[1−e(1−1/n)],
    S_total   = p−e(1−1/n).

Use G_i=pP_i tensored with identity and uniform fallback. Only deleting the correct label can hurt. Its lost probability is bounded by ep locally or e in total. For uniform deletion the rate e is worst. This proves achievability. The converse for uniform follows by averaging at rate e since Σp_i≤d.

For each i separately thin clicks with probability α_i x_i(y). The success on i becomes

    [1−α_i(1−q_i)]p_i + α_i J_i.

This is a fixed rule on the physical record, not access to private coins. The worst pair is bounded by the average over these pairs. For local loss choose α_i=e. Writing s for the guaranteed success and b_i=1−e+eq_i gives

    s Σ 1/b_i ≤ d−D₀+eΣ J_i/b_i ≤ d,

since eK≤1−e. By convexity Σ1/b_i≥n/(1−e+e/n). This gives the local converse.

For total loss it suffices to consider receivers guaranteeing at least s₀=p−e(1−1/n). Then t_i≥p_i≥s₀ by the no-loss test. For e>0 choose α_i=e/t_i≤1. In the matrix slice, α_i∫x_i dM≤eI by the trace. **This last inequality alone need not lift to an arbitrary spectator algebra.** For the total converse here take the accessible algebra to be the matrix factor itself or require that the receiver ignores the spectator. The unrestricted spectator case is addressed separately below. In the matrix case summing the attacked successes gives at most

    d−D₀−e(n−1)+e Σ [(1−q_i)(t_i−p_i)+J_i]/t_i
    ≤ d−e(n−1),

because e(1+K)≤s₀. This proves the third formula in the matrix case, including e=0 directly. The gap in risks between total and local is e(1−1/n)(1−p). The total versus uniform gap is e(1−p).

## FS1939C · PROVED · Scope and examples
The matrix restriction on the total converse is substantive. If an accessible pure ancillary system can implement the isometry Vv=(√p⟨u_i,v⟩)_i, the same statistics admit orthogonal projective readout. Explicitly embed the input with a fixed pure ancilla in dimension d times an ancilla dimension at least n, embed the n output coordinates into disjoint outcome subspaces and extend the isometry between input and output subspaces to a unitary by completing bases. Pull back the coordinate-block projections by this unitary. Every total deletion on such a projection is supported there and hence ≤e times that projection. Thus local success is attained even for total loss. The local converse already covers arbitrary spectators. This demonstrates dependence on which algebra the all-state calibration tests, even with the same nominal statistics. No conclusion for arbitrary mixed spectators is needed. The third formula of B throughout applies only to the matrix receiver without ancillary access.

For the real trine take the three unit vectors at angles 0, 2π/3, 4π/3. Direct summation gives p=2/3, c=1/2, K=3. At e=1/8 the successes in B are 5/8, 11/18 and 7/12 respectively. Total minus local risk is 1/36. Total minus uniform risk is 1/24, exceeding e/4. Thus 1938 A cannot transfer to total calibration in general.

For continuous noncommuting families on the matrix receiver include, in each flag, every qubit density within trace distance δ of its trine projector. The total risk is at least its old value by restriction. The local trine policy still reports the original flagged targets. For any fixed admissible attack the output distribution changes in total variation by at most δ by the effect bound. Loss at each fixed report changes by at most δ by the triangle inequality. The local risk rises by at most 2δ. Hence δ=1/200 retains a gap at least 4/225. The accessible state now also varies within each flag. The family still has a discrete hidden sector.

## FS1939D · PROVED · First-order optimal reconstruction modulus
Let Δ(e) be the supremum over unrestricted-receiver reconstruction problems of the optimized total minus optimized unknown-uniform risk, in the single-input, fixed-fallback setting of 1937 F. Each problem specifies the accessible algebra and optimizes over all its POVMs. For 0<e≤2/15 take the largest positive integer k with p=(2/3)^k≥5e. Use all tensor words of length k over the trine. The frame sums tensorize, n=3^k, d=2^k and c=1/2 since two different words differ at least once and equality is attained at one difference. This is one copy of a word state with arbitrary letters, not repeated copies of one unknown letter. Now p<15e/2. By B and 1937 F,

    e−(15/2)e² < Δ(e) ≤ e−e².

Consequently Δ(e)/e tends to one as e decreases to zero. This determines the leading coefficient with both receivers optimized. The dimension grows and the order-e² coefficient is open. For continuous neighborhoods the same leading lower coefficient follows on perturbing each accessible state by at most e², using the argument of C for uniform loss.

## FS1939E · NUMERICAL · Controls
[Code](checks/control.py), [output](experiments/control.txt). Exact rational tests of threshold conditions, gaps and tensor choices. No finite check proves the asymptotic statement. No physical implementation or priority inferred.
