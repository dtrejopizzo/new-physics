# CLOSED · A continuous kinetic reference changes the independence cost

## Record check

[878](../phase-878-approximate-independent-errors/FINAL-MEMO.md) imposes internal charge covariance. [867](../phase-867-local-sideband-converter/FINAL-MEMO.md) exhibits outgoing parabolic channels with total energy equal to rail threshold plus kinetic energy. Here allow all invariant joint measurements of that sum, including access to the kinetic packets, with deferred readout. See [search limits](bibliography/), [check](checks/kinetic.py) and [receipt](experiments/kinetic.txt). No new experimental data or priority claim.

## Model

Use ideal right-moving outputs in N distinct ports, in units of ℏΩ. Fixed ordering of orthogonal ports identifies the one-electron-per-port antisymmetric sector with a tensor product. Each electron has a D-rail sine state rotated by its independent uniform input phase θ_i, tensored with a known pure kinetic packet f in a positive band of width W<1. Thus total energy is the sum of the rail charges, kinetic multipliers and an optional independent external standard G. The spectral condition is commutation with all total free time translations. The packet phases share a preparation convention. Preparing these coherent packets is a resource, even when G is absent. Invariant uncorrelated ancillas can be absorbed into the measurement. No local scattering synthesis or finite switching error is assumed in these ideal bounds.

Let Z_i denote the unit report error phasors, P their joint law and Q the product of their actual marginals as in 878. Assume |E Z_i|≥s. Write C_D=cos(π/(D+1)).

## KIRA1 · PROVED · A conservation bound and a hard independence obstruction

If the external standard has spectral width B, every degree-k common rotation test as in AIEV1 has zero P expectation for k>B+NW. To see this, fix the relative signal angles and average the common angle. The selected rail matrix elements differ in total charge by k. Their ancillary energy supports after translation are disjoint, so invariant effects have zero matrix element between them by the spectral theorem. This argument uses continuum support, not integer-valued kinetic energy.

Consequently exact independence with nonzero means requires B≥N(1−W), from the product of all N phasors. Exact independence still has linear external cost at fixed W<1 and fixed s<C_D, since one can ignore kinetic energy and use separate constant-size standards as in [877](../phase-877-joint-error-resources/FINAL-MEMO.md). With no external reference a single packet of width below one has zero attainable first harmonic. A joint set of packets need not.

## KIRA2 · PROVED · Activation and exponentially small full-record dependence

Choose f as an equal coherent superposition of a normalized positive-band packet of width 1/8 and its translate by 1/2. This has W=5/8. In energy coordinates on these bands the packet factors into a common continuous residual and an equal two-state superposition with gap 1/2. This is just a coordinate decomposition of a multiplication operator. The residual is untouched. Pair the kinetic factors of even N electrons. Measure whether their two band bits agree, without learning which equal value. This projector commutes with energy. With probability 1/2 the pair now supplies (|00>+|11>)/√2 of energy gap one. Pair successes are independent, and the rail states remain intact.

Privately request a token for each rail with probability 1/8 independently. If supply suffices, give each requester one distinct successful pair and use the invariant sector Fourier readout of 868 with continuous offset. The adjacent opposite energy transfers exactly cancel on every residual fiber. Nonrequesters report independent uniform angles. On shortage let all reports be independent uniform. These are ideal joint invariant operations, allowed also when the rail and kinetic factors have different original port assignments. They need a buffer and do not prove immediate online feasibility.

The comparison experiment with unlimited tokens is a product law with each first moment C_D/16, since requested readout has score C_D/2. The actual record couples to it except on shortage. The count of requests is Bin(N,1/8) and supply is Bin(N/2,1/2). Splitting at 3N/16, the two bounded-sum tails give shortage probability p≤2 exp(−N/128), by the centered log moment bound t²/8 per Bernoulli variable and exponential Markov optimization. There is no conditioning on successful supply. Each actual mean is at least C_D/16−2p. Joint TV to the ideal product is at most p, each marginal TV at most p, and replacing product factors successively gives

    TV(P,Q) ≤ (N+1)p.

At N=100000 this is below 10^−200. Thus for any fixed s<C_D/16, eventually even exponentially small TV tolerance (for example exp(−N/256)) is feasible with zero external coherent span. Exact independence remains impossible by KIRA1. This is a counterexample to carrying the external-only law of 878 across a change of observable algebra. The total available kinetic support already grows linearly.

The effect is not confined to a deliberately split spectrum. For the sine-power packet of [866](../phase-866-gated-timing-noise/FINAL-MEMO.md), use two interior subintervals separated by 1/3, each of length less than 1/6. On corresponding points attenuate both amplitudes to their smaller value, zeroing all other energies on the success branch. This is a diagonal contraction with invariant complementary effect and strictly positive success probability q. Three independent successes projected onto all-equal bits yield a gap-one token with group probability q³/4. In disjoint triples request at any fixed rate below q³/12. The same midpoint tail proof gives exponential decay at a positive, possibly very small score. This does not imply high precision for that packet.

## KIRA3 · PROVED · High-accuracy stability using a collective rotation test

Let σ² be the variance of a single kinetic energy and V the external generator variance. For every real h,

    |h| √(V+Nσ²) ≥ 1−2 TV(P,Q)−8(1−s²)/(N s² |1−exp(ih)|²)

when the denominator is nonzero. First, rotating the signals together by h is equivalent by invariance to oppositely rotating the kinetic and external standards. By uniform priors, computing errors relative to the original angles after this shift rotates the joint error law by h. Hence TV between P and its rotation is bounded by the trace distance of the two reference states. Purify with a neutral spectator, remove the mean phase, and use |exp(iu)−1|≤|u| in the spectral integral. This gives the left side by independent variance addition.

For Q rotate each coordinate by a fixed angle making its mean positive. The average has mean a≥s and mean-square deviation at most (1−s²)/N. Test Q against its common rotation by choosing the nearer of the two mean points. A wrong decision requires distance at least half their separation. Markov's inequality bounds the sum of error probabilities by the displayed fraction. Subtract twice the product-approximation tolerance by the triangle inequality. This test requires neither diagonal covariance under P nor energy discreteness.

At s²=1−3.94/100000, TV≤0.01, W=1/2 and h=0.1/√N the rational check gives √V>9.38√N, using σ²≤W²/4. A bounded external spectrum therefore needs span above 18.76√N. At fixed D=6144 this s is below C_D, so 878 also gives an O(√N) external upper bound at this fixed tolerance by ignoring kinetic modes. Thus the high-accuracy example retains square-root order under the larger measurement class, even with deferred reports. This is a mean-phasor criterion, not a converse for arbitrary variable-confidence squared risk.

## OPEN

Locate the transition between kinetic-only activation and necessary external coherence. Price the synchronization of incoming packets, quantum buffering, Fermi occupancy and local interference. The illustrative exponential TV bound concerns the ideal input, not an error guarantee under 100000 imperfect conversions. Priority and all four gates remain open.
