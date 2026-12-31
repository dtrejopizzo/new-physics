# CLOSED · Private phase challenges and uniform quantum recovery
## Record check
[Screen](bibliography/). Reopen [1786](../phase-1786-visibility-probe/) by moving trust from readout to source isolation. Collective readout, the leakage margin and thresholds were added during analysis. Priority OPEN.

## PV1787A · PROVED · Sharp orbit guarantee
Let σ be any density operator on a rail qubit A and arbitrary environment E. Only A is accessible. The full family has upper off-diagonal block exp(−iθ) C and fixed diagonal blocks A₀,A₁, obtained by a relative phase on A alone. Denote the rail marginal by ρ_θ, a=Tr A₀, b=1−a, r=2√(ab), V=2|Tr C|, W=2‖C‖₁. Use trace norm without the half factor. For the best uniform error e over channels from rail to joint system,
    W−V ≤ e ≤ W(1−V/r) ≤ r−V ≤ 1−V.
At r=0 the orbit is constant and e=0. Opposite phases have trace norm distances 2W and 2V respectively by the paired singular values of the off-diagonal difference. The lower bound follows by contractivity and the triangle inequality.

Purify σ as √a |0〉u + √b |1〉v with u,v unit vectors on E and an extra system F. Then C=√(ab) Tr_F |u〉〈v|, proving W≤r by contractivity (equivalently duality). Encode rail basis vectors isometrically as |0〉u, |1〉v with a fixed relative phase canceling arg Tr C, then discard F. This preserves the desired diagonal blocks on ρ_θ and produces the desired off-diagonal scaled by V/r for every θ, giving the upper bound. The channel depends on σ but never on θ.

For pure joint states W=r and both bounds coincide. Balanced pure states realize every V in [0,1] by choosing the overlap of u,v. Thus 1−V is the sharp worst-case guarantee using visibility alone. It prices full continuous orbit recovery from the rail, not discrimination of a promised pair. The opposite phases only witness the converse.

## PV1787B · PROVED · An untrusted collective reader
For N independent copies of the same preparation the trusted source applies fresh private signs (phase 0 or π with probability one half) before releasing the rails. A common phase offset is harmless. The reader must return a string before disclosure. Replace every erasure or malformed response by an independent fair guess. No shots are discarded. Allow any joint POVM, ancillary state independent of the input and arbitrary internal memory. The reader must have no access to E or the randomizer except through the transmitted systems.

More generally let the two actual reader input densities τ₀,τ₁ have half-distance D≤V+ℓ for a known leakage allowance ℓ, with conditional product inputs. For example, trace distance (half norm) ≤ℓ/2 from the corresponding ideal rail tensored with a fixed ancillary state suffices for each sign. Let H count mistakes and q=(1−D)/2. For 0<t<1 define B_y=(τ_y+t τ_{1−y})/2. A common positive upper bound is
    Y=(B₀+B₁+|B₀−B₁|)/2,     Tr Y=1−q+qt.
For each reported string the tilted averaged input equals the tensor product of its B factors. It is dominated by the tensor power of Y by positivity. Summing over POVM effects proves E t^H ≤ (1−q+qt)^N even without independent guesses. Thus for k<Nq,
    Pr(H≤k) ≤ exp(−(Nq−k)²/(2Nq)).
Indeed apply Markov with t=k/(Nq), use 1+x≤exp(x) and 1−t+t log t≥(1−t)²/2, taking a limit for zero. This bounds false acceptance against a collective reader, without guaranteeing power for a poor detector.

## PV1787C · CONDITIONAL · Finite test and a fixed channel
Set N=100000, k=250 and q₀=.0031. Acceptance means H≤k. If e>2q₀+ℓ, then D≤V+ℓ<1−2q₀. By B false certification probability is below .01. At zero leakage the certified uniform trace norm error is at most .0062. This is a prospective test, with no measured data. A rail implementation can use the same normalized positive-energy envelope in two separate channels. The sign gate must preserve that envelope and not couple the phase setting to hidden modes. No independent reference qubit is needed. High efficiency is still necessary for useful power: a missed-trial fraction f contributes f/2 in expectation from random guesses.

If the fixed environmental marginal τ=A₀+A₁ is available for preparation, a specified channel appends τ. Its error is ≤2√δ+4δ with δ=(1−V)/2. Indeed in the equatorial basis aligned to the rail coherence, the two positive diagonal blocks have traces 1−δ,δ. The off-diagonal has trace norm ≤√δ by purification. Removing it costs ≤2√δ. Each diagonal block differs from its trace times τ by norm ≤2δ, and changing the dephased rail marginal back to the actual one would cost extra. To avoid this last cost for unbalanced rails, instead use the eigenbasis of ρ_θ throughout: the smaller eigenvalue is ≤δ by the equatorial Rayleigh quotient, and no rail off-diagonal remains. The basis is used only in the proof. Thus the fixed channel costs ≤.1244 at zero leakage on the certified region. This is a looser guarantee with a different preparation requirement.

## PV1787D · NO-GO · Trust cannot be removed entirely
Identical pure rail orbits tensored with two orthogonal constant environment states have identical rail data and individually zero error. Any one channel chosen from those data incurs error at least one in one model by triangle inequality, also in expectation for randomized learning. Thus certification of existence does not identify a recovery channel. Removing the local phase-orbit assumption is worse: tensor the ideal equatorial rail at θ with an environmental equatorial qubit at 2θ. The same rail observations now coexist with e≥(2−√2)/2 by comparing θ=0 and π/2. Finally a reader given the private sign through a side channel can pass perfectly even for a maximally entangled preparation with V=0 and e=1. None of these failures is repaired by more trials.

## PV1787E · NUMERICAL · Decision
[Replay](experiments/local.txt) checks the exponential tail by a positive Taylor partial sum, norm margins and pure-state examples. OPEN — price the trusted randomizer, bound envelope distortion and control leakage without assuming the desired orbit. This is not a hardware or universal uncertainty verdict.
