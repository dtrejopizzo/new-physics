# CLOSED · A verified parity option and a simpler binary control
## Record check
[Coverage](bibliography/). DERIVED. Retain [PW1404](../phase-1404-parity-workspace/FINAL-MEMO.md) and [MD1403](../phase-1403-meter-dephasing/FINAL-MEMO.md). Same triple source, 100000 slots, r=−9/10, mixing sine squared 1/4, 255 virtual spins, n-independent per-slot flagged invalidation ≤10^(−6), independent meter and triple sign visibilities 49/50. Assume input-independent flags, independent block preparation and no feedback from a failed block.

## VP1405A · PROVED · No prescribed reset value
Supply an uncorrelated workspace bit in any state each slot. Read it projectively in Z and repeat nondestructively for nine reports. Assume the physical value remains constant during the read cycle and the reported classical bits flip independently with probability 1/100. Repeat at conversion end and accept only equal majorities. For initial majority one reverse the signs of all triple phases controlled by the workspace (leave the direct low bit unchanged). This is because the temporary prefix bit is complemented. The inverse circuit still cancels its control phases. A correctly identified initial value therefore suffices. No small preparation error probability is required. A correlated workspace or physical demolition during readout is not covered.

Each majority is wrong with probability ε=1218536857/10^17 by the binomial tail from five to nine. Let L=T₂/τ and t=1/(10L), allocating one fifth of each split slot to conversion. The exceptional event in any slot is at least two phase jumps during conversion, at least one jump together with either majority error, or both majority errors. The union over the run has probability at most

p=n(t²/2+2tε+ε²).

This uses independent classical flip variables even on branches whose physical readout values change. Conditional on no exceptional event, a lone report error without a jump always rejects. A single jump without report errors has the PW1404 sign-character law: complementing the entering parity multiplies the projected sign by a constant only. A clean slot always passes. Conditioning on the good event increases the probability of a clean slot, since every clean slot is locally good and slots have independent noise. Hence use e=b(t+2ε) as an upper bound on a nonclean slot somewhere in a block, and also on such contamination conditional on acceptance. Keep s=(199/200)(1−e), A=(z+z²)/2−2e and D=z−2e with z=1−b/L as in PW1404. During the two Z-read cycles workspace phase flips do not alter the measured Z value. Stored bits dephase throughout τ.

## VP1405B · PROVED · Refined common certificate
Here k²=34384/51529 by RS1401. Thus the norm square cap K in FS1402 may be one. There is a second improvement: the one-electron sector comes exclusively from initial vacuum and is tracial at zero even conditional on the occupation string. Its rotated transverse mean vanishes identically. Only the two-electron plane with amplitude k contributes to the conditional kick mean. Thus its squared conditional mean averaged over strings is bounded by 4k²α² J at fixed kick α: apply Cauchy to the two-electron contribution and bound its second moment by the full J. Replace K by k² only in the transverse covariance penalty, keeping one in the slope loss. This holds for both codes.

Explicitly set u=a²bJ, x=1−a²(1/3+bJ+2H), y=1−ma²/2. Use

    X=s(J/q) A² x² / [1/(mν²u)+(m−1)/m ((1−D)/(2u)+D)]
    Y=s(J/q) ν² y² / (1+2k²Hma²).

For binary storage use exact distance polynomials of MD1403 evaluated at z, s=199/200 and p=0. The [grid check](checks/local.py) verifies both normalizers above 1/10 and raw vector norm below two. Thus PW1404B with normalized report bound 20 and √n≤317 gives the simultaneous ratio

    [1−p(1+20·317)]² / [1/min(X,Y)+400nqp].

All normalizations are fixed at the null. No hypothetical fault flag is used by the receiver.

## VP1405C · CONDITIONAL · Selection and timing
After deriving the bounds search b in {1000,1250,2000,2500,4000,5000} and reciprocal angle 60 through 150 in integers. The [outputs](experiments/local.txt) are floors in parts per million relative to the ideal pair-charge-first ceiling. Both codes prefer b=1250 on this grid. At L=300000 the binary bound exceeds 1.0165 and the split bound exceeds 1.0111. At L=500000 the best certificates are 1.047247 and 1.054435 respectively to six decimals rounded down. This is not an ordering of physical optima. The earlier fixed-angle binary certificate crossing was not a necessary coherence threshold.

At equal physical T₂ fix binary L=500000 and reciprocal angle 79. For split reciprocal angle 82 and the same block size its certificate crosses the binary one between L=446895 and 446896. Monotonicity follows from increasing z,s,A,D and decreasing exceptional penalty with increasing L (u<1/2). Thus about 11.88 percent additional slot time exhausts that certificate advantage. If binary τ=10 ns, T₂=5 ms, the split slot at the sufficient crossing is approximately 11.19 ns. Conversion takes one fifth. Its 28 rotations and seven phase terms require total area ≤7π+254√(3/2)/(2·82)<23.90. Eighteen serial readouts in the rest would have less than 0.50 ns each even before charging other operations. They total 1800000 reports per train. No evidence here supports that timing or independent errors at that speed.

Prefer binary for the next hardware test: it needs neither this workspace nor parity readout, and already gives a positive certificate. This is a conditional engineering choice. The next dependency is the cost and noise of preparing and reading the persistent binary meter itself across 80 blocks, including any dead time. All grand gates remain open.
