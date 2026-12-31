# CLOSED · Phase winding and uncertain terminal stages

## Record check

[488-1](../phase-488-static-drive-mixing/FINAL-MEMO.md) reopens for complex initial amplitudes. [Search](bibliography/). Priority OPEN. The slope test, extension to the common-gain supremum and conservative finite parameters were selected after design. All rates and phases below use normalized action time s, not laboratory time.

## PHS1 · PROVED · A phase speed requirement

Use the [SDM3](../phase-488-static-drive-mixing/FINAL-MEMO.md) cascade with final two nominal rates λ≥10, independent ±.01 relative amplitude errors there, and a fixed complex pure preparation. For nominal emission f satisfying the contract, choose phase so f(0)>.94. Write f(s)=|f(s)|exp(iφ(s)) on [0,1] with φ(0)=0, possible because the continuous modulus is bounded away from zero. The nominal release and conditional envelope imply .94<|f(s)|<1.007 throughout by CGF1 and b=.0001.

Suppose |φ(s)|≤.16λs there. Taking the real part in the terminal contrast identity of SDM3 gives

    Re l(v_last−v_prev) ≥ L − 12·1.007·.16² > 3.4438,
    L = 4·.94(1−11/20000)−95/20000.

Indeed the original tail estimate uses only the half-line norm and is unchanged. The loss on [0,1] follows from 1−cos φ≤φ²/2 and integrating 4λ²s exp(−λs) times 1.007(.16λs)²/2 to infinity. Perturb the last two amplitudes with opposite signs at the two extremes. The squared onset values differ by 4·.01 f(0) Re l(v_last−v_prev), exceeding the allowed width 1.013−(8/9)·.996·.9999. Thus some s must violate that phase bound. In particular sup |φ′|>.16λ by the mean value theorem. This necessary condition is for a fixed pure state.

## PHS2 · PROVED · An uncertain finite tail preserves the sharp common-gain supremum

Append m initially empty stages to the ordered proportional calibration cascade. Their rates in normalized action time are arbitrary constants in [0,Λ], with m and Λ finite and known. The upstream array has common squared gain t in [r,1], r≥.8 as in [CGF1–3](../phase-486-common-gain-frontier/FINAL-MEMO.md). No coupling measurement is supplied. The uncertainty set must contain a subfamily scaling all stages together for the converse. This holds for the full tail box, and also when the extra errors multiply a common gain and include zero relative error. For complex preparations the supremal worst release subject to the CTS density envelope is still r^α, α=.996 H/b.

The upper bound follows by restriction to common scaling. For achievability use a positive continuous q with strict uniform conditional slack and cumulative Q as in CGF2. Write h=√q, which is piecewise continuously differentiable with finite variation for that construction. The limiting upstream amplitude at gain t is

    u_t(s)=√t h(ts) exp(iΩts).

Its phase has no effect on the desired density. A zero-initialized terminal stage of rate λ transforms an incident amplitude u by

    T_λ u(s)=u(s)−2λ ∫₀ˢ exp(−λ(s−x))u(x) dx

by the scalar flux equation. This map has sup norm ≤3. Integrating the oscillatory term by parts gives

    ‖T_λ u_t−u_t‖∞ ≤ 2Λ (3‖h‖∞+Var(h))/(Ωr).

The endpoint terms cost at most twice the amplitude supremum, the exponential derivative costs at most one more, and the scaled envelope derivative costs at most its variation. This includes the turn-on transient. Telescoping bounds the m-stage error by this expression times Σ_{j=0}^{m−1}3^j. It vanishes uniformly for fixed m and Λ as Ω grows.

For each fixed Ω, [PTC2](../phase-483-passive-tag-cascade/FINAL-MEMO.md) applies to the complex function h(s)exp(iΩs): the uniform convergence argument uses absolute differences, Jensen uses squared modulus and the triangular inversion is complex linear. Its half-line normalization approaches one in the rescaled coordinate by taking the auxiliary truncation ratio toward one and then sufficiently large degree. Thus the upstream normalized amplitude can approximate the target uniformly. Common scaling introduces at most the same sup error, amplified by at most 3^m through the tail. Take Ω large and the approximation error small before reducing the CGF2 slack. Uniform amplitude convergence implies uniform intensity and release convergence, and hence conditional convergence since Q(t)≥Q(r)>0. The construction keeps the terminal stages empty. The supremum is not attained at finite size by the same nonzero residual argument.

## PHS3 · PROVED · Explicit separation for the two-port test

Take the two final rates in [10·.99²,10·1.01²] independently and no upstream gain uncertainty. Set k=10^12, a=.95k and Ω=200000. Use k equal upstream rates a. By PTC1 triangular inversion choose the initial vector giving unnormalized amplitude

    f₀(s)=exp(−as) Σ_{j<k} ((a+iΩ)s)^j/j!.

Equivalently solve 1ᵀN^j v=(−(a+iΩ)/(2a))^j/√(2a) for j<k using the PTC1 matrix N, then normalize v. Put R=|a+iΩ|<a+1. On the aperture the omitted exponential tail in absolute value is bounded by exp((R−a)s) times the probability of at least k events in a Poisson law of mean Rs. Exponential Markov at .01 bounds this product by exp(1+(a+1)(exp(.01)−1)−.01k)<10^−20. Thus the target is exp(iΩs). Each terminal stage changes this target by at most 4Λ/Ω using the explicit exponential integral. After both stages the unnormalized deviation is at most ε=16Λ/Ω+9·10^−20, Λ=10·1.01².

The squared initial norm B equals the half-line integral of |f₀|². The pointwise modulus is bounded by (R/a)^k times the Poisson lower tail at mean as. Squaring the latter only decreases it, so B≤(k/a) exp(kΩ²/a²) by termwise integration. The [check](checks/phase.py) and [receipt](experiments/phase.txt) give release ≥(1−ε)²/B>.906413 and conditional density relative to w between .9999((1−ε)/(1+ε))²>.996641 and its reciprocal. Here the exponential upper estimate for the norm uses exp(x)≤1/(1−x) for x<1. Thus the same [CTS3](../phase-482-causal-tag-supply/FINAL-MEMO.md) conditional combined risk below .098331 applies with fixed unknown terminal errors and the original auxiliary and detector assumptions.

This establishes a separation from any single real pure preparation on that array. The construction is an existence certificate with 1.9·10^24 upstream action and no claim of practical preparation or numerical stability. The checker bounds the formula without enumerating the stages.

## PHS4 · PROVED · A classical randomization control

For any complex unit vector v=x+iy and any real time-dependent emission row R, the density |Rv|² equals (Rx)²+(Ry)². Randomly prepare x/‖x‖ or y/‖y‖ with probabilities ‖x‖² and ‖y‖², omitting zero terms. With the choice hidden, this gives exactly the same density and no-tag probability under every real coupling error, before conditioning on registration. Draw fresh choices each attempt. The equivalence survives independent losses and the entire classical selection protocol by equality of the conditional kernels. Conversely any mixture of two real pure preparations can be encoded by their square-root weighted real and imaginary parts. The sign readout branch is unchanged.

Thus the strict separation concerns one fixed real pure preparation versus two real components. Time-resolved intensity alone cannot witness the coherence between these components. Complex analysis modes measuring off-diagonal temporal coherence need separate treatment.

## OPEN

Can a finite low-action design with a phase-sensitive calibration record separate a coherent preparation from every real mixture while surviving the same terminal uncertainties? The present result neither certifies a quantum advantage over those mixtures nor handles arbitrary errors throughout the upstream array.
