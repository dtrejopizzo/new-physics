# CLOSED · Sharp two-sided gain under absolute transport

## Record check

[1032](../phase-1032-hidden-redistribution/FINAL-MEMO.md) route 1032-2 reopens under initial-to-final spectral transport. Use [1030](../phase-1030-passive-redistribution-cost/FINAL-MEMO.md) for the kernel convention, [1028](../phase-1028-thermal-source-rotation/FINAL-MEMO.md) for the aperture quotient and [1026](../phase-1026-loss-reservoir-frontier/FINAL-MEMO.md) for collective access. [Design](DESIGN.md), [search](bibliography/), [checks](checks/cuts.py), [receipt](experiments/cuts.txt). The shrinking cut neighborhood and path norm were chosen during analysis. Priority OPEN.

## ATF1 · PROVED · Two transport prices

Keep fixed k>0, matched transmission η>0, ideal memory and q as in TSR2, so q∼1/L. Use the PRC1 finite-work unitaries on the signed line plus a memory atom of energy zero, with absolute energy weights in the domain. Write K=U−I, V for line vacancy, V(memory)=0, and N=1−V. Prepare before encoding the unknown memory phase. Compare s=1 (mix only positive frequencies with memory) and s=2 (both signs allowed). Charge either of the following separately, with integral measure including the atom:

    S = (1/2) ∫∫ |x−y| |K(x,y)|² dx dy,
    P = ∫∫ |x−y| N(y) |K(x,y)|² dx dy.

S averages particle and vacancy transport. P weights occupied input labels. Neither is a measured many-body work distribution or dissipated heat. Set the chosen budget ≤e. These costs are defined from the complete preparation unitary. Under P the absolute net energy is ≤P by integrating (x−y)N(y) against |K|² and using equal row and column marginals. Under S the same bound follows by subtracting 1/2 from N in that integral.

For almost every cut t the upward and downward squared kernel fluxes are equal to some b(t), by equal marginals on the lower half-line and subtraction of its internal mass. Thus S=∫b. Also P≥∫N_line(t)b(t)dt by the upward crossings alone, since N_line decreases and the atom is fully occupied. In particular

    ∫∫ |V_line(x)−V_line(y)|² |K(x,y)|² dx dy ≤ C_k e

on line-to-line entries. Indeed the absolute difference is at most (π/k) times the integral of N_line between the labels by the logistic derivative, and each cut sees twice b. This bound works under either price.

Write f(x)=U(x,memory) on the line. Then ∫|x||f|²≤e by outward atom crossings in S, or directly in P. Its squared norm equals the incoming line mass of the memory row. That row has squared mass O_k(e) outside [−1,1], since each such transition crosses a unit interval where N_line has a positive minimum, and inside has mass ≤q/V(−1) by the prescribed memory vacancy. Hence ||f||²=O_k(q).

## ATF2 · PROVED · The cost of a near-zero column

Let c=1 for S and c=3/2 for P. Set δ=1/L and B={e/q≤|x|≤δ²} on the allowed signs. Then

    ∫_B |x||f(x)|² dx ≤ (1+o(1)) e/c.

For S this follows above. For P, on cuts |t|≤δ² all inputs y≤δ pay at least a=N_line(δ)=1/2−O_k(δ) per squared crossing, and atom inputs pay one. The exceptional crossings from y>δ to x≤δ² have total squared mass O_k(e/δ) because they cross every cut between δ² and δ and the weighted flux bound applies. Their integrated contribution to the missing baseline on the small cuts is O_k(eδ). Write b₀(t) for outward atom flux across t. Then b≥b₀ and the priced flux is at least 2ab+(1−a)b₀ minus that exception. Integration gives the result since each f entry in B crosses length |x|. This step rules out using almost empty high-energy inputs as free return traffic.

## ATF3 · PROVED · Uniform compression and converse

Let Q be the aperture map and l the port-memory vacancy column before attenuation. As in PRC2,

    l=−V f conjugate(U(memory,memory)) + r.

Here ||r||≤O_k(√(eq)) by ATF1 applied to the line commutator and the memory row. The port vacancy differs from the initial V in operator norm by O_k(√e+q): the line commutator times the port block contributes O_k(√e), and the memory term is an outer product bounded by ||f||². This is o(q).

