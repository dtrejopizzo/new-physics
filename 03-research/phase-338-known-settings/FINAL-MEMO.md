# CLOSED · Predictable setting weights for a sparse binary record

## Record check

[337-1](../phase-337-setting-dependence/FINAL-MEMO.md) reopens under a known generator. [Search](bibliography/). Priority OPEN. Factor increments were optimized over an explicit rational grid before any experiment. The guarantees below require genuine conditional setting probabilities.

## KST1 · PROVED · Weighted binary claims

Retain BIC5's fixed target. At each prior public history let π be the known distribution on the sixteen setting quadruples, with ρ≤r_z=16π(z) and ρ≥.14. Require fresh draws independent of hidden local tables and input states given this history. Each side sees only its own setting before local commitment. Afterward the processor sees both and replies once. Audit coins are fresh and private. Dependence among the four current setting variables is allowed.

For q=.14 and x>0 set v=3x/5, D=16x/(5q)<1. On setting z use

    a_z=1+x/r_z,   b_z=1−v/r_z,   c_z=a_z−D,   q_z=q/r_z.

Use b on no, a on yes except an audited mismatch which gets c. Require b positive. For any nonhit the expected factor is at most a_z−Dq_z/2=b_z. For a hit it is at most a_z. Averaging gives at most 1−v+(x+v)h where h is the hypothetical uniform hit probability for the same conditional behavior. Since h≤3/8 under either BIC1 null the product test has size at most 10⁻⁹ with the original cap and threshold. This uses a counterfactual uniform average of the same response kernels, justified by independence and full support. It would fail if the hidden table distribution depended on the draw.

Moreover the probability of audit demand equals q times the uniform average of the yes probabilities. Thus BIC6's overflow argument applies without a factor 1/ρ. No trials are discarded. Independently retaining each setting with probability ρ/r_z would instead produce exactly a ρ fraction in expectation with uniform conditional law among retained settings. This is the largest such fraction guaranteed by a floor ρ since each cell must contribute at least that fraction divided by sixteen. We make no power optimality claim.

## KST2 · CONDITIONAL · Inverse factors and the thermal line

Use the 50000-trial thermal alternative and conditional declaration errors of BIC6. For a weight ratio r_z write R(f)=1+r_z(f−1) for a reciprocal factor value or conditional average f. The biased average of f equals the uniform average of R(f), including for operators with identity in place of one. Direct substitution gives

    R(1/a_z) ≤ A=1−x/(1+x/ρ),
    R(1/b_z) ≤ B=1+v/(1−v/ρ).

A yes with one mismatched arm adds qD/[2a_z(a_z−D)] to the first transformed reciprocal and with two mismatches adds twice as much. Thus upper bounds for these two cases are L=A+qD/[2(1−D)] and C=A+qD/(1−D). The [check](checks/known.py) verifies A<B<L<C. Even if an individual transformed value is negative, its use here is only in a linear upper bound before averaging.

For error probabilities r=.01 and δ=.0001 the uniform hit and opposite-win effects are equal by BIC5. A reciprocal upper weight on raw wins is therefore

    w=[(1−r)A+rB+(1−δ)B+δC]/2,

and on raw losses l=(1−r)B+rL. With w<l the OET3 diagonal lower effect and SAR2 backward induction apply to the actual positive reciprocal process. The uniform replacement gives the same history-independent upper bound at each step. Use BIC3's defect generating function with m(y)=[w+l+(w−l)y]/2. The code checks the two-defect inequality and bounds the exponential and overflow tails as in SDP3. The grid x=j/10000, j=100 through 300, minimizes the certified reciprocal base separately at each stated floor.

| Minimum relative probability ρ | x | Miss probability below |
|---|---|---|
| .60 | .0192 | .127492747 |
| .70 | .0213 | .006682496 |
| .80 | .0230 | .000472748 |
| .90 | .0244 | .000044711 |

The [receipt](experiments/known.txt) reports ceilings in billionths. The same 3350 trusted-bit cap applies throughout. For example eight cells at .70/16 and eight at 1.30/16 have total variation .15 from uniform yet meet the second row when the generator is trusted. This is a different condition from SDP3's hidden dependence. Known marginal frequencies alone cannot support the calculation.

## KST3 · NO-GO · Missing support and unrestricted local records

Suppose a joint setting (i,j), including both ray signs, is permanently absent. Assign independent fair binary signs to each of the four local choices per party except the two entries for i and j. Choose those two signs fair and perfectly correlated in one model and perfectly anticorrelated in another, independently of all remaining entries. These are local hidden tables independent of the generator. All observed pair laws agree, even under full retrieval, but the designated hit at the missing pair has probability 1/2 in one model and zero in the other. The uniform hit functional differs by 1/32. Independent repetition makes the entire accessible laws identical even with adaptive processing. Thus an unrestricted exact restoration of that statistic fails. This is not an impossibility for every alternative Bell witness or for a narrower trusted quantum model.

## OPEN

Determine whether the full local conditional-law requirement can be weakened to partially monitored side information. In particular, test whether a constrained physical preparation and charge-sector structure restore missing settings that are unidentifiable for general local tables.
