# CLOSED · A common angular model and a charge-resolved boundary

## Record check

[Design](DESIGN.md), [search](bibliography/), [DSE2](../phase-095-resolved-sea/FINAL-MEMO.md), [TBB1–3](../phase-104-two-bath-bases/FINAL-MEMO.md). Keep trusted planar parity only. The null is a common hidden signal state for each preparation. It does not demand a fixed random unitary acting on every input.

## MIX1 · NO-GO · Every bath basis on the weak reconstruction disk

Let x index any choice of bath measurement after the same controlled interaction. For outcome j write q_xj for its probability and d_xj for the cross multiplier in DBR1. Thus |d_xj|≤q_xj, sum q_xj=1 and sum d_xj=D independent of x. Define joint measures for an angle θ and each setting's response,

    μ_xj(dθ) = [q_xj + Re(exp(−iθ)d_xj)] dθ/(2π).

These are nonnegative. Their sum μ is common to every setting. Draw θ from μ and respond to setting x with the density ratios μ_xj/μ, arbitrary on the null set. Give the trusted signal hidden vector 2w exp(iθ). It has norm at most one for |w|≤1/2 and its integral against μ_xj equals w d_xj by Fourier orthogonality. This reproduces all parity records, including axes chosen from the reported label. The same construction on outcome sets defines a probability kernel for general POVMs by linearity and countable additivity of the scalar measures. The bath responses and the angular prior do not depend on w. A pre-reported common charge also works by first applying the construction within each charge sector when its total probability and cross multiplier are independent of the subsequent choice.

In particular the entire SBC3 disk lies inside the simulated region. No number of alternative bath bases can demonstrate this type of steering there. The hidden vector can have twice the input length. Treating the map as a universal physical amplifier or a random phase channel would be incorrect. The result concerns a hidden-state test on a restricted preparation family.

## MIX2 · PROVED · Exact two-basis boundary with charge declared before the choice

Suppose the conserved bath number is genuinely fixed in the record before the setting coin, with a nondemolition charge flag or equivalent trusted constraint. An unrestricted untrusted device announcing charge after the coin need not obey this premise. Both TBB1 settings preserve charge. The empty and double sectors have common phase models. If the single sector has positive weight normalize its density to trace one. Assume equal diagonals, as for SCI1 common capture with empty initialization and symmetric incident occupation since the diagonal difference equals the difference of the two mode means. Set v=2|r|/(A+B) using the original TBB1 block, so 0≤v≤1.

Rotate coordinates by the known input phase and gate midpoint. Write R=|w|, c=cos h and s=|sin h|. For s>0 the occupation setting gives the two vectors R(c,±s) with equal probabilities. The balanced setting has probabilities and vectors

    q_±=(1±cv)/2,    (R x_±,0),    x_±=(c±v)/(1±cv).

This follows by adding and subtracting the two interference terms in TBB1. The imaginary component vanishes by equal diagonals. A common disk exists exactly when

    R s ≤ sum_± q_± sqrt(1−R² x_±²).

Indeed couple the two response labels conditionally on the hidden variable. The occupation sign times the vertical component has mean R s, bounded by the expected absolute vertical component. Within each balanced label the latter is bounded by the displayed square root by disk geometry and concavity. Conversely sample the balanced label with the indicated probability and an independent fair occupation sign. Use horizontal component R x_± and vertical component equal to the sign times the corresponding square root times a common factor in [0,1] chosen to reach R s. If both sides vanish take zero vertical component. This realizes both vector averages since sum q_± x_±=c.

For v>0 and s>0 the boundary is the unique root on (0,1). The left side strictly increases and the right side decreases weakly, with value s sqrt(1−v²)<s at R=1. For v=0 the criterion holds throughout. For s=0 the phases coincide and simulation is immediate. For v=1 the threshold is 1/sqrt(1+s²), which also gives a sufficient simulation region at all smaller v since |x_±|≤1. No physically implemented charge herald is assumed in STR1, which has a different null.

## Next dependency

A bright calibration standard can expose steering even though every weak target in the reconstruction comparison admits a common hidden disk. To attribute an inference advantage to a quantum resource, compare against an explicitly constrained preparation-independent channel or access observables outside planar parity. A steering result on standards alone cannot supply that attribution.
