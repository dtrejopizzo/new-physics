# Testing the driven register with finite random targets
## Record check
[Design](DESIGN.md), [screen](bibliography/), [JM2505](../phase-2505-joint-monitor/LAW.md), [RB2502](../phase-2502-response-budget/LAW.md). Replace the idle arm and remove equality of idle and driven dephasing. The two-failure threshold was selected by rational tail comparison.

## AM2506A · CONDITIONAL · Changed noise class
Retain JM2505's source, additive mask, independent bundles, uniform storage survival s and other losses. Allow the chance and times of complete Y occupation dephasings to depend arbitrarily on the entire programmed command (including its waiting period), independently of input, probe target and loss. Conditional on a schedule of jumps, otherwise execute the prescribed one-body evolution. Match these laws between active probes and signals. No idle data enter. Use a trusted final passive analyzer for the monitor, outside the tested interval. The probe source may emit vacuum or one electron of any state. Drive controls and analyzer settings must not leak the probe target into the tested dynamics. Choose the signal command table from the 18000 bypass attempts first. The other arms use fresh independent trials conditional on this table.

## AM2506B · PROVED · Which commands to sample
Condition on the calibrated phase estimate. With no false mask, the distribution among accepted signals of the four species labels, eight splitter signs and eight-valued X Fourier output is uniform on their product. Indeed commute uniform loss back as in LR2503C, retaining any hidden bath marks. The Y acceptance effect is identity on its one-electron sector regardless of the applied number-preserving command or jumps. Tracing that sector kills every off-diagonal placement exchange since its Y modes differ. Split extras have no coherence. For a diagonal placement the eight splitter signs have equal probabilities and the single X electron has uniform Fourier output, independently. The accepted diagonal weights are identical across species by equal preparation and loss. This includes leakage. Thus sample four independent fair species bits, eight fair signs and a uniform Fourier port, then apply exactly the corresponding signal command. Repeated commands retain their multiplicities.

Write j̄ for the mean jump probability under this law. For the measured conditional complement probability the jump correction is at most j̄, since a jump changes a bounded event probability by at most one for that history. For the null the clean component alone has the same uniform law, but its conditional complementary probabilities could correlate with the command. We therefore use the additive bound .066−j̄ before mask contamination, not a multiplicative independence assumption. The mask correction remains D/p as in JM2505D.

## AM2506C · PROVED · Active probe
Independently choose a unit target ψ in eight output modes. With probability 1/9 choose a uniform coordinate vector. Otherwise choose equal amplitudes with independent uniform fourth-root phases. For the sampled ideal command U request input U*ψ, without assuming successful preparation. After the driven interval measure in a basis containing ψ. Count failure unless the designated port alone reports one electron among the eight. Missing electrons count as failures.

For any fixed unit vector v the target satisfies E |⟨v,ψ⟩|⁴=1/36. In the flat case the fourth moment is (2−Σ|v_i|⁴)/64 by phase matching, and the coordinate draw contributes Σ|v_i|⁴/8 before weighting. For any orthonormal basis let x_i be the eight squared overlaps. Then
    E max x_i ≤ 1/8 + √[(7/8)(E Σ x_i²−1/8)] = 5/12.
Indeed each centered coordinate is the inner product with a centered coordinate vector of norm √(7/8), followed by Cauchy and concavity of the square root.

Condition on a command and a jump schedule with at least one jump. Immediately after the last jump the one-electron state is diagonal. Even allowing arbitrary input dependence on ψ, its no-mask probability to hit the target is bounded by the maximum squared overlap with the basis transported by the remaining evolution. That basis is independent of ψ. Vacuum cannot improve this probability. Hence the population failure rate f satisfies
    f ≥ (1−D)(7/12) j̄,     f ≥ 1−es−D.
The second bound holds because at most one electron enters the same capture, storage and reporting path. No trusted pure input or measured jump times are required for soundness.

## AM2506D · PROVED · Certification
Require at most two failures in 6000 active slots. Keep JM2505's blank threshold, concurrent parity monitor and bypass calibration. Conditional on the table, if D≤.0002 but es<.98, the active lower tail uses failure probability .0198. If es≥.98 but j̄>.002 use .9998·(7/12)·.002 instead. The worst of these, the blank and the z cases is below .029603. For clarity, the blank and z bounds hold unconditionally. First partition by fixed D and es, then by fixed z, using the corresponding monitor bound when any fails. Only when all three pass in population need one condition on the bypass table to control the event of accepting a bad j̄. This avoids conditioning a bypass parity test on its own data.

## AM2506E · PROVED · Corrected decision thresholds
For a good table use e,s≥.98, j̄≤.002 and p=4·.98^11/81. The null conditional rate is at least .066−.002−.0002/p > .058. The alternative upper bound stays .035 under good calibration by JM2505D. Use 46000 signal slots and the first 1650 accepts. Require fewer than 76 complementary counts, all monitors passed and no shortage or undefined angle. Charge all 100000 slots. Bound false joint claims by the worst bad-monitor pass probability plus the null lower tail. Bound misses by the alternative upper tail, JM2505's shortages and phase tail, and the three monitor failure tails at the stated power margins. See G for the final arithmetic.

For power require blank and same-species adverse rates at most 3 and 120 per million as before, and f≤80 per million for every correctly calibrated command table. These imply the relevant good parameters by C and JM2505C. For instance e=s=.99999, correct loading with probability .99999 and vacuum otherwise, j̄≤.00002, D≤.000001, blank contamination ≤.000001 and z=.999 suffice by a union bound. This is a stringent hypothetical operating point. A noisy probe can cost power.

## AM2506F · NO-GO · Boundaries
No worst-command claim follows from an average. If the controller distinguishes signal trials from monitor trials, a device with jumps only on signal inputs has the same monitor law as a jump-free device. The proof needs command-matched, input-independent jump statistics. It does not test unknown coherent pulse errors or remove the final analyzer assumption.

## AM2506G · NUMERICAL · Certificate
[Output](experiments/control.txt) uses rational binomial sums and exponential enclosures. The preliminary .060 null floor and 78-count cutoff were replaced by .058 and 76 to allow command-dependent jumps. Final bounds are .043914 for false joint claims and .035984 for misses. Independent priority and physical specifications remain open.
