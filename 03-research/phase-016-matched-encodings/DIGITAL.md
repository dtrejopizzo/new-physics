# An electronic test with three final symbols

## Record check

12 December 2026. Read the [prior detector](../phase-014-background-floor/RECEIVER.md), [pulse and raw certificate](../phase-014-background-floor/experiments/certificate.txt), [finite cap test](../phase-015-spatial-scores/CERTIFICATE.md), [event thresholds](../phase-015-spatial-scores/ELECTRON.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [hardware search](../phase-013-charged-record/bibliography/PHYSICAL-REVIEW.md), [design](DESIGN.md) and [sector pair](SECTORS.md). Project and [context](../../01-context/) queries included finite comparison, charged veto, source off, digital, correlated and rejection. The change of target supplies the trigger for routes 015-16 and 015-17. The cap is chosen from the exact score, after the mathematical comparison. These are proposed controls on the same temporal hardware. There is no additional detector proposal or experimental data.

## MD1 · PROVED · One event and the total attain the exact ideal price

Use the BR2 100 ps window, 112 GHz response pole, phase reference, ideal filled channel, three-level capture, command RMS ceiling 2, transmissions 0.8, 0.8 and 0.491479, identical occupation readout and no report on 000. The code orientation and the two conditional laws are those of MS3. Keep $t=0.44$ and $v=0.133$. The target is either sector law on logical inputs encoded in the **temporal** rails of that calibration. A direct measurement on the spatial wavefunctions would be a separate physical experiment.

At the low branch use $U=\{h>0\}$. The successful labels are in U or its complement, with a separate failure. The SS2 lower bound uses just these two regions at this t. It lower bounds the coarse cost, while the full decoder attains it by grouping. The three-symbol optimum therefore equals the optimum for the complete target distribution. The symbol alone is insufficient for complete tomography. It also has a different preimage in the two spatial codes. [MS5](SECTORS.md) provides a common mask when fixed label coordinates are required.

Let m be the cap mass at the mixed logical input, H its full positive-part mean and $p=(p_x,0,p_z)$ the common unit vector of MS3. In the projected order w,x,z the cap effect is
$$
 X_U=(m,d p_x,d p_z),\qquad d=(tH-h_0m)/\|(h_x,h_z)\|.
$$
Indeed the sine terms vanish on the symmetric arc and $\frac13\sum b_j=\sqrt{2/3}\,p$. Applying h to this effect gives $tH$. Rule T then gives the cap loads of the five projected words
$$
 F_U=G_U=0,\qquad A_U=tH,\qquad B_U=M(X_U)-r_0 A_U,\qquad
 C_U=c_{\rm form}(X_U)-a_c A_U-b_c B_U.
$$
The y component is zero and both members of each pair receive equal loads. The total loads are those of MS4.

## MD2 · NUMERICAL · Two thresholds per occupied word

On each triggered window draw a uniform integer $j=0,\ldots,2^{20}-1$ independent of the electronic data. For one setting, report the cap for $j<$ its first threshold, the complementary success for j from the first threshold up to but excluding the second, and failure otherwise. Both thresholds are zero for 000 and 111. [Outward arithmetic](checks/matched.py) gives the following [nearest integers](experiments/matched.txt).

| Word | Plus cap | Plus any | Minus cap | Minus any |
|---|---:|---:|---:|---:|
| 110 | 172368 | 172368 | 135426 | 135426 |
| 101 or 011 | 282195 | 968189 | 399092 | 1025930 |
| 100 or 010 | 248712 | 562729 | 273696 | 560826 |
| 001 | 0 | 716233 | 0 | 666710 |

The change to each cap and total probability is bounded by $2^{-21}$ on any input, since the weights of the raw words sum to one. Ideal probabilities before rounding are

| Preparation | Plus cap | Plus any | Minus cap | Minus any |
|---|---:|---:|---:|---:|
| $+p$ | 0.16843386 | 0.44 | 0.19109475 | 0.44 |
| $-p$ | 0.13922048 | 0.44 | 0.16360112 | 0.44 |
| Source off | 0.13176732 | 0.40920765 | 0.15298685 | 0.40797481 |

## MD3 · CONDITIONAL · A finite challenge

Assume independent stationary windows within each preparation, trusted assignment of the two logical poles and a source-off control with the same drive and receiver. Interleave the preparations. Use one million windows of each, including all failures. Evaluate both fixed tables on the same raw data in the calibration run. The two arms may be correlated. Do not use the source flag, the word or the random seed as extra features in the delivered inference task.

1. Test the twelve event frequencies against the unrounded model values with absolute tolerance 0.00301 each. Require independently bounded systematic bias at most 0.0005 per cell including preparation, missed triggers, charge confusion, drift, reset, randomization and dark events. The sampling error exceeds 0.0025 in any cell with probability at most $24e^{-12.5}<0.00009$ by the [bounded sample argument](../phase-011-temporal-aperture/ELECTRON-TEST.md). Reject the prediction if any tolerance fails or the 000 veto ever fails. The two conditional cap contrasts must each exceed 0.00602. The observed excess of the minus cap over the plus cap on the positive pole must also exceed 0.00602. The predicted three contrasts all exceed 0.01204.
2. The off-price gap is smaller than this absolute tolerance. In the **calibration log** use the conditional expectation of the difference of the two any-report indicators given the same raw word. In the order A,B,C,G the values are $(36942,-57741,1903,49523)/2^{20}$ and zero for the other two words. The range has length less than 0.103. Thus the probability the sample mean misses its expectation by more than 0.00025 is at most $2\exp(-2\cdot10^6(0.00025/0.103)^2)<0.000016$. Require separate validation that the entire off-word distribution is within total variation 0.002 of the model, including systematic changes in electronics, and audit the thresholds exactly. This contributes at most 0.000206, and threshold rounding at most $2^{-20}$. Compare with $+0.00123284024$ for $C_+-C_-$. Reject if the absolute deviation exceeds 0.00046. Require an observed positive difference above 0.00046, since $0.00123284>2(0.00046)$.

The conditional estimator integrates out firmware randomization when comparing the two expected costs. Its range bound would be invalid for the raw difference of two independently randomized bits. Direct frequency checks and firmware audits serve different purposes. The additional validation of systematic budgets needs independent data. If those budgets cannot be established, this particular test is inconclusive. No repetition rate follows from the control pole. The unrounded optimizer addresses the specified ideal law at fixed calibration. Passing these tests would establish neither continuous-label simulation nor optimality after unknown drift.
