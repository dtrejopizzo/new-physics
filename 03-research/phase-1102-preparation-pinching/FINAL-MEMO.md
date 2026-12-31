# CLOSED · Preparation pinching and bandwidth

## Record check

[1101 SBF1](../phase-1101-sideband-bandwidth-frontier/FINAL-MEMO.md) has a noiseless encoder. [1089 FEP1](../phase-1089-feedback-energy-price/FINAL-MEMO.md) treats an unflagged wait of fixed dimension. Here neither the jump time nor the occupied dimension is fixed. [Search](bibliography/) incomplete. [Checks](checks/) cover only scalar bookkeeping.

## PPN1 · PROVED · Rate envelope

Take SBF1 with the [1094 SLC1](../phase-1094-slew-limited-clock-code/FINAL-MEMO.md) clock and input cutoff. Use a common deterministic duration T. Independently during preparation only, a homogeneous Poisson process of rate λ per dimensionless time applies complete rank-one ladder pinching at each event. No flags, side memory, intermediate feedback or change of controls in response to events. Keep the original wait and reply. For a sufficiently small fixed target gain cδ define λ* as the supremum of feasible rates over controls and durations. With L=log(1/δ), B≥B₀ and M→∞ as in FEP1,

    log(δ/λ*) ≍ log L + L log L/(1+B).

This prices one specific dephasing channel. It gives neither a sharp rate prefactor nor a bound on all electronic detectors.

## PPN2 · PROVED · Early exposure

Condition on any nonempty schedule of jumps. At the first pinch Alice can measure the ladder and send the classical outcome with the first message. All later local operations can be simulated from that outcome and the reply. Even with the schedule disclosed independently of the input this gains at most o(δ) uniformly by [1086 RQM3](../phase-1086-reverse-quantum-message/FINAL-MEMO.md). Thus the no-event protocol must itself gain at least cδ/2 eventually. Its O(δ) upper bound from FEP1 also implies exp(−λT) bounded away from zero.

Put X=L log L/(1+B). By [1100 IBC1–3](../phase-1100-iterated-bandwidth-cuts/FINAL-MEMO.md), T exceeds

    τ = max(a L², exp(a X)−1)

for a sufficiently small fixed a. At every s≤τ before any jump the amplitude outside D=O(L) levels is o(δ), uniformly with references. Indeed for the quadratic term apply SLC2–3 with fixed β as there and choose a small enough that the positive exponent proportional to time divided by cutoff is below half the negative exponent in magnitude. For the exponential term use IBC3 with N a fixed small fraction of L. When m≥1 its m log N/4 dominates a X by the floor estimate. When m=0, X=O(log L) with uniform constant so the quadratic term suffices after decreasing a. Use the larger cutoff.

Condition on at most one early jump in [0,τ]. The channel is an average over uniform s of a pair of trajectories with identical past and identical subsequent channel, differing only by pinching at s with probability p=λτ/(1+λτ). This follows from the constant one-event time density and independent increments. Later jumps are integrated into the common decoder. At s reset the tail to ground in both alternatives as in SLC3 at bounded-loss cost o(δ). FEP1 applies with D levels since pre-s evolution belongs to the first instrument and later operations can be folded into the reply-dependent POVM. Hence conditional gain for λ>0 is at most

    O(δ² + δ/√M + δ² D/p) + o(δ).

Two or more early jumps alone give o(δ) as an upper bound by the first argument. Consequently p=O(δ L), hence λ=O(δ L/τ). Taking logs costs log L, absorbed because log τ ≥ 2 log L + O(1) and log τ ≥ a X + O(1).

## PPN3 · PROVED · Achievability and limits

Choose SBF1 controls with ideal gain ≥2cδ. The probability of any jump is ≤λT and the summed squared loss is bounded by 12. Thus λ=cδ/(12T) suffices. SBF1 gives the opposite logarithmic inequality. At sufficiently large linear bandwidth IBC4 yields a sufficient rate proportional to δ/L² versus the necessary O(δ/L). That factor remains unresolved.

## Next decision · OPEN

Before refining this factor, test whether the shared-record advantage requires a coherent resource unavailable to a passive fixed electron counter array. Exhibit a channel implementing the reply-dependent measurement under the same resource budget or a separating family. A ladder result alone cannot certify the calibrated 100000-shot gate.
