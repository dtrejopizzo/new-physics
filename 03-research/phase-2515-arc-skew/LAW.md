# Cubic reference bias and a sixth-power ambiguity scale
## Record check
[Design](DESIGN.md), [screen](bibliography/), [DR2514](../phase-2514-drifting-reference/LAW.md), [LF2513D](../phase-2513-locking-frontier/LAW.md). The dispersion relaxation in DR2514E loses the cancellation of the first angular moment.

## AS2515A · CONDITIONAL · Arc class
Use DR2514's causal setting, fixed electronic phases, eight rails and ideal counting. Every realized reference path lies in some circular arc of half-width at most h, in radians. Its center is unknown and need not be fixed in advance. Supply the bound h and survival η to the receiver. Keep the worst case over input jitter 39/40≤z≤1. Write A=1/(nη⁶), B=1/(nη⁸). The population ambiguity calculation separately concerns an iid reference law supported in such an arc and access only to particle-number sectors below eight.

## AS2515B · PROVED · Uniform angular expansion
For any empirical or population law in the arc let m_k=E exp(ikτ). For h≤1/100 unwrap on the arc and put X=τ−Eτ. The offset in the synchronized estimate of μ is
    β=arg m₁−(arg m₂)/2  modulo π.
Choose the representative near zero. Then
    |β−E X³/2| ≤ 1100 h⁵.
Indeed set r=2kh≤.04 for k=1,2. The centered moment has real part R with 1−R≤r²/2 and imaginary part I with |I|≤r³/6 and |I+k³ E X³/6|≤r⁵/120 by Taylor remainders. Since R≥1/2,
    |arctan(I/R)−I| ≤ 8|I|³/3+|I|r².
Adding the sine remainder gives error at most r⁵. Subtract half the second angle from the first; the linear center cancels and 2⁵+4⁵/2≤1100. Centered reflection symmetry gives zero offset exactly in this range.

## AS2515C · PROVED · Extremal skew and the low-number experiment
For a law on [−1,1] with mean m, split it into a mixture of laws on pairs straddling m, each with mean m, and possible mass at m. Explicitly for left and right restrictions L,R and distances u=m−x,v=y−m take mixing measure (u+v)L(dx)R(dy)/s where s=∫u dL=∫v dR. Weight x by v/(u+v) and y by u/(u+v); integration restores both restrictions. The case s=0 is constant. Each pair has centered third moment uv(v−u). Its absolute maximum for u+v≤2 is 4/(3√3), since at spread two it is 2t(1−t²) with t=|v−u|/2. Equality holds at endpoints with mass (1−1/√3)/2 on the right or its reflection. Therefore
    sup |β| = 2h³/(3√3) + O(h⁵)
with absolute remainder at most 1100 h⁵.

For iid references this supremum is exactly the minimax angular radius with perfect population knowledge of all sub-eight sectors. The upper estimator reads the two signal/reference six-particle exchange phases and the four-particle A exchange phase from the corresponding off-diagonal entries with all other rails empty. The extra vacuum factors are positive real. The phases give μ+β by SS2512B,F. For the reverse inequality rotate any law so m₂ is positive real and arg m₁=β modulo π, choosing the small branch. Reflect it, and set both signal phases to −β in the first experiment and +β in the second. The target means differ by 2|β|. Below eight particles the only changing entries are opposite A exchanges or opposite B,C exchanges by SS2512C. The first see identical second moments and the latter see identical compensated first moments, including within-group pairs. Diagonals agree. Hence the entire restricted experiment agrees. Triangle inequality forces radius at least |β|. The corresponding squared minimax risk is the squared supremum. This population result is not an exact constant for finite-shot estimation.

## AS2515D · PROVED · Finite upper bound
For h≤1/100 measure the synchronized passive pairs of DR2514B in every trial. Their centered-vector squared errors are O(A) by conditional orthogonality, including causal dependence. Both empirical harmonic magnitudes are bounded below by cos(2h) by projection on the arc center. Normalization and the squared arc triangle inequality give risk O(A+h⁶) by B–C. Alternatively the internal eightfold estimator costs O(B). Select the smaller certified scale using h,n,η. For larger h use the internal design and bounded loss, since h⁶ is then bounded below by an absolute constant. Thus the upper order is min(1,A+min(h⁶,B)).

## AS2515E · PROVED · Matching collective lower bound
The constant path already forces order min(1,A) by SS2512D. For the other term take the extremal endpoint law in C at half-width l≤min(h,1/100), rotate and reflect as there, and use LF2513D's mixed input jitter with mass .99 at one and .01 uniform. These iid path priors are supported entirely on admissible paths. By B–C the target separation is bounded above and below by positive constants times l³.

In the centered convention the imaginary part of every reference moment up to order eight is O(l³) by |sin y−y|≤|y|³/6. The additional rotation needed to make m₂ positive is O(l³) by B's centered angle estimate. Hence every reflected moment differs by O(l³), uniformly over the finite list. Each signal shift is also O(l³). In a normalized number sector the matrix difference Δ therefore obeys
    |Δ_xy| ≤ C l³ √(D_x D_y)
for the fixed normalized diagonal D: each entry before the relative twirl is bounded by the geometric mean by positivity and acquires one reference moment of order at most eight and a signal phase factor with exponent at most four. All sectors below eight have Δ=0.

Interpolate the two one-trial densities linearly. Every normalized sector on the segment dominates .01⁸ D by LF2513D and convexity. That phase's diagonal score comparison now bounds the interpolation information per normalized sector by C' l⁶. The total is at most C''η⁸ l⁶ since sector weights are fixed and at most 32 particles enter. Along the product of n interpolated states the derivative of any joint effect probability is bounded by √(n C''η⁸ l⁶) by score Cauchy. Take l=min(h,.01,c B^(1/6)) with a sufficiently small absolute c. The endpoint variation is at most 1/4, forcing risk at least a constant times min(h⁶,1,B) by nearest-endpoint testing. The interpolating path need not itself be physically prepared. Combining terms proves
    minimax squared arc risk = Θ(min(1, A + min(h⁶,B))).
Constants are uniform but the lower comparison is conservative. No known center, measured jitter, or joint receiver is needed for the upper bound.

## AS2515F · NO-GO · Variance alone
The reflected endpoint laws have equal centered variance and opposite cubic bias. Even their first two harmonic magnitudes agree. Thus neither variance nor these two magnitudes resolve the low-number ambiguity. Conversely a symmetric empirical path has no cubic bias. The h⁴ upper term obtained by dispersion alone cannot describe the uniform sharp order: for η=1/k, n=k¹³ and h=1/k the new risk has order k⁻⁶, whereas replacing h⁶ by h⁴ yields k⁻⁵. The design choice here uses a known arc bound.

## AS2515G · NUMERICAL · Controls
[Checks](checks/control.py) test rational enclosures, the extremal polynomial, reflected moment matching and scale examples. No independent priority or hardware certification.
