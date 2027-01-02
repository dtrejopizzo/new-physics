# Two capture thresholds for calibrated phase recovery
## Record check
[Design](DESIGN.md), [screen](bibliography/), [HE2574B](../phase-2574-hidden-exchange/LAW.md), [ST2589](../phase-2589-sea-triangle/LAW.md), [TP2590E](../phase-2590-triple-price/LAW.md), [MR2629](../phase-2629-mediated-record/LAW.md). Reopen 2590-5 and 2629-5. Retain the complete field after capture and before mixing. Priority open.

## CS2630A · CONDITIONAL · Access
Use d fixed exchange slots with independent slot twirls and common uniform phase as in PT2587. One A and one B per slot, orthogonal paths, fixed matched wave packets (or independent hidden labels with identical ordered internal states in interfering histories and label-independent control). A fresh bath applies arbitrary controlled unitaries V_x depending on the A path word x before loss. Only those paths control the bath. Trace the bath and any private random controls. This includes ordered density interactions, not particle transfer. Each of the 2d input particles passes the same aperture with probability η, independently on each fixed path word. The loss ports of distinct paths and inputs are orthogonal. No mixing before loss, no bath access. The state after capture includes all surviving labels and coherent paths. Independent blocks, m standards and n signals as in LC2627, fixed common background, zero drift unless specified. Write N=mn/(m+n).

## CS2630B · PROVED · Observable support
For a nonconstant balanced word difference h let S be its support. Fix the common A bits t outside S. Define F_h(t) as the average of the history overlap Tr(ρ_b V_y* V_x) including the fixed source coherence factors and any phase disorder, with x−y=h. For a general sea use its state functional instead of a trace. Factor out the unknown arm phase exp(i h·θ). Normalize so a unit-visibility conditional odd coherence has coefficient one. Expand F_h in Walsh signs with coefficients f(h,T)=E_t F_h(t)(−1)^(Σ_{j∈T}t_j) for uniform t.

An h entry requires A and B in each changed slot: the slot twirl leaves only the exchange between opposite assignments, so loss of either particle traces orthogonal path labels. Elsewhere the two histories agree and the diagonal A and B bits are independent and fair. Unobserved A bits are averaged. Observing B alone supplies no A bit since the B path and packet law there are independent of the A bit. Thus on a captured subset the remaining coefficient is the Walsh expansion retaining exactly T contained in the surviving spectator A list. Its nonvanishing for some observed assignment is equivalent to at least one such nonzero coefficient. This is a matrix-element statement, valid before choosing any readout. Conditional on the survival pattern the density family is a diagonal phase orbit, with no information in the pattern itself.

Conversely select the slots S for equatorial product analysis, leave spectator paths unmixed, and keep the signed port product and Fourier factor of IP2628E when S is odd and retained and all A in T are present. Multiply by their path signs and assign zero on failure. Averaging the independent axes and the diagonal bits gives mean
     
    2^(−|S|) w^|S| η^|T| f(h,T) exp(i h·θ),    w=η²/2,

and second absolute moment w^|S| η^|T|. The sign convention fixes the ordering of the exchange words. All counts within a setting commute. Hence the minimum number of captured particles exposing h is exactly

    k(h)=2|S| + min{|T| : f(h,T) nonzero},

with infinity for an empty minimum. This recovers the same characters as arbitrary collective access.

## CS2630C · PROVED · Local precision and global identification
Delete the anchored coordinate. Let L be the first cost where exposed rows span the real space and G the first where they generate the full integer lattice. If G is infinite a fixed nonzero torus shift survives every measurement by LC2627B. Otherwise, for fixed kernels, or a class with a common cost-L basis and cost-G generating list with specified Walsh witnesses bounded away from zero, the following bounds hold for sufficiently small η. For lower bounds use a member having those thresholds and arbitrary common offsets. Positive constants depend on the fixed experiment. For minimax summed chord risk R,

    c [min(1,1/(N η^L)) + exp(−C N η^G)] ≤ R
    R ≤ C [min(1,1/(N η^L)) + exp(−c N η^G)].

