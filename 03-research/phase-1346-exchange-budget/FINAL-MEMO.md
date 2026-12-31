# CLOSED · A synchronization budget for invariant calibration

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Retain the continuum signal model, unrestricted inverse pulse and reference family of [CG1345B](../phase-1345-calibration-geometry/FINAL-MEMO.md) with ε=1/2. In particular σ has diagonal 1/3 on levels 0,2,4, gap-four entry h=1/32, and unknown complex gap-two vector z with 1/16≤l=‖z‖≤3/32. No purity value is supplied. Use n≥1 independent signals, m independent oriented pilots and q extra reference-only pairs. This consumes n+m+2q reference particles in addition to the signal and spectator preparations. The extra pairs are independently prepared, not clones of unknown individual states.

Each extra pair starts as σ⊗σ on two spin-polarized one-electron rails. Apply oscillator rotations θ and θ+δ_i where θ is fresh uniform on the full circle, independent of the relative error δ_i. Different pairs are independent. Put λ_i=E exp(−2iδ_i), ν_i=E exp(−4iδ_i). Initially assume the λ_i known. Define

B = Σ_i |λ_i|²,     H = (1+m+B)^(−1/2).

## EB1346A · PROVED · Invariant measurement

Use [XCD1](../phase-510-exchange-clock-diagnostic/FINAL-MEMO.md) with discrete orbital labels, full collection, no other populated modes and an energy-independent balanced splitter. Before mixing apply a known rotation on the second rail so its effective λ_i is nonnegative real with value |λ_i|. This is a relative delay, requiring no knowledge of θ. Record S=+1 for separate ports and −1 for the same port. For distinct reported levels j,k, conditioned on internal pure wavefunctions f,g, the two separate-port amplitudes have magnitude |f_j g_k+f_k g_j|/2 and the two same-port amplitudes have magnitude |f_j g_k−f_k g_j|/2. This follows by substituting the sum and difference of output creation operators divided by √2 and reordering by CAR. The signed probability for the unordered pair is therefore 2 Re(f_j conjugate(f_k) g_k conjugate(g_j)). Extend by mixture to the two conditionally independent density matrices.

Set X_i=S for level difference two and zero otherwise. Averaging gives E X_i=2|λ_i| l² and |X_i|≤1. The statistic is invariant under common rotation. For B>0, Σ |λ_i|X_i/(2B) has mean l² and variance at most 1/(4B). Projection onto the allowed squared interval followed by square root gives mean squared scale error O(1/B), since l stays bounded below. The purity is 1/3+2(h²+l²). Independent uniform rotations have B=0, while common rotations have B=q. This implements the calibration step only.

## EB1346B · PROVED · Sufficient resources and necessity of orientation

For absolute positive constants the worst signed squared risk optimized over measurements satisfies

C₁(1/n + H/√n + exp(−C₂ m)) ≤ risk ≤ C₃(1/n + H/√n + exp(−C₄ m)).

For the upper bound use whichever is larger of B and m to choose the exchange scale estimate or the pilot vector norm estimate of CG1345B. Use a constant in the allowed interval if both are below two. Thus E(l_est−l)²≤C H². For clarity the signal vector U estimates cz to mean squared error O(1/n) and the radial fourth moment Q estimates c² with the same order. Minimize over b in the unit interval

n(Q−b²)² + (‖U‖−b l_est)²/(1/n+b² H²).

At a=|c| the objective has bounded expectation. As in CG1345B, with Z one plus this objective and the three squared estimation errors normalized by their respective rate bounds, E Z is bounded. Optimality and triangle inequalities give (b−a)²≤C Z(1/n+(a+b)²H²) and (b−a)²(a+b)²≤C Z/n. Their minimum gives expected loss O(1/n+H/√n). The same oriented pilot medians and projection of U as in CG1345B give the stated exponential sign term plus O(1/n).

For the converse the known-reference floor applies even with all extra pairs since they are independent of c. Replacing z by −z conjugates σ by a quarter turn. The reference-only pair state is unchanged by shifting the common uniform angle. Flipping c simultaneously also leaves all unknown signal states identical. The pilots have the common component of weight (3/8)^m from CG1345C. Thus the orientation term persists for any q. With m=0 the exact worst risk is one.

## EB1346C · PROVED · Collective scale converse

In the two-rail tensor identification, the averaged pair matrix entry in row (j,k), column (s,t) is

1_{j+k=s+t} σ_{js} σ_{kt} E exp(−i(k−t)δ_i).

Only opposite gaps survive. The gap-zero and gap-four terms are fixed. The remaining terms are quadratic in z and multiplied by λ_i or its conjugate. Replacing z by (1+u)z produces a matrix difference of Hilbert–Schmidt norm at most C|λ_i|u for 0≤u≤1/2. Each density dominates I/64 because the individual states dominate I/8 and averaging preserves order. The square-root Sylvester inequality of [RO1342B](../phase-1342-reference-order/FINAL-MEMO.md) bounds squared purification distance by C|λ_i|²u². This does not restrict how pairs may subsequently be measured.

When H≥1/√n choose u=ηH and a=η/(nH²)^(1/4), comparing (a,(1+u)z₀) with (a(1+u),z₀), ‖z₀‖=1/16, η small. The leading signal products coincide. By CG1345C the n signal and m pilot squared purification costs are bounded by C(n a⁴u²+m u²), and the pair cost adds at most C B u². The sum is O(η⁶+η²). Choose η small enough for product TV at most one half. Nearest-estimate testing then forces risk at least (au)²/16, of order H/√n. For smaller H the oracle floor suffices.

Consequently O(1/n) risk requires m at least of logarithmic order and m+B at least of linear order in n. Those conditions suffice with a sufficiently large logarithmic constant. A fixed nonzero |λ| allows a linear number of pairs to replace linear oriented calibration, leaving logarithmically many oriented pilots. The cost in total reference particles remains linear. No absolute finite-shot advantage follows from these orders.

## EB1346D · NO-GO · Uncalibrated relative jitter

Allow unknown relative densities 1+2λ cos(2δ) with respect to normalized uniform measure, 0≤λ≤1/4. These have ν=0. Take the same scale alternatives but set λ=1/4 at z₀ and λ=(1/4)/(1+u)² at (1+u)z₀. The full pair matrices coincide exactly for every q despite different purities and λ bounded away from zero. Repeating the lower bound with H=(1+m)^(−1/2) proves that ignoring all extra pairs is rate optimal in the scale term for this uncertainty class. This obstruction concerns the stated pair architecture without another timing observation. The [check](checks/local.py) verifies exact instances of the collision and the weighting identity.

## OPEN

Test whether a protected harmonic of the reference can measure the same relative jitter under a specified clock model. Keep the possibility of indistinguishable jitter laws with identical fourth harmonic. Physical level resolution, charging the signal inverse, finite aperture, priority and the four grand gates remain open.
