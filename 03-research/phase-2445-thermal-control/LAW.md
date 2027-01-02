# Thermal relaxation and continuous pairing recovery
## Record check
[Design](DESIGN.md), [screen](bibliography/). Use [CD2444A–F](../phase-2444-control-dephasing/LAW.md) with changed populations. The earlier balanced floor comparison alone does not cover rare filters.

## TC2445A · CONDITIONAL · Channel
Keep CD2444A including the shell, pilot, preassigned electronics and independent control assumptions. On each control after interaction map its population vector z to h z+(1−h)τ sum(z), with target probability vector τ and survival h in [0,1]. Multiply coherences by λ√h, 0≤λ≤1. This is a mixture with weights τ of damping to each basis state i (Kraus diagonal 1 on i and √h on the opposite j, plus √(1−h)|i><j|), then dephasing. No bath access. Parameters known. Set g=uλ²h with u=sin²(θ/2).

## TC2445B · PROVED · Achievability
Every equatorial test has diagonal entries 1/2 after pullback and transverse entries scaled by λ√h. Thus CD2444B–D apply literally with residual coherence λ√h. In particular the transfer is λ√h u/4, independent of τ.

## TC2445C · PROVED · Uniform rare filter bound
For a unit rank-one output test with diagonal x,1−x write t=(1−h)(τ₀x+τ₁(1−x)). Its pullback has diagonal a=t+hx,d=t+h(1−x) and off-diagonal modulus λ√(hx(1−x)). Put S=a+d. If ad>0 define ρ as this modulus divided by √(ad), otherwise put ρ=0. Positivity gives ρ≤1. We have
    Sρ² ≤ 2λ²h.
Put y=min(x,1−x). Both a,d are at least y. Hence x(1−x)(1/a+1/d)≤2, proving even 2 throughout.

## TC2445D · PROVED · Cell converse
For S positive divide the pulled effect by S. This is the mixture with weight ρ of a pure unit test with populations a/S,d/S and matching phase, and weight 1−ρ of its diagonal. The pure test has the CC2443D bound uniformly in its populations, and its positive baseline floor is at most twice the diagonal floor by block positivity. The diagonal test mixes two passive branches. Thus the two cases ρ≤1/2 and ρ>1/2 of CD2444E give the normalized mean squared sign change over floor at most
    C b²t₀⁴(D^(−3/2)+ρ²u/D).
Restoring S multiplies this ratio by S. Use S≤2 and C above. Zero effects carry zero change.

## TC2445E · PROVED · Collective order
The same four-dimensional span of sign changes in CC2443E survives the linear channel. In particular whiten the four real entries by their direction second moment on its support. Their squared whitened norm has expectation at most four and simultaneously multiplies all fixed-test second moment bounds by Cauchy. Floors remain independent of directions. Hence the same product fidelity argument gives mean squared distinguishability at most C X D^(−4s)(D^(−3/2)+g/D). Choosing the CD2444E cutoff and retaining the U obstruction by data processing matches B. With X=Nb², p=2s/(4s+1), q=4s/(8s+3), U=N^(−s/(2s+1))+X^(−2s/(6s+1))+1/(Mb²), squared orbit minimax risk has order
    min(1,U+min(X^(−q),(Xg)^(−p)))
uniformly in τ, using infinity at zero. This is an order comparison, with no assertion about identical finite sample constants.

## TC2445F · PROVED · Threshold
For the CD2444F example and h=h₀N^(−γ) with positive prefactor and γ≥0, substitute β+γ/2 for β. Ideal order persists through α+β+γ/2≤1/28 and passive order returns at ≥1/16. At fixed angle without extra dephasing these boundaries are γ=1/14 and 1/8. A thermal target at fixed h cannot alter this exponent. Physical temperature may itself change h.

## TC2445G · NUMERICAL · Controls
[Exact grid](checks/control.py) tests the stronger constant two, positivity and the balanced test. No device fit.
