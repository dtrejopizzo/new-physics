# CLOSED · A sharp message bound and a priced switch model

## Record check

[1017](../phase-1017-drifting-pair-test/FINAL-MEMO.md) route 1017-2 reopens for imperfect switches and leakage. [1016](../phase-1016-unknown-phase-loss-test/FINAL-MEMO.md) UPL3 defines the local score. [Design](DESIGN.md), [search](bibliography/), [program](checks/isolation.py), [receipt](experiments/isolation.txt). The initial exponent check failed because a local-event coefficient overwrote the communication ceiling. The final program separates them and checks the stronger original target. Numerical tolerances selected during analysis. No hardware observations or priority clearance.

## BSL1 · PROVED · Sharp classical communication allowance

Use UPL3 settings 1,2 and its inverse-probability signed score S. Condition on history and all shared prechoice randomness. Settings are fresh and independent of that information and each other. Allow a classical message from Alice to Bob drawn from a channel indexed only by Alice's setting and similarly in reverse. The two channel noises are conditionally independent. The TV distances of the two laws in each direction are at most α,β. Outputs may depend arbitrarily on the local setting and incoming message. Allow independent private randomization, but no other channel, feedback, shared message noise or information about the remote channel noise.

Then the sharp conditional upper bound for E S is

    Λ = 1−(1−α)(1−β).

Split each pair of message laws into their common minimum measure and the two residuals. Each residual branch occurs with the actual TV probability independent of which input is chosen. When both branches are common, the local answer-table bound gives zero. Otherwise the algebraic bound is one because only the 11 event contributes positively in the setting sum. Independence gives the stated upper bound. This proof works with arbitrary alphabets using densities against the sum of the laws.

For sharpness, independently reveal each setting with probability α or β in its direction and otherwise send an erasure. Alice answers yes unless she learned that Bob chose 2. Bob answers yes when he chose 1 or learned that Alice chose 1. The signed setting sum is zero when neither reveals and one otherwise. The program checks all four reveal patterns. This construction needs no detector model.

Marginal channel tests alone do not prove this certificate. If arbitrary joint setting-dependent messages are permitted, use uniform bits U,V with U XOR V equal to one only at setting 22 and zero otherwise. Give one bit to each party as its yes indicator. Both marginal laws are constant, yet E S=1/2. This is a countermodel to inferring a joint channel from marginals, not a construction from independent one-way links.

## BSL2 · PROVED · Switch and response envelope

Retain DPT1–4, including stable central phase with excursions ≤0.02, detector pair means in [0.80,0.84], half differences ≤0.15 and equal capture 0.98. Before each physical assignment, after the analyzer, independently randomize the relative phase of the two output modes by zero or π with equal probabilities. The passive switch is the intended permutation followed by an arbitrary two-port unitary with off-diagonal amplitude ≤0.004, independent of these random phases. This includes a residual mixing angle of at most 0.004 radians. Assume trusted number-preserving local optics, no extra admitted ports and the original conditional detector model for Gaussian soundness and target power.

The phase average dephases each local one-particle sector in the output occupation basis. Vacuum and double sectors are one-dimensional and do not mix with it under the switch or number detection. Thus a single occupation changes its intended label with probability at most 0.004², and a double or empty word is unchanged. Coupling both arms and applying the same subsequent losses gives total variation at most twice this value. This quadratic bound would not follow from small coherent rotations without the independent dephasing.

For the alternative and Gaussian test assume an additional conditional whole-record TV budget 0.00008 at each setting relative to the intended switched apparatus, including any disturbance due to communication. One sufficient physical condition for this extra budget is an integrated perturbing Hamiltonian norm ∫‖ΔH‖dt/ℏ≤0.00008 on a common dilation with the same initial state. Indeed differentiating the relative propagator and integrating bounds the final vector distance by that integral, also after purification. Measurement TV is bounded by this distance. This is an assumption about dynamics, not implied by the classical message bound. Conversely the classical null does not assume quantum dynamics. The combined per-setting TV budget is ε=0.000112.

## BSL3 · PROVED · Pilot and parity stage

Use the 17000 randomized DPT2 pilot pairs. Each coordinate conditional mean shifts by at most 2ε because only half the settings use that coordinate and its active range has length four. Its conditional second moment increases by at most 4ε. The centered absolute bound remains three since the ideal coordinate mean has magnitude ≤1−2ε. In the DPT2 exponential argument use B=2h²+4ε for upper net gain h=0.8232. At t=0.036 the pilot failure probability is below 4/2400. With minimum visibility V from DPT2, the sine bound becomes

    0.04 + √2 (t+2ε)/V < √(1−0.985²).

The expected central chord error is at most 2[0.02+(√(2B/17000)+2√2 ε)/V]<0.105. Pilot performance applies only to the target, with no pilot success assumption for either null.

Keep 4500 DPT3 parity trials and change the threshold to 0.106. Since the score has range length two, the Gaussian upper mean increases by at most 2ε and the good-pilot alternative lower mean decreases by at most 2ε. Both margins exceed 0.06, preserving error below 1/3000 on each side.

## BSL4 · PROVED · Leakage-adjusted betting test

For the 78500 local trials take α=β=0.00008, hence Λ=0.0001599936. Use the positive factor (1+λ S)/(1+λ Λ) with λ=0.014. Reject at terminal product at least 40. BSL1 gives a supermartingale, hence false alarm at most 0.025 under this enlarged classical null, with arbitrary local detector errors.

On the good-pilot alternative retain the DPT4 lower contraction H=197460442443265324897168/1917357472069062707484109375. The per-setting event errors reduce H by at most

    P = λ ε [1/(1+λ/0.36)+2/(1−λ/0.24)+1/(1−λ/0.16)].

The conditional reciprocal expectation is at most (1+λΛ)(1−H+P)≤exp(−H+P+λΛ). Thus miss is below 40/1600 since 78500(H−P−λΛ)>7.393 and its exponential exceeds 1600 by the rational series check. Requiring both test rejections gives false joint rejection at most 0.025 under either stated null and total miss below 4/2400+1/3000+40/1600=0.027 under the target. The protocol counts all 100000 pairs.

## OPEN · Physical interpretation

No measured isolation, dark counts, spacelike separation or switch precision is asserted. The independent classical links and the TV disturbance limit are separate requirements for different parts of the verdict. In particular a check of observed no-signalling frequencies cannot certify them. Next seek an operational isolation bound with explicit calibration cost or a no-go for inferring it from the same records. The four-pillar goal and priority review remain open.
