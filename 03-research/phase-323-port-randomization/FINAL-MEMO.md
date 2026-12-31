# CLOSED · Physical randomization before differential readout

## Record check

[322-1](../phase-322-paid-calibration/FINAL-MEMO.md) reopens for separate port errors. [Search](bibliography/). Priority OPEN. The path constants were selected after bounding information. An early sign assumption on the quadratic coefficient failed for small path slopes and was replaced by absolute bounds. The two-control-bit comparator strengthens the planned test.

## PRS1 · PROVED · Uniform finite risk under oblivious drift

Use PCR1's continuous occupation family, plane constants and parameter rectangle. Fresh signals and conditionally independent symmetric bit flips have arbitrary deterministic port rates e₁ᵢ,e₂ᵢ in [.09,.11] fixed before all random choices, the same for signals and known inputs at slot i. Assume an ideal physical swap of the bright outputs before detection, at no additional slot cost. Settings and seeds are public. This is a device assumption, not a hardware demonstration.

Of N=99999 slots take a uniform random m=20000 subset for controls. Each control sends one known-zero read from an independently uniform port. For each of the n=79999 signals independently choose sign σ=±1 uniformly, exchanging the ports for negative sign. Multiply the observed difference by σ to get X. Use [EBT1](../phase-308-equal-bits/FINAL-MEMO.md) on signals only, freezing the carry and sending the raw control bit on control slots. Slot 100000 sends the carry. Thus one private bit and one immediate bit per slot recover both sums.

Write p=tS with S=a+b. The ideal port means are p±σcθ. Put gⱼ=1−2eⱼ and ē=(e₁+e₂)/2 at a slot. Before sign correction the expected difference is

    (e₁−e₂)(1−2p) + σ(g₁+g₂)cθ.

Consequently E X=2(1−2ē)cθ. With ideal discordance probability D₀≤2p, the observed discordance is e₁+e₂−2e₁e₂+g₁g₂D₀ by XOR of the two errors. This bounds E X² by D=.1958+.82²·1.1S.

Conditional on the control subset, let e_s,e_c be the signal and control averages of ē. Clip the control mean to [.09,.11] to obtain ê. The unprojected control mean has conditional variance at most .11·.89/m and conditional expectation e_c. Sampling without replacement gives

    E(ê−e_s)² ≤ .11·.89/m + .01² N²/[mn(N−1)] = v.

Indeed the population variance with denominator N is at most .01² by centering at .10. Two distinct uniform draws have covariance minus that variance divided by N−1 by the fixed total. Average m draws and use e_c−e_s=N(e_c−population mean)/n. Projection reduces error.

Estimate θ by the signal mean divided by 2c(1−2ê), clipped to [−.4,.4]. Conditional on subset and controls, signal randomness remains independent. As in PCR1 the uniform squared risk is bounded by

    D/(4nc²·.78²) + 4·.4²v/.78² < .001986.

## PRS2 · PROVED · Fixed wiring cannot match this risk

Allow the same fixed bright measurement without physical exchange, arbitrary classical storage and estimation, both raw bits and adaptive choice at each of 100000 slots between a signal and two known control bits. Purely digital relabeling is included. No alternative optical settings, extra copies or independent monitor of detector errors are granted. It suffices to restrict the supremum to stationary rates along the nuisance path t=.5, e₁=.1−kθ, e₂=.1+kθ with k=.011. This is a subfamily of fixed parameter tuples, not feedback from the sample.

Let g=.8, T=ab, M be the mean reported sum and H the double probability. Direct multiplication of the two conditional flip laws with PCR1's ideal determinant yields

    M=.2+gS+4kcθ²
    H=.01+.08S+g²T+Rθ²+4k²c²θ⁴
    R=−k²(1−2S)+2kc−g²c²−4k²T
    p±=M/2−H±[gc−k(1−S)]θ,   p00=1−M+H.

The [check](checks/swap.py) uses JSL1–2 and ESC1's envelopes including .028<c<.03. For discordant cells divide the sum of squared derivatives by their common probability lower bound, using (u+x)²+(u−x)²=2(u²+x²). For the other cells divide squared absolute derivative bounds by positive probability floors. Write I for the resulting signal Fisher upper bound. Each known control bit costs at most C=k²/(.09·.91) in Fisher information. Conditional score increments have zero conditional mean, so total information is at most 100000 max(I,2C) even with adaptive allocation.

Use prior cos²(πθ/(2h))/h on [−h,h], h=.4. Its squared log derivative integrates against the prior to π²/h². Integration by parts against the joint law and prior gives expectation one for estimation error times joint score, since the boundary term vanishes. Cauchy–Schwarz gives worst risk at least

    1/[100000 max(I,2C)+π²/h²] > .002562.

The [receipt](experiments/swap.txt) lists 1000k, two-control risk floor, signal and single-control information ceilings, single-control risk floor (all four scaled by a million), then single-control floor to PRS1 bound ratio in thousandths. With one control bit per slot k=.014 gives a floor above .003321. The first comparison alone guarantees over 22 percent reduction of worst squared risk. The comparison changes the available physical setting, not the quantum state family.

## PRS3 · NO-GO · Digital exchange and setting-dependent drift

Digital exchange alone is already covered by PRS2. If errors may follow the logical port through a physical swap, assign the PRS2 path rates to the logical outputs instead of fixed physical detectors. After undoing the permutation the full experiment again obeys the same information bound, with controls also assigned by logical label. Thus PRS1 cannot extend uniformly to such drift. The separation does not certify a quantum origin of the advantage.

## OPEN

Price switching transients, finite settling time and imperfect isolation of the random assignment from readout errors. The proof targets slope risk, not simultaneous recovery of intercept and slope under unrestricted drift.
