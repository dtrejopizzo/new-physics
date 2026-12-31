# CLOSED · Complete-source classical records versus finite-aperture storage

## Record check

Reopen [1190-3](../phase-1190-capture-channel-twirl/FINAL-MEMO.md). Change the concentration of the incident modes explicitly and lift the classical collection restriction entirely. Use the [1186 advance-information bound](../phase-1186-advance-information-law/FINAL-MEMO.md) before any channel. The original four-mode half-transmission instance remains undecided for this comparator. The larger dimensions 16 and 32 were added after testing 4 and 8. The [screen](bibliography/) is preliminary. The [program](checks/source.py) uses exact fractions and the [receipt](experiments/source.txt) rounds outwards.

## FSM1191A · PROVED · Comparator independent of collection

Use the [1185](../phase-1185-late-weyl-record/FINAL-MEMO.md) continuous complex disk with Bob dimension D, two Alice modes, independent uniform nonidentity Pauli labels and a fresh hint channel with at most 0.01 bit of conditional mutual information per shot as in 1186. The common record must be classical before disclosure, with no residual correlated quantum system. Allow unlimited within-shot operations, all 100000 shots for signals, classical adaptation between shots, perfect phase and channel knowledge and the full incoming pair. Other systems including the background have a specified state independent of the signal and label. No additional preparation record carries the label or x.

Any aperture instrument followed by classical commitment induces a POVM on the input pair: append the known ancillary state and pull effects back by the channel. Equivalently on a field algebra, evaluate the positive effects in the ancillary state on the complementary modes, using the ordered fermionic embedding and even ancilla. The resulting functional on the finite pair matrix algebra is positive on all pair states and normalized on the total effect. This does not need a trace for the infinite sea. Thus optimization of the accessible aperture, additional empty or filled modes, and arbitrary nonlinear readout before disclosure are covered. A known source rotation can be undone. Allowing all shots to be signals dominates using prescribed pilots since they can be synthesized by ignoring an input.

For D=4,8,16,32 respectively take q=0.33,0.17,0.10,0.06. For a=D/(D²−1) the check proves d(q||a)>0.01 in bits by raising the likelihood ratio to integer powers. Thus the conditional center Fisher trace is at most q by 1186A. The prior of 1186C with radius 1/8 gives raw worst squared disk risk at least

    4 / (N q · 8/7 + 1536).

There is no transmission factor or sea replacement error in this lower bound. An early true label would instead allow separate Alice and Bob settings with trace one, defeating the premise. In particular this is a timing and memory comparison, not a prohibition on classical inference after arbitrary label-dependent measurements.

## FSM1191B · PROVED · Positive-band source and control scaling

Set K=D+2, k=8K, carrier C=96K and band [64K,128K] in cycles per aperture. Use the K-dimensional temporal span of [1108B](../phase-1108-shared-collector-separation/FINAL-MEMO.md). The distance to each out-of-band tail starts at ≥30K. Keeping the smoothing factor there gives leakage for every unit vector at most

    4K/(π²·30K) · (4k/(π·30K))^(2k) ≤ (4/270) 2^(−16K) < 1/200.

Indeed the coefficient absolute sum is ≤√(2K), and integrating the two squared inverse-frequency tails gives the displayed factor. Diagonalizing the band compression as in 1108B therefore permits the filler construction at common overlap squared p₀=199/200 for D=4,8,16. For D=32 take p₀=1/2 to test weaker transmission. All arms see the same source within each row. These are prepared wave packets selected for high overlap, not a claim about generic inputs.

Use the capture model of [1188](../phase-1188-six-mode-control-budget/FINAL-MEMO.md) at λ=197/200 and dimensionless nominal damping ≤0.001. Demodulate at C+K−1 cycles per aperture. In normalized time the target column R satisfies

    ||R|| ≤ √(2K),   ||R'|| ≤ √(2K) [32K+2π(K−1)].

