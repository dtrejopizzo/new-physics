# CLOSED · A common Fisher ceiling hides a global ambiguity

## Record check

[Design](DESIGN.md), [screen](bibliography/), [amplitudes and continuum gate](../phase-1219-pentagon-phase-transfer/FINAL-MEMO.md), [directional witness](../phase-1225-optimal-pentagon-witness/FINAL-MEMO.md), [paid test](../phase-1236-charge-priced-pilots/FINAL-MEMO.md). Use the PT1219 fixed passive isometry, independent pure equatorial probe with continuous unknown θ and any phase-independent active two-particle density, empty auxiliaries. Record all counts. Information below is classical Fisher per test launch in inverse radians squared averaged uniformly over θ. No hidden preparation label. This changes the criterion from the fixed quadrature reward.

## PF1237A · PROVED · Exact optimum

For a pure active state write x for its normalized skew amplitude matrix in five coordinates with zero row sums. A mixed-side triple has probability p=a+Re(exp(−iθ)z), a=(|u|²+|v|²)/2 and z=u conjugate(v), with u=(x_kl−x_jl)/(2√5), v=x_jk/(2√5) on the left and swapped on the right. Extreme triples have no phase dependence. For any fringe with b=|z|≤a the uniform mean of p'²/p is

    a−√(a²−b²).

Indeed p'²/p=2a−p−(a²−b²)/p. The mean reciprocal for a>b equals 1/√(a²−b²) by shifting the phase and substituting t=tan(θ/2), giving the integral of 1/[a+b+(a−b)t²] over the line divided by π. At a=b>0 use the identity away from the single zero, irrelevant to the integral. Identically dark events contribute zero. For pure amplitudes the result is min(|u|²,|v|²). Thus

    I = (1/10) Σ_{j<k,l} min(|x_kl−x_jl|², |x_jk|²) ≤ 1/2.

Equality requires and suffices that the first argument dominates everywhere. For mixtures apply Cauchy-Schwarz to the derivatives weighted by probabilities. Equality requires all positive-weight components to saturate and have identical logarithmic derivatives wherever both probabilities are positive almost everywhere for each outcome. This also suffices. PT1219B verifies saturation for the coherent cyclic state.

## PF1237B · NO-GO · Strict advantage against all Gaussian pairs

Partition the five rows into groups of sizes 2,2,1. Take the unnormalized skew matrix constant on group pairs, zero within groups and with cyclic entries (1,2,2) on (01,12,20). Its row sums vanish. Its rank is two since it factors through a nonzero three-dimensional skew matrix and has a nonzero minor. Thus after division by √20 it is a single Slater determinant in the active plane coordinates (real skew normal form on the constant vector's orthogonal complement). For a cross-group edge the singleton in either endpoint group gives equality of moduli. In the third group the other two cyclic weights add, at least the edge weight. Within a group the bound is automatic. Hence the Gaussian control also reaches 1/2. [Exact enumeration](checks/fringes.py) and [receipt](experiments/fringes.txt).

The control has projector one-body density, different from I/2. It refutes only an unrestricted Gaussian advantage in this metric. All its fringes are real so θ and −θ give identical records. The cyclic state has both real and nonreal fringes (edge 01 with singleton 0 and 2), identifying both quadratures. If a known independent uniform offset is applied before encoding and retained as a setting, both experiments have pointwise information 1/2 by translation and both identify the phase modulo 2π by any nonzero fringe observed over offsets. This requires a controllable reference. It does not solve blind fixed-setting reconstruction.

## PF1237C · CONDITIONAL · A continuum floor under common thinning

With the PT1219C identical capture channels at ΩT₀=200π, let δ=1/4000 bound total variation from ideal counts uniformly in phase. All output probabilities remain first harmonics by linearity. Write primed coefficients for the perturbed law. Then Σ|a−a'|≤2δ and Σ|b−b'|≤4δ by Fourier integration. With h=a+b and g=a−b, the sum of absolute changes of √(hg) is bounded by

    √(Σh Σ|g−g'|) + √(Σg' Σ|h−h'|) ≤ √(12δ)+√(6δ),

by telescoping square roots, Cauchy-Schwarz and Σa=Σa'=1. The sums of a cancel in the information formula. This bound holds also after identical phase-independent postprocessing of both laws.

Suppose ideal triple retention q is common to every triple, with deletion only, independent of θ conditional on the triple. Retained triples alone give q/2 for either saturator. Thus at q≥0.98 the captured and thinned information is at least 0.49−√0.003−√0.0015 > 0.396 per test (square 0.055 and 0.039 for upper bounds). Under independent per-electron retention η the requirement is η³≥0.98. The bound concerns a fixed known channel. Average survival alone under selective loss, unknown nuisance, paid router drift and reference cost require separate arguments. Neither experimental feasibility nor a strict macroscopic gap follows.

## OPEN

Can any hidden convex Gaussian mixture with exactly I/2 one-body density meet the equality conditions? This is the matched comparison before optimizing hardware or inferring a universal uncertainty law.
