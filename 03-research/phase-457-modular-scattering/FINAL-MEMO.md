# CLOSED · Finite-frequency crossing on the interval

## Record check

[456-1](../phase-456-transfer-spectrum/FINAL-MEMO.md) reopens for fixed detuning. [Search](bibliography/). Priority OPEN. The box test and simultaneous-shift identity were added after choosing the interval coordinates. We use the negative-frequency convention of ESC1, opposite to the positive projection sign in Paper 02 Appendix A.

## MSC1 · NO-GO · Unpriced phase modulation

Fix a nontrivial [LSC](../phase-453-local-scattering/FINAL-MEMO.md) cascade. Even at fixed nominal detuning ν, replacing B(t) by exp(−2πiLt)B(t) keeps every instantaneous magnitude, duration, drift matrix and terminal register transfer unchanged. The actual kernel gains exp(2πiL(t−s)). Thus [ESC2](../phase-454-edge-scattering/FINAL-MEMO.md) at ν+L drives holes and both crossing costs to zero as L increases. The infimum is zero and ESC3 prevents attainment. This does not keep the physical carrier or complex slew fixed. It rules out using a nominal carrier and an intensity trace alone as a finite-frequency bound. The high-carrier coefficient for each fixed envelope is unchanged.

## MSC2 · PROVED · The two-coordinate modular measure

Let I=(0,D), F the negative-frequency projection with Fourier convention exp(−2πiet), J=I_identity−F. Let K(t,s) be the actual finite-carrier field defect, zero outside the square. Write N=‖K‖²_HS. Define x=log(t/(D−t)), w(t)=dt/dx=t(D−t)/D. Use the unitary change U f(x)=√w(t) f(t), followed by Fourier transform in angular frequency p with kernel exp(−ipx)/√(2π). Denote the combined unitary by V. Set

    dμ(p,q)=|(V⊗V)K(p,q)|² dp dq,     f(p)=1/(1+exp(2πp)).

Then for the two crossing terms of ESC1

    H₀=‖FKJ‖²_HS=∫ f(p) f(q) dμ,
    P₀=‖JKF‖²_HS=∫ (1−f(p))(1−f(q)) dμ.

In particular the integrands with respect to μ have ratio P₀-density / H₀-density = exp(2π(p+q)). These are mathematical spectral weights. They do not assume a thermal detector or identify an observed energy distribution with a modular one.

Proof of the single-coordinate formula. The restricted F has kernel one half identity minus i/(2π) times principal value 1/(t−s), by taking the limit of the negative Fourier integral with exponential regulator exp(ηe), η decreasing to zero. The real Poisson part tends to half identity and the odd part converges by subtracting the diagonal on smooth interior tests. U changes the principal kernel to 1/[2 sinh((x−y)/2)] by direct substitution, with the ratio of cutoff widths tending to one. Thus the bounded transformed operator commutes with translations. On the constant input 1 the restricted output is 1/2−ix/(2π). The transformed input g=√D/(2 cosh(x/2)) has Fourier image proportional to sech(πp). Indeed integrating exp(−ipz)/(2 cosh(z/2)) around the strip of height 2πi gives (1+exp(2πp)) times the real-axis integral from the pole at iπ with residue exp(πp)/i, with the vertical sides tending to zero. The Fourier output on g is ĝ/2+ĝ′/(2π)=f ĝ. Translates of g span densely since ĝ never vanishes (orthogonality would annihilate the Fourier transform of an L¹ product). This proves the multiplier on the entire space.

For vectorization use the same Fourier sign on both kernel variables. Right multiplication by J acts as its conjugate F on the second variable, hence the two identical factors. Only the quadratic form of each compressed projection is used, not its square. The same argument gives the complementary formula. For a rectangular rank-one kernel constant in both variables the four sector masses are each N/4, as also follows by reality and factorization.

## MSC3 · PROVED · A computable lower bound with a causal jump

Let K(t,s)=1_{s<t} k(t,s), with k Lipschitz on the closed triangle. This includes the bounded-generator LSC case after putting the carrier into k. Let R_t,R_s be the L² norms on the open triangle of (w∂+w′/2)k in each respective variable, and define

    Z=∫_I w(t)|k(t,t)|² dt.

For every u>0 both H₀ and P₀ are at least

    [N−u²(R_t²+R_s²)/2−3u Z/2]_+ / (1+exp(2π²/u))².

In modular coordinates the derivative in the first variable has a regular part of norm R_t plus a jump on x=y of amplitude w(t)k(t,t). Its squared line norm with parameter y is Z. For a translation by h>0 the integrated regular derivative has norm ≤h R_t. The jump contributes on a strip of width h and norm √(hZ). Squaring the sum costs at most 2h²R_t²+2hZ. The same applies to the second variable with opposite jump. By Plancherel the first squared difference averaged over h in (0,u) is the integral of 2(1−sin(pu)/(pu)) against μ. At |p|≥π/u the multiplier is at least 2(1−1/π)>4/3. Divide both averaged estimates by 4/3 and sum to bound the mass outside the square. The least weight of either crossing on the square gives the claim. For N>0 sufficiently small u makes the numerator positive.

An initial calculation used two as the multiplier floor, which fails on positive sidelobes. The [check](checks/) uses the corrected 4/3. For a unit box contact k(t,s)=exp(−(t−s)/2), D=1, direct integration gives N=exp(−1), Z=1/6, and each R≤(5/8)√N since w≤1/4 and |w′|≤1. The box coupling jumps at the exterior edges but its interior kernel satisfies the present hypotheses. At u=4/5 the [receipt](experiments/modular.txt) gives a lower bound exceeding 27 times 10⁻²⁴. This very loose number illustrates positivity, not a usable estimate of hardware disturbance.

## MSC4 · PROVED · Simultaneous translation avoids the singular derivative

In contrast to either individual generator, the sum of angular modular frequencies has finite second moment:

    ∫(p+q)² dμ = ‖[(w(t)∂_t+w′(t)/2)+(w(s)∂_s+w′(s)/2)] k‖²_triangle.

The diagonal delta terms cancel in the weak sum derivative since the two flow speeds coincide there. Thus the transformed kernel lies in the domain of the self-adjoint joint translation generator, unitarily represented by multiplication by p+q on the maximal domain of square integrability after that multiplication. Plancherel proves the identity. The sum alone does not specify the factors in MSC2, which depend also on p−q.

## OPEN

Can a stronger finite-carrier bound be obtained directly from the causal diagonal? MSC3 loses an exponential factor and does not recover the sharp inverse-square limit. Raw sea occupations include the additional register term in ESC1.
