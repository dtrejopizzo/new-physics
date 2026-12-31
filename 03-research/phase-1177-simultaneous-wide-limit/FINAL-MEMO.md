# CLOSED · The wide side of the joint limit

## Record check

Reopen [1176-2](../phase-1176-joint-oracle-risk/FINAL-MEMO.md). Use the [1173 tangent](../phase-1173-unit-visibility-rate/FINAL-MEMO.md) and [1174 frames](../phase-1174-sharp-visibility-coefficient/FINAL-MEMO.md) but neither sequential asymptotic conclusion as a uniform estimate. [Checks](checks/) and [screen](bibliography/).

## SWL1177A · PROVED · Statement

Use the 1176 independent vacuum experiment, P=p²s>0 fixed, v stationary in [1−ε,1], ε→0 with ε√(NP)→∞. Let R_N and O_N be the unknown and disclosed minimax risks there. Then

    NPt² R_N = 1 + 3ε/2 + o(ε),
    NPt² O_N = 1 + 4ε/3 + o(ε),
    R_N/O_N − 1 = ε/6 + o(ε).

The second line follows from 1176C's finite lower inequality with m of order √N (the error is O(ε²+N^(-1/2))) and the [1168C](../phase-1168-internal-visibility-pilot/FINAL-MEMO.md) known allocation score with disclosed v. The critical window with ε√(NP) bounded but not small is not resolved by A.

## SWL1177B · PROVED · Moving prior

Fix 0<d<8/9, ρ=√(dε), c=9/4, A=1+3ρ²/2. Put h=N^(−1/4). For |z_i|≤h use

    x=ρ+z₁+i z₂,    v=1−ε+cρ(h−z₁).

This stays in the parameter set eventually, since h=o(ρ). Uniformly on the square the weighted signal Fisher trace (weights A²,1) divided by 4Pt² is at most

    1−4ε/3+(21/16)ρ²+o(ε).

To justify uniformity in [1173B–D](../phase-1173-unit-visibility-rate/FINAL-MEMO.md), take any sequence of points of these squares and paired atoms. The directional derivatives are unchanged. At a singular limit the endpoint contraction uses (1−v²)/(2ε)→1, and the signal derivative bound uses |x|=o(1), so the same strict margin holds. At a regular limit away from equality strict slack persists by continuity. Near equality replace the bit mean at (ρ,1−ε) by its value here. Its change is O(h)=o(ρ), and the original mean is O(ρ+H²), H²=1−|n·y|² in the tangent proof. Thus the squared mean changes by o(ρ²+H²). The signal derivatives change by O(ρh), and the visibility derivative by O(h) before multiplication by cρ. These are exactly the remainders absorbed in 1173C, including H/ρ unbounded. The same frame integration applies.

Use the cosine square prior of 1169B and the weighted score with diag(A,1). Its prior trace is π²(A²+1)/h²=o(Nε). Conditional information adds even with adaptive stages, so NPt² R_N is at least

    (A+1)² / {4[1−4ε/3+(21/16)ρ²+o(ε)]}.

The linear coefficient is at least 4/3+3d/16. Take the liminf before sending d to 8/9.

## SWL1177C · PROVED · A single instrument family and direct estimators

Spend floor(√N) shots on a projected preliminary estimate x₀ via the protected Z allocation with both quadratures (1169C). Its uniform mean squared error is O(N^(−1/2))=o(ε). Rotate into its frame, writing r=|x₀| and x=X+iY in that frame, arbitrary orientation at zero. Set E²=(X−r)²+Y². On the remaining n shots keep the 1174B orbit construction with these choices:

* Inner r≤ε^(1/3): f=ε/18 and H=√(3/8)r.
* Outer r>ε^(1/3): f=2ε and H=0.

Here H replaces the imaginary tilt called h in 1174B. In both cases put q=(b−f)/(1−f), w=(2b/3−f)/[(b−f)(1−H²)], g=2√(q(1−q)), D=√(1−H²), J=2qH√(w(1−w)), L(v)=1−(1−v)(1−w). Both frames are feasible for all sufficiently small ε by the identical moment calculation. Conditional on x₀, the pilot, radial and tangential counts are multinomial with probabilities Pf, P(1−f)/2, P(1−f)/2 and the remainder failures. Their conditional signed bit means are respectively

    v,   D[g X L(v)+(1−v)J],   −g v Y.

These follow from 1174C since n·C e₂=0 on the radial seed. Given counts the three sets of bits are independent. Clip the pilot mean to [1−ε,1] to obtain u. From the other two means M₁,M₂ estimate

    X̂=[M₁/D−(1−u)J]/[g L(u)],    Ŷ=−M₂/(gu).

Project the pair to the disk and undo the rotation. Report zero if any required count vanishes.

## SWL1177D · PROVED · Uniform risk accounting

Condition on the preliminary data. For a count of mean μ use E[1/K; K>0]≤(1+O(1/μ))/μ. Indeed 1/K≤1/(K+1)+3/[(K+1)(K+2)] for K≥1, and binomial shifting bounds the expectations by 1/μ and 1/μ². Missing counts cost exponentially little even after multiplying by N since Nε≫√N. In the signal variance bound replace denominators L(u),u by L(1−ε),1−ε. In the squared bias use E[(u−v)²; all counts positive]≤2ε(1+O(1/(nε)))/(nPf). No independence of the three counts is assumed.

Write m₁,m₂ for the two signal bit means above. In units nPt² the conditional variance contribution is at most

    (1+O(1/n)) (b/q)/2 · [(1−m₁²)/(D² L(1−ε)²)+(1−m₂²)/(1−ε)²],

using (1−f)g²/(4t²)=q/b. The conditional means of the unprojected estimates differ from the targets by (v−u)[X(1−w)−J/g]/L(u) and (v−u)Y/u. Thus the bias contribution is at most

    (2t² ε/f) (1+O(1/(nε))) · [(X(1−w)−J/g)²/L(1−ε)² + Y²/(1−ε)²].

In the inner region these bounds sum to at most

    1+3f+4ε/3+3r²/16−3(X²+Y²)/8
      + (27/4)[(X/3−r/6)²+Y²] + O(E²)+o(ε).

Indeed w=2/3+O(ε+r²), J/g=r/6+O(r(ε+r²)), b/q=1+3f+O(f²). Squared signal means have total 3(X²+Y²)/4 up to O((ε+r²)(r²+E²)), by X²+Y²≤2(r²+E²). All Taylor errors are bounded by O((ε+r²+1/(nε))(ε+r²+E²)), which is O(E²)+o(ε) since r⁴≤ε^(4/3) and 1/(nε)=o(ε). The three X,r terms collapse to 3(X−r)²/8. Consequently the inner bound is 1+3ε/2+O(E²)+o(ε).

In the outer region the sum is at most

    1+O(ε)−3(X²+Y²)/8 + (3/16)(X²/9+Y²).

Here all coefficients have errors O(ε) uniformly on the disk since H=0. Using X²+Y²≥r²/2−E² and r²>ε^(2/3) absorbs the O(ε) term for sufficiently small ε, leaving at most 1+O(E²). Averaging and using N/n=1+o(ε) proves A.

## Next decision · OPEN

The 1176 sufficient small-width window and this wide limit bracket the transition at scale 1/√(NP). They do not determine a sharp threshold constant. At fixed ε√(NP) the number of negative pilot bits can remain finite, and the preliminary direction error can enter the first correction. Test that regime before inferring any finite-shot one-sixth price. Hardware and independent priority remain open.
