# CLOSED · Storage drift throughout the release sequence
## Record check
[Screen](bibliography/). Reopen [1738](../phase-1738-flag-calibration/FINAL-MEMO.md) with storage kicks and erroneous controlled shift directions. Unlike [1659](../phase-1659-noisy-carry/FINAL-MEMO.md), no independent Gaussian path assumption. Width and tolerances selected during analysis. Priority OPEN.

## RM1739A · CONDITIONAL · Protected experiment
Keep 1738 A and C including its 100000 releases, b=1100 successes per block, 75 blocks and disk estimator. Use m=125 in the binomial amplitudes on 4096 positions. Abort to zero also if any block takes over 1600 slots. Charge a slot for each failed release. Conditional on starting each block, the next 1600 potential independent trials have mean successes above 1337. By the exponential bound in 1738 C, the extra failure probability is at most 75 exp(−60)<2^(−64), extending the trial sequence hypothetically if necessary. Total shortage still contributes at most 2^(−32).

In each slot before use or discard, apply an unknown exp(iδQ) storage error with Q signed integer position, |δ|≤d=.0007 radians per position step. This includes idle time. A classical path can be arbitrarily correlated across the run but must be exogenous to the quantum experiments, private coins and direction faults. Sandwich the kick with the same randomly selected identity or reflection Q↦−Q, independently and fairly each time, including waits. This implements an independent sign on every phase conditional on the entire path. Reflection is modular negation, exact on occupied support since m+b<2048. For a uniform slot time τ under constant detuning Δ per position step the requirement is |Δ|τ≤d. This prices integrated error, not the synthesis of the reflection. Allow independent classical shift inversions with probabilities ≤p=.001, meaning translation by minus the intended X eigenvalue. All other gates including reflections and checks remain ideal.

## RM1739B · PROVED · Correlated angle control
Fix path and flags with no abort. Denote the initial Fourier angle by P, with density |Σ_j f_j exp(ijP)|²/(2π) on a period. Since no path wraps, embed in the integer line for all marginal calculations. In position readout, tracing the spins gives independent signed X shifts and kicks cannot alter position probabilities. For the Y record, move each kick forward past later translations. Commuting through translation by sX, s=±1, adds the spin phase exp(±iδsX) with the convention-dependent sign fixed throughout. Terminal position phases disappear on tracing. Conditional on P and the signed kicks, Y outcomes are independent with means y' cos(2P+2Σ ξ), summed kicks ξ preceding that use. Indeed shift inversion reverses the whole rotation and the input has zero Z. The same representation follows by multiplying conditional translations in the Fourier basis.

Let c,c₄,V be 1738 B's overlaps and variance at this width. Write D=1600d². At each use the cosine mean lies in [c(1−2D),c], since each kick multiplies it by cos(2δ)≥1−2δ². For current angle U, adding a fair ±2δ gives
    Var cos(U±2δ)=cos²(2δ) Var cos U + sin²(2δ) E sin² U.
The sine second moment increases by at most 4δ² by the analogous square expansion. Hence each cosine variance is at most
    W=(1+c₄)/2−c²+4D[(1−c₄)/2+4D].
Cauchy bounds each within-block covariance by W in absolute value. Across blocks the fresh meters and coins give independence conditional on path and flags. We need no unconditional decorrelation.

## RM1739C · CONDITIONAL · Risk certificate
Set N=82500, e the 1738 A bias bound, A=1−e and B=A(1−2D). The conditional mean gains of the two reports before projection are in [A(1−2p),1] and [B,1]. Each signed X shift has variance at most 1−A²(1−2p)²x². Each Y sign has variance at most 1−c²B²y², and distinct within-block signs have covariance at most y²W by B. Thus summed conditional squared error after averaging and before projection is bounded by
    (1+V/b+1/c²)/N + Lx x² + Ly y²,
    Lx=(e+2p)²−A²(1−2p)²/N,
    Ly=(e+2D)²−B²/N+(b−1)W/(Nc²).
Here negative variance corrections pay for part of the systematic error. Taking max(0,Lx,Ly) for the last two terms, projecting and adding both abort probabilities gives risk below .000025174. Conditioning before bounding bias protects against even a common drift across all blocks. This beats 1/38875 for the adaptive single-release passive comparator of 1738 D. That comparison permits collective decoding but excludes cross-release coherent encoding.

## RM1739D · NO-GO · Removing the reflections
Keep the same estimator and width with constant δ=d every slot, perfect shift directions and θ=(0,1). Without reflection, on any nonaborted schedule the ith successful Y sign in a block has mean c y' cos(2d t_i) with i≤t_i≤1600 counting elapsed slots. The cosine decreases on this range and 1−cos u≥u²/4 for u²≤6 by the fourth-order Taylor upper bound. Thus the unprojected average Y report has conditional mean at most
    H=1−d²(b−1)(2b−1)/6
by summing the squares from zero to b−1 and using 0≤y'≤1. Its variance is ≤1/(75c²) by independent blocks bounded in magnitude by 1/c. The projected y coordinate is at most the positive part of the original report. For a variable of mean ≤H this positive part has second moment ≤H²+Var by replacing the mean by H before squaring the positive part. Therefore its expectation is below .9 by E, also after abort. Jensen gives squared risk above .01. This refutes drift tolerance of the unmodified estimator, not every possible decoder with phase calibration.

## RM1739E · NUMERICAL · Exact checks
[Replay](experiments/local.txt) computes the pointer overlaps, thermal nuisance bound, abort and risk inequalities, and constant-path stress test by rational arithmetic. At the original m=100 the preliminary upper bound was about .000029338, insufficient to certify separation. Increasing m uses the same register dimension. OPEN — implement the reflection and shift at bounded slew, include errors during those pulses and compare coherent cross-release encoders. No measured hardware parameters or universal ceiling. All gates open.
