# CLOSED · A common sea and a correlated capture bound
## Record check
[Screen](bibliography/). DERIVED. Reopen [1558](../phase-1558-band-collection/FINAL-MEMO.md). Keep its ten collected lines (four port outputs, six reference paths), same fixed port over time, hidden classical label preparation, detector scrambling after capture and independent empty memories. Replace independent line copies by one stationary sea per line and a preloaded translated train. The infinite lattice construction and gauge-invariant noise lemma were finalized after design.

## CS1559A · PROVED · A train with uniform band control
Use angular frequency as in 1558 A. Let G map the standard basis of ℓ²(ℤ) to translates of its normalized aperture g by jτ, τ≥T. Windows may touch. G is isometric. For B the projection to [20π/T,100π/T], set H=G*BG. Then

    (1−ε)I ≤ H ≤ I,     ε=5⁻¹⁶.

Indeed, for any finite coefficient sequence demodulate the synthesis at 60π/T. The eighth derivatives of its envelopes have disjoint supports and no endpoint distributions by 1558 A. The squared derivative norm is at most (8π/T)^16 times the coefficient norm squared. The out-of-band Fourier mass is bounded by dividing by (40π/T)^16. Pass by density. This uniform estimate avoids summing pairwise overlaps.

Define F=BG H^(−1/2) by bounded functional calculus. Then F*F=I and G*F=√H. Time translation commutes with B, so H commutes with the lattice shift and F synthesizes exact translates of one pulse. Populate only the first N=100000 of these modes per line. Their tails need not be causal. For the inclusion J of those slots the aperture overlap is J*√H J, positive with lower bound √(1−ε). No finite truncation of a pulse is assumed.

## CS1559B · PROVED · A finite CAR channel lemma
Suppose m output annihilators have signal block A positive with √(1−d)I≤A≤I, d<1. The residual modes are independent of the joint signal and spectator input as a group, in any gauge-invariant state, possibly correlated with each other. Then the trace distance (half trace norm) to ideal transfer with spectators is at most

    tr[(arccos A)²] ≤ m d/(1−d).

Diagonalize A, rotating input and output by the same basis change. CAR normalizes the residual rows to orthogonal modes b_i after dividing by sin θ_i for θ_i=arccos A_i. Pad zero rows with unused vacuum modes. The output is the first block of a rotation generated up to sign by the bounded self-adjoint operator

    D = i Σ θ_i (a_i† b_i − b_i† a_i).

This follows by differentiating the rotated annihilators using CAR. Purify the residual state by an inert register and let V append that purification, using signal-first fermionic ordering. Then V*DV=0. Also V*D²V≤cI for c=Σθ_i². To see this diagonalize the residual one-particle density by changing b basis. Each resulting b_j couples to a linear signal annihilator a(v_j), with Σ||v_j||²=c by unitary invariance. Anomalous moments vanish and distinct indices have zero normal contractions. The surviving term is a convex combination of a(v_j)†a(v_j) and a(v_j)a(v_j)†, each ≤||v_j||²I by CAR. No Wick expansion is needed.

For K=V*exp(iD)V, Taylor's formula with integral remainder gives ||K−I||≤c/2 because ||V*D exp(isD)DV||≤||DV||²≤c. This contraction is one Kraus operator obtained by projecting back onto the environmental purification. Its branch differs in trace norm from the input by at most c. All other branches together have trace ≤c by the same estimate. Halving proves the first bound. Finally θ≤tan θ gives the second. The argument tensors with spectators. Positivity of A matters: the lossless block diag(1,−1) sends a balanced one-particle superposition to an orthogonal state despite zero attenuation. Singular values alone cannot certify identity transfer without phase compensation.

## CS1559C · CONDITIONAL · Common-line risk comparison
Assume the Markov capture equation of 1558 B with residual r=10⁻¹⁰ on each disjoint window, using fresh empty memories and a one-way input field. Earlier downstream outputs never reenter the input. Use the same chiral continuum port with energy-independent rail scattering. Before capture, the selected F modes have exactly the ideal [1557](../phase-1557-fixed-charge-flag/FINAL-MEMO.md) product experiment: passive scattering commutes with common temporal synthesis. The selected subspace reduces the sea projection (it is in its kernel), and all injections are prepared solely there. Thus its complement, including unused positive modes and the negative sea, is independent and gauge invariant. The actual memory block on each line is √(1−r)J*√H J. The residual includes the shared sea and empty memories. Its cross-window correlations need not vanish. Apply B once with m=10N and d=r+ε.

Both comparisons concern a fixed incident train, with no feedback into the source. The smaller receiver obtains the captured signal memories and scrambled reference totals only. It may measure collectively across all slots. The larger uses the [1557 B](../phase-1557-fixed-charge-flag/FINAL-MEMO.md) weighted disk estimator. Postprocessing, including detector permutations, unequal loss and all coarse records, contracts trace distance. Project estimates onto the disk, so loss lies in [0,4]. For each strategy and parameter the risk therefore differs from ideal by at most P=4md/(1−d). This transfers the ideal upper bound upward and the ideal minimax lower bound downward, even if total records now reveal some interslot information. Giving either receiver access to uncollected fields would change the experiment.

## CS1559D · NUMERICAL · Decision
[Exact output](experiments/local.txt) gives P≤.000427, resolved risk ≤.043482 and smaller risk ≥.097880. Relative reduction exceeds 55.57 percent using unrounded bounds. The effective train lasts (N−1)τ+T in detector time. This removes sea resets, not the need for fresh memories or a source capable of preparing the delocalized train. Test finite-temperature occupations and source preparation next. The background lemma allows correlated residual noise but does not imply independence of prepared packets from a thermal bath. Priority and all four gates OPEN.