For the upper bound allocate fixed positive fractions to each selected row in both arms. Normalize the B statistics to estimate unit phasors, then divide signal by standard. The triangle inequality as in IP2628E gives mean squared chord error O(1/(N η^k)) per row, capped at four. For any fixed small angular tolerance the probability of exceeding it is O(exp(−c N η^k)). Indeed condition on the binomial number of successes of mean μ in each arm. The probability of less than μ/2 is ≤exp(−μ/8) by applying Markov to 2 raised to minus the count. Above that threshold the real and imaginary bounded means have exponentially small fixed deviations by Hoeffding, and conditional mean modulus is bounded below. Rounding allocations is absorbed in constants for small samples.

Integer combinations of the G-list give each coordinate character, hence an initial estimate with exponentially small probability of a fixed-size error. For L choose an invertible integer row matrix B. The measured B phases have a finite set of exact torus preimages separated by a fixed positive distance (one preimage when unimodular). Take the closest to the initial estimate. For sufficiently small errors in both stages this is the branch given by lifting the row errors and applying B inverse, by separation and the triangle inequality. Its squared error is bounded by a constant times summed L-list errors. Outside that event use bounded loss. No independence between stages is needed.

For the lower bound choose a unit direction annihilating all rows below L. A block with fewer than L survivors is constant along it. On every other pattern the generator is a bounded sum of at most d path occupations, so information is ≤4d² by purifying and applying score Cauchy–Schwarz. The total is O(η^L) by a union bound. Use independent uniform arm angles and reciprocal allocation velocities as in IP2628E. A coordinate with nonzero velocity gives the first term by periodic integration. For the second choose a nonidentity shift annihilating all rows below G. Shift only the smaller arm (with a compensating change of target if it is the standard). With probability at least (1−C₀η^G)^min(m,n) every block there has fewer than G survivors. The two conditional states then coincide. The average chord loss for two separated targets is bounded below by a positive constant on this event. Since min(m,n)≤2N this gives the exponential term. The larger of two lower bounds dominates half their sum.

## CS2630D · NUMERICAL · Checks
[Enumeration](checks/control.py) sums independent capture patterns at three efficiencies for 3,5,7 slots and checks the two triangular Walsh coefficients at p=3/4. See [output](experiments/control.txt). These checks do not simulate the entire sea.

## CS2630E · PROVED · Two open costs resolved
For ST2589D at either fixed temperature regime the 01 coefficient is purely odd in the third bit, the 02 coefficient is constant, and 12 vanishes. Thus costs 5 and 4 generate the anchored lattice, L=G=5. This proves the matching η^(−5) sample power left open in TP2590E, with no uniformity as the odd contrast tends to zero.

For MR2629 each active omission has exactly one Walsh bit, the omitted slot. Hence L=G=2s+1 by MR2629C. The price for five slots is η^(−9), compared with η^(−10) for the coarse instrument. With the same selected row the probability ratio is η/w=2/η. This result does not require the other spectator particle. A bounded coherent phase drift of norm at most ε adds an O(ε²) upper term by triangle inequality and an Ω(ε²) obstruction for small ε by offsetting the target by the opposite drift.

## CS2630F · NO-GO · Local rank alone
For a single active row up to reversal take density 1+cos(h·ξ) against independent uniform phases. An attempted ordering with all pair rows more expensive than four-slot rows fails at d=5 because a pair has at most three spectator bits and costs at most seven when active.

Instead take d=5, use the three independent four-slot rows of LC2627F on slots 0–3 and the pair 04, each as a separate positive-weight component using the single-row density above. These rows already span over the reals at cost eight but have index four. Include the IP2628B full set of four-slot rows in additional single-row components, each conjugated by a graph phase between the omitted bit and one changed bit (as in MR2629B, with an independent choice of component). Their only Walsh coefficient has cost nine. Constant and spectator terms do not cancel in the Walsh basis. The cost-nine list generates by IP2628B, so L=8 and G=9. The phase coefficients are nonzero for fixed positive visibility. This demonstrates a discrete ambiguity invisible to the local rank test.
