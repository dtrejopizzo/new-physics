# CLOSED · A polynomial obstruction to shallow collective readout

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Keep both [CS1363](../phase-1363-collective-scores/FINAL-MEMO.md) local experiments. Depth here counts signal-reference copies jointly processed per batch, not gates or physical particles. Between batches allow only classical memory. Settings may depend on previous data. Normalize radial and signed scores to X=S/√J and Y=T_v/√D with v=z/‖z‖. Each has unit second moment at the common null ρ. Relative losses are one minus Fisher information divided by the respective single-task optimum times all launches.

## DW1364A · PROVED · Tensor witness

For b copies let X_b,Y_b be sums and σ the product null. Define C=i√ρ [X,Y] √ρ and similarly C_b using summed scores. These trace class forms are differences of products of Hilbert–Schmidt maps by the second moments. Sector truncation converges in these norms. C_b is the sum of tensors with C in one slot and ρ elsewhere.

For any record let d_X,d_Y be the two relative losses on the batch. Then

‖C_b‖₁ ≤ 2b(√d_X+√d_Y).

Indeed refine by excitation tuples, decreasing losses. In each tuple stack the maps √E X_b √σ into a column A over outcomes, and similarly B for Y_b, using trace densities of effects. Replace each score by its real classical score on that outcome to obtain A₀,B₀. Across tuples the squared Hilbert–Schmidt norms of A,B are b and those of replacements at most b. The squared errors are the refined absolute deficits by RI1362C. Since A₀*B₀=B₀*A₀, expand A*B−A₀*B₀=(A−A₀)*B+A₀*(B−B₀) and subtract its adjoint. Trace norm Cauchy–Schwarz gives the bound. This is a coarse information regret argument, not a priority claim.

Reference parity fixes ρ and reverses C. Thus H=sign(C) with zero on the kernel is a centered contraction. The two effects (I±H)/2 map ρ to fair signs and C to signed masses ±‖C‖₁/2. Applying this map independently gives

‖C_b‖₁ ≥ ‖C‖₁ E|ε₁+…+ε_b| ≥ ‖C‖₁ √(b/2).

The first inequality follows by splitting C_b into positive and negative parts. For b=2m the expectation is 2m binom(2m,m)/4^m by telescoping the binomial sum. For b=2m+1 replace the prefactor by 2m+1 since one extra step adds the probability of zero. The central ratio is at least 1/(2√m) by induction from m=1 using (2m+1)/(2m+2)≥√(m/(m+1)). Check b=1 directly. The binary map is a proof witness only.

## DW1364B · PROVED · Uniform oscillator constant

Use h,A,B,r,β,q from CS1363C and p=(1−q)q^(h−2)/3. The middle null weight is p and endpoint weights are pq²,p/q² where present. In each sector C has only middle-to-endpoint links. Its trace norm is twice their Euclidean norm. After removing the common factor 12p/(37√(JD)), the absolute link contributions from diagonal differences alone are

q√A |r_h−r_{h−2}| |v₁|,   √B |r_{h−2}−r_{h−4}| |v₂|/q.

The corner of S can subtract at most qβ B√A |v₂| and β A√B |v₁|/q respectively by the triangle inequality. Project the two absolute entries onto the unit vector (|v₁|,|v₂|), bound the mixed product by 1/2 and sum h=2 through 80. Missing links have B=0. The two diagonal totals are weighted by squared coordinates summing to one, so retain the smaller total. All omitted sector norms are nonnegative. The [rational enclosure](checks/local.py) rounds positive roots down and penalties and denominator up at 12 decimal places and proves ‖C‖₁>0.313 uniformly in the true reference direction.

Consequently d_X+d_Y ≥ ‖C‖₁²/(16b). Every nonempty batch costs more than 0.313²/16 in summed normalized absolute deficits. Conditional Fisher information adds by centering, including for history-dependent sizes with fixed total budget N. Pilot-only launches cost two each and may be counted as singleton batches. Even granting known calibration, a cap L implies at least N/L batches. Therefore

max(d_X,d_Y) > 0.003061/L

for the full record. In particular 99.9% retention of both requires at least four copies in some batch and 99.99% requires at least 31. This bound does not constrain a coherent memory spanning batches.

## DW1364C · PROVED · Sufficient depth

Share one pilot pool of size m across 3200 independent data batches of size L=20k² with pointer variance w=k/2 and report scale one, for integer k≥10. Take m=20000k. Conditional on the pilot record information adds, so CS1363B applies with radial noise cost w/(LJ) per data copy and unchanged signed cost. The pilot fraction is at most 5/(16k). Since J>1/20 and K/(2D)<2/5 the radial data loss is below 1/(2k) and e²<0.4/k, hence e≤0.2. The signed data loss is below (0.4+0.1824·1.44)/k. Both total losses are below 1/k. This construction exceeds the experimental budget.

Separately at N=100000 take 18000 pilots, 200 batches of 410, w=13/2 and report scale 3/4. The [certificate](experiments/local.txt) gives radial retention above 57.29% and signed retention above 57.15%. Settings were tuned analytically against bounds, not optimized. These are local information guarantees under ideal coherent control, not global risk, measured performance or a hardware advantage.

## OPEN

Necessary depth grows at least linearly in inverse loss and sufficient depth at most quadratically. Determine whether a different collective instrument achieves linear depth or whether a stronger lower bound survives. Quantify physical memory and bandwidth before using the budget example as a device proposal.
