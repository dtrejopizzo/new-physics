# Sublinear pilots and a two-resource stopping converse
## Record check
[Design](DESIGN.md), [screen](bibliography/), [WR2606](../phase-2606-weak-reference/LAW.md), [SC2604](../phase-2604-self-calibration/LAW.md). Reopen 2606-5 by changing which paths experience the drift. The pilot is additional access, not a processing of the original data.

## PF2607A · CONDITIONAL · Resources
Keep WR2606 including independent locations. Between ordinary rows allow fresh six-electron pilots with both data inputs set to standards and the same random phase applied to all three slots, including the weak reference. For example a common phase shifter on all three marked A paths realizes the phase operation when the differential drift can be bypassed. No knowledge of that phase is required. Assume the same hidden sign means, bank pairing, aperture, capture and sea response as on ordinary shots. Pilots share no origin information with ordinary rows. They use the same binary-control class with no coherent coupling before capture. This requires a switchable common path preserving the weak coherence. No fabrication or switching time result is assumed.

Let R and P denote worst expected ordinary rows and pilot shots. Total incident shots cost at most 2LR+P. Put H=η³ε², V=H²/L, b=1+log(1+log(1/ε)). We attain R=O(1/V), P=O(b/H) for joint squared chord risk ≤1/16. Conversely at fixed L,η every uniform rule satisfies V R + H P = Ω(b) along a sequence ε→0. Constants in the upper bound depend on the fixed positive data visibilities and sea contrast, which are not inputs. This is a limsup tradeoff.

## PF2607B · PROVED · Paid pilot
A common shift translates the baseline away. On pilot route i versus 0 at zero axis each hit has sign mean r_i=c_i/q with c_i=η³ε a_i(2p−1)/8 and q=η³(2−η)/4 by WR2606C. Hits have probability q independent of all phases. Separately for each route take fresh stages j≥1 with t_j=2^(−j) and

    n_j=256 · 4^j (1+ceil(log₂(j+1)))

hit signs. Stop when their mean reaches 2t_j and return t=t_j. By SC2604B the stage deviation probability at t_j is at most 2 exp(−n_j t_j²/16)≤2·2^(−16)(j+1)^(−16). Their sum is below 1/10000. Off this failure event t≤r_i. Let j₀ be the first j with 3t_j≤r_i. Then t_{j₀}>r_i/6. For j≥j₀ the probability to miss at that stage conditional on reaching it is at most ρ=2^(−15). Thus Pr(J≥j₀+k)≤ρ^k by fresh sampling. Since 16ρ<1, E t^(−4)≤C r_i^(−4), including calibration failures. Summing stage sizes before j₀ and using n_{j₀+k}≤4^k(1+k)n_{j₀} thereafter gives expected pilot shots O((1+log(j₀+1))/(q r_i²))=O(b/H).

Additionally wait for 128 hits on a fresh pilot stream and write D for shots consumed. Set q_low=64/D. This costs 128/q in expectation. The probability q_low>q is at most exp(−16) by the multiplier-two binomial bound of BS2603C. The sum of 128 independent geometric waiting times has second moment ≤(128²+128)/q² by summing the geometric series. Hence E q_low^(−2)≤5/q² independently of the two sign scales.

## PF2607C · PROVED · Joint readout
For each i spend ceil(8192 L/(q_low² t_i⁴)) fresh ordinary rows, using signal then standard on every candidate. Normalize the sum of all complex products as in WR2606C, assigning any unit value at zero. Conditional on successful pilots the coordinate risk is at most 64L/(rows · q² r_i⁴)≤1/128. The sum including failures is ≤2/128+8(2/10000+exp(−16))<1/16. Independence and the fourth inverse moments give R=O(L/H²). The pilot budget divided by the oracle row scale is O(bH/L), tending to zero at weak reference. Even with unlimited pilots the ordinary row lower order persists: at known ε their parameter-independent output can be prepared in the WR2606 simulator given the actions without any unknown z. This lower bound concerns the cost in ordinary rows, not additional quantum hardware.

## PF2607D · NUMERICAL · Accounting
[Exact control](checks/control.py) verifies the loose tail and risk constants and scale ratios. No numerical optimization.

## PF2607E · NO-GO · Two resource clocks
Use WR2606B at fixed known d and give the other fixed nuisance values to the receiver. For a pilot the rebased reference angle is zero. Its simulator draws from 1+2ε cos Y on the same triple flag, and otherwise needs no ε-dependent preparation. Its likelihood second moment against the common ε=0 null is ≤1+2·4320 H. For ordinary rows it is ≤1+2·4320² V. Write C=2·4320². For adaptive selection of the next resource, stop the transcript before either cap N rows or M pilots would be exceeded. Its likelihood second moment is ≤exp(C(NV+MH)): squared likelihood divided by exp(C times accumulated weighted counts) is a nonnegative supermartingale by the conditional bounds, and the truncated history has at most N+M uses. Terminal quantum processing is simulated by the same parameter-independent kernels. Events of reporting inside the rectangle are measurable here even if the full null rule never terminates.

Take ε_j=1/(2j!), with V_j,H_j as above. Suppose eventually V_j R_j+H_j P_j≤log(j)/(64C). Take nested caps N_j=ceil(log(j)/(8C V_j)), M_j=ceil(log(j)/(8C H_j)). By Markov the probability of exceeding either is ≤1/8. On the preceding rectangle the two opposite z laws are o(1) apart by the second-moment bound since the adjacent scale ratios are j⁻⁴ and j⁻². Under z=0 a correct zero decision there has probability ≤1/32+o(1) by comparison with z=π. As in WR2606C, the probability of reporting zero in the current rectangle outside the preceding one is therefore ≥1/2. Cauchy-Schwarz transfers these disjoint events to null probabilities ≥exp(−C(N_j V_j+M_j H_j))/4. Their sum diverges since the exponent cost is ≤log(j)/4+o(1). This contradiction proves A using b comparable to log j. In particular oracle-order rows cannot coexist with uniformly o(b/H) pilots. The argument does not apply to standards that directly encode z.

## PF2607F · NUMERICAL · Replay
[Receipt](experiments/control.txt) contains rational checks only. Physical realization and priority remain open.
