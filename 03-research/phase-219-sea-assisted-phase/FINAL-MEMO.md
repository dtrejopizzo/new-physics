# CLOSED · Calibrated phase from one stream and its own sea

## Record check

[218-2](../phase-218-calibrated-phase/FINAL-MEMO.md) reopens. [211](../phase-211-logarithmic-apertures/FINAL-MEMO.md) measured matched counts, destroying useful coherence. We keep both halves coherent. Quasifree distillation is [prior art](bibliography/). No priority assertion.

## SAP1 · PROVED · Finite common-stream embedding

Use a sharp free chiral sea on the time line, occupied at negative angular frequencies. Fix integer d≥2, N,M≥1 and R>0. Write

    r=2(N+M),   n=12 ceil(log₂(2d)),   m=r+2n,
    ε=1/(100 d⁴),    L=32√n/ε,   κ=ε²/(100 m√r),   η=1−ε²/(10m).

Access only m specified one-port capture outputs within [−2R,2R]. No output-stream access. The early party may transmit only a d-dimensional system. The cut is at zero. All processing after local loading can be collective and charge preserving with local fixed-charge ancillas. The stream supplies all initial correlations. Assume exact local control conventions, no shared random seed. The drift α acts on the prepared signal and calibration as in CPF1, not on the link or mode bases.

The loaded state is uniformly within half trace distance ε of the following pure product in the selected modes (using a fixed fermionic order):

* N signal and M calibration logical electrons of [218](../phase-218-calibrated-phase/FINAL-MEMO.md).
* n occupied delocalized orbitals, each a balanced superposition of a distinct early and late sea mode with known phase. The orthogonal partners are empty.

**Proof.** Use the n reflected pairs from LAP1 in [−R,R] with logarithmic length L instead of 64. Their time supports are disjoint up to endpoints. Before injection each matched block has diagonal 1/2 and off-diagonal modulus ≥1/2−8π/L² by the translation estimate there. Choose the higher eigenvector occupied and the lower empty. The sum of wrong occupation probabilities on these 2n target directions is ≤16πn/L². This uses no independence of pairs.

In [−2R,−R] split time evenly into 2N cells, and similarly 2M cells in [R,2R]. Use normalized sine windows √(2/τ) sin(πt/τ) in local time on each cell of length τ, zero outside, modulated to center W>0 in angular frequency. Let τ_min be the shortest length. Take W=2π/(κ τ_min). Let F be the isometry of these r time rows as orbitals, and P the spectral projection onto [W/2,3W/2]. Each column loses norm at most κ under I−P by Plancherel and the unmodulated weak derivative norm π/τ. Thus ‖(I−P)F‖≤√r κ<1. The isometric polar factor G of PF differs from F by at most 2√r κ, since all singular values of PF lie between 1−√r κ and 1. Prepare the CPF1 electrons in paired columns of G, early groups at phase θ+α and late groups at α. They are orthogonal additions above the sea with compact positive band. The full train is prepared globally. Its small temporal tails are retained in the analysis.

Write P0 for the filled projection and H for the rank N+M logical occupation projection in the r coordinates. The incident covariance is P0+GHG*. Compared to P0+FHF* the difference has operator norm ≤4√r κ, costing at most 4m√r κ in the sum of wrong occupations. The latter comparison operator need not be a state. Its sea term on the r time rows costs at most rκ² in total since P0≤I−P. The ideal F addition vanishes on all mirror rows. Load each time row into a fresh empty level at intensity η via [CACT1](../phase-085-capture-action/FINAL-MEMO.md). Loss costs at most m(1−η) in wrong occupations. Thus the total defect is bounded by

    16πn/L² + 4m√r κ + rκ² + m(1−η) < ε².

All target occupations commute and specify a unique Slater vector. The union bound gives overlap probability ≥1−ε². Projecting a purification onto that vector and normalizing gives pure-state distance ≤ε and restriction cannot increase it. In particular neither residual tails nor cross-pair correlations can be exploited to change any bounded event probability by more than ε.

