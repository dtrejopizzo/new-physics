# A sufficient coherence regime with a paid phase reference
## Record check
[Design](DESIGN.md), [screen](bibliography/), [PL2499](../phase-2499-pooled-phase-limit/LAW.md), [CH2498](../phase-2498-calibrated-histories/LAW.md), [PM2497D](../phase-2497-phase-mixtures/LAW.md). The changed hypothesis is stronger input coherence. The particular C-controlled bath and measurement are selected within the previous comparison class.

## CT2500A · CONDITIONAL · Source and cost
Use PL2499's four rails at Q=d=2, independent uniform survival η≥9/10 before the controlled interaction, stationary unknown continuous phases, independent preparations and ideal downstream access. Write z for squared modulus of the single-rail B,C jitter harmonic. Require z≥39/40 for power. This replaces the weak-harmonic assumption. For example independently mix no phase jitter with uniform gauge scrambling with probabilities √z and 1−√z, before the common twirl. This also changes the A harmonic, which drops out of the selected sectors. Neither z nor η is provided to the test. The null is any PM2497A phase mixture. The measurement may act coherently inside a fixed number sector. Each trial costs four rail preparations, including failures.

## CT2500B · PROVED · Separation by a tetrahedral frame
Use the two gate modes of PM2497D at n=50. First apply a fair random parity on the first bath gate independent of the signal. This removes the 10,01 coherence and leaves probability at least 1−1/5000 on 10. When exactly one marked C is present on rail j, rotate 10 to the unit vector v_j with
    v₁=(1,0),  v_{2+k}=(1/√3,√(2/3) exp(2π i k/3)), k=0,1,2.
Use ordered controlled one-body rotations as in PM2497D so other mark patterns have a definite prescription depending only on marks. Let G_jk=⟨v_k|v_j⟩. The synthesis identity Σ v_j v_j*=2 Id follows by summing cube roots, so P=G/2 is a rank-two projection. Measure its complement.

For any four unit phases ξ the complement probability on ξ/2 is at least
    1−(1+√3)²/8 = (2−√3)/4 > .066.
Indeed the maximum norm of the phase-weighted vector sum is max_u Σ |⟨u,v_j⟩| over unit u by duality and alignment. For x_j=|⟨u,v_j⟩|² the sums of x_j and x_j² are 2 and 4/3. The latter follows by expanding the three modulated entries, using zero mean cosine and mean square cosine 1/2. The quadratic interpolating √x at 1/3 (value and derivative) and 1 majorizes √x on [0,1]: the Hermite remainder has sign of (x−1/3)²(x−1) since the third derivative is positive (subtract the interpolant and a multiple of that cubic vanishing in error at x, then apply Rolle three times; extend continuously to zero). Its sum is fixed by the two moments and equals 1+√3 at u=v₁. Thus the floor is sharp for scalar phases and remains valid for mixtures and arbitrary diagonal phase corrections.

## CT2500C · PROVED · Pooled contrast probability
Resolve all 16 disjoint choices of one species per rail in the ten-particle blocks of CH2498A, retaining coherence between the four placements of C within each block. The total success probability is 4η^10/81, with uniform independent species labels conditional on acceptance. This follows by multiplying 16 by 4η^10/6⁴. Within each block remove the estimated input phases by a diagonal rotation and measure Id−P. This is one fixed-number projective measurement conditional on the calibration. Under the null the residual probability is at least .066 even with imperfect calibration: the jitter-dephased phase mixture is a convex combination with Id/4, itself a phase mixture.

On the 10 bath component, with phase-difference estimation error δ, the conditional signal density is (1−z)Id/4+z D G D*/4, with D carrying the residual species phases. Averaging over the independent labels multiplies every off-diagonal by cos²(δ/2). Hence the alternative residual probability is bounded above by
    (1−z)/2 + (1−cos δ)/4 + 1/5000.
For cos δ≥.94 this is ≤.0277. The bath error term uses the dephasing step in B and arbitrary probabilities on the remaining bath component.

## CT2500D · PROVED · Calibration using 20000 trials
Bypass the interaction. On the first two rails select the pair C₁ B₂ and B₁ C₂ (subscripts here denote species on the respective rails), ignoring rails three and four. Use the passive six-splitter parity readout of CH2498B. The reduced twirled input has this pair with probability η^6/18. Its conditional sign means in the two quadratures give the real and imaginary parts of z exp(i(φ₁−φ₂)). Use 10000 trials per quadrature and the first 220 acceptances in each. Take the argument of the empirical complex mean. A zero estimate or any shortage returns no rejection.

If both coordinate errors are ≤.23 then the displacement is at most √2·.23. The disk about the true mean subtends a half-angle with sine at most √2·.23/z, giving cos δ≥.94. For independent signs the centered log moment generating function has second derivative equal to a tilted variance ≤1 and zero value and derivative at zero. Applying exponential Markov with tilt .23 to both tails bounds combined failure after sufficient accepts by 4 exp(−220·.23²/2). The sign laws conditional on the acceptance indicators are unchanged.

## CT2500E · PROVED · Decision and errors
Use 80000 signal trials, retaining the first 1200 successes. Reject the phase null only if all counts suffice and fewer than 52 complement events occur. All failures count toward the budget. Given calibration, accepted signals are independent and identically distributed including the random labels. Under the null the false rejection probability is bounded by
    exp(.4·52−1200·.066(1−exp(−.4))).
Under the alternative, conditional on good calibration and sufficient counts, the missed rejection probability is bounded by
    exp(−.4·52+1200·.0277(exp(.4)−1)).
These follow by exponential Markov and 1+x≤exp(x). Add the calibration tail in D and all three shortage bounds for unconditional miss probability. For a binomial count with mean at least μ and target m<μ, shortage costs at most exp(−(μ−m)²/(2μ)) by the negative tilt (μ−m)/μ and exp(−t)≤1−t+t²/2. Use μ=10000·.9^6/18 twice and μ=80000·4·.9^10/81 once. The [rational certificate](checks/control.py) gives false rejection below .01 and miss below .04. No pilot trials beyond these 100000 bundles are assumed.

## CT2500F · NO-GO · Scope of the threshold
PL2499 precludes two five-percent errors with both harmonics ≤1/4 even granting arbitrary collective measurements. Thus source-independent impossibility and source-independent sufficiency both fail over the enlarged family. Taking the no-jitter plus uniform mixture in A with √z≤1/4 or √z≥√(39/40) gives two regimes of the same one-parameter family. No optimal transition point follows. The certificate tests phase mixtures conditional on the source model. It is neither a device-independent witness nor a construction of the ten-particle projector by passive optics. It does not establish a macroscopic phase-estimation advantage or a realistic bandwidth cost.

## CT2500G · NUMERICAL · Verification
[Exact rational enclosures](experiments/control.txt) cover tail and angular constants. No physical measurements, independent priority review or hardware certification.
