# Removing common polarity before aggregation
## Record check
[Design](DESIGN.md), [GS screen](bibliography/), [fault obstruction](../phase-2204-shared-polarity/LAW.md), [parallel control](../phase-2203-batched-readout/LAW.md), [risk allocation](../phase-2202-sequential-budget/LAW.md). Internal derivations, priority open.

## DV2205A · CONDITIONAL · Instrument
Use the BR2203 stable target writes on disjoint rails. Give each data pointer a simultaneous fresh reference pointer driven by a fixed positive control on a separate rail pair, with its own blank channel. In the controlled generator replace the target projection by identity for the reference. The commuting propagator argument of BR2203B applies. Decode both ternary signs after the rail permutations. Require a common polarity convention within this pair from this point to multiplication. This models a swapped sign convention on the two outputs. Physical exchanges before label decoding, preparation errors, gain changes and missing writes require their own analysis.

## DV2205B · PROVED · Pathwise quotient
For raw signs d,r in {−1,0,1}, a shared bit with multiplier z gives (zd)(zr)=dr even at zero. The bit may change adversarially between votes. On conclusive pairs the product labels exactly the two orbits of simultaneous reversal since equal products imply the same ratio of corresponding signs. On blanks we deliberately erase. Even in an adaptive run, induction on batch requests gives the same transcript and cost after cancellation. Separate unconstrained reversals act transitively on conclusive sign pairs, so no invariant decoder of this pair can retain a sign under that larger group.

## DV2205C · PROVED · Vote envelope
For size control assume that after this quotient, conditional on any frozen target sign, votes relative to truth are iid across requests with a single sign-symmetric law shared with independent known-target controls. Keep the BR2203 independent pairs, mask and pre-read assumptions, including reliable basis rotations and stable controls. For power take the stronger operating point of independent data and reference responses, each correct with probability at least t0=.99³×.95 and opposite with probability at most .005 as in SQ2202F. Then a product is correct with probability at least t0², wrong with probability at most .01 by union bound. No pre-read X erasure is included in these per-vote rates. It remains a bank-level event.

## DV2205D · PROVED · Qualification
Accept 5000 independent known-target products if at least 4100 are correct and at most 100 wrong. Require effective correct rate at least .79 and wrong rate at most .03. For sample fraction x on the adverse side of a Bernoulli mean y, exponential Markov applied to the count with tilt log[x(1−y)/(y(1−x))] gives the one-sided bound

    B(x,y)=(y/x)^(5000x) ((1−y)/(1−x))^(5000(1−x)).

For an invalid law one violated condition suffices, so pass probability is at most max(B(.82,.79), B(.02,.03)) by binomial monotonicity. For the operating point the miss probability is at most B(.82,t0²)+B(.02,.01). Always return nonrejection on failed qualification. At a valid law the uncensored signal test already has size .05. At an invalid law the pass probability alone bounds size below .05. Independence gives the product lower bound for power. No assumption about the probability that an instrument is valid enters. This tests rates conditional on the model, not iid behavior or transferability.

## DV2205E · PROVED · Two rounds
Set j=8 for spectator, 7 for X. Accept a unanimous signed batch of j products or else add twelve and threshold pooled margin at ±j. BR2203C's ordered coupling applies at (.79,.03), with an additional .01 abstention allowance for X. For c=5/N, R=.95 the mean number of products per pair is bounded by

    (2+2R)(8+12(1−.79⁸))+2(7+12(1−.79⁷))+120c.

The last term covers all jump pairs. Costs lie in [0,120]. Hoeffding at 115N gives exponent above ten for both schedules, hence overflow below 1/20000. Abort before exceeding this cap. Use SQ2202G unchanged with new bank tails, the original capture allowance (at most 200000 spectator modes), and the replayed N. All size and power statements refer to that parity experiment, including the two pure alternatives and uniform null size. The ideal visible bound uses the same N and c. Ancillary known controls independent of the hypotheses can be simulated by randomization at fixed instrument law.

## DV2205F · CONDITIONAL · Timing and resources
Two equal slots still require pulse plus feedback within D_phys/200 and the same survival and slew conditions per lane as BR2203E. Four simultaneous early banks can require 96 physical pointers in a second slot, two late banks 48. A first-slot calibration pair fits alongside at most 64 early pointers given additional control routing. Count two pointers per product and 10000 extra for qualification. The planned schedule reserves 5000 cycles for controls and uses N=95000, changing the expected jump count per pair to 5/95000. Its comparison is restricted to that many signal pairs. Post-design, to avoid reducing comparator exposure, also run N=100000 at the original 5/100000 with one concurrent independent known-target pair in each of the first 5000 cycles. Compute qualification before releasing any verdict. This uses 100000 signal pairs (200000 signal electrons), plus the control preparations. It does not meet a cap counting every preparation as a separate shot.

## DV2205G · NO-GO · Persistent differential errors
On each bank flip only the data rail throughout with probability .005, otherwise use ideal responses. Each product meets both rate conditions, but a unanimous wrong bank occurs with probability .005. Repeating independent single-vote control preparations cannot distinguish this mechanism from independent .005 flips. Therefore the small calibration bill cannot replace SP2204's residual test for unrestricted bank faults. In particular a persistent fault after multiplication is still dangerous.

## DV2205H · NUMERICAL · Comparison
[Exact replay](checks/control.py), [results](experiments/control.txt). At the operating point the qualification miss bound is below 79 parts per billion. False passage at an invalid law is below .000060654. Net endpoint lower bounds are .992278 and .992285 versus matched visible upper .991808. Physical pointer caps are 21860000 and 23010000. These are sufficient designs, not minima. Post-design relaxation of the original .82/.02 channel requirement to .79/.03 leaves statistical room for qualification. The alternative acceptance thresholds .83/.018 fail to certify separation with the same bound. Intermediate positive and negative powers in the Chernoff factors require exact ratios because one factor exceeds one. Initial separate fixed-grid rounding was vacuous and discarded before certification. No device validation or macroscopic gain follows.
