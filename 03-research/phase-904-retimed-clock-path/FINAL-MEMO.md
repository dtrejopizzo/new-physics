# CLOSED · Throughput without shortening the causal path

## Record check

[903](../phase-903-swept-clock-interface/FINAL-MEMO.md) uses a return sweep. [901](../phase-901-homogeneous-clock-learning/FINAL-MEMO.md) does not feed the measured phase back into the quantum update. Here use a second forward track and retime the entire circuit. [Search](bibliography/), [check](checks/retime.py), [receipt](experiments/retime.txt). Timing and noise examples selected after design.

## RCPA1 · PROVED · Ordered circuit

Use the SWCI path with L=13041 sites, relabelled x=0,...,L−1. The source at the left knows the availability mask as generated and alternates sink labels on available reads. It can select loading versus reading by trial index and the available token count. Keep all 100000 slots, padding missing inputs and unused loading slots by identities. Transmit classical settings along the path at least as fast as the corresponding input wave, with a fixed launch offset if required. Time below starts when settings are ready at injection. Initial phase convention and stationary compensation are as in SWCI. Give every site two separate transport tracks, one for input and one for collected output. Both run left to right. Use matched empty registers and exchange conditioned on occupation as in SWCI1. A forward collection sweep works just as well as the reverse one on the one-excitation sector. Each endpoint receives the complete record after a fixed delay, with the availability metadata supplied to the right.

A failed transfer or guard returns the input flag. Always run the remaining circuit and replace scores from the first failure onward by independent uniform fallback at the right. This is equivalent to abort for the scored record because the flags are orthogonal, no later quantum operation uses that outgoing register, and no later pointer is needed on that branch. Shortage is treated as in HCLK1. The learned correction uses only earlier outputs, which arrive in order.

Decompose each pulse into blocks centered at the output site y. Loading sends x to y=x+t and reading to y=x+4(j−d). A block couples the eligible incoming labels to orthogonal Fourier directions at y. Different blocks use disjoint one-excitation basis labels, even where sites coincide. Their generators thus commute on this sector, and each extends to a local excitation-preserving unitary on [y−8,y+8] clipped to the path. For example implement the block on the one-excitation subspace of that interval and act identically on its vacuum and higher sectors. Ineligible inputs are untouched. This requires bounded-diameter coherent control, not just nearest-neighbor two-site gates.

## RCPA2 · PROVED · Schedule

Use ticks of length 2T under the per-operation norm and slew caps of SWCI3. For trial i starting at tick 80i perform the following at relative ticks:

* 2x — exchange input at site x. At 2x+1 swap its track with site x+1 if present.
* 2y+18 — execute the block centered at y within one tick.
* 2x+36 — exchange output at x. At 2x+37 swap its track with site x+1 if present.

After the last site extract the payload locally and restore the blank. Allow one extra tick for this. Each track has L slots with at most 327 scheduled traveling payload positions simultaneously. Paths of consecutive payloads are separated by 40 sites. Neighbor swaps always run into slots cleared by the preceding payload. Different trials never use the same track slot out of order.

On any memory site x all blocks touching it start between 2x+2 and 2x+34 relative to launch. Thus the local input precedes every such block and collection follows them all before the next input. At equal ticks the block centers differ by multiples of 40. The nearest simultaneous input or collection exchange is at least nine sites from a center. Track-only swaps act on separate registers. Consequently all noncommuting local operations retain the serial circuit order. More explicitly choose the serial block order by increasing y within each trial, valid by RCPA1. The new schedule is a topological ordering of that circuit on each wire, so commuting disjoint operations gives exactly the same channel, including spectator correlations. This proof uses the complete ideal circuit, not a classical trajectory of the occupied site.

The initial arithmetic check caught an 80-tick underestimate of the path latency. The following counts include the correction. The launch interval is 160T. The one-way latency is at most 26118 ticks, including endpoint extraction. The makespan is at most 2T[80·99999+26118]=16052076 T versus 104324 T per trial for serial transport alone. The latency remains linear in path length. The comparison assumes normal local pulse caps in parallel, not a fixed sum of all actuator powers. The source and endpoint must sustain the launch interval. Delay-dependent phase corrections are fixed in the interaction picture. Payload loss, dispersion and switching errors cannot be removed by circuit reordering.

## RCPA3 · CONDITIONAL · Parallel exposure budget

Retain the noiseless HCLK3 baseline, including pre-access losses. Suppose each scheduled track hop independently fails with probability p, regardless of content. Conservatively replace the entire record by uniform fallback if any such fault is heralded, even on a blank hop. This requires a final validity flag and deferred scoring. There are at most H=2·100000·13040 scheduled hops. With no other errors the full padded schedule with exactly H such tests has mean equal to the ideal mean times (1−p)^H. For instance p=10^−9 forces mean below 0.1 even starting from one, since exp(2.608)>10. This is specific to whole-batch rejection, not a converse for local recovery.

As an alternative to the charge-gradient diffusion of 903, let the path undergo continuous unobserved position pinching at Poisson rate γ. Its channel at one event is sum_x P_x ρ P_x with P_x the occupation projectors tensored with identity on labels. It is the jump unraveling of γ(pinching−identity), including during gates. The probability of any event is bounded by γ times makespan. Coupling to the ideal record until a fault gives the lower bound

    mean ≥ L_score − 2 Hp − 2 γ·16052076 T

by bounded cosine, with L_score from HCLK3. At p≤10^−12 and γT≤4·10^−10 the [check](checks/retime.py) gives mean above 0.48. This sufficient bound allows arbitrary corrupted scores on fault branches. It applies only to this explicit noise model. The synchronous charge-diffusion analysis does not automatically carry over: overlapping waves can place two amplitudes at different logical stages. No material noise rates are assumed known.

## OPEN

Control charge-gradient noise on a partially executed circuit, improve whole-batch fault handling and price parallel actuator power. Synchronized positive-band preparation, coherent range-eight blocks and transport remain assumptions. No hardware or priority claim. All gates OPEN.
