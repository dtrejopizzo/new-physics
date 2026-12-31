# CLOSED · Common loss before the receiver split
## Record check
[Coverage](bibliography/). DERIVED. Apply [SA1412B](../phase-1412-spectator-access/FINAL-MEMO.md) independently after addition and orientation undo on every successful slot, without a branch flag. Number transmission η=0.9801, phase visibility λ=0.995, coherence multiplier γ=√η λ. Both arms receive this same channel. One uses c and the other has full pair CAR access only. The pair statistics are unchanged. More precisely on the present locally charge invariant input only the slotwise pair charge pinching contributes after restriction, since the output still has definite local charge blocks. For those locally even effects the spectator channel is trace preserving on each fixed pair sector. This argument requires no identity on unphysical odd probes. Use the zero-access floors in SA1412C. Keep the [JD1411](../phase-1411-joint-disk/FINAL-MEMO.md) train, independent flags, 100000 clock slots versus 101000 pair slots, f=0.10 and unknown r in [−0.91,−0.89].

## CA1413A · PROVED · Local response with unobserved loss
Retain [CT1409](../phase-1409-clock-transfer/FINAL-MEMO.md) nominal bright vector (√3 l,m). Give each string a list of entries (V,d,K,z) for its square moment, transverse slope, squared active eigenvalue and signed drift numerator. These are unnormalized sector contributions. Vacuum gives (1,1,1,0) and initial a gives (3l²/2,0,k²,3l²/2). For initial b,c use (w,σ)=(1/4,+1),(3/4,−1) respectively. Define

    H=[3l²(1−w)+σ 3lmγ/2 + m²wη]/2, G=k²wη/2,
    d=σ 3lγ/4 + mwη.

Indeed in the ab,ac,bc matrix, the ab population is unchanged, both c populations and their mutual coherence scale by η, and the ab cross entries by γ. Projecting onto the bright vector gives H and the opposite population weighted by k² gives G. Hence the two-electron row is (H+G,d,k²,H−G). The lost c branch carries the input qubit on a,b with weight p=(1−η)w, adding (p,p,1,0). The annihilation sign is common in ac and bc.

Initial ab,ac,bc can produce triple occupation with respective probabilities 1/8,3/8,1/2: addition must fill the remaining hole, with squared overlaps w/2 for the first two and 1/2 for the last. Loss on this branch leaves ab. For each probability p include (Z,0,k²,Z), Z=3l²p(1−η). Initial abc contributes nothing. Ignoring these full-occupancy losses would miss both noise and drift.

## CA1413B · PROVED · Propagation without observing a branch
For X sum the deviations from one in CT1409A over each list, counting the constant once. Conditional on a string the output still factors. The derivative bound of [BP1410B](../phase-1410-bias-parity/FINAL-MEMO.md) uses the sum of slopes per string: each is nonnegative and the total ≤1 by the displayed rows. Its expectation is below 0.19 over all cells. Thus the same interpolation constants 16 and 320 apply. For Y replace the single cosine term by the sum of d cos(√K ag) across the list. Only one row per string has nonzero z, so the drift square bound uses the sum of z². New double-occupancy rows have zero slope. The left endpoint coefficient remains positive and the right one is positive by the checked inequality 0.75 times the lower slope mass ending empty exceeds the upper slope mass ending occupied. Consequently the signed covariance sums of JD1411A remain nonpositive. Use JD1411B separately for each K in the mean and sum the moment and slope bounds. Cell weights in binary abc order are P,A,B,A,A,B,A,P by the chain transitions. Nothing conditions the actual decoder on a loss label.

## CA1413C · CONDITIONAL · Two comparisons
[Check](checks/local.py) and [output](experiments/local.txt). The initial mesh of 40 correlation intervals and X step 0.002 gave summed upper 0.000135899 at the original divisors. After inspection refine to 80 intervals and X step 0.001, keeping 200 correlation cells for Y. With the original 3.50 and 345 the sum is bounded by 0.000135374 versus the pair-only floor 0.000137192. The X bound 0.000070260 does not separate the coordinate maximum.

Post-inspection deterministic rescaling to 3.495 and 344, with no change to gates or data collection, gives

    X ≤ 0.000069825, Y ≤ 0.000064773,
    maximum ≤ 0.000069825 < 0.000070044,
    sum ≤ 0.000134598 < 0.000137192.

Both losses compare worst expected coordinate risks as defined in JD1411, allowing biased decoders. This is a sufficient point with known channel parameters, not a loss threshold. The arm that discards c cannot access it before loss. Other passive mode selections and hardware feasibility remain open. Next challenge the privileged signal pair by optimizing which orbital is discarded before collective decoding. All gates OPEN.
