# CLOSED · The value of keeping the axis

## Record check

[266-1](../phase-266-probe-mismatch/FINAL-MEMO.md) reopens with X and Z retained separately. Use [DFE2](../phase-262-late-erasure/FINAL-MEMO.md), [SWT1](../phase-261-swap-transfer/FINAL-MEMO.md) and [CAT2](../phase-264-calibration-test/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN.

## AXR1 · PROVED · A support test for overlap

Keep PMX2 except for retaining the trusted transfer axis. Each conditional binary probability can shift independently by ρ on each hypothesis. Let P,Q be half the conditional signed means on X,Z after averaging the randomized input sign. Thus the two positive probabilities are 1/2+P and 1/2+Q and S=P+Q. J,R,m retain their CAT meanings.

Consider any target with P,Q>2ρ, J₀=J−2ρ>1/4 and r=R+4ρ≤1 realizable at m by transmissions m(1±√(1−r²)). Set B=1+r−2J₀. For B≥0 overlap with some early explanation is equivalent to the following family for every w>0:

    w(P−2ρ)+Q−2ρ ≤ max tr √(W G W),    W=diag(w,1).

Here G is SWT1's flip covariance with x=b+c,y=a+b, joint b. Maximize over the Pauli simplex at (1+r)y+2rc≤B. If B<0 overlap is impossible.

Indeed a matching explanation must attain at least both lower coordinates and J₀, with link correlation at most r. As in PMX2, remove depolarization, twirl and increase correlation to r after correcting any negative Bell slope. Each sign correction preserves both coordinates individually. Transfer depends only on the maximally mixed signal marginal after early erasure. The resulting compact convex set of pairs at unit visibility, correlation r and Bell overlap at least J₀ is closed under independent sign flips of either coordinate by flipping the corresponding outer code input. Its support is the displayed maximum by scaling the first observable in SWT1's polar optimization, which weights both corresponding rows and columns of G. Thus separation of the lower-coordinate point requires only nonnegative normals by sign symmetry, with zero coefficients obtained by continuity.

Conversely, attain that point. Uniformly conjugating the output by Paulis with compensating outer input signs preserves both coordinates and gives Bell overlap 1/4. Mix with the unmodified channel to reach J₀. All ideal probability differences are now at most 2ρ, so moving to midpoints gives identical laws. This proves sufficiency, including the upper side of the Bell interval.

## AXR2 · PROVED · Strict but limited separation

At the CAT2 late point write A=x(1−x), D=y(1−y), C=b−xy, t=√(AD−C²) with x=.21575 and y=b=.172. Let p=(16−15·.002)/17 and q=1−p. In DFE2 each block contributes to weighted support

    f(w;p,q)=√(w²Ap²+Dq²+2wpqt).

Sum over (p,q) and (q,p) and multiply by .999. The slope at one gives P, and the intercept of that tangent gives Q. Indeed every maximizing receiver gives an affine minorant touching there, so differentiability fixes both coordinates. For a block at general positive w the slope and intercept are

    ((wAp²+pqt)/f, (Dq²+wpqt)/f).

The [check](checks/axis.py) rounds square roots outward on a 10⁻¹² mesh and bounds individual coordinates above by subtracting the other lower bound from the upper total.

At ρ=.005 take w=.81482644. For positive H with diagonal 2.3007283,3.0880904 and off-diagonal −.7954129, matrix Cauchy gives

    2 tr √(W G W) ≤ tr(H⁻¹ W²)+tr(H G)

by factoring W√G through H⁻¹/² and H¹/² and bounding the trace norm by the product of Hilbert-Schmidt norms. Linearize as in PMX2 at y=.16294509, b=.11693814 and x=b+(B−(1+r)y)/(2r). The rational upper bound violates AXR1, proving disjointness.

At .0051 the same channel parameters failed the simultaneous lower-target check. Retuning to y=.163277, b=.117159, w=.815501 with x set by the same cost equality succeeds. For the early polar support use one block with p=q=1 in the formula above, since this gives tr √(W G W). Its slope and intercept are attained simultaneously and exceed both lower targets. Mix independent outer sign reversals to reach the targets exactly. AXR1 gives matching records. See the [receipt](experiments/axis.txt). These witnesses were selected by exploratory optimization. Only the rational inequalities enter the proof.

Thus the infimum bias for collision moves from [.00490,.00492] to [.00500,.00510]. The improvement holds for unlimited data. No finite-sample advantage follows directly.

## OPEN

Can coherent probes involving both outer code levels expose a separation unavailable to any reweighting of these two axes?