The inverse norm bound 8.5 is dimension independent. Hence a coupling cap B≥8.5√(2K) and slew cap S≥8.5√(2K)[32K+2π(K−1)]+(B³+0.001B)/2 suffice. A first-order line of nominal response time ≤T/1000 needs envelope drive ≤B+S/1000 in units T^(−1/2). The exact nominal action is bounded by K log(1/0.014) by 1188A. The assumed calibrated pulse error remains the norm budget of 1190B, so a normalized line time error alone must satisfy |Δτ|≤1/(5000S) for that sufficient test. The frequency band, carrier and coupling resources increase with K.

## FSM1191C · CONDITIONAL · Same budget, calibrated finite-risk comparison

Keep all assumptions of 1190 including source phase cycling, independent resets, stationary incident row error δ≤1/2500, cold loss ports, compressed thermal background at k_B Θ T/h≤4, downstream unitary error ≤1/200, five-T schedule, storage and drift. Extend the trusted arbitrary Bob rotations and depolarization model to dimension D. The pulse operator norm bounds in 1188 use a principal logarithm and do not bound the number of physical actuators. The source selects among D²−1 rotations and the true label must reach the stored receiver within the assigned deadline. Include 50000 pilots within N=100000 as in [1187](../phase-1187-interleaved-phase-reference/FINAL-MEMO.md).

For clarity the changed constants in 1190 are as follows. Write p=λp₀. The environmental normalization costs at most 60 in squared norm since 1−(√p+δ)²≥1−p−2δ−δ²>1/60. Below frequency 192 the distance is ≥64K=8k and the source has no support. Thus each nominal row's thermal occupation is at most 4^(−k)+2^(−64)<10^(−18) by the same split as 1188B. The normalized nonvacuum weight is bounded by b=60K(δ+10^(−9))². Put

    r=δ(2+δ), h=p/100+r, s₀=(p−r)²−h²,
    η=(1−b)(1995/2000)s₀, c=1−2(h²+b)/η.

These follow by the two-leg telescoping and accepted channel argument of 1190 with √p≤1. The trace argument uses the two Alice blocks with normalized Bob trace and is independent of D. The conditional bits therefore obey 1187 with success ≥η and visibility floor 0.999c after a common phase shift. Apply its variance and bias bounds with unchanged diameter 0.051. No calibrated value of the actual contraction is supplied to the estimator.

All risks below are multiplied by **N/4=25000** for both arms, unlike the earlier transmission-normalized table. Bounds refer to worst squared error over the whole disk.

| D | p₀ | B | S | Drive cap | Stored upper | Full-source classical lower |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | .995 | 30 | 21000 | 51 | 2.281118 | 2.547752 |
| 8 | .995 | 39 | 45000 | 84 | 2.290069 | 4.769952 |
| 16 | .995 | 51 | 103000 | 154 | 2.308943 | 7.713328 |
| 32 | .500 | 71 | 275000 | 346 | 9.651721 | 11.914488 |

The D=16 bound certifies over 70 percent reduction, since the upper is below 0.30 times the lower. This is a ratio of risk guarantees under the timing restriction. It is neither a measured effect nor a comparison against a quantum receiver that keeps the incoming field until disclosure.

## FSM1191D · PROVED · Surviving comparator memory

As a post-design stress test, allow the full-input arm a classical record plus quantum dimension m=D/4 on every branch at disclosure for D=8,16. Composition with any upstream collection channel remains an instrument with the same output cap. Replace a in A by mD/(D²−1) as in 1186A. Both satisfy d(0.31||a)>0.01 by the exact check. Hence the normalized lower bound exceeds 2.705293, still above both corresponding conditional upper bounds. This is a dimension cap on the whole surviving system including ancillas.

## Next decision · OPEN

Charge the time and reliability cost of delivering the label. The physical resource envelope, synthesis of the source, relevance to unknown continuous wave packets beyond this family, independent priority and all four gates remain open.
