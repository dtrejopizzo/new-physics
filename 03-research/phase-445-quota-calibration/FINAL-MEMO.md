# CLOSED · What the reconstruction run can certify

## Record check

[444-1](../phase-444-heterogeneous-fanout/FINAL-MEMO.md) reopens without a gain floor. [Search](bibliography/). Priority OPEN. Period scan and two-branch countermodel added after the design. The arithmetic check includes the old count calculation only for the separate sufficient regime.

## QCA1 · PROVED · Risk debited by observed shortage

Keep HFO1–3 including stable fresh efficiency masks independent of routing and protected tags, but allow joint efficiencies anywhere in [0,1]. Use the same 465,665 quotas. On any shortage S across the nine settings return I/3. Write loss for squared Hilbert–Schmidt error. In the isolated experiment we claim

    E[loss · 1(success)] ≤ .260561.

In one setting, use HFO2 notation. At step i for each still open quota k take its retained indicator times the difference of signed mark and ideal perturbed mean t_k, scaled by c_k/n_k. Sum to obtain Y_i. Let a=max c_k/n_k. The ideal centered numerator vanishes edge by edge for every predictable gain including zero. Thus conditional on the past

    |E_i Y_i| ≤ q a (1+m)(2e+l),     D=N q a (1+m)(2e+l),

where E_i denotes expectation before step i and N=5555. This uses the one-norm budget on disjoint assigned classes and does not divide by gain. The centered sum M of Y_i minus their conditional means has second moment at most

    V=Σ c_k²/n_k + 2m a D.

Indeed cross-time centered products vanish and the same-step distance indicators are disjoint. For a sign Z use (Z−t)²=1−t²−2t(Z−t). The first part sums to at most the quota terms pathwise. The second part uses the same absolute drift calculation with coefficients bounded by 2m a times the original magnitudes.

On success the contrast error is M plus predictable drift bounded by D plus the deterministic PCT3 error bounded by .032+r (r the linearization remainder). The same sum defines an auxiliary error on failure. By the triangle inequality in L² and PCT4 reconstruction, the success-weighted loss is bounded in expectation by 4(√V+D+.032+r)². There is no conditioning on quota completion.

## QCA2 · PROVED · Observable penalty and limits

Use the entire-record TV comparison ETR2 with BRS3 constants, followed by the identical branch and controller processing. Since the success-weighted loss is between zero and two, at period 1800T

    E_train[loss − (2/3) 1(S)] ≤ .261576.

Indeed I/3 has loss at most 2/3 by the purity bound. Thus the computable random quantity .261576+(2/3)1(S) upper bounds risk in expectation. It is neither a single-run confidence limit nor a guarantee conditional on passing. In the sufficient .64 regime the isolated shortage chance is ≤18 exp(−12) by HFO3, giving unconditional train risk ≤.261656 by transferring the total isolated loss once. HFO3 itself is sharper there. The [check](checks/) and [receipt](experiments/quota.txt) use millionths rounded up for drift, variance and isolated bound, then period, TV, success-weighted bound and sufficient total bound.

No unconditional uniform improvement over 2/3 is possible without some response assumption. If all detectors are dark the data law is state independent. The average squared distance to the three basis states is 2/3 plus squared distance to I/3 for every reported density matrix, and the constant center attains the minimax bound.

## QCA3 · NO-GO · Rare branch calibration from the same run

Compare independent .8 efficiency bits at every branch with an alternative modifying just two branches in different ports in one public setting. Replace their joint table in order 11,10,01,00 from (.64,.16,.16,.04) to (.60,.20,.20,0). All other bits remain independent. Marginal efficiencies agree, the minimum joint efficiency drops to .60, and the two-bit TV is .08.

In the isolated experiment even a log of all actual clicks, commands, flags and assigned branches can differ only if the two relevant branches both receive particles and a maximal coupling of their occupied-bit laws fails. Efficiency bits for unilluminated branches are not observed. Conditional on the same history and routing to at most one target branch use the identical marginal. For simultaneous illumination the physical edge probability is at most 2(1+b)/49+e by FER1 and skew, with gating only deleting events. Uniform branching adds a factor 1/196. Thus the whole-run agreement probability is at least

    [1−.08 (2(1+b)/49+e)/196]^5555.

Carry the identical history forward whenever coupled, including subsequent settings. Two whole-record TV transfers to the coherent train at 1800T yield TV ≤.157002. Hence any certificate with false acceptance ≤.05 under the defective model accepts the good model with probability at most .207002. The argument allows knowing the source and the suspect pair. It excludes direct efficiency-mask telemetry or targeted illumination. It does not imply poor state estimation, since a rare defect may matter little to the pooled statistic.

## OPEN

Compare to marginal receivers under the same timing and references. In particular fractional slot delays may break the common-row argument of phase 423. Price a calibration of pooled response rather than demanding a worst-branch certificate.
