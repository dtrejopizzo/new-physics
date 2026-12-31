# CLOSED · Paying for a shared phase

## Record check

Reopen [1193-1 and 1193-2](../phase-1193-early-prefix-reversal/FINAL-MEMO.md). Keep separate the [1192 hardware assumptions](../phase-1192-late-basis-bandwidth/FINAL-MEMO.md) and a new ideal constant-phase minimax experiment. [Search](bibliography/) is preliminary. [Exact check](checks/phase.py) covers constants only. The test radius 0.7 was selected near the ideal worst point.

## ARL1194A · PROVED · Finite three-bit comparison

Take the 1193 serialization, three early data bits with independent 1 percent errors and up to 0.01 bit of further conditional information. Both receivers have N=100000 attempts, with the same exogenous phase path and pilot preparation of 1187. Choose pilot or signal before the fresh label, hint and bit errors, allowing adaptation from past classical data. No coherent inter-shot processing. With equal 50000 pilot counts the full-source classical arm has normalized worst risk >3.033559 while the stored strategy has normalized risk <2.467214 under 1192B. The ratio guarantees over 18 percent reduction. Even if the classical arm uses up to 60000 signal slots its lower bound exceeds 2.547752. These inequalities use the common N/4 normalization.

Indeed the conditional center trace per signal is at most q=0.55 by the 1193B divergence check. Grant the classical arm perfect phase knowledge without changing its slot cap. Pilot likelihood derivatives in x vanish given history. On radius 1/8 the signal trace is at most 8q/7 by affine comparison. The same score argument as 1193C gives N/(8nq/7+1536) for a cap n on signal attempts. The [receipt](experiments/phase.txt) verifies both claims. This does not close the finite three-bit comparison with unrestricted pilot allocation.

## ARL1194B · PROVED · Ideal adaptive phase law

Now take lossless independent full-source shots of 1185 with one unknown **constant** phase θ. The receiver can select a reference with coherence exp(iθ) or a signal with coherence y=exp(iθ)x, |x|≤1. The target is x. Each selection costs one attempt and is made before the fresh label and hints. The label is eventually disclosed exactly. Memory up to Bob dimension D may survive to disclosure within a shot. Only classical history persists across shots. No external phase oracle or mixed signal-reference probe is allowed. Let R_N be minimax squared complex risk over the disk and phase. Then

    lim (N/4) R_N = (1+√2)²/4.

For a common-record receiver with a uniform conditional center Fisher trace cap q≤1 for each fresh disk shot, including references viewed as disk inputs, the lower bound for every 0<r<1 is

    liminf (N/4) R_N ≥ [(1+√(1−r²))/√g(r) + r/√g(1)]²/4,
    g(r)=(q+r)/(1+r).

The q=1 lower bound holds even with unrestricted single-shot access. No estimator unbiasedness is assumed.

### Lower bound

Write y=r exp(iφ), so x=r exp(i(φ−θ)). Condition on history and shot choice. A refined disk probability is w(1+u·y), with ||u||≤1, E_w u=0 and E_w ||u||²≤q. This includes labels and hints since their law is parameter independent. In radial and tangent axes let l=r u_rad. For the signal Fisher matrix,

    (1−r²) I_rr + I_φφ/r²
    = E_w[(||u||²−l²)/(1+l)]
    ≤ 1−(1−q)/(1+r)=g(r).

Use the identity in 1182B. For a pilot the angular Fisher information is at most g(1) by the same calculation at radius one, with zero likelihood terms assigned zero contribution. At l=−1 the angular derivative is zero and the upper majorant 1−l−(1−||u||²)/2 remains nonnegative. The ordinary first derivative identity still holds through zeros. The center cap follows from 1185 or 1193 at fixed history, even if the setting was selected for a particular phase.

