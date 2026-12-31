# CLOSED · An exponential resolution law for a mirrored pair

## Record check

[222-1](../phase-222-finite-phase-test/FINAL-MEMO.md) reopens under a direct cap on the register coupling. [211](../phase-211-logarithmic-apertures/FINAL-MEMO.md) is a trial family. [Search](bibliography/). Priority OPEN.

## MPC1 · PROVED · Uniform barrier

Use one free chiral stream with thermal time β, allowing infinity. On either side of the cut, distances x in (0,R), retain one passive capture row f with squared norm at most η≤1 and pointwise |f|²≤Γ as in [213](../phase-213-peak-memory-law/FINAL-MEMO.md). Initial receivers are independent of each other and of the stream. The two rows can differ and may be complex. Define

    D=(β/π)tanh(πR/β)  (D=R for a sharp sea),   G=ΓD.

Here Γ is an inverse time. For the magnitude b of the matched cross covariance the following exclusions hold, including arbitrary internal passive mixing before the row is read.

| Maximum squared row norm | If G is at most | Then b is below |
|---|---:|---:|
| 1 | 55000 | 0.453 |
| 0.99 | 160000 | 0.453 |
| 1 | 48000000000000 | 0.488 |
| 0.99 | 20000000000000000000 | 0.488 |

For two identical independent copies with half-filled marginals and the particular FPT2 decoder, b≤0.453 implies no gain over the ideal separable optimum by its increasing score formula. The other two rows price the sufficient amplitude threshold used in FPT3. That threshold is not necessary for every statistical separation.

**Proof.** Remove phases by taking absolute values against the positive kernel of LAP1. Change distance to u=(β/π)tanh(πx/β). The identity

    k(x+y)=√(u'(x)u'(y))/(2π(u(x)+u(y)))

follows by the hyperbolic addition formula. In t=log(D/u)≥0 the transformed absolute row h=|f(x)|√(u/u'(x)) preserves its L² norm and satisfies

    h² ≤ G exp(−t)/(1−exp(−2t)).

The cross form now has convolution kernel 1/[4π cosh((t−v)/2)] on the half-line. On the full line its Fourier multiplier at angular frequency ξ is 1/[2 cosh(πξ)]. Indeed integrate exp(−iξz)/(4π cosh(z/2)) around a rectangle of height 2πi. The vertical sides vanish at infinity, the horizontal contributions add with factor 1+exp(2πξ), and the pole at iπ gives exp(πξ) after multiplying its residue by 2πi. Positivity bounds the cross form by the mean of the two diagonal forms. Extend by zero for Plancherel. Since cosh y≥1+y²/2, each diagonal is bounded above by that of the kernel

    K_s(t,v)=exp(−|t−v|/s)/(4s),   2<s≤π/√2,

whose multiplier is 1/[2(1+s²ξ²)].

Fix w,T>0 and write λ=1/[2(1+s²w²)], A=1/[2(s²/4−1)], c=1/2−1/s. Let H(t)=cos(wt)+sin(wt)/(sw). Require

    wT<π, H(T)>0, λ H'(T)+(λ/s−Ac)H(T)≥0.

Then H is positive throughout [0,T] by zero spacing. Use a positive weight p=H/H(T) there and p=exp(−v/2) for v=t−T≥0. A supersolution g equals λp inside and (λ+A)exp(−v/s)−A exp(−v/2) outside. It is continuous, obeys g'(0)=g(0)/s and has a nonpositive derivative jump at T by the last inequality. Off T it satisfies (1−s²∂²)g=p/2. Thus g≥K_s p: the residual at T is a nonnegative point mass and the inverse kernel is 2K_s by its derivative jump and boundary condition. The decaying homogeneous solution satisfying that boundary condition is zero.

Applying 2ab≤a²+b² with weights p(t)/p(v) to the positive kernel yields

    b ≤ λη + G exp(−T)/(1−exp(−2T)) (λ+A)c/(1−c).

Indeed g/p−λ vanishes inside and equals (λ+A)(exp(cv)−1) outside. Integrate against the row envelope. The [rational certificate](checks/mirror.py) verifies the conditions and bounds with s=2.22, Taylor remainder bounds for sine and cosine and a positive partial sum for exp(T). For π>3.14 one may use π/4=4 atan(1/5)−atan(1/239) by tangent addition and the alternating series through the cubic for the first lower bound and linear for the second upper bound. [Output](experiments/mirror.txt). Parameter choices were tuned after design. Only the displayed inequalities are certified, not optimality of the finite choices.

## MPC2 · PROVED · Sharp leading cost

Fix R,β and 0<η<1. Let b*(G) be the supremum of matched magnitude for the passive architecture above including programmable one-level capture with squared row norm η. There is no separate slew cap. Then

    lim (log G)² (η/2 − b*(G)) = η π⁴/4        as G→∞.

For the lower bound on the deficit choose s=π/√2, T=log G+4 log log G, w=π/(T+20). As T grows, H(T) tends to 20/s−1, H'(T) tends to −1/s and λ tends to 1/2. The limiting jump expression is positive: Ac=1/[s(s+2)], so it is −1/(2s)+(20/s−1)/(2(s+2))>0 for 2<s<3. These limits have errors O(T^(−2)) by expanding sin(20w) and cos(20w) with bounded Taylor remainders. MPC1 therefore applies eventually, with tail O((log G)^(−4)). Expanding λ gives the claimed lower limit.

Conversely choose log length L=log G and identical real transformed rows √(2η/L) sin(πt/L) on [0,L], zero elsewhere. Undo the coordinate changes. The squared physical amplitude is bounded by 2η exp(L)/(DL) since u'≤1. By the passive inverse of [085](../phase-085-capture-action/FINAL-MEMO.md) the peak rate is at most this divided by 1−η, hence ≤Γ for L≥2η/(1−η). The rows have weak square-integrable derivatives at each finite L. The true multiplier satisfies 1−sech y≤y²/2 by integrating sech y tanh y≤y for y≥0. Plancherel and squared derivative norm ηπ²/L² bound the deficit by ηπ⁴/(4L²), proving the reverse limit. Thus the required log peak-time product grows as (π²/2)√(η/deficit) at fixed η, by monotonicity and the two-sided asymptotic. The statement is not uniform as η tends to one.

## Scope and next test

The ceiling concerns single matched passive rows. It does not exclude different decoders, multiple modes per side, active pre-processing or a resource obtained in another geometry. No device-specific Γ or temperature was assumed. OPEN: can a change of coding exploit smaller b than the FPT2 threshold without increasing the link or adding hidden flags?
