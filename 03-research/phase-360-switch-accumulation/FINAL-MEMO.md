# CLOSED · Singular jets and finite-switch approximation

## Record check

[359-1](../phase-359-forced-saturation/FINAL-MEMO.md) reopens for temporal structure. [Search](bibliography/). Priority OPEN. We close the prescribed necessary-condition test. Exact finite switching remains open. The moment replacement was developed after identifying the regularity gap. Use fixed D in the GCO1 model, a=.04, b=1/3, K the zero-state cascade, S=.16 and P=.09.

## SWJ1 · PROVED · Necessary simultaneous zeros

Fix a maximizing code (a local maximum suffices) and any optimal decoder on the span H of the old mean differences. With that decoder held fixed, the conditional expected reward for index i is a Gaussian convolution in the projected mean. Its gradient G_i belongs to H. Indeed differentiating the translated density integrates the bounded payoff against the centered Gaussian coordinate, justified by Gaussian domination on compact shifts. This argument includes ties by fixing the decision function before taking the derivative. The fixed-decoder value touches the optimized objective from below. Hence along every feasible segment varying one command with fixed initial value,

    ∫ p_i(t)(v(t)−u_i(t)) dt ≤ 0,      p_i=K*G_i.

The positive setting probability cancels. On any interval of strict positive sign the command must equal the pointwise upper envelope given its endpoints: the minimum of P, the forward slope-S cone from the left endpoint and the backward slope-S cone from the right. Replacement on a closed subinterval preserves feasibility and strictly improves the linear functional unless equality holds. Passing to the interval ends by continuity gives the claim. Negative sign gives the lower envelope. Thus each sign interval needs at most three linear pieces.

Write G_i=K w_i for some linear combination w_i of command differences. For ∂ denoting time differentiation, the forward and reverse first-order equations give

    (1−a²∂²)(1−b²∂²) p_i = w_i.

Here p_i has four continuous derivatives and a Lipschitz fourth derivative by successive integration of the Lipschitz input. No analytic dependence on physical time follows from analyticity of Gaussian convolution in the mean. If the command is not locally finite-piece at t*, zeros of p_i must accumulate there, including the case of a zero interval. Otherwise the two adjacent punctured intervals each have constant strict sign. Iterated Rolle and continuity force p_i through its fourth derivative to vanish there, also at one-sided endpoints. In particular

    G_i(t*)=G_i′(t*)=w_i(t*)=0,

by G_i=(1−a∂)(1−b∂)p_i. These conditions hold for every optimal decoder. Absence of simultaneous vanishing jets for some decoder per index implies finite switching by compactness. We have not excluded those jets globally.

Pointwise saturation alone fails: start at zero and alternate slopes ±S on successive intervals of lengths c·2^(−j), j≥1, with 0<c<min(D,P/S). The continuous extension at c exists and remains strictly inside the rails. Continue at positive slope until reaching a rail or the terminal time, then hold. This extreme command has infinitely many switches. It is not claimed to optimize reward.

## SWJ2 · PROVED · Exact state and moment replacement by at most eighteen pieces per cell

Partition into m equal cells of length h=D/m. In each cell use local time t. For **every** admissible command there is a replacement with the same endpoints, rails and slope bounds, matching the five integrals against

    1, t, t², exp(t/a), exp(t/b).

To see this take the compact convex family with prescribed endpoints and map into six moments by adjoining t³. Compactness follows from uniform boundedness, equicontinuity and closure. Maximize the sixth coordinate at the given five. The resulting point is a boundary point even for a lower-dimensional image. A nonzero supporting normal exists: project points just above it onto the closed convex image and take a convergent subsequence of normalized outward residuals. The nearest-point inequalities pass to the limit. Any realizing command therefore maximizes the integral against a nonzero linear combination of those six functions. This weight has at most five distinct zeros. Four derivatives leave a combination of two distinct real exponentials with at most one zero unless both coefficients vanish, in which case the original polynomial has at most three zeros. Rolle gives the assertion and also proves independence. Apply the sign-envelope argument of SWJ1 on at most six intervals. The result is saturated, with at most eighteen pieces. Concatenation preserves continuity and the global slope limit.

For a cell input difference δ, the two exponential moments ensure zero state differences at the right endpoint whenever both initial differences are zero. This follows directly from the first impulse exp(−t/a)/a and the cascade impulse (exp(−t/b)−exp(−t/a))/(b−a). Thus errors never propagate between cells. For y=Kδ both y and y′ vanish at each endpoint. Integrating δ=y+(a+b)y′+ab y″ against 1,t,t² successively and integrating by parts shows all three output moments vanish too. Hence the two commands are exactly indistinguishable by any bank of piecewise quadratic projections on this grid.

## SWJ3 · PROVED · Uniform cubic error and code-specific sixth order

In local time |δ(t)|≤2St. The nonnegative cascade impulse is at most t/(ab) by convolution. Thus |y(t)|≤St³/(3ab) and the whole exposure norm satisfies

    ||y||₂ ≤ C h³,      C=S√(D/7)/(3ab).

The Gaussian TV comparison of GCO1 gives uniform reward loss at most .018 C h³/√(2π) for the optimized decoder, with no rank hypothesis. The [check](checks/switches.py) gives [bounds](experiments/switches.txt) at D=4. Even m=64 suffices to transfer the TRW3 strict obstruction to a bank of drives with at most 1152 pieces each. This is a complexity guarantee, not a discrete search over switching times.

For any fixed optimal code and decoder let B=max_i ||G_i'''||∞ (essential supremum). This is finite since each G_i=K w_i with Lipschitz w_i. The cellwise quadratic Taylor remainder of G_i is at most B h³/6. Moment cancellation therefore bounds the linear change by B√D C h⁶/6. The Gaussian second derivative along any unit vector has integrated absolute value E|Z²−1|≤√2. For payoff range [0,.018] its Taylor remainder is at most .018 ||y||²/√2. Averaging over the settings and retaining that same decoder proves a loss at most

    (B√D C/6 + .018 C²/√2) h⁶.

This is an existence rate for approximating the optimum. B is not numerically certified and may depend on the chosen representation of the optimal decision problem. Neither rate proves a finite exact switch count.

## OPEN

Can one rule out the SWJ1 singular jets or bound B uniformly without resolving the optimizer? Investigate the decision gradient in near-degenerate signal spans.
