# CLOSED · Spectator measurements change the Bell experiment

## Record check

[686-1](../phase-686-continuous-record/FINAL-MEMO.md) excluded extra observables. Retain the source of [679](../phase-679-renewal-source/FINAL-MEMO.md), the local obstruction of [682](../phase-682-blind-bell-clock/FINAL-MEMO.md) and the capital method of [683](../phase-683-parity-tracker/FINAL-MEMO.md). [Search limits](bibliography/README.md). The mode rule and bets were selected after exploratory numerical scans. An attempted common vector certificate for all tag efficiencies through one failed at unit efficiency in the .8 case. We use a narrow effective tag interval and allow calibrated thinning. [Rational check](checks/ready.py), [receipt](experiments/ready.txt). No novelty claim for event-ready testing.

## SPR1 · CONDITIONAL · The additional physical resource

Use the single-label aligned source with equal toggle probability s, uniform eight-rail marginals and surviving links of three Bell pairs in the binary rail labels. One carrier is a single electron in eight modes. The first logical bit carries the Bell test and the other two are spectators. Use 33333 rounds of two fresh consecutive sites, skipping one further site on failure of the preliminary comparison. Start in pilot mode.

* In pilot mode read all three rail bits at both sites. A hit means both readings succeeded and all bits agree. Do not perform a Bell test.
* In candidate mode read only the two spectator bits at both sites. A hit means both succeeded and these labels agree. Commit every hit to a Bell test. Generate both private setting bits only after this commitment. On a miss there are no Bell settings.
* A hit in either mode sets the next mode to candidate. A miss skips one emission and sets the next mode to pilot. The win bit never enters this rule.

A spectator reading is a projection onto the two rails sharing that label, preserving their internal coherence. For example route each two-rail subspace coherently to its own spatial arm and sense total arm occupation, with no detector record distinguishing the two logical values. Equivalently couple two pointer bits by controlled flips from the spectator bits, then measure the pointers. Resolving all eight rails and erasing a bit in software destroys the required superposition. This is a new receiver-side herald, not access to a controller message. The metadata comparison, two stations, buffering and timing exceed a strict one-bit interface.

Assume pre-choice independent erasures of the preliminary readings, with joint success τ in [.98²,.9801²] for both modes. Higher known success can be independently thinned to the target before comparison. Require correct labels on success. No such narrow calibration is needed for the test readout: assume independent neutral efficiencies η_A,η_B≥.98, assigning independent fair signs on all test misses. Use w≥.98 survival and stored logical visibility v≥.96 including waiting and the preliminary measurement. Alice measures Z or X and Bob (4Z±3X)/5, as in PTR1. The logical ZZ and XX correlations on a surviving link are 1 and v. These are assumptions about power, not assumptions needed to bound false rejection.

## SPR2 · PROVED · Exact comparison kernel under SPR1

Condition on a controller path a→m→e over the two sites, with zero empty and one pending. Let l=w on path 010 and zero otherwise. Put k=8 in pilot mode, 4 in candidate mode. Then

    hit probability H = τ[l+(1−l)/k],
    candidate hit and win probability W = H/2 + τ l η_A η_B (4+3v)/20.

Indeed on a surviving internal link the two spectator labels agree and projection leaves the logical Bell pair with its stated visibility. Pilot dephasing preserves computational agreement. On a reset the two halves are independent and uniform. On every noninternal path at least one endpoint is fresh and maximally mixed, independent of the other. This holds even if an older pending endpoint has been steered by previous measurements. Conditioning on equality leaves the fresh logical bit uniform because its spectator is an independent tensor factor. The other side may be biased but the product is fair. The path probabilities therefore suffice for these two events even though individual signs and labels have longer memory.

At the nominal .8 point, using spectator hits on a fixed stationary pair without scheduling gives link posterior 4λ/(1+3λ) with λ=.8²·.98/2=.3136. The win probability .5+.98²·.344·4λ/(1+3λ) is below .75. Thus the stationary hit comparison alone does not give this particular CHSH violation. The scheduling step is consequential.

## SPR3 · PROVED · Finite error guarantees

Choose a table row in advance. Define x=2(b−3)/(3+b²), r=1+x, t=1−bx. Start at capital one. Only committed tests change it: multiply by r² after a win and t² after a loss. Reject locality at terminal capital at least H₀². Both factors are positive and 3r²+t²=4. With pre-choice readiness, fresh independent fair inputs and isolation of the stations during each trial, the conditional local win probability is ≤.75 by the parity contradiction. Capital is then a nonnegative supermartingale, so false rejection is at most H₀^(−2). Arbitrary historical memory and pre-choice communication are allowed. All test losses remain in the sample.

For power order states by mode (pilot, candidate) then occupancy (empty, pending). For each path multiply the two toggle or hold probabilities. On a hit route to candidate with occupancy e, weighting by H for pilots or by W/r+(H−W)/t for candidates. On a miss route to pilot after one more controller transition from e, weighting by 1−H. The resulting nonnegative matrix M propagates the expected inverse square root of the capital. The conditional kernel above permits induction even if earlier tests steer future pending halves.

The program generates a positive integer vector z per row by rounded iteration, then independently verifies Mz≤(1−δ)z by exact rational arithmetic. Each of the three transition probabilities is tested at both endpoints of the stated range. For each row the inequality is separately affine in the transition probabilities, τ, w, η_Aη_B and (4+3v)/20. Checking their box corners therefore suffices. This proves the terminal miss bound H₀(max z/min z)(1−δ)^33333, by positivity and Markov's inequality, uniformly over initial occupancy. The last comparison of powers is exact.

| Toggle range | b | H₀ | δ | False rejection ≤ | Miss < |
|---|---:|---:|---:|---:|---:|
| .8000–.8001 | 3.06 | 10 | .000170 | .01 | .04 |
| .8400–.8401 | 3.10 | 100 | .000500 | .0001 | .00001 |
| .9200–.9201 | 3.17 | 1000 | .001900 | .000001 | 10^(-20) |

These are separate certified ranges; no interpolation between them is asserted. At s=.92 the nominal point belongs both to this model and to CTR4's source model. With size 10^(-6), CTR4 bounded power below .0014 for the restricted sign experiment, whereas the enlarged apparatus has power above 1−10^(-20). The old converse cannot be applied after physical pre-choice filtering on the same pair. This is a change in the available instrument, not a violation of that converse.

## OPEN

At most 99999 emitted sites are consumed, with no separate calibration budget. Demonstrate coherent arm readout, bound tag errors and measurement backaction, and price the extra communication delay. The probabilities are conditional design guarantees, not observed Bell violations or experimental feasibility.
