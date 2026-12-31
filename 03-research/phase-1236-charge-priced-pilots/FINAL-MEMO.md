# CLOSED · Hard pilot supply for the ten-rail test

## Record check

[Design](DESIGN.md), [screen](bibliography/), [transfer](../phase-1235-aggregate-action-transfer/FINAL-MEMO.md), [CF1233D](../phase-1233-causal-pilot-frontier/FINAL-MEMO.md), [flag protocol](../phase-1232-majorana-pilot-bound/FINAL-MEMO.md), [reward and privacy](../phase-1230-coherent-router-drift/FINAL-MEMO.md). This changes the pilot law and raises the required survival from 94% to 98%. The question concerns a conditional local Gaussian null versus the inherited honest source, not optimal phase estimation.

## CP1236A · PROVED · Optimal minimum radius-one coverage

Draw a uniform cyclic shift of 1110100000 on ten rails. Every consecutive triple sees each binary pattern once except 000 which occurs three times, by sliding around the word. The boundary pairs of the open line inherit coverage by marginalization. No pilot law of mean charge at most four electrons can exceed minimum triple probability 1/10. Indeed each site belongs to a full triple and four patterns fill that site, so minimum probability p costs at least 40p expected electrons. This optimizes the coverage certificate only.

With the same closed relabeled nearest-neighbor residual as CF1233D, JT≤0.001 and exact endpoint dephasing, thin matches to 1/10 as in AT1235A, using all sites. Thus worst mismatch ≤10f+0.0005 by the ten-row propagation tail of CF1233D, where f now averages over shifts. This holds per command and history. Initial dephasing leaves a classical input with conditional memory states. Coupling each string to its ideal output leaves the spectator unchanged, so any reward in [−1,1] shifts by at most twice this bound. Require the identical residual map for both trial types even if their charges differ, no access to discarded systems and the original private commands. Charge leakage to a controller could invalidate the test.

## CP1236B · CONDITIONAL · Paid decision

Use 100000 independent private type draws with pilot probability 1/5 and fresh independent shifts. Abort without certification before using pilot 21001. At most 84000 pilot electrons enter the router. Couple to the uncapped protocol by continuing virtually after overflow. The overflow event costs at most exp(−20) by Hoeffding for a deviation of 1000 above mean. It cannot inflate false certification.

Keep the inherited endpoint and gate reward allowance 0.0015, comparator absolute probability bias ≤0.0005 and source assumptions. Let u be the predictable average conditional flag probability given pilot across all launch opportunities. Certify only with ≤14 flags and total reward divided by 100000 above 0.212, counting zero on pilots. On null paths with u≤0.002 average conditional drift is at most

    0.8(0.2+0.0025+20·0.0025)=0.202.

Under the honest model require u≤0.00025 and ideal average triple survival ≥0.98 almost surely in the uncapped experiment. Drift is at least

    0.8(0.3·0.98−0.0025−20·0.00075)=0.2212.

Here 0.0025 includes twice the propagation tail. Both one-sided reward deviations cost ≤exp(−100000·0.009²/2) by conditional Hoeffding with range length two. The conditional Bernoulli exponential supermartingale of CR1230B with compensator 20000u gives null pass on higher-u paths ≤exp(14 log 2−20) and honest flag rejection ≤exp(5(e−1)−15). Each exponent is below −4.05 using log 2<0.7 and e<2.75. Thus even including overflow each directional risk is below 0.04 by union bound. [Rational check](checks/charge.py) and [receipt](experiments/charge.txt).

## OPEN

Charge counts injected pilot occupations only. Test preparation, switching, independent comparator calibration and thermal costs remain unpriced. A device must establish triple survival, residual norm and flags jointly at the same operating point. This score test alone gives no Fisher gain over optimal signal measurements. Next compare the source and bandwidth needed for the survival floor with the continuous phase reconstruction benchmark before refining calibration further.
