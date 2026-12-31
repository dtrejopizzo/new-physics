# CLOSED · A high-scoring spin triple that cannot be compressed

## Record check

[965-2](../phase-965-optimal-scalar-cones/FINAL-MEMO.md) left irreducible triples open. Here compression is before the question and must preserve only one joint state's optimal average prediction score. [Design](DESIGN.md), [literature leads](bibliography/), [exact inequalities](checks/qutrit.py), [receipt](experiments/qutrit.txt). This is not a priority claim about measurement compression.

## ISM1 · PROVED · Faithful example

Use the three equally weighted directions (s cos θ,s sin θ,c) at θ=0,2π/3,4π/3 with c=24/25 and s=7/25. Let A be a spin and B a qutrit with basis 1,2,3. Use ordinary Pauli matrices on A and their zero extensions on the indicated pair in B, with Z_23 positive on 2. Set ε=1/50, h=1/500 and Φ=(|0,1〉+|1,2〉)/√2. Define

    ρ=(1−ε)|Φ〉〈Φ|+ε I₆/6
      +(h/2)(X tensor X_23 − Y tensor Y_23 − Z tensor Z_23).

The perturbation norm is at most 3h/2<ε/6. Both marginals are unchanged, with tracial A and faithful B. Writing a=(1−ε)/2, the signed B matrices are diagonal conjugates of

    F = [[ac, as, 0], [as, −ac−hc, hs], [0, hs, hc]]

by diag(exp(iθ),1,exp(−iθ)). This follows by partial trace, including the minus sign from transposing Y on the Bell pair. Before adding the 23 off-diagonal the top block has one negative eigenvalue of magnitude between a and a+hc, and one positive at least a−hc. The third eigenvalue is hc. The omitted term has norm hs. Hence all absolute eigenvalues exceed g=1/1000 and the sole negative eigenvalue −l has a−hs≤l≤a+h(c+s). Since the trace is zero the optimal bias is t=2l, strictly between c and 99/100. The optimal signs U_j=I−2P_j are unique by the gap, where P_j projects onto the negative direction v_j.

For θ=0 take a real normalized negative eigenvector. Relative to its middle component the other two have magnitudes as/(ac+l) and hs/(hc+l). Their squared sum is below 1/9, so the middle squared exceeds 9/10. Every component exceeds d=1/2500 in modulus. The rotated vectors have pairwise absolute inner products greater than 1/2 by the reverse triangle inequality. Their column matrix has smallest singular value at least √3 d, since its rows are the three orthogonal Fourier rows scaled by the respective components. In particular the signs generate an irreducible algebra: a commuting Hermitian operator makes the three nonorthogonal spanning vectors eigenvectors with the same eigenvalue.

## ISM2 · PROVED · Uniform loss with arbitrary finite classical flags

Let a channel from B to a flagged qubit be followed by the best binary predictions after learning the question. One may choose output symmetries W_j separately on each flag by binary optimality. Write K for any nonzero 2 by 3 Kraus matrix of one branch, first rescaled to Hilbert–Schmidt norm one. Let E=K* K and e=max_j ||W_j K−K U_j||_HS. Then E has trace one, rank at most two and

    ||[E,U_j]|| ≤ 2e,     ||(I−P_j) E v_j|| ≤ e.

The first bound uses the residual and its adjoint with ||K||≤1. The second uses U_j=I−2P_j. Put λ_j=〈v_j,E v_j〉. Hermiticity gives |λ_j−λ_k| |〈v_j,v_k〉|≤2e, hence |λ_j−λ_k|≤4e. Thus each column (E−λ_1 I)v_j has norm at most 5e. Inverting the vector matrix gives ||E−λ_1 I||≤5e/d. A positive rank-at-most-two matrix of trace one has spectral diameter at least 1/2, hence its distance to any scalar is at least 1/4. Consequently e≥d/20.

For the original unscaled Kraus matrices sum over all flags and Kraus indices. If D_j denotes the pulled-back sign, completeness gives

    Σ_K ||W_j K−K U_j||_HS² = 2 Tr(I−Re(U_j D_j)).

The bias deficit is Tr |F_j| (I−Re(U_j D_j)), since |F_j| commutes with U_j. The second factor is positive by contraction. Thus the average success deficit is at least

    (g/12) Σ_K Σ_j ||W_j K−K U_j||_HS²
       ≥ (g/12) (d/20)² Tr I₃ = g d²/1600.

The same uniform bound holds for countable flags by summation. No limiting sequence of finite flagged qubits can preserve the score.

## ISM3 · PROVED · Why this does not violate the frontier

For any full extension satisfying the fixed memory assumptions with this accessible state, test Φ versus its complement in [953](../phase-953-general-modular-recovery/FINAL-MEMO.md). The signal probability is at least 1−ε since the perturbation has zero Φ expectation. The product reference probability is at most 1/4 by the Bell marginal. The root recovery guarantee is therefore at least (1−ε)^(3/2)>19/20 from that outcome alone. At t<99/100 the high branch of [961](../phase-961-paired-cone-frontier/FINAL-MEMO.md) has q>1/20 since c²+s²(9/10)²>(99/100)². Its root value is below 19/20 by monotonicity in q and √(19/20)<39/40, √(1/20)<1/4. Thus the example strictly clears the proposed floor despite its compression loss.

## Scope

This excludes a universal proof by lossless flagged qubit compression, even with the channel tailored to the state. It does not certify a device-scale effect or a smaller worst recovery guarantee. Next seek a direct witness for irreducible triples with no dominant Bell projection. All gates remain open.