Use a smooth squared bump prior in radius on a compact interval inside (0,1), and independent uniform angles on both circles. Write e for the unit vector at φ−θ and f its positive quarter turn. Form the two-by-three matrix W with columns

    e √((1−r²)/g(r)),    f/(r√g(r)),    −f/√g(1).

For either shot type the conditional expected squared norm of W times its likelihood score is at most one. Orthogonality handles the two signal columns. The pilot uses only the third column. Adaptive score increments are conditionally centered. Thus for joint score S including the prior, E||WS+div W||²≤N+C with finite C from the fixed prior and rowwise divergence. Integration by parts against the joint density gives

    E[(estimate−x)·(WS+div W)] = E[(1+√(1−r²))/√g(r)+r/√g(1)].

The radial boundary vanishes and angles are periodic. At finite N differentiation acts on the product of the conditional affine kernels at fixed outcomes, not on the policy. One can dominate by the product of conditional center laws with factors bounded by two and bounded first derivatives. Cauchy–Schwarz, then N tending to infinity and then localization of the radial prior prove the bound. At q=1 the maximum is at r=1/√2 by Cauchy–Schwarz on (r,√(1−r²)).

### Uniform attainment

By measuring Alice at a chosen quadrature and keeping Bob until disclosure, 1185 supplies a ±1 bit with mean any chosen Cartesian projection of y or of the reference vector p=exp(iθ). Spend floor(N^(3/4)) preliminary attempts on each of the two coordinates of each vector. Call their sample estimates y₀ and p₀. Their errors have second and fourth moments O(N^(−3/4)) and O(N^(−3/2)) uniformly, by expanding sums of independent centered bounded bits (only repeated indices contribute to the fourth moment).

Set u=y₀/|y₀| and v=p₀/|p₀| with arbitrary unit choices at zero. Use remaining attempts in fractions a,b,a on the signal along u, signal along iu and pilot along iv, respectively, rounding counts within two, where

    a=1/(2+√2),    b=√2/(2+√2).

Combine the first two sample means as a Cartesian estimate Y in the chosen basis. For the final pilot sample mean m set Z=v+(iv)m. Report the disk projection of Y conjugate(Z). Given the preliminary record write y=αu+βiu and p=cv+d(iv) with real coordinates. Then E Y=y, E Z=p+(1−c)v. The squared pilot bias has expectation O(N^(−3/2)) since 1−c=|p−v|²/2 and |p−v|≤2|p−p₀|. Also |β|≤|y−y₀|, including at y=0.

For the independent final batches the conditional squared loss before projection is exactly

    Var(Y) E|Z|² + |y|² [Var(Z)+(1−c)²].

Here complex variance is mean squared distance from the mean. Uniformly after averaging, E|Z|²=1+o(1), the conditional Var(Y) is O(1/N), and E[ N Var(Y) ]=(1−r²)/a+1/b+o(1). Also N Var(Z)≤1/a+o(1). The resulting upper constant is 1/a+1/b=(1+√2)², uniformly up to both disk boundaries. This proves attainment. In particular the pilot fraction tends to about 29.3 percent in this construction. No uniqueness is asserted.

## ARL1194C · PROVED · Equal-resource asymptotic comparison

In the ideal model with the noisy early prefixes and residual conditional hint of A, 1193B gives q≤0.55 for three and q≤0.99 for four early bits. At r=0.7 the normalized adaptive lower bounds are respectively >1.951837 and >1.465265, while the ideal stored optimum is <1.458. Thus both prefixes leave a strict asymptotic gap even when each side optimizes its own pilot allocation. This does not contradict the four-bit reversal in 1193, which granted a reference oracle to only one side and forced the other to spend half its trials on pilots. A full early label allows both sides to implement the upper protocol and removes this ideal gap.

## Next decision · OPEN

Test whether the adaptive law can be transferred to finite drifting blocks without a trusted inter-block phase. The ideal result does not establish a finite four-bit advantage, physical feasibility or priority. All four program gates remain open.
