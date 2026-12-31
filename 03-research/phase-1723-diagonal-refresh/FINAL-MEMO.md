# CLOSED · Destructive renewal of a diagonal meter
## Record check
[Coverage](bibliography/). Use the known biased-noise teleportation strategy to reopen [1722 D](../phase-1722-syndrome-history/FINAL-MEMO.md). Width, schedule and crude bad-branch penalty selected during analysis. Priority OPEN.

## DR1723A · PROVED · Transfer without a surviving data rotation
Keep [1721 C](../phase-1721-charge-compiler/FINAL-MEMO.md) at the disk center with the six-bit Gray meter and the 1722 odd phase repetition encoding of width d. After every bank transfer each bit to d fresh |+⟩ wires, the logical X-positive state. Couple each of d independent |+⟩ probes by CZ to all 2d old and fresh wires. Read all probes and the old block destructively in X. Do not measure the fresh data. In the absence of faults the probes copy a common logical ZZ parity b in X and the old X reports are all equal to a. For a logical basis input x the resulting map is
    |x⟩ ↦ (−1)^(ax) |x xor b⟩ / 2.
Indeed the parity projector selects one fresh computational logical label, and the X overlap supplies the sign. Each branch is a scaled unitary even against a purifying reference.

Track the Pauli X^b Z^a classically, multiplying previous frames on the left by this byproduct. To implement the desired diagonal meter control with pending X flips, complement the appropriate Gray bits in the scratch parity computation by choosing the opposite control rail on one wire of each affected parity. Use the same convention when uncomputing. This realizes the desired bank action in the tracked frame. A phase frame commutes. Terminal decoding accounts for the remaining frame.

During storage and transfer all operations touching live wires are diagonal after preparation and before destructive analysis. Physical Z jumps anywhere in those intervals commute to the end of the wire's life, including through partial CZ pulses and through any bank scratch operations. A probe Z flips its own report. A data Z flips its eventual individual X vote. The old block is retired, so no final change of basis returns a transverse error to live storage. A phase jump before the destructive analyzer is included, while nonclassical analyzer faults are outside this reduction. After the last transfer assume ideal terminal syndrome recovery using minimum weight on the fresh block, followed by ideal frame-aware logical readout. This is an explicit residual endpoint assumption.

## DR1723B · CONDITIONAL · Timing and faults
Take d=25, N=100000 and N/2 banks. Allow one density contact per rail at a time. Keep the 1721 cap convention and programmable one-body layers. Replace the two Gray interaction layers by 6d slots each: for each of the d wire indices, schedule the triangular six-by-six incidence matrix by cyclic offsets, skipping absent contacts. For transfer in each block, pair probe i with data (i+t) mod 2d for t=0,...,2d−1, running the six disjoint blocks in parallel. Add two layers for preparation and destructive basis analysis. Serialize five other density layers conservatively: 16 contacts for four charge registers, 25 for cyclic labeling, 24 per matching, 36 for label–scratch. The onsite phase can accompany the last diagonal schedule. Singleton sectors use padding. The total is
    21−2+12d+2d+2−5+16+25+48+36 = 491 layers.
The scheme still requires long-range addressability and parallel single-particle multiports. There are 150 live data bits, 150 replacement bits and 150 probes at peak, in addition to the bank workspace.

Set τ=491t*+t₀ including selection, detection, classical frame updates, waits and resets. Each wire lives at most two periods including its birth and retirement. Assume independent computational dephasing with coherence exp(−s/T₂) over any live interval s, T₂≥100τ. The odd jump probability is at most s/(2T₂)≤0.01. Allow additional independent preparation Z or classical report faults with combined probability ≤0.01 per wire lifetime. Require parameter-independent schedules and faults, ideal diagonal pulses apart from this noise and ideal bank workspace. Each vote has error probability ≤1/50. With k=13 the probability of any bad majority including terminal syndrome recovery is bounded by
    β = 6(N+1) binom(25,13) (1/50)^13.
There are two votes per bank per bit plus terminal recovery. The bound counts faulty subsets, without assuming independence between different rounds. Error patterns are independent of the quantum experiment. Conditioned on a good pattern the original instrument is recovered exactly after dropping the vote history. At zero overhead the sufficient T₂ is 49100 layer units. This pays for correction contacts, unlike a phenomenological check budget.

## DR1723C · PROVED · Silent bad frames need no herald
Use the fixed statistics of [1720 B–D](../phase-1720-meter-frontier/FINAL-MEMO.md), shift sine D and signed sum Y, bounded by 800 and N respectively. The good branch is the ideal logical circuit, so even using the conservative 1720 damping allowance the trial Fisher trace per input exceeds 1.3383 at δ≤0.001. Specifically the proof there lower bounds the quadratic trial value Σ_i (2∂_i E R_i − E R_i²)/N for R=(D,Y), by the dilation residual identity. This value is affine under parameter-independent mixing and lower bounds the actual Fisher trace by completion of squares.

For any fixed bad pattern the whole run remains an input POVM. Each directional input energy is N, so |∂_i E R_i|≤√N ‖R_i‖∞ by score Cauchy. Therefore the bad trial contribution per input is at least −L with
    L=((800+317)²+(N+317)²)/N.
Since √N<317 this even allows arbitrary incorrect control conditioned on an earlier wrong vote. The unconditional bound (1−β)1.3383−βL exceeds 1.338. It compares to separate two-input banks only. No fault identification or postselection is invoked.

## DR1723D · NO-GO · Single-wire marginals alone fail
With probability 0.01 apply simultaneous Z to every probe of one block at a transfer. Every individual marginal meets the rate cap but the parity vote is unanimously wrong with probability 0.01. After a final transfer on logical zero, decoding with that frame returns logical one on this event. Thus marginal rates alone cannot imply the majority estimate. This counterexample attacks the protection certificate, not every possible Fisher advantage.

## DR1723E · NUMERICAL · Checks
[Exact replay](experiments/local.txt) verifies the transfer signs, probe matchings, depth, tail and trace comparisons. OPEN — replace ideal endpoints and independent classical analyzer errors by a microscopic readout model, including correlated phases, bank gate errors and local routing. This conditional local trace result closes no pillar.
