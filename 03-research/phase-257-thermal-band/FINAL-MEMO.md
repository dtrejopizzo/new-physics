# CLOSED · A finite band with thermal occupation and a bounded carrier

## Record check

[256-1](../phase-256-sea-disturbance/FINAL-MEMO.md) reopens with finite source support in frequency. Keep SLD1–4's two chiral rails, central Bell target, flag accounting and post-capture controls. [Search](bibliography/). Priority OPEN.

## TFB1 · PROVED · Exact source choice at every central budget

Frequencies ν are in cycles per aperture T relative to the Fermi level. Each independent rail starts in a gauge-invariant quasifree state with multiplier F(ν)=1/(1+exp(ν/θ)), θ=k_B Θ T/h, and the negative half-line projector at θ=0. On both rails replace the modes of one normalized orbital f in a fixed frequency interval J=[l,u], 0<l<u<∞, by the dual-rail Bell input, discarding their old contents and correlations. Retain the original marginal on the orthogonal modes. This ideal preparation can consume particles and work. It is not unconditioned creation on top of a thermal state.

For the terminal dot row g let η=‖g‖²<1, τ=|〈g,f〉|² and a=〈g_perp,F g_perp〉 with g_perp=g−f〈f,g〉. On a pure spinor the rotated rail occupations are a+τ and a, independently: the reset places a single occupied mode in the first rail and vacuum in the second, and the two complementary marginals have identical compressed covariance with no cross terms. Their product is unchanged by rail rotation by the quasifree determinant rule. Thus SLD1–2 apply with these a,τ, including p=τ+2a(1−a−τ). At zero temperature f lies above the sea, so a reduces to SLD1's negative-frequency weight.

Assume g is a real envelope times a carrier of nonnegative frequency c, up to constant phase. Then 〈g,Fg〉≤η/2 by pairing c±x and using F(c+x)≤1−F(c−x). Let P_J be the band projection, τ*=‖P_J g‖² and a*=〈(1−P_J)g,F(1−P_J)g〉. For a nonzero aperture-limited row τ*>0 by the entire-function argument of SLD1. The choice

    f*=P_J g / √τ*

is simultaneously optimal for every budget. In fact put d=τ*−τ. Since the band reduces F and the in-band residual has squared norm d,

    a=a*+b,    0≤b≤d/2.

The matched pass probability p* satisfies

    p*−p=(d−2b)(1−2a*) + 2b(τ*−d+b) ≥ 0,

by expansion and a*≤η/2. The disturbance at nonidentity weight e in [0,3/4] is 1−p/4−τ(3/4−e) and transfer is p times the nonnegative SDF3 curve. Both comparisons therefore favor the matched band at the same e. This removes the source degree of freedom exactly without assuming that a detected charge certifies a true capture.

## TFB2 · PROVED · Strict cost of finite bandwidth

Impose the peak and slew limits of SLD3 with finite B,D>0, η*≥1/2 and 0≤c≤c_max finite. Write λ_J for the largest energy fraction in J among unit rows supported on the aperture. It is strictly below one: the truncated Fourier integral from the unit interval to J has square-integrable kernel and is compact (approximate the kernel in squared norm by finite sums of rectangles). A maximizing unit sequence has a weakly convergent subsequence with strongly convergent images. Norm one would thus give a nonzero compact-time function vanishing in frequency off J, impossible by analyticity. Hence τ≤λ_J η*. At fixed a≤η/2 the pass probability increases with τ and τ≤η−a. Therefore p≤η+(1−2η)a≤max(η,1/2)≤η*. In particular the minimum central disturbance obeys

    δ₀ ≥ 1−η* + 3η*(1−λ_J)/4.

The positive correction excludes even approach to the unrestricted carrier floor of SLD3 at fixed finite band. The feasible peak/slew envelopes are compact in uniform norm by equicontinuity and closedness. The row, its band and thermal quadratic forms and the pass probability are continuous in envelope and carrier. Thus optimizing the continuous pair (disturbance, transfer) over those controls and e in [0,3/4] attains the best transfer whenever feasible, allowing the zero row separately at unit budget. This does not evaluate the global optimum.

## TFB3 · CONDITIONAL · A blocked-attempt-inclusive test point

Use the SLD4 sine loader, carrier c=64 and J=[24,104]. The derivative estimate there bounds the **combined** out-of-band mass by (8π²+320)/(2π·40)². Thus τ*>0.99267. Use the SDF3 parameter t=17/20. These estimates apply at every temperature under deterministic replacement.

Alternatively test both f* modes for vacuum before injecting. On a blocked attempt output a distinct erasure orthogonal to the ideal successful Bell target and score zero. On success assume ideal preparation in the vacant modes. The success probability is H=(1−〈f*,F f*〉)². For θ≤3 the occupation is less than exp(−8), so H>(2499/2500)². The conditional exterior of J is unchanged: the quasifree covariance is block diagonal across J and its complement, hence determinant expectations of even observables factor. Although the test may change the other in-band modes, the matched dot row has no component in those modes. Thus on success the same a*,τ* law holds. This argument requires ideal mode-selective access before injection. Source optimality with this extra blocking price is open.

Including all attempts gives δ=1−H[(p*+3τ*)/4−τ*e]≤1−Hτ*(1−e) and L≥Hτ*(1+t)√A(t). The [rational check](checks/band.py) gives δ<0.100 and L>0.473, including blocking. For T=400 ps and Θ=300 mK the dimensionless temperature is below three, the carrier is 160 GHz, the energy band ends below 1.08 meV, the peak rate is 40 per ns and the drive pole time is 40 ps. These are requirements in the model. No available device or fidelity of the post-capture gates is inferred. Band-limited f* has tails outside the aperture. The energy bound concerns the prepared excess electron, not the background or control work.

## OPEN

Price the finite preparation time or causal approximation of f*, and optimize with blocking included. The model does not yet establish macroscopic gain over a marginal benchmark or a calibrated detector.
