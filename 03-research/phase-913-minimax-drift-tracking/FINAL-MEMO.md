# CLOSED · A minimax exponent for paid tracking

## Record check

[912](../phase-912-pilot-pair-extrapolation/FINAL-MEMO.md) exploits a single slope. [911](../phase-911-pilot-budget-converse/FINAL-MEMO.md) PBCV1 supplies the directional witness method for fixed times. Here use a blockwise adversary and control adaptive branches without conditioning on their final selection. [Search](bibliography/), [check](checks/minimax.py), [receipt](experiments/minimax.txt). The finite constants were selected after the scaling argument.

## MDCV1 · PROVED · Experiment and result

Use the four-rail source and unswapped M=10 endpoint transmission of [908](../phase-908-public-phase-routing/FINAL-MEMO.md) with a fixed exogenous endpoint schedule. Each available data input has independent Haar phase. The ideal reference score per attempted data trial is m_i=ρ h_i in [0.532,0.54] by [910](../phase-910-paid-phase-tracking/FINAL-MEMO.md), with independent loss and h_i the received first-mode norm. In particular the reference comparison uses the same lossy channel. A pilot replaces a data input with a known phase of the same raw four-rail state and scores zero. Choose before seeing the current availability, using arbitrary previous classical outcomes. No bypass, extra reference, joint preparation across trials or feedback encoding of unknown data. Reports are immediate. All receiver instruments are charge covariant, with invariant classical outcomes. Start invariant. Before each trial the entire retained quantum memory rotates by an exogenous increment ξ_i, independent of preparation randomness and masks. The only drift condition is

    E ξ_i² ≤ σ² for each i.

Bias, temporal dependence and non-Gaussian increments are allowed. The setting includes a common mean-square bound on unwrapped increments, not a guarantee for arbitrary noise on the source. Define risk as the mean over N attempts of m_i minus the expected cosine contribution, including zero on pilots and misses. For small positive σ, put L=ceil(σ^(−4/5)). Uniformly for N≥2L,

    inf_causal sup_drift risk = Θ(σ^(2/5)).

Finite but growing memory is allowed. For sufficiently long horizons an order-optimal strategy must pay expected pilot fraction Θ(σ^(2/5)) on a suitable hard law, as qualified in MDCV2. The result concerns first-harmonic risk, not Fisher information or reconstruction of arbitrary states.

## MDCV2 · PROVED · Adaptive converse

Use independent centered Gaussian slopes X of variance σ² in successive length-L blocks, constant within each block. Let p be the expected number of pilot requests in one complete block. At trial t of that block let τ be the predecision state including classical history, averaged over all previous data labels, losses and noise. Let m be its unit-charge mode trace norm. The contribution from that trial is at most m_i m. Indeed the data-branch selector is a covariant trace-nonincreasing map, so cannot increase the unnormalized mode norm. Then apply the first-mode contraction of [909](../phase-909-shared-drifting-burst-clock/FINAL-MEMO.md) SDRC1. Independently, the score is at most m_i times the probability of requesting data by the one-shot ceiling on every history.

We claim

    m² ≤ I/(1+I),     I=1/(σ² t²)+5p.

To see this, rotate τ by s. Move that final rotation and the preceding common drift through all covariant instruments back to block entry. Conditional on X this gives entry rotation tX+s and rotations (t−j)X+s on previously accepted preparations at within-block times j<t. This identity holds branchwise by covariance with invariant outcome labels, so adaptive choices are preserved as functions of the history. Change variable to x=X+s/t. The entry rotation becomes tx independent of s, the shifted Gaussian density has mean s/t, and fresh Haar preparations after averaging remain invariant. On a pilot branch the residual rotation is (j/t)s in addition to (t−j)x. The block entry state, including past history, is independent of X.

