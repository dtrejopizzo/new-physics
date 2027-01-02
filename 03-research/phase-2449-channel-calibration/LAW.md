# Paying for unknown stationary control noise
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [WT2447](../phase-2447-weighted-transfer/LAW.md) with separate channel probes. Work directly with effects to avoid instability at small determinants.

## CA2449A · CONDITIONAL · Access
Keep WT2447A with 0<s<1/2. The common independent control channel is unknown. Before any signal setting, one trial may instead prepare a trusted qubit input and measure one trusted Pauli axis after this same channel. Each such use replaces one of N signal pairs. M matched visibility pilots remain separately charged. Controls, gate angle and electronic geometry are known. No drift or probe mismatch. Let H=N^(1/(4s+2)) and reserve
    n=12 ceil(H^(2+2s))
trials, using zero estimation if n>N/2. This costs O(N^((1+s)/(1+2s)))=o(N) at fixed s. Constants below can depend on s, including the finite initial range where zero is used.

## CA2449B · PROVED · Uniform calibration
Use equal independent batches for inputs 0,1,+,+i (last two equal superpositions with relative phases 1,i) and output X,Y,Z. Fit a physical channel minimizing squared differences to the twelve means. Finite-dimensional compactness follows from positivity and fixed partial trace of the Choi matrix. Equivalently, the Choi matrix is the image of the unnormalized maximally entangled projector under the channel on one side, and conversely its positive rank-one decomposition reshaped into matrices supplies Kraus operators with completeness given by the partial trace. Choose a deterministic minimizer for each possible data vector.

The fitted mean vector differs from truth by at most twice the empirical error in Euclidean norm. Each sample mean has variance at most 12/n. The four input matrices span Hermitian matrices and output traces are fixed. Thus by linear inversion the supremum Δ of the operator norm error of pulled unit output rays satisfies EΔ²≤C/n (expand inputs in this fixed basis and outputs in Pauli coordinates). This bounds every electronic effect error as well, by tensoring with a projector and compressing by the fixed input isometry. Consequently
    Pr(Δ>1/(100H))≤C H^(−2s),     EΔ≤C H^(−1−s).
The good event is used only in analysis.

## CA2449C · PROVED · Stable design
For 1≤D≤H, m=√D, modify WT2447A by replacing the denominator by
    P=W+mL+1/m.
Keep the passive floor 1/m. Call the maximum G, and its fitted version Ĝ. Then 4F/5≤G≤F since any winning original frame has W≥4/m by positivity. For every common setting |P−P̂|≤4mΔ and |K−K̂|≤Δ. On the good event both denominators are comparable since m²≤H. The inequality |K|²≤2|K̂|²+2Δ² and mΔ²≤1/m then give G≤CĜ and conversely, simultaneously over all settings and dimensions. This avoids any continuity assumption on maximizing frames.

Choose a fitted maximizer if Ĝ>1/m. Then |K̂|≥1/m and
    P/|K̂|²≤C/Ĝ,     |K/K̂−1|≤mΔ.
Otherwise use clean passive counting. The denominator padding pays the partner split cost even when nominal leakage is zero.

## CA2449D · PROVED · Resolution and variance
Let X=Nb², X'=(N−n)b². Choose the largest integer D≤min(H,(X')^(1/(6s+1))) satisfying D^(4s+1)≤X' Ĝ(D). Use zero for missing or bounded cutoffs. On the good event D is within constant factors of
    min(H,X^(1/(6s+1)),d)
when this minimum is large, where d is the true WT2447A root with all N trials. Indeed Ĝ is comparable to F, X'≥X/2, and reducing d by a fixed factor decreases its left power while F can only increase. Increasing d by a sufficiently large factor fails the inequality. Integer rounding changes only constants. If the minimum is bounded, the oracle rate is bounded below by a positive constant.

Use WT2447D's filtered score divided by fitted transfer. Its projected second moment conditional on calibration is at most C D P/|K̂|²≤C D/Ĝ, also in passive mode by AP2423E. Thus final projected cross fluctuations after division by the visibility floor cost O(√(D/(X'Ĝ)))≤O(D^(−2s)). The other independent batches retain [FM2424E](../phase-2424-four-mode-threshold/LAW.md) bounds.

## CA2449E · PROVED · Calibration bias
For actual visibility v≥b the cross mean on the two fitted lines is multiplied by K/K̂, since the phase filter isolates the same matrix element for every channel. Its absolute bias is at most v mΔ by the unit pairing norm. In passive mode this bias vanishes. Apply the rank-one fit of PA2420E. Before visibility division the squared orbit error for the projected target scaled by √v is at most six times the Frobenius observation error by RD2417C. On the event |v̂−v|≤v/2, division by √v̂ costs at most 2/v in squared loss, so the bias costs O(mΔ), with no inverse b. The rescaling error costs O((v̂−v)²/b²). Outside this event probability is O(1/(Mb²)) by the independent pilot mean-square bound, using zero for insufficient pilots. Project the final vector onto the unit ball, which contracts distance to every phased target and bounds loss by four even on failed calibration.

## CA2449F · PROVED · Oracle order
Averaging adds at most
    C(H^(−2s)+√H H^(−1−s))≤C' H^(−2s)
because s≤1/2. This is absorbed by the first term of U. Combining truncation, neutral fits and pilot costs gives uniformly for each true channel the squared orbit risk order
    min(1,U+d^(−2s)),
where U=N^(−s/(2s+1))+X^(−2s/(6s+1))+1/(Mb²). The matching pointwise minimax lower order follows by granting the known channel and all N signals. Its independent calibration data can be simulated without state information. The result supplies a sufficient allocation, not its minimum. In particular the DP2448F thresholds persist at s=1/8 with O(N^(9/10)) trusted probes. This asymptotic statement gives no useful device budget without constants.

## CA2449G · NUMERICAL · Controls
[Exact grid](checks/control.py) checks padding, perturbation and budget exponents. No fitted data or optimization is used for the proof.
