# Local advantage with negligible absolute information
## Record check
[AL2666](../phase-2666-alternating-line/LAW.md), [DC2656](../phase-2656-drift-contrast/LAW.md), [OS2657](../phase-2657-offset-stability/LAW.md), [GS](bibliography/). Reopen 2666-5 with paid labels and an independent finite-sample converse. Priority open.

## AR2667A · CONDITIONAL · Matched experiment
For the local comparison keep AL2666E's same two remote settings, same eight discarded cycles and 49996 uses per setting. Observe a single occupation each time. Use independent electronic copies conditional on the predetermined line and randomized allocation. Nuisance parameters may affect the apparatus, but at θ=0 the signal and absolute center standard have the same law and the same nuisance derivatives in each slot. No setting depends on the trial label. Work with regular scores, estimating the two packet coordinates. For the separate absolute converse allow adaptive single remote captures with any real signed envelope and gap-only detuning subject to PL2665's endpoints. No additional field observation, retained quantum output or second counter. Use the sharp empty injection band, real phase screen, and coherent signed packet ball of SA2661A. No assumed probability floor is needed for the converse.

## AR2667B · PROVED · Paid score projection
For each setting uniformly permute 22498 signals, 22498 absolute center preparations and 1250 of each of four known signed coordinate standards. Observe the assignments. Put p=22498/49996. Let s_i be the vector score of slot i if it were a signal at zero. Form the sum Z of s_i/2 on signals, −s_i/2 on centers, zero otherwise. Given labels, cross-slot products vanish in expectation by independence and centering. Averaging labels, Z is orthogonal to every nuisance score by the common derivative assumption, even with time-dependent coefficients. Its covariance and cross covariance with the actual target score both equal (p/2) times the sum J of the all-signal conditional Fisher matrices. Thus the efficient score covariance dominates (p/2)J by orthogonal projection (subtract Z from the efficient score and take covariance).

By AL2666E this strictly exceeds 5p/2 times the repeated all-signal oracle matrix for any indefinitely admissible repeated command on that same menu. This is design-averaged local information including labels, not an estimator guarantee for one allocation. It requires matched center standards. An unknown signal-only offset can destroy the result by DC2656D.

## AR2667C · PROVED · One-bit affinity without a noise floor
Take antipodal packet parameters ±θ of norm b. Their one-body signal contributions X± after the screen and transmission are positive contractions conjugate in the time basis because the profiles and screen multiplier are real. The incoming covariance before screening is the direct sum of the occupied sea and the packet density on its empty code. Split the incoming vacancy analogously into a common part and the code complement I_code−ρ±. Applying the same positive one-body map gives conjugate vacancy contributions Y± with X±+Y±≤I. The inequality follows from the phase mixture, restriction and passive attenuation; vacuum loss adds only common vacancy. Hence occupation and vacancy probabilities for one captured row w are respectively

    C + 〈w,X±w〉,    C′ + 〈w,Y±w〉,

with nonnegative common terms including reset and sea. No conjugation symmetry of the sea itself is required. Rotate w by an irrelevant constant phase. Reverse triangle inequality on the vector (√C,√X₊ w) and its counterpart with w replaced by its conjugate bounds the difference of the two square roots by ||√X₊(w−conj w)||. Do the same for vacancy. The sum of squared differences is at most ||w−conj w||². For w real signed times a phase of oscillation Δ choose the phase midpoint. Since ||w||≤1 the latter square is at most Δ². Thus conditional binary affinity is at least 1−Δ²/2, including dark outcomes.

## AR2667D · PROVED · Absolute risk and control threshold
Every compared pair of times in a remote capture cycle spans at most one commanded gap. The free tail from the preceding endpoint contributes at most cST³ P to absolute integrated frequency over one period. For the new command, its frequency during the gap has integrated absolute value at most

    H ∫₀ᵀ (T−s)|u(s)| ds ≤ H S T³/8

by the zero-endpoint tent. More precisely use the preceding tail bound up to the gap end and the actual new endpoint bound cST³ after the gap. These free-evolution portions have total length at most P. Thus Δ≤S T³(H/8+cP) even for nonperiodic robust histories.

Conditional affinity bounds multiply by summing over each successive observation at common histories. Standards contribute affinity one. For at most N observations and Δ²≤2 the full affinity is at least (1−Δ²/2)^N. For equal prior antipodes and transcript masses Q,R the optimal posterior squared Euclidean error is b² Σ 2QR/(Q+R), at least b² times squared affinity by Cauchy–Schwarz. Hence any estimator, even biased and given the instrument, has worst risk at least

    b² (1−Δ²/2)^(2N) ≥ b²(1−NΔ²).

Use a uniform upper bound for Δ throughout. The constant center estimate costs b². Reducing this worst risk by fraction f requires N S² T⁶(H/8+cP)² ≥ f. This is necessary only. No extrapolation to simultaneous multi-mode records is valid because their joint probabilities can depend on background coherences.

## AR2667E · NUMERICAL · Decision at 100000 cycles
[Checks](checks/), [output](experiments/control.txt). In the AL2666 example l=1,H=2,P=log 2,c=1/96, additionally set S=1 and 0<T≤0.1 in scaled units. Then Δ<247/960000 and minimax risk exceeds 0.9933 b². Even eight times this slew ceiling cannot guarantee half risk under the same endpoint scaling. The paid local ratio exceeds 56245/49996>1.12 whenever AL2666E's sufficiently small control hypotheses hold. Those hypotheses do not certify the ratio specifically at T=0.1. Their intersection with this risk regime is nonempty since the previous construction permits arbitrarily small positive T.

## AR2667F · NO-GO · Verdict
The alternating-line relative gain cannot by itself deliver useful absolute disk reconstruction in this short-gap regime with one real remote readout, even granting oracle calibration. This result does not establish the universal ceiling in Pillar IV. The next relevant discriminator is whether two compatible counts can use a complex off-diagonal sea element when the line phase is zero.
