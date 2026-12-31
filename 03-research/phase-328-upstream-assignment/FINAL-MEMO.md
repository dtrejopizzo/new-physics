# CLOSED · Relative slope without standards and absolute slope with drift

## Record check

[327-1](../phase-327-transfer-ambiguity/FINAL-MEMO.md) reopens by permuting capture rows before attenuation. [Search](bibliography/). Priority OPEN. The covariance ratio and scale interval arose after the initial sign test. The guard and pilot grid is exploratory. This is a model result without a priority or device claim.

## UAS1 · PROVED · A gain-independent contrast

Use the [PCR1](../phase-322-paid-calibration/FINAL-MEMO.md) continuous family. Let t be the intercept, θ the slope, S=a+b. The two bright modes have means tS±cθ and real off-diagonal t(a−b). Apply the identity or exchange to the two orthogonal capture profiles, with setting σ=±1, before physical arm losses. A downstream label exchange would also exchange the losses and fails by PTA4. Use [M13](../phase-003-fermionic-readout/CAPTURE.md) with known nominal probability .99, permuting its two rows and conjugating the storage Hamiltonian accordingly. For the three stages of PTA1 use an identity mixer and additional unknown independent vacuum attenuation on the stored arms after the first stage. The resulting net probabilities ηᵢ are in [.90,.97], achievable since .99³>.97. The row change does not require knowing ηᵢ.

For stationary independent symmetric readout flips eᵢ in [.09,.11] put hᵢ=(1−2eᵢ)ηᵢ. Write μᵢσ for the reported means, Δᵢ=μᵢ₊−μᵢ₋ and Cσ for their within-setting covariance. Wick's determinant and conditional independence give

    μᵢσ=eᵢ+hᵢ[tS+(−1)^(i−1)σcθ],
    Cσ=−h₁h₂ t²(a−b)².

Thus for either setting the population law identifies

    ρ=θ/t=sign(Δ₁) |a−b| sqrt(Δ₁Δ₂/Cσ)/(2c).

The signs inside the root cancel. Both gains are positive, a>b and t>0. At zero contrast the slope is zero. This is an exact population identity. Dividing estimated moments by a noisy covariance need not yield a stable estimator. A connected four-point correction or shared readout noise can spoil this cancellation.

## UAS2 · PROVED · Exact stationary fiber at nonzero contrast

For compatible data and ρ≠0 recover zᵢ=t hᵢ=|Δᵢ|/(2c|ρ|), then eᵢ=(μᵢ₊+μᵢ₋)/2−Szᵢ. Put vᵢ=zᵢ/(1−2eᵢ). Exactly the following t remain possible:

    [.45,.55] intersect (0,.4/|ρ|] intersect both [vᵢ/.97,vᵢ/.90].

Every such t works with θ=tρ and ηᵢ=vᵢ/t. These substitutions preserve the entire covariance matrix before flips, since the off-diagonal becomes sqrt(v₁v₂)(a−b). Quasifreeness then preserves the whole delivered state in both settings. For example (t,θ)=(.5,.3) with both efficiencies .96 can be scaled by 1.05 while dividing efficiencies by 1.05. Both points are admissible. No downstream record resolves their absolute scale without additional assumptions or standards. This does not characterize the remaining nuisance fiber at zero slope.

## UAS3 · CONDITIONAL · Paid random standards under arbitrary oblivious drift

Now allow every ηᵢ and eᵢ to vary by slot within the same ranges, fixed before the experimental randomization. They must act identically on standards and signals and be independent of the assignment. Use B independent fair assignment blocks of L active slots, each preceded by d paid programming slots. Assume the selected capture waveforms are realized exactly after the guard. Each active slot uses PTA1 timing. Require fresh independent inputs, including selectable vacuum and a filled pair of bright modes, prepared within the slot. No unknown pilot infidelity is included.

Uniformly partition N=BL active positions into m empty, m filled and n=N−2m signal slots. At each standard report one independent uniformly chosen port. For slot j let uⱼ be the arm average of e and vⱼ the arm average of e+h. Estimate the signal average H of v−u by the filled sample mean minus the empty sample mean, clipped to [.78·.90,.82·.97]. Denote this estimate by Ĥ. Use EBT1's one-bit carry for the sum of σ times the reported difference on signals, frozen on standards, and flush in one final slot. Divide the signed sample mean by 2cĤ and clip to [−.4,.4].

For any deterministic population of width w the squared difference of disjoint random m- and n-group means has expectation at most

    G(w)=w²N(1/m+1/n)/[4(N−1)]

by the without-replacement covariance in PRS1. The filled probability lies in [l,r]=[.11+.78·.90,.09+.82·.97] since e+(1−2e)η decreases in e. Conditional on positions the pilot noises are independent, centered and independent of assignments. Thus

    E(Ĥ−H)² ≤ V=[l(1−l)+.11·.89]/m + 2[G(r−l)+G(.02)].

For each signal the signed mean given assignment is cθ(h₁+h₂)+σ[e₁−e₂+tS(h₁−h₂)]. The second term has magnitude at most R=.02+.55S(.82·.97−.78·.90). The pre-flip discordance is at most the sum of transmitted means ≤1.1·.97S below 1/2, so by SPC3 reported discordance is bounded by D=.1958+.78²·1.1·.97S. Conditional on positions and pilot data, each off-diagonal covariance within a block is at most R², and different blocks are independent. Therefore uniform MSE is bounded by

    [D+(L−1)R²]/[4nc²(.78·.90)²] + .16 V/(.78·.90)².

The [check](checks/pilots.py) uses JSL1's lower c bound. The [receipt](experiments/pilots.txt) gives d,L,m,B and risk ceiling in millionths. For d=5,L=43,B=2083,m=1500 the 100000 slots pay for 86569 signals, 10415 guard slots, 3000 controls, one flush and 15 padding. Risk is below .002451.

## UAS4 · CONDITIONAL · Matched fixed assignment comparison

Restrict fixed assignment to the stationary subfamily with η₁=η₂=.97³ and the PTA3 nuisance path. The actual three .99 stages with additional attenuation give the same signal law. Grant known net efficiency, both raw bits, no guards and adaptive allocation. Even the filled and empty references can be simulated by first drawing their pre-flip labels under the known attenuation independently of the path, then using the two known-label controls allowed by PRS2. Consequently the PTA3 floor above .003068 holds for this enlarged comparator. The guaranteed worst-risk reduction exceeds 20 percent. It concerns the fixed bright plane and assignment class, not arbitrary alternative measurements.

## OPEN

Unknown efficiency must be tied to the physical arm, not the waveform. A loss following the logical profile commutes through the programmable exchange and restores the PTA4 ambiguity without upstream standards. Price imperfect filled-pair preparation and test which contrast survives non-Gaussian input cumulants.
