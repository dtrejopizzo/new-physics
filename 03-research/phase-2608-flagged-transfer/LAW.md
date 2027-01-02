# What a delayed record of pilot noise is worth
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PF2607](../phase-2607-pilot-frontier/LAW.md), [WR2606B](../phase-2606-weak-reference/LAW.md). Reopen 2607-1. Instead of assuming that the standard bypass eliminates all relative phase, use the classical record left by that error.

## FT2608A · CONDITIONAL · Access and claim
Keep PF2607A except that the weak reference on each pilot additionally acquires a random phase relative to both standard inputs. Define ξ as data phase minus reference phase after common translation. A classical flag F returns after the analyzer setting and outcome, before the next decision. The pairs (ξ,F) are iid, independent of packet labels, private signs, apparatus and science shots. The conditional first moment k(F)=E[exp(iξ)|F] is a known measurable response function; the flag law need not be known. This is a calibration assumption. No other noise record is available. Put

    D = E |k(F)|²,  H=η³ε²,  V=H²/L,  b=1+log(1+log(1/ε)).

For D>0, joint squared chord risk ≤1/16 is achievable with expected ordinary rows R=O(1/V) and pilot shots P=O(b/(H D)). Along a sequence ε→0 any uniform rule satisfies VR + HDP = Ω(b) for each fixed noise law, L and η. This is a resource order, not an exact Fisher ratio.

## FT2608B · PROVED · Clock with no known flag frequencies
On each pilot of route i choose α uniformly from 0 and −π/2 and read signed score S. Its hit probability q is constant. Conditional on hit and F, Z=2S exp(−iα) has mean r_i k(F) by the harmonic law in PF2607B, averaging the private axis. Hence X=Re[conjugate(k(F)) Z] on hits has mean r_i w with w=|k(F)|² and magnitude ≤2√w. On misses set X=w=0. The weight distribution is independent of the sign parameter conditional on fixed capture. Conditioning on all weights and flags leaves independent centered errors, each bounded by 4√w with variance ≤4w.

At stage j≥1 let t=2^(−j), n=1024·4^j(1+ceil(log₂(j+1))). Accumulate fresh pilots until the weight sum A reaches n. Retain zero-weight trials in the cost. Report this t and stop if ΣX/A≥2t, else start the next stage. For D>0 the expected stage length is at most (n+1)/(qD): stop also at a deterministic cap, expand the expected sum as qD times expected truncated length by independence of the next increment from continuation, then take increasing caps. Thus A lies in [n,n+1] almost surely. Conditional on the flags and hits, the centered exponential moment is at most exp(4λ²A) for |λ|≤1/4 by expanding each exponential as in BS2603B. Taking λ=±t/8 gives deviation probability ≤2 exp(−nt²/16), smaller than PF2607B's envelope.

Therefore the chance t>r_i is below 1/10000 per route, E t⁻⁴≤C r_i⁻⁴, and stage costs sum to O(b/(HD)) by the same geometric miss bound after 3t≤r_i. Complete the independent 128-hit capture pilot and ordinary estimator of PF2607B–C unchanged. Hit probability ignores residual phase. This proves the risk and budget claims without requiring a common rotation or phase correction before detection.

## FT2608C · PROVED · Collective lower envelope and loss under coarsening
At fixed F the weak reference input has precisely its first harmonic multiplied by conjugate(k(F)); its populations and the spectator term are unchanged. In WR2606B's pilot simulation one therefore replaces the unit cosine by Re[exp(iY) k(F)] (the phase drawn represents the reference angle −ξ). This law is nonnegative since ε≤1/2. Conditional on F the squared likelihood increment against zero visibility averages to 2 f ε² |k(F)|², where the triple-survival flag probability f≤4320η³. The flag is freshly drawn only after committing a pilot use, so the full conditional second moment before that use is ≤1+8640 HD. The simulator can withhold F until its scheduled return. Quantum memory and adaptive actions remain parameter-independent kernels of the simulator history.

For caps N ordinary rows and M pilots the stopped second moment is ≤exp(C(NV+MHD)) by PF2607E. For D>0 substitute HD for H in its nested pilot caps. The adjacent ratios are unchanged at fixed noise law, giving the claimed limsup lower bound. This includes the cost of waiting for rare informative flags. At D=0 all pilot states conditional on F are independent of ε, so no pilot count can help learn it and WR2606C applies directly to ordinary rows.

For a coarsened flag G obtained from F by a parameter-independent channel without additional access to ξ, write k_G=E[k(F)|G]. Then

    D_F − D_G = E |k(F)−k_G|²

by expanding and conditioning on G. Equality of the resources holds exactly if k(F)=k_G almost surely. In that case the entire conditional pilot state given F is already determined by G, so F can also be resampled from G if the flag law is known. The marginal unflagged value is |E exp(iξ)|².

## FT2608D · NUMERICAL · Example
For equiprobable errors 0 and π and a flag reporting the sign correctly with probability 3/4 independently of the sign, the two conditional moments are ±1/2. Thus D=1/4. An independent erasure of half the flags lowers D to 1/8. The unflagged value is zero.

## FT2608E · NO-GO · Blind averaging
No universal calibration cost formula based solely on the averaged pilot visibility can hold: erasing every flag in D leaves the same residual phase distribution but removes all pilot information about ε. Even retaining a perfectly resolved second harmonic alone does not help in this example because exp(2iξ)=1 for both errors. The realization uses classical side information, not a witness of quantum memory. If the residual noise record also tags science shots or the response function is uncalibrated, these limits need separate analysis.

## FT2608F · NUMERICAL · Replay
[Exact checks](checks/control.py) verify binary flag, erasure and quadrature identities. [Receipt](experiments/control.txt). Priority and device transfer open.