The local column Ql equals a constant A plus an L² error O_k(√(e log L)), where

    A=−conjugate(U(memory,memory)) ∫_B V f dx /√(2π),
    |A|² ≤ (1+o(1)) s e L/(8πc).

Indeed below e/q use width and ||f||, above one use Plancherel and the first moment, between δ² and one use weighted Cauchy–Schwarz with log length 2 log L per sign. Inside B the Fourier phase error costs O(√e) by the same moment. Finally ∫_B V²/|x| dx=(1+o(1))sL/4 by continuity at zero, giving the bound by ATF2.

For diverging bandwidth the naive division of this error by √q would be insufficient. Instead refine the constant approximation: include the integral between δ² and one in A. Its magnitude is O_k(√(e log L)), negligible relative to √(eL), and its Fourier phase error is O(√e) by ∫|x||f|²≤e. Call the refined constant A'. Now the weighted quotient amplitude error is O(√(e/q)), negligible compared with √(eL F_k(q,D)) as F_k diverges by TSR4. At bounded D the fixed vacancy floor of TVC3 gives O_k(√e) directly.

Consequently the TSR3 sector formula bounds one-mode information by

    J_D ≤ (1+o(1)) η s e L F_k(q,D)/(2πc).

The denominator perturbation is o(q) including squared coherence O(eL). For D infinite the full collective upper proof in PRC4 applies with variance O(eL), core radius q² and the preceding o(q) port perturbation. No simultaneous diagonalization of the redistributed covariance is assumed.

## ATF4 · PROVED · Attainment, subdivision and paid risk

Put a=(1−L^(−1/3)) e/(2c). Choose a unit packet g proportional to 1/|x| on a≤|x|≤δ² on the s allowed signs with common phase. Put v=∫V|g|²=1/2+O_k(δ²), p=q/v and rotate the memory into g with angle θ=arcsin √p. The memory vacancy is exactly q. In TSR2, h=1/2+O_k(1/L) and the reference packet vacancy equals 1/2+O_k(eL) by its first moment and Lipschitz continuity. Hence q=(1+O_k(1/L))/L. The packet's absolute first moment is

    X=a log(δ²/a)/(1−a/δ²)=a L (1+O(log L/L)).

Memory crossings cost pX for S and pX(3/2+O_k(δ²)) for P. The line block change is −(1−cos θ) gg*, so line crossings cost O(p² X) by |x−y|≤|x|+|y|. Thus the reserved margin ensures both the chosen cap and the net bound. The main column f=√p g saturates weighted Cauchy–Schwarz to leading order since V is uniformly 1/2+o(1) on this support. Explicitly |∫ Vg|²∼s a L²/4, giving |A'|²∼s e L/(8πc). The same quotient argument gives equality to leading order in ATF3.

Simply adding the endpoint prices of individual coherent substeps fails: splitting the same angle into m pieces costs O(θ² X/m) in that sum. This is not the cost of intermediate projective measurements. For a subdivision-invariant alternative, √S is the norm of the family of cut commutators [1_(−∞,t),U] in integrated Hilbert–Schmidt square norm divided by √2, by counting both directions. The product rule and unitary invariance give √S(UW)≤√S(U)+√S(W). For a differentiable path from identity with integrable speed in this norm, the squared integrated speed bounds S by the triangle inequality. For the rotation path the norm of [cut,∂θ U] squared after integration and division by two is

    cos²θ X + (sin²θ/2) ∫∫ |x−y| |g(x)g(y)|² dx dy ≤ X.

Hence the squared length is ≤θ²X=pX(1+O(p)). The S optimum survives this stronger path constraint with the same margin. This is a geometric price, not an actuator model.

At fixed k and matched charge, signed access therefore gives twice the leading positive-only information under either price, and under the squared S length. Balanced calibrated squared chord risk is asymptotic to 4/(N_trials J_D) for N_trials J_D diverging by the independent-copy score and quadrature arguments in PRC4. The common HDR3 overwrite still costs τ log 2 per use in its ideal limiting convention. The result is a factor of two in information, not a device advantage at 100000 trials. Next test whether a source duration bound prevents the inverse-frequency packet from using the full log interval.
