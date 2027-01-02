# A signed-area challenge for a two-level mediator
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2561](../phase-2561-local-current/LAW.md), [2560](../phase-2560-current-loop/LAW.md), [2550](../phase-2550-shared-bell-record/LAW.md). The extra settings test a mechanism, not a gain in phase information.

## SL2562A · CONDITIONAL · Interface
Keep LC2561's schedule. After the first 5500 standard contrast events reserve the next 2048 such heralds for a challenge. These are additional uses within the same 100000 bundles. Independently swap the two decoded paths with probability one half and discard this random bit. Prepare a fresh balanced spectator. Halve only the Q area and choose independent fair signs s,t for Q,P after preparation. Use exactly inverse return pulses. Read spectator Pauli Y before any Hadamard, assigning zero on loss. Set H=−stY. All signs are private until their respective drive. Require independent mediator and controls, fixed generators for each challenge conditional on the past, no sign leakage into preparation or analysis, and no direct conditional phases. Allow at most .01 extra error in the conditional expected score from these controls on challenge trials only. A sufficient condition is total branch unitary norm error ≤.005 by trace distance, beyond the nominal LC2561 approximation. Science tolerances are unchanged.

## SL2562B · PROVED · Uniform single-transition ceiling
With J=1 the relative operation between spectator paths is C_st=U^s V^t U^(−s) V^(−t). The Y mean for the balanced input is Im Tr(ρ C_st), since the lower-left path entry is Tr(ρ C_st)/2. With J=0 the operation cancels and the mean vanishes. Tracing out J removes off-diagonal terms. The private swap therefore gives a factor one half on valid single-occupation paths, independent of the incoming phase.

On any two-level space remove scalar phases and write U^s=aI+i s X and V^t=bI+i t Y₀ with real a,b and traceless Hermitian X,Y₀ of norms √(1−a²),√(1−b²) by spectral decomposition. The odd part in both variables is
    Σ st C_st /4 = ab (Y₀X−XY₀).
Indeed exactly one X and one Y₀ must be chosen in the product. Its norm is at most 2|ab|√((1−a²)(1−b²))≤1/2. Equality is possible with orthogonal Pauli axes at angles π/4 and a state polarized along the commutator. The same bound holds for an arbitrary common block decomposition into dimensions at most two by taking the supremum, and for randomized choices independent of the current signs. Thus E H≤1/4 even granting perfect constant detection. This includes two-level models with arbitrary gains at the challenge, without fitting the full-area endpoint. A larger memory changing the operations after seeing the signs is outside the null.

## SL2562C · PROVED · Current response
By CL2560B the conditional phase at half area is exp(−i st π/2)=−i st, giving E H=.97/2 for ideal valid paths at .97 survival. No return-phase estimation or initial path calibration is required. The LC2561 compression estimate still holds because the coherent rectangle shrinks, its length decreases, and the cycle area bound only decreases. A norm error e therefore costs at most 2e in this score. The bilateral finite filling gives identity instead. Occupation errors before heralding are charged conservatively in D.

## SL2562D · NUMERICAL · One budget
Reject the two-level null at mean H≥.36. With preselection error η from the DC2555 ledger and q_c=.998^7 Qν−η, use b=η/q_c. The ideal decoder produces valid paths. Conditioning costs at most 2b in this bounded score, by CD2551C. Thus use null ceiling .25+.01+2b and alternative floor .485−.01−2b−2e. The [bounds](experiments/control.txt) apply Hoeffding to 2048 scores and charge an extra binomial shortage for 7548 standard contrasts. Missing quotas or overflow cannot trigger rejection. The idealized unlimited schedule with independent preparations supplies the reference for the power calculation. False rejection of the rival is ≤.000044. Joint failure of the scan, both Bell tests or reconstruction within .11 radians is ≤.008492 under the alternative. Under a joint null satisfying both sets of assumptions, the union of false rejections costs ≤.021047.

The total is up to 24048 fresh rings and spectator electrons and 96192 long pulses. The added 2048 trials are drawn from the standard stream, not evidence about each individual unknown pulse. The long storage and timing requirements of LC2561 remain.

## SL2562E · NO-GO · A four-level counterfeit
On a four-level space let U|j>=(−i)^j |j> and V|j>=|j+1 mod 4>. Then UV=−i VU. The signed commutator is −i st times identity, and doubling the first area gives U² and commutator −I. Fixed Hermitian generators exist by choosing real eigenangles for both unitaries. Thus a single four-level mediator duplicates both the signed half-area response and the full-area gate for every initial state. Neither a continuum lower bound nor uniqueness of the current algebra follows. The three-level case is not decided here.

## SL2562F · NUMERICAL · Replay
[Code](checks/control.py) checks the threshold orientation, finite clock relation, LC2561 error and rational risk bounds. No physical scan or priority determination.