## SAP2 · PROVED · No flag transmission or postselection

In the ideal state the sea part expands over early subsets S of the n orbitals, with complementary late subsets and equal modulus 2^(−n/2). All phases including ordering signs can be corrected locally since either subset determines its partner. Order the code groups as separate blocks of fixed particle numbers. Their reordering signs thus depend at most on the subset. Measure local sea number. For early number k both sides know k from their own counts and have a maximally entangled state of rank binom(n,k). In a predetermined matching ordering partition that basis into full blocks of d and one remainder. Both parties measure the block label locally. Results match exactly on the ideal state. In a full block the parties now share rank d. Within a fixed number sector any such relabelling into a one-electron d-rail system and a fixed residual state extends to a number-conserving unitary with spare empty rails (full blocks require k,n−k≥1). The early party can send this encoded half before the late measurement by commutation of the local maps. The late half need not already have been captured.

On a remainder send a default d-rail state and use a default estimate. Define local defaults also for any unexpected input or incompatible charge. No consistency comparison, side message or discarded trial is permitted. On the ideal state the remainder probability is at most

    p_bad ≤ (n+1)d/2^n ≤ d^(−4),

since n≤12(2+log₂ d), n+1≤25+12d and 2^n≥(2d)^12. In full blocks use the d²-label dense code and rounding protocol of CPF2. Within fixed charges its measurements can be implemented as logical POVMs followed by compatible counts, allowing arbitrary local unitary dilation. The continuous Fourier and rounding operations may equivalently be integrated into bin effects for the sender. The late Fourier estimate may use continuous outcomes or a fine discrete Fourier grid of more than M+1 points, preserving its first moment by Fourier orthogonality.

For minimax circular loss over θ and α and this fixed access, write R* for optimal risk. Then

    max(1−A_N,1−A_M,1−sinc(π/d²)) − 2ε ≤ R*
      ≤ 3[(1−A_N)+(1−A_M)+π²/(2d⁴)] + 2p_bad + 2ε.

Indeed the risk shift for every strategy is ≤2ε by SAP1. The ideal lower bound uses the assisted domination argument of CPF2, valid for any initial ancillary marginal independent of the phases, including this larger sea resource. The upper bound prices all failures at loss two. Consequently R* has order 1/(N+1)+1/(M+1)+d^(−4), using the elementary bounds in CPF2.

**Control.** Dephase the early mirror occupations in their original time-row basis after capture. The ideal reference becomes a mixture of product states independent of both angles. Even revealing its common label to both parties leaves the uniform-prior score bounded by CPF1 for each label. The real minimax risk is therefore at least 1−sinc(π/d)−2ε. Classical shared randomness alone cannot supply the exponent. This compares the specified access and its dephased version, not all signal-only receivers or other stream modes.

## Resource boundary

The shortest mirror distance is a=R exp(−nL). For the explicit passive inverse with row f, the peak rate is bounded above by

    η/(1−η) max(2/τ_min, 2/(La)),

using the remaining row Gram denominator from CACT1. It is also at least 2η exp(nL−L/2)/(LR) by evaluating the innermost sine at its logarithmic midpoint. Rates are inverse seconds. Thus even at zero temperature this prescription has exponentially large peak requirements in nL and high carrier W. The finite aperture is for loading only. Local coherent processing, aligned controls, storage lifetimes and a noiseless d-level link are ideal resources. There is no demonstrated realistic hardware advantage, preparation on demand after the cut, or claim of a universal uncertainty principle.

## Next dependency · OPEN

At comparable signal and pilot counts, can polynomial peak rate in d suffice for this phase advantage? The product-state approximation here is much stronger than the fidelity actually needed for reliable coding. Test error-correcting use of many moderately correlated modes without transmitting unpriced syndrome information.
