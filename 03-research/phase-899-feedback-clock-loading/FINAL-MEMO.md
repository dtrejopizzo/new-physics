# CLOSED · Spin feedback instead of coherent normalization

## Record check

[898](../phase-898-collective-clock-coupling/FINAL-MEMO.md) CCLC1–3 normalize the collective coupling on all sectors simultaneously. Keep the same finite triangle, charge convention, independent source, trigger and between-slot time assumptions. Use [897](../phase-897-slew-limited-clock-gates/FINAL-MEMO.md) SLCG1–3 for flagged pulses and memory diffusion. [Search](bibliography/), [check](checks/feedback.py), [receipt](experiments/feedback.txt). Lifetime and arithmetic margins selected after design.

## SFCL1 · PROVED · Fixed interaction and adaptive duration

Let n=1800. Replace the loading V of CCLC1 by W, its unnormalized two-row creation/annihilation matrix divided by √n, with the same input cutoff N<n and orthogonal output flags. W*W=(N+1)/n on those inputs and zero elsewhere. Thus i(W−W*) has global norm one. Apart from the finite boundary the entries are linear in oscillator operators. Flag transitions and the oscillator cutoff remain physical requirements.

The previous upper/lower flags give N=2j classically, without observing the magnetic coordinate. Use the optimal SLCG1 pulse of duration T stretched horizontally by d=√(n/(2j+1)). The amplitude is unchanged and slew decreases. On the occupied sector the reduced angular speed cancels the stretch, producing exactly the desired isometry in the noiseless model. Other sectors need not transfer. Check the output flag and abort to uniform reports on failed transfer. This makes the instrument defined also on noisy histories. Each duration is at most √n T. The source must be triggered on demand with the known free phases compensated. Fixed-rate arrivals with no buffering are not assumed.

## SFCL2 · PROVED · Time cost on ideal histories

Before token k, write h=k−1 and p=(1+r)/2, q=1−p for the two eigenvalues of the mixed token of [896](../phase-896-mixed-token-clock/FINAL-MEMO.md) MTCL1. For j=h/2−l the spin multiplicity is binom(h,l)−binom(h,l−1), by subtracting dimensions of consecutive magnetic weight spaces since each spin contributes once per weight. Diagonalize along the polarization axis. MTCL2 gives the sector probability as this multiplicity times

    sum_{i=l}^{h−l} p^(h−i) q^i = [p^(k−l)q^l − p^l q^(k−l)]/r.

Dividing the multiplicity by 2j+1 gives binom(k,l)/k. Drop the subtracted term and extend the positive binomial sum to obtain

    E[1/(2j+1)] ≤ 1/(kr),    E[d²] ≤ n/(kr).

Hence the expected total loading pulse time on ideal histories is ≤2nT/√0.66 <4432 T by summing the inverse square roots. This is not a hard latency guarantee. Shortage may terminate the sequence early. The deterministic cap is n√n T. No score argument substitutes the mean duration for the actual branch duration.

## SFCL3 · PROVED · Fine-spacing readout

Retain all residues coherently. After loading use a flagged transfer from |A,B〉 to fine index l=8800+A and a neutral N label. The charge l/4−2200 equals A/4 up to the same common offset as in CCLC2. This map is injective since B=N−A. It is still an ideal routing primitive. Conditional on the known N there is no loss of coherence in A. In the reader use indices 0 through 19400, guard [8,19392] and shifts 4(j_rail−d_sink) with the same Fourier pointer and sink as SLCG1. Thus adjacent rail interference samples the fourth memory coherence directly. Different residues do not mix. Initial indices lie in [8800,10600]. The centered excursion below 2197 in coarse units with accumulated mean at most 1/2 keeps each initial edge inside the guard, since 4·2197.5<8800−8. The CCLC2 noiseless lower bound L is unchanged. The read register has 19401 levels rather than 4851. No quotient operation or residue measurement is required.

## SFCL4 · CONDITIONAL · Duration-weighted diffusion

Maintain CCLC3 memory-only dephasing at lifetime T₂ throughout gates and waits. Trigger and classical feedback latency count toward the same idle allowance of at most T per trial plus T for conversion. Telescope using ideal prefixes and noisy suffixes. For the kth successful input, center the conserved charge by (N+1)/8 on each input history, as in CCLC3. Let b be its conditional fourth-root moment. The spin label history is classical and the unconditional fourth moment obeys E b⁴ ≤3k²/4096. The memory differs by at most 1/4 during loading, so the trace cost in units T/T₂ is at most

    4 E[d(b+1/4)²] ≤ 4 √(n/(0.66k)) ((3k²/4096)^(1/4)+1/4)² < 270.

Here Cauchy–Schwarz retains the correlation of time and charge spread, followed by Minkowski. The last maximum occurs at an endpoint since after expansion the dependence on √k is a positive linear term plus a constant and a positive reciprocal. The bound also covers abort branches by contractivity of the flag instrument. Arrival flags are independent of the ideal spin process. For idle loading the cost per interval is at most 4√3 n/64 <196. Use 256 per conversion interval as in CCLC3. Fine reading still uses total charge differences 0 and ±1, so SLCG3 applies unchanged. Overall

    score ≥ L − [1800·270+3000·196+2·256+17·97001/2] T/T₂ > 0.48

for T₂≥8·10^7 T. This is a sufficient ratio relative to the base pulse duration, not the longest adaptive pulse. The improvement includes tighter estimates, not a measured change in physical coherence.

## OPEN

Price the cutoff, degenerate storage, feedback latency and the remaining routing isometry with local controls. Stable preparation, ideal labels, protected ancillas and charge-selective boundaries remain assumptions. No experimental or priority claim. All gates OPEN.