Purify with an orthogonal x register and untouched copies of classical histories. Use controlled isometries for decisions, preparations and fixed dilations. At fixed x, inserting a raw pilot vector centered by its mean charge gives derivative perpendicular to the whole image of the preparation isometry: on each chosen branch its inner product with the vector is zero, and other branches are orthogonal. Thus cross terms with all earlier derivatives vanish, even if the probabilities of histories vary with s. The squared derivative norm increases at zero by at most (5/4)(j/t)² times the probability of that pilot, since raw charge variance is 5/4. Erasures and fixed encoding follow this preparation. The scalar square-root Gaussian derivative contributes 1/(4σ²t²). Integrating gives at most I/4. The argument uses direct integrals for continuous records, with bounded pilot derivatives and Gaussian square-root derivative in L². A conjugate-mode contraction witnessing m by polar decomposition has a rotating expectation of derivative modulus m. Centering the witness and its adjoint in this purification yields m≤√I √(1−m²), as claimed.

The mean risk on the block is at least 0.532 p/L. On its last half t≥L/2 the directional bound also gives block mean risk at least

    0.532 / [4(1+4/(σ²L²)+5p)]

using 1−√(I/(1+I))≥1/[2(1+I)]. Average over complete blocks by convexity of the reciprocal, replacing p by their mean. These blocks cover at least half the horizon and remaining risk is nonnegative. If mean p≥σ^(−2/5) the pilot cost gives the lower order. Otherwise the second bound does. For pilot necessity at an unspecified risk constant, the prior term at L alone has that order. We vary the block length below.

### Pilot fraction refinement

For a strategy of worst risk ≤C σ^(2/5), choose instead blocks of length ceil(A σ^(−4/5)) with A a sufficiently large constant depending on C. If N≥2 ceil(A σ^(−4/5)), the preceding inequality forces mean p≥c(C) σ^(−2/5) because 4/A² can be made smaller than 0.532/(16C). The pilot cost bounds the total expected fraction above by C σ^(2/5)/0.532. Thus the pilot-fraction necessity refers to this longer-horizon regime and this chosen hard law only. The minimax risk theorem itself already holds for N≥2L.

## MDCV3 · PROVED · Matching construction

Split the horizon into blocks of lengths between L and 2L by merging the remainder. Reset to an energy eigenstate at each start. Send n=ceil(σ^(−2/5)) pilots first. Use the Fourier sum receiver of PPTC1 and correct data by the argument of the mean pilot phasor, counting missing reports as zero. Use only this block. A finite ladder with 22L+1 levels accommodates all nonnegative charges at most 11 per arrival without centering or guards. No coherence is supplied by reset.

Conditionally on the drift path and uniform initial auxiliary angle φ, the phasors are independent with means m_j exp(i(φ−Φ_j)), where Φ_j is accumulated drift since block start. This follows by the same density recursion as PPTC1 for nonidentical rotations. For a data time t compare the pilot mean with z equal to the average pilot m_j times exp(i(φ−Φ_t)). Conditional variance costs at most 1/n. The expected squared distance of the conditional mean to z is at most (2Lσ)² by convexity, the chord bound and the triangle inequality in L², without independence of increments. Normalizing the estimate changes its distance to the target unit vector by at most a factor 2/|z| relative to this raw error. The expected directional deficit is therefore at most 2[1/n+(2Lσ)²]/0.532². Adding the pilot fraction n/L proves the claimed order.

## MDCV4 · PROVED · Finite budget without a drift law

Return to N=100000, σ=0.00015 and the 17046-level guarded memory of PPTC3. Use 40 blocks of 2500 with 28 pilots each. If total absolute drift over the pilot prefix is ≤0.08 the pilot mean modulus is at least 0.532 cos(0.08)>0.53. Its direction lies within the unwrapped pilot sector. At time i the distance in angle to this sector's mean direction is at most the sum of absolute increments through i, with rms ≤iσ. The exceptional prefix event costs at most 2(nσ/0.08)² by Markov. Thus use PBCV3's V/2+3U/2 bound, plus the sine correction V iσ and quadratic term i²σ²/2 on good paths. The same PPTC3 guard bound applies conditionally on the drift path because charge diagonals are unchanged. The [exact arithmetic](experiments/minimax.txt) certifies expected cosine above 0.482 with 1120 paid attempts. This stronger robustness assumption on the protocol does not extend the 595-pilot certificate of 912 to arbitrary paths.

## OPEN

The constants and optimal finite pilot count are unknown. Audit related causal tracking, resource theory and minimax filtering results before priority claims. The upper construction assumes ideal reset, a synchronized pilot source and invariant detection. No laboratory or universal uncertainty claim. All four gates OPEN.
