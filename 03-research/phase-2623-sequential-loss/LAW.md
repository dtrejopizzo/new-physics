# Sequential readout and the cost of early alignment
## Record check
[Design](DESIGN.md), [screen](bibliography/), [JL2622](../phase-2622-joint-localization/LAW.md), [FE2621](../phase-2621-feedback-envelope/LAW.md), [FA2619](../phase-2619-finite-alignment/LAW.md). Reopen 2622-6. The proof uses the collective score as a comparison object. All numerical dual parameters were tuned after inspection. Initial scaled penalties 6948 and 4520 failed the polynomial test and were increased to 6949 and 4522. Priority open.

## SL2623A · CONDITIONAL · Comparison
Keep FE2621A, q=96/625, v=2/5, μ=1+5q. At most N=100000 preparations, fixed m reserved for direct attempts after monitoring. A forward miss aborts, a hit mandates five reverse uses. Every axis may depend on the previous classical record. Grant the current reverse flags in advance after the forward hit. Offsets are independent uniform per attempt, signal phases uniform as in FA2619. Information is taken in the d direction there and averaged over the prior after integrating offsets. Price per expected consumed direct use is q/98. For m<6 there is no direct contribution.

## SL2623B · PROVED · Orthogonal losses
For n reverse hits use the auxiliary state ρ and symmetric logarithmic derivative L from FE2621B. Conditional on previous data, flags, forward sign and private randomness, adaptive equatorial spin measurements are projections onto an orthonormal product basis (different leaves first differ at an orthogonal split). For any diagonal real score operator D in that basis, expanding Tr ρ(L−D)² and minimizing each diagonal entry gives exactly collective information minus readout information at the minimum. In units v⁴ this is at least κ times squared normalized Hilbert–Schmidt distance from L/v² to the diagonal space when 2ⁿρ ≥ κ Id. Normalized trace means Tr/2ⁿ.

At node j with prefix projector P on the first j−1 qubits and next chosen axis f, use P tensor the equatorial Pauli matrix along f perpendicular (a quarter turn of f), tensor identity on the rest. Its diagonal vanishes and its squared norm is 2^(1−j). Different nodes are orthogonal by prefix disjointness or tracing the later Pauli matrix. Bessel's inequality therefore charges, at each depth, κ times the fair-prefix average of |V|² sin²δ. Here V is the equatorial Pauli coefficient vector at site j of L/v² after taking the prefix expectation and normalized future trace, and δ is its angle relative to f. Fair weights are trace weights, not physical probabilities.

## SL2623C · PROVED · Rotation of conditional scores
Work in coordinates rotating with the peak angle t=2d plus the fixed forward shift. At zero angle L is imaginary antisymmetric. Only Pauli strings with an odd number of Y factors contribute, and Z drops out of equatorial prefix expectations. By permutation invariance V=C Y+p in this frame. At depth one p=0. At depth two p=B(y₁,x₁) for signed prefix direction (x₁,y₁). At depth three sum this term over the first two sites and add the contraction of a symmetric tensor with components YXX and permutations equal to H and YYY equal to U, all others zero. Its bilinear norm is bounded by max(H²+U²,2H²)^(1/2) by fixing one unit input and taking the Frobenius norm of the resulting matrix.

The [control](checks/control.py) checks κ=.77,.70,.64 for n=3,4,5 by positive elimination pivots, verifies all matrix entries of the logarithmic derivative equation, and extracts the normalized Pauli coefficients. In this order C exceeds .878,.835,.799 and |B| is below .062,.054,.047. At depth three use only n=3, with tensor norm below .096. All uncharged depths have nonnegative loss.

In complex coordinates the speed g=d(arg V in laboratory coordinates)/dt is 1+Im[p'/(iC+p)], prime in the rotating frame with respect to t. For depth two |p| and |p'| are bounded by the bound on |B|. For depth three the bounds are .220 and .316 by differentiating each unit input. The fair prefix mean of p' is zero since each signed input has conditional fair mean zero, also after differentiation. Thus for bounds r,s on |p|,|p'|, weight is at least (C−r)², |g−1|≤s/(C−r), and the fair mean speed is at least 1−sr/[C(C−r)] by subtracting 1/(iC) inside the average. The bounds are uniform in programmed feedback. Depth two admits weights .665,.609,.565, speed at most 1.077 and mean at least .994. Depth three admits .430, 1.500 and .870 respectively. At depth one factor out the squared C lower bound and use unit weight and speed.

## SL2623D · NUMERICAL · Two score tests
Retain JL2622's first and second axis terms for n=1,2. For every charge use JL2622E with z=sin²δ and F=b sin(2δ)(1+kz+hz²), k=.49, h=.38. For lower weight W, upper speed G and lower mean speed S, certify

    W−8bG[2−3k+(4k−5h)z+6hz²]−4b²(1−z)(1+kz+hz²)²/λ > 0.

The bracket is nonnegative. Differentiation and score completion as in JL2622 give expected loss at least 8bS−λA for earlier-history information A. The script checks degree-512 Bernstein coefficients for both tests per row. Arguments to charge after the weight are W,G,S in thousandths and two (b,λ) pairs scaled by 10000 and 10000000 respectively. Each second λ is larger. The second test replaces the first only on an early subset when useful. See [output](experiments/control.txt).

## SL2623E · NO-GO · Fixed allocation at 100000
Let J be the binomial average of the normalized oracle ceilings in FE2621, rounded up as in JL2622. The oracle price ratio 98v⁴J/μ is below R=1.045. Put p=q/196. In the start-weighted law FA2619C bounds average history information by

    p[N−m+R(m+12)].

Indeed each prior completed forward hit costs at most v⁴J in information, and qv⁴J≤2μpR. Conditional on reaching attempt j the same truncation argument gives at most p(N−m)+2μpR(j−1). For m≥8000 take early indices 0≤j−1<m/(2μ). Their start probabilities are decreasing and each exceeds .98. To see this, generate potential lengths even after stopping. Their sum before j has mean ≤m/2 and variance ≤25q(1−q)m/(2μ). Failure to reach requires that sum to exceed m−6, hence be at least m−5. Chebyshev gives failure below .02. Since expected starts are at most m/μ, early mass is at least .49. The mean early index minus one is at most m/(4μ) by decreasing weights. Hence early information averages at most

    p[N−m+Rm/2].

Apply the first dual everywhere. Its total normalized loss guarantee is base−extra·m in the script. On early indices the improvement from replacing it by the second dual is bounded below using the early information upper bound, since λ increases. Take the better of retaining the first test and switching on the entire early set. Thus add max(0,offset+slope·m), where offset and slope include .49. The switch point exceeds 8000 so the same formula holds for smaller m without the early argument. Both tests apply to identical physical policies.

The loss bound decreases then increases, minimized at the real intersection (floor 8903). Subtracting that minimum from J and multiplying by 98v⁴/μ gives a ratio strictly below **0.999771**. This excludes crossing the information price throughout the specified budget. The intersection is a feature of the certificate, not an optimal experimental allocation.

## SL2623F · PROVED · Scope
Smaller total budgets obey the same bound by using N as an upper bound in both history estimates. This comparison coexists with the [asymptotic construction](../phase-2617-coherence-window/LAW.md). It gives neither a finite minimax risk ordering nor a threshold for other stopping, quantum memory, or learned allocations. Return to the calibrated multiparameter comparison in the [pillar audit](../../05-meta-and-planning/30-PILLARS-II-III-AUDIT.md).
