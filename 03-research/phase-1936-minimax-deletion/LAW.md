# Exact minimax separation for a continuous segment
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1935 A](../phase-1935-merged-miss/LAW.md). Reopen 1935-1 by replacing the fixed prior with worst individual risk. The known uniform rate calculation was refined after checking the interior maximum.

## MD1936A · PROVED · Three games
Let N=M₂ ⊗ S (von Neumann tensor product), τ any fixed normal state on S, possibly a type III spectator. A single input is

    ρ_t = diag((1+rt)/2,(1−rt)/2) ⊗ τ,    −1≤t≤1, 0<r≤1.

Capture C=I. Allow any POVM with classical responses and a fixed fallback on erasure, including private randomization independent of the input. No side record survives erasure. Loss is half the predual norm between the input and the reported normal state. Evaluate expected loss, not distance to the average report. Measuring the first diagonal projection on the estimate and clipping its probability to the model interval gives a parameter estimate s with loss r|t−s|/2 no larger than the original by the effect bound. Conversely reporting ρ_s attains that loss by the direct sum norm. Thus express risks below in units r/2.

The receiver minimizes the supremum over t and allowed deletion operations. A fixed uniform deletion has known rate e. Unknown uniform permits any constant rate in [0,e]. Selective permits any positive submeasure of the click POVM with total effect ≤eI as in 1935. On arbitrary outcome spaces scalar thinning is included. The attack cannot see t. Taking the supremum over all pairs (t,attack) nevertheless requires the same design to pass every pair. This distinction from one attack evaluated on a prior is essential.

Write U for unknown uniform and W for selective optimal scaled risks. Then

    U = 1/[1+r(1−e)],
    W = min{1, 1/[(1+r)(1−e/2)]}.

Proof of lower bounds. Slice any POVM on the two coordinate states tensored with τ to obtain two classical output distributions. Denote mean reported parameters by m₊,m₋, with A=(m₊−m₋)/2 in [−1,1]. The undeleted midpoint risk is at least |A| by the triangle inequality. Average the risks of t=±1 under uniform deletion e. Endpoint loss is affine in the report, so fallback cancels and the average is 1−r(1−e)A. A tempting selective attack removes only matching input coordinates. That prescription may fail to define a submeasure for a noncommuting POVM. Instead write m(y) for the mean report conditional on click label y and q for the fallback mean. At the positive endpoint delete the fraction e on labels with m(y)>q. At the negative endpoint use the reverse inequality. Each rule by itself is scalar thinning admissible on all normal states. The average endpoint risk increases from the undeleted 1−rA by

    e/2 [E₁ (m−q)₊ + E₋₁ (q−m)₊] ≥ e(1+r)A/2.

Indeed retain only the matching coordinate contribution of weight (1+r)/2 in each expectation and bound each positive part below by its argument. This uses no access to private randomization. Thus each design has worst selective risk at least max{|A|,1−kA}, with k=r−e(1+r)/2. Minimizing this bound over A gives 1/(1+k) when k≥0 and 1 otherwise. The same argument with k=r(1−e) gives the U bound.

## MD1936B · PROVED · Attaining designs and threshold
Read the coordinate and return ±a with matching sign, fallback zero. By symmetry take t≥0. Undeleted risk is a−rt² for t≤a and t−rat otherwise. For U take a=1/[1+r(1−e)]. In the first region any allowed uniform mixture of the undeleted risk and t is ≤a. In the second the worst is t[1−(1−e)ra]≤a.

For W with k≤0 always return zero. Otherwise take a=1/(1+k). On coordinate projections any deleted subeffect is supported in that projection and ≤e times it by compression. Only deleting the positive guess can increase risk. For t≥a the resulting worst risk is

    t(1−ra)+ea(1+rt)/2,

increasing to a. For t≤a it is

    a−rt²+e(1+rt)(2t−a)₊/2 ≤ a.

Indeed (2t−a)₊≤t²/a and e(1+ra)≤2ra follows by substitution from (2−e)k≥0. This proves the formulas even for subeffect attacks. For 0<r<1 and 0<e<1, W>U. At e≥2r/(1+r) selective loss destroys every minimax advantage over the midpoint. At r=1 the two risks coincide. These are properties of this continuous commuting family, not a universal reconstruction threshold.

## MD1936C · PROVED · Known uniform deletion
For fixed known e the receiver can replace both coordinate-conditional report laws and the fallback by their means by convexity, implementing these means by coordinate readout. Reflect the strategy under sign reversal and average the two rules pointwise. Convexity bounds the worst risk by the original supremum. Hence ±a and zero suffice. Negative a cannot beat the constant strategy by endpoint risk. Put b=1−e. For e=1 risk is 1. Otherwise let x=e/(2br). The optimal scaled risk is

    1−br                                      if x≥1,
    1−br a*,  a*=(1−e²/(4br))/(b(1+r))       if x<1.

Indeed for t≥a the maximum is 1−bra at t=1. On [0,a] maximize b(a−rt²)+et at min(a,x). If a≤x this value a(1−bra) is ≤ the endpoint. When x<1 and a≥x the maximum on the first interval is ba+e²/(4br), increasing to at least the endpoint at a=1 because the interval then includes 1. Intersection yields a*. Thus the midpoint need not be the controlling interior point at a known rate.

## MD1936D · NUMERICAL · Scope
[Script](checks/control.py), [output](experiments/control.txt). Rational grid checks include both thresholds, optimizing vertices and endpoints. For r=1/2,e=1/5 the three scaled risks are 27/40, 5/7 and 20/27 respectively. The input is a continuous line of mixtures. Exact noncommuting risks and the energy-constrained aperture remain open. In particular 1935 remains valid for each prior with one common attack. Taking a worst state allows distinct extremal pairs in a lower bound.

## MD1936E · PROVED · Strict separation with unknown coherences
Post-design extension. Replace the diagonal qubit by all Bloch vectors (x,y,rt) with x²+y²≤δ², δ²+r²≤1, retaining the spectator. The target is the entire state. The selective minimax risk in physical units is at least rW/2 by restriction to the original segment. The unknown uniform risk is at most (rU+δ)/2 because coordinate readout sees unchanged probabilities and discarding the off-diagonal entries costs at most δ/2 by diagonalizing their difference (eigenvalues ±√(x²+y²)/2). Tensoring the fixed spectator preserves the norm by restriction and the contractive slice. Therefore δ<r(W−U) suffices for strict separation on a noncommuting family with interior. At r=1/2,e=1/5 take δ=1/100. The certified difference is at least 61/37800 in physical units. This is a lower bound on the difference, not an exact optimal risk on the enlarged family.
Correction 2026-12-31. The first control rejected the hand conversion 31/18900. The exact expression (5/378−1/100)/2 gives 61/37800.
