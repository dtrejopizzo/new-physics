# CLOSED · A burst-delay threshold with finite charge

## Record check

[905](../phase-905-covariant-link-repair/FINAL-MEMO.md) CLRE1–3 cover individual lost shares. [904](../phase-904-retimed-clock-path/FINAL-MEMO.md) RCPA2 fixes the transport schedule. Here a common outage can erase every carrier crossing a given link in affected slots. [Search](bibliography/), [check](checks/burst.py), [receipt](experiments/burst.txt). Constants chosen after design.

## BCLK1 · PROVED · Necessary time span for high fidelity

Consider transmission of the full d=19 dimensional SWCI payload, including vacuum labels and arbitrary entanglement with spectators. Allow a fixed one-way encoding into m discrete time slots with arbitrary simultaneous lanes, no feedback, bypass or pre-shared resource. A flagged interruption removes all outputs of any one contiguous interval of at most B slots, B≥1. Fidelity here is overlap probability with the original maximally entangled input after recovery, as a channel test. Supplying such a test state is not a resource of the receiver.

If m≤2B, partition the slots into two consecutive sets of size at most B. Recovery after losing either set could be run simultaneously on disjoint survivors of the same uncorrupted encoding. Their respective fidelities F and G satisfy

    F+G ≤ 1+1/d.

Indeed let P and Q be the maximally entangled projectors of the reference with the first and second recovered outputs respectively, extended by identities. On a vector consisting of the first maximally entangled pair times an arbitrary unit vector, projection onto the other pair has norm 1/d by direct contraction in the common basis. Thus ‖PQ‖=1/d. The row operator [P Q] times its adjoint is P+Q, and its reverse product has diagonal blocks P,Q and off-diagonal blocks of norm 1/d. Its quadratic form is bounded by 1+1/d on unit vectors. This proves the inequality for every resulting state, including mixed encodings. For an empty set use an independent dummy output. Thus some outage gives fidelity ≤10/19, regardless of energy span. This is a full-channel obstruction, not a bound on a single phase score.

## BCLK2 · PROVED · Matching time span and charge scaling

Send one share at slots 1, B+1 and 2B+1 respectively. No permitted burst hits two. Use the neutral label code of CLRE2. For k=k_j in quarter steps let a_j=floor(k/2), b_j=k−a_j. Both lie between zero and six. With the same sine amplitudes u_r send the coherent charge pair

    sum_{r=1}^M u_r |r+a_j〉 |M−r+b_j〉.

The third share is neutral. Each charged alphabet has M+6 levels, and the offset supply is M in a charge eigenstate. No charge superposition is supplied externally. If either charged share is erased, first decode the neutral registers as in CLRE2. The surviving charge s is converted to output charge k and garbage s−k+12 with a fixed auxiliary supply of 12. The garbage and lost charge add to M+12. Consequently the discarded pair is indexed by the lost charge alone, with amplitudes translated by a_j or b_j respectively (up to a common reversal). Erasing the neutral-only share is exactly correctable by unpreparing the charge pair. All operations can preserve total charge on their occupied sectors.

For either charged loss compare the environmental vectors v_j with the same sine vector shifted by three, v. A unit shift has squared distance 2(1−cos(π/(M+1)))≤π²/(M+1)² by the neighboring sine recurrence. Hence ‖v_j−v‖²≤D=9π²/(M+1)². Projecting the environment onto v yields a diagonal real contraction A with entries in [1−D/2,1]. On any state with spectators the trace norm difference between AρA and ρ is ≤D by telescoping. The orthogonal remainder is positive with trace ≤D since 1−A_jj²≤2(1−A_jj). Thus the total trace norm error is at most 2D. In particular at m=2B+1 worst-case entanglement fidelity approaches one as M increases. Together with BCLK1 this is the exact slot threshold for arbitrarily accurate full-channel recovery.

For a finite-span isometric encoder with fixed total offset and no retained sender, divide 2B+1 slots into groups B,1,B. Each whole group is a permitted erasure. CLRE1 applied to these groups forces some two-label entanglement infidelity at least 36/(sum R_i)² where R_i are the group spectral ranges. For the construction sum R_i=2(M+5). Hence the worst input error has inverse-square order in the total charge range for fixed B. There is no claim of optimal constants.

## BCLK3 · CONDITIONAL · Pipelined budget under correlations

Take B=4, M=8192. Use nine transmission subslots plus encoding and recovery, each of duration 2T as in CLRE3. Replace every old tick by eleven subslots. Each hop needs local buffers for unsent and received shares (at most two waiting at each end plus the current transmission), ideal stationary energy supplies and lossless storage. Known phases due to different waiting times must be compensated. The transport alphabet dimensions are 19(M+6), 19(M+6), 19. Local sector operations and flag delivery must fit their allocated times. Scheduling changes the launch interval to 1760T and multiplies the RCPA2 makespan by eleven.

Allow arbitrary correlations across links and hops in an exogenous classical outage schedule independent of the quantum data. Within each hop the damaged slots must fit in a single window of length ≤4. Let the probability that either charged share is hit be at most p=10^−6 per hop (union probability). Conditional on the entire schedule assume ordinary erasure, no further coherent fault. Telescoping the channels for that schedule and averaging gives score cost ≤H p 2D for H=2608000000 padded hops without any independence across hops. Only the expected count of damaged charged shares enters. With position pinching rate γT≤10^−11 as in RCPA3, subtract also 2γ·11·16052076 T. The [rational check](checks/burst.py) gives mean cosine above 0.49 over 100000 attempts.

One common blackout covering the whole nine-slot window violates this hypothesis. If it removes all shares the receiver has no input-dependent output for that hop, so no recovery on that link beats maximally entangled overlap 1/d². The per-hop probability and storage assumptions are model inputs, not measurements. The result does not transfer the earlier bare-link error rate to this architecture.

## OPEN

Resolve charge-gradient noise on the retimed path and finite-buffer dephasing. Characterize the cost for preserving only phase scores rather than all payload states. Physical implementation and priority remain open. No pillar closes.
