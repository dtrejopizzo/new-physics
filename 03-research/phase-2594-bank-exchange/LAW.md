# Exchange before control removes band dilution
## Record check
[Design](DESIGN.md), [screen](bibliography/), [source](../phase-2574-hidden-exchange/LAW.md), [reference and converse](../phase-2593-rotated-control/LAW.md). Reopen 2593-3 by changing which two paths interfere.

## BE2594A · CONDITIONAL · Interface
Use RC2593A with path-only rotations identical on every envelope and path-selective, frequency-blind controls. Permit exchange of A and B paths, equal synchronized capture η on each input envelope, and number resolution. Keep matched offsets, independent blocks, fixed a>0 and p>1/2. The hidden labels are shared within each rail as in HE2574B. No bandwidth guarantee.

## BE2594B · PROVED · Uniform converse
Condition on all six envelope labels, revealed as a parameter-independent oracle, retaining the phase twirls. Every path remains inside the span of at most six orthogonal translated packets, including after either bath-controlled path operation. The trace bound in RC2593B now gives λ=min(1,6η), regardless of d. Its degree proof applies to each tuple separately since the positive mixture supports contain each conditional support. Thus each coordinate has Fisher information at most 20(6η)³ per block, also after forgetting labels. This controls the exponent, not the sharp coefficient.

## BE2594C · PROVED · Matching construction
Select data slot j. Mix A and B on rail zero into symmetric and antisymmetric ports. Route the antisymmetric port to the X controller by permutation, undo routing after X and leave reference Z unchanged. With both electrons on rail zero their identical envelopes give the wedge of the two output ports up to sign. With fewer, at most one can reach the controller anyway. Its bit t is binary. Trace rail zero entirely. This dephases distinct controller outcomes so the reference sign R has conditional expectation η²a(2p−1)(−1)^t cos θ/2 and second moment η²/2 by RC2593C.

Mix rail one similarly with an adjustable phase α. Take D to be the detected plus count minus minus count, choosing its overall sign to cancel the wedge sign. In rail order the odd paths are A0 B1 and −B0 A1, with identical ordered envelope pair (i,j') even when i differs from j'. The parity on rail zero swaps A0 and B0 in this sector. The signed rail-one difference swaps B1 and A1 with phase and capture factor η. Contracting the two conjugate coherences of magnitude a/4 therefore gives
E[(-1)^t D | θ] = ηa cos(θ+β_j+α)/2.
Even populations contribute zero mean. Odd inputs contribute η/2 to E[D²]. Double rail-one occupancy gives a filled output pair and contributes 2η(1−η)/4 by independent equal capture. Thus S=RD takes values 0,±1 with

    E S = η³a²(2p−1) cos(β_j+α)/8,
    E S² = η³(2−η)/4.

Here reference and data factor given θ,t since the discarded control fixes the bath history before Z. At quadrature the information is (mean derivative)²/E S² = η³a⁴(2p−1)²/[16(2−η)]. Splitting trials between both slots and sine and cosine settings gives both continuous angles modulo 2π. The same normalized complex estimator and matched-offset two-point argument as [CT2588](../phase-2588-calibrated-triangle/LAW.md) give squared chord risk of order min(1,1/(Nη³)), N=nm/(n+m) for n signals and m standards: divide each sample mean by its amplitude, costing O(1/(nη³)) variance per component, project onto the circle (at most twice the error), then subtract standard angles. For the lower bound shift one angle by δ and its offset by −nδ/(n+m). Total Fisher length along this segment is at most δ√(4320Nη³) by B and conditional score additivity. Taking δ a small constant times min(1,1/√(Nη³)) bounds total variation below 1/2 by integrating the score, forcing constant testing error and hence risk at least a constant times δ². All constants are uniform in d.

## BE2594D · NUMERICAL · Comparison
Against the specific reversed first-edge sign of RC2593D the ratio is 1/[η(2−η)], strictly above one for 0<η<1. At η=4/5 it is 25/24. This compares statistics at quadrature, not optimized receivers.

## BE2594E · NO-GO · Unmatched sources
If the two rail-zero envelopes are orthogonal on double occupancy, the antisymmetric port receives both with probability 1/4 (squared wedge coefficient). Binary support then fails. This construction cannot certify independent label sources.

## BE2594F · NUMERICAL · Replay
[Exact checks](checks/control.py) test odd interference, even loss and the ratio. Priority open.
