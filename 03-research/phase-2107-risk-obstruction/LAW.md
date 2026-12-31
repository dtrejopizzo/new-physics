# A finite obstruction to the raw-risk comparison
## Record check
[Design](DESIGN.md), [screen](bibliography/), [OM2104D–H](../phase-2104-output-mixing/LAW.md), [CS2105B–G](../phase-2105-collective-scores/LAW.md), [SS2106G](../phase-2106-streaming-scores/LAW.md). The six-axis test and extension to arbitrary scalar priors were chosen during analysis. Priority open.

## RO2107A · PROVED · Scope
Fix the least favorable bath common to those information bounds. Use the radius R=N^(−1/4) and n signal triples. Consider the raw estimator of CS2105E, allowing arbitrary scalar rescaling and offsets for each output coordinate conditional on pilots, including shrinkage. Each coordinate uses its own ordered position totals with pilot-dependent weights. Its maximum squared Euclidean risk over the ball is at least

    L = 9 / [ n F_hi/(1−R²/3) + 9/R² ].

This is a lower bound on the raw risk used as an upper certificate for projected risk. It does not lower bound projected risk. The following derivation also covers lattice generators before position digitization.

## RO2107B · PROVED · Six alternatives
Average over the six equiprobable inputs ±R times a coordinate vector. Conditional on pilots and the earlier random angles for a given marginal, the report is a weighted sum of independent local spectral outcomes plus independent Gaussian noise by SS2106G. The angles are independent of the parameter. Absorb weights and conjugations into local Hermitian matrices H. At each site the state is affine in s and positive on the unit ball. Write the local mean as a+v·s and its central variance as w. Averaging local variances gives w−R²|v|²/3 by affinity of the second moment.

## RO2107C · PROVED · Variance retention
For any direction u of unit length, probabilities of the spectral outcomes at ±u are nonnegative. Their central derivatives along u therefore have absolute value at most the central probabilities. The classical directional score has second moment at most one, with zero-probability outcomes omitted by affinity. Its covariance with the spectral outcome is v·u. Cauchy gives |v|²≤w by choosing u parallel to v. Hence at least 1−R²/3 of central intrinsic variance survives the six-input average. All additional Gaussian and conditional-mean variances can be dropped for this lower bound.

## RO2107D · PROVED · Joint slope price
Let a₀+Bs be the unconditional vector mean. For coordinate j each local contribution to B_jj is an averaged covariance with the directional score for axis j, bounded in modulus by √(w I_ij), where I_ij is the central symmetric logarithmic derivative information for that site's input direction j before the pointer gates. This follows by pulling back the rotated spectral measurement as in CS2105B. The sum over j of I_ij is at most F_hi for every pilot setting by CS2105F,G. Sites and loaders are common to the three marginals even though their angle representations differ. Thus (tr B)²≤n F_hi W by Cauchy over sites, coordinates and expectations, where W sums the expected central local variances. No joint classical angle representation is needed.

## RO2107E · PROVED · Bias tradeoff
The average squared bias is |a₀|²+R²||B−I||_F²/3 ≥ R²(tr B−3)²/9. Adding the variance floor gives a quadratic in tr B. Its minimum is L by completing the square. This integrates arbitrary pilot errors with the same nuisance at all six points. No uniform small-error expansion or oracle calibration is used.

## RO2107F · PROVED · Ceiling on scalar prior certificates
Consider certificates 9/(U+I_prior) where U upper bounds expected classical Fisher trace for every allowed one-copy strategy over N preparations at the fixed bath, and the prior has square root f in H¹₀ of the ball, normalized in L², with I_prior=4∫|∇f|². This includes the earlier radial integration-by-parts bound. Randomly orient the optimal central one-copy measurement of OM2104 with a recorded uniform proper signed permutation. For each effect the gradient norm stays fixed and the denominator averages to its central probability. Convexity of the reciprocal gives trace at least J* at every point. A fixed apparatus tuned numerically to the least favorable bath is allowed even when the actual bath is unknown. Repeating it forces U≥NJ*.

For smooth compactly supported f discard angular derivatives and set g(r)=r f(r,u) along each ray. Integration by parts gives ∫r²|∂r f|²dr=∫|g'|²dr. Writing g=sin(πr/R)h and integrating the cross term leaves ∫|g'|²−(π/R)²∫|g|²=∫sin²(πr/R)|h'|²≥0. Endpoint terms vanish. Integrate in u and extend by H¹₀ density. Thus every such certificate is at most C=9/(NJ*+4π²/R²). This ceiling concerns the proof method only. It does not apply to weighted score identities, different subexperiments or nonlinear estimators on the collective side.

## RO2107G · PROVED · Decision
At N=100000 the two pilot groups cost 11246 shots and the complete batches use n=84240. H verifies L>C at all three settings. Thus even exact integration of the raw risk cannot certify the desired separation against any scalar prior certificate above. Dropping pilot and batch costs altogether still gives this obstruction at .4. At .9 and 1 the zero-cost check is inconclusive. A sharper one-copy converse or direct analysis of nonlinear reconstruction could change the comparison. The asymptotic separation is unaffected.

## RO2107H · NUMERICAL · Directed comparison
[Code](checks/control.py), [output](experiments/control.txt). Columns are efficiency in tenths, upper √C and lower √L in millionths, first signal count escaping this rounded obstruction, and whether it persists at n=N. Use 316.22<√N<316.23, 4π²>39 (π>3.14), lower J* and upper F_hi from the cited internal tables. The count is a necessary screening condition only. No physical performance or priority claim.
