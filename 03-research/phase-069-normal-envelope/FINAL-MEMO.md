# CLOSED · A normal certificate from an optimal record

## Record check

See [comparison](bibliography/) and [design](DESIGN.md). Appendix H supplied both the benchmark answer and an obstruction. This argument replaces its estimate by optimization of the game itself. Priority unresolved.

## NE1 · PROVED · Finite decisions

Let N be a unital von Neumann subalgebra of M. Use normal states on M, with any faithful normal reference in standard form. No domination by that reference is required. Write f_j for finitely many self-adjoint normal payoff functionals restricted to N, j in a nonempty finite set. They may have either sign. For example, for question i with weight w_i, hidden label h with conditional prior p_ih, reward u_i(h,a) and state rho_ih, use all answer tuples j and set

    f_j = sum_ih w_i p_ih u_i(h,j_i) rho_ih | N.

This includes finite-grid estimation with negative loss. A simultaneous classical record with stochastic decoders gives a POVM G indexed by tuples by taking the product of the decoders conditional on the record and integrating. Each marginal reward is unchanged. Conversely report the tuple coordinate. This reduction requires no common quantum memory after disclosure.

    V = max_{G_j >= 0, sum G_j = 1} sum_j f_j(G_j)
      = min_{y in N_* self-adjoint, y >= f_j for all j} y(1).

Here domination means positivity of the difference on every positive element. The maximum exists by ultraweak compactness of the finite product of effect intervals, closed normalization and normality. Any feasible y bounds the maximum by summation.

Fix an optimal G. On self-adjoint x define

    y(x) = sum_j f_j((x G_j + G_j x)/2).

The same complex-linear expression defines a self-adjoint normal functional by separate ultraweak continuity of multiplication. For any bounded x >= 0 insert t x into outcome k after replacing every G_j by B G_j B, B = (1 - t x)^(1/2). For 0 <= t ||x|| <= 1/2 this preserves normalization and positivity. By scalar Taylor expansion on [0,1/2] and functional calculus, B = 1 - t x/2 + O(t² ||x||²) in norm. The right derivative of reward is f_k(x) - y(x) <= 0. Thus y is feasible with y(1)=V. This excludes a singular-only optimizer even on type III factors.

For any feasible pair the gap is exactly the sum of (y-f_j)(G_j). It vanishes iff every term is zero, equivalently G_j kills the support of y-f_j. Indeed the square root of G_j kills the representing positive vector and hence its closed commutant orbit, the support space. Conversely this annihilation gives zero. Cauchy–Schwarz for each positive difference then gives (y-f_j)(x G_j)=(y-f_j)(G_j x)=0 for every x. Summing recovers the displayed formula for any optimal y, proving dual uniqueness. Zero scores can leave every parent optimal with unique dual zero.

## NE2 · PROVED · Exact loss split

For binary success with signed contrasts phi_i of Appendix H, let c be the weighted prior probability of the negative labels. Take f_j as above for success. With positive weights summing to one the full advance-disclosure success minus V equals

    sum_i w_i [phi_i^+(1) - (phi_i | N)^+(1)]
    + [c + sum_i w_i (phi_i | N)^+(1) - y(1)].

The positive part mass is the maximum over effects by the Jordan decomposition, attained at its support. This proves the identity by adding and subtracting the accessible advance score. Each bracketed loss is nonnegative. The first sum vanishes iff every full optimum value can be attained separately in N. The second vanishes iff some parent attains each accessible optimum, since the individual shortfalls are nonnegative and the maximum exists. No faithfulness of the contrasts is needed. This is decision loss, with no asserted equality to relative entropy loss.

## NE3 · PROVED · Control with arbitrary spectator

Use N = M = M_2 tensor R with R any von Neumann algebra carrying a faithful normal state tau. Prepare equal priors (I ± r Z)/2 or (I ± r X)/2 tensored with tau, equal question weights and 0 < r < 1. Slice each effect by id tensor tau, a positive unital map (test each scalar vector compression by tau). Write H for this matrix slice. For tuple a,b in {−1,1},

    f_ab(G) = Tr[(I/4 + r(aZ+bX)/8) H],
    y(G) = Tr[(I/4 + r sqrt(2) I/8) H].

The square of aZ+bX is 2I by anticommutation. Thus domination holds, with equality on the top eigenspace. The two spectral projections of (Z+X)/sqrt(2) tensored with identity, reported as ++ and -- respectively, saturate. All optimal parents are precisely those with each slice supported on its corresponding top eigenspace, by the gap formula. Separate measurements give (1+r)/2. Hence the exact deficit is r(1−1/sqrt(2))/2, including for a type III spectator. With N reduced to the spectator alone every score is tau/2 and the full loss r/2 is entirely restriction. This does not sharpen the original commutator expression itself.

## Boundary

A freely retained quantum record can defer both measurements and avoid the common classical loss. Next test compact continuous estimation with normal certificates. An arbitrary norm-continuous family of normal scores need not come with a summable decomposition. Control integration before exchanging limits. The four gates remain open.
