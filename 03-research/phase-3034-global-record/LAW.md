# Finite changes with one delayed-question memory

## Record check
[Design](DESIGN.md), [screen](bibliography/), [shared equality](../phase-1831-hybrid-saturation/SATURATION.md), [binary representation](../phase-1954-testing-profile/LAW.md), [Paper 04](../../04-papers/04-shared-records/main.tex). Unlike the symmetric interior experiment of 1954, use a one-sided alternative up to the support boundary. The rare-event and simulation tests were selected after deriving the inequality.

## GR3034A · CONDITIONAL · Experiment
Use the faithful normal baseline s, accessible inclusion and memory game of Paper 04 Theorem 6.1. For finitely many normal states ρ_i≤Ms and weights w_i>0 summing to one, the question i selects the pair (ρ_i,s) and is revealed after storage. Use a common encoder and one final classical decoder per question, fixed under either hypothesis. Let g be the optimal summed curvature deficit for velocities √w_i(ρ_i−s), and L the infimal weighted input minus classical output relative entropy. The label is not a report of which state was sent.

## GR3034B · PROVED · One-sided integral
For one direction h=ρ−s and fixed procedure use l±(z) for the drop of the optimal positive part P(±h−zs) as in 1954C. Both are nonnegative. The curvature drop c is twice their total integral. The entropy drop b is the integral of l+/(1+z) on [0,M−1] plus l−/(1−z) on [0,1]. See Section 7 of [the manuscript](../../04-papers/04-shared-records/main.tex) for the resolvent calculation. In the 1954B reduction keep each input entropy D(s+uh||s) separately, replacing h by h/max(1,M−1) for the testing norm estimates. For fixed u<1 the corresponding state dominates (1−u)s, so the compressions, lifting, and variational convergence there apply. Testing functions converge individually by bounded strong-star approximation. Both kernels are bounded on their respective fixed compact supports for u<1. At u increasing to one use lower semicontinuity and convexity separately for input and output, and monotone convergence of u²/(1±uz). Domination bounds entropy by log M and controls curvature. This uses no common optimal test across thresholds.

## GR3034C · PROVED · Endpoint transfer
The lower bound b≥c/(2M) follows by denominator comparison. Put f(y)=l−(1−y)≤y. For A=∫f and r=√(2A)>0, integrate f/y ≤ f/r + (1−y/r)₊. Thus ∫f/y≤√(2A)≤√c, including the trivial zero case. The positive part is at most c/2. Weighted averaging and concavity, then using a local optimizing sequence for the upper bound, give

    g/(2M) ≤ L ≤ g/2 + √g.

If all ρ_i≥ms for m in (0,1], both denominators are at least m on their supports and L≤g/(2m). A faithful ensemble barycenter works with M=1/min w_i. This does not require a faithful alternative.

## GR3034D · PROVED · Exact preservation
Theorem 6.1 attains the local optimum. Thus L=0 iff a single instrument preserves every listed entropy exactly iff g=0. Equivalently, the common normal return restores the reference and all directions, and the restricted score columns lie in the real self-adjoint column closure of a unital degree-at-most-d subalgebra of the reference centralizer. This says nothing about a decoder independent of i. It does not turn a nonfaithful reference into a faithful one by compression of an arbitrary accessible subalgebra.

## GR3034E · NO-GO · Uniform linear transfer
For masses (1/4,1/4,1/2), likelihood ratios (0,e,2−e/2), 0<e<1, merge the first two atoms by restriction. Reading the partition saturates both optima since all allowed reports are its postprocessings. The lost conditional score variance is e²/8 and entropy loss is e log(2)/4 by subtracting the merged contribution e log(e/2)/4 from e log(e)/4. Thus no larger uniform exponent than 1/2 works at zero even with M=2. The [exact check](checks/control.py) tests five rational scales and the triangular profile in [output](experiments/control.txt).

## GR3034F · PROVED · Matched simulation test
For nested direct and assisted classes under identical budgets, a parameter-independent direct simulation of every assisted output within total variation ε gives 0≤R_D−R_A≤4ε for minimax squared disk risk. Project into the disk, integrate loss level sets below four, then take supremum and an optimizing sequence. An unrestricted pullback alone does not certify that the simulator fits the controls or is independent of nuisance.

## GR3034G · OPEN · Physical and foundational boundary
Price the upstream simulator or prove separation at matched budgets. The entropy experiment is a finite-displacement extension. It gives no preparation-product constant, no all-loss decision equivalence and no hardware construction.
