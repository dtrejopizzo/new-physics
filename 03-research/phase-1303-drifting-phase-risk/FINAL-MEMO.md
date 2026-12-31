# CLOSED · A drift budget for simultaneous phase risk

## Record check

[Coverage](bibliography/). AR1302E used stationary gains. Reopen with nonlinear mask errors, a second phase layer and interleaved standards. Constants selected after screening. All results DERIVED. The sufficient tolerances below are joint design specifications, not estimated thresholds.

## DR1303A · PROVED · Per-shot moment transfer

Keep the ten-block source at radius .3, signed label scores and random matching Slaters of CR1301B. Use 25000 groups in order science, calibration, science, science. For each of six modes issue two successive phases independently uniform on the fifth roots. Use the sum of nominal commands in the original score. Each command t produces t+e(t) with |e(t)|≤ε=.02 radians. Tables may differ across all modes, layers and times. Condition on an exogenous trajectory fixed independently of the randomized experiment, allowing correlated tables and detector changes along it. Given the trajectory, trials are independent. Each table entry depends only on its local command. The post-mask instrument can vary with time but must not receive the realized commands, matching or input type separately.

For label j let d_j=1_B−1_A and g_ij be the unmasked complex response of shot i, as in CR1301B. Define

G_ij = g_ij Π_{mode k, layer l} E_t exp(i d_jk e_ikl(t)).

In the score mean, a density matrix element with occupation difference h contributes a product of factors E exp(i(h_k−d_jk)t+i h_k e(t)). If any h_k=0 the term vanishes. Thus only complementary pairs survive. Every incorrect surviving character differs in at least two positions since both words have weight three. Each differing position contributes at most ε² by root cancellation in both layers and the chord bound. The intended character contributes the displayed product. The science mean divided by .03 exp(iφ_j) differs from G_ij by at most 19ε⁴, counting the remaining ordered complementary entries. For calibration divide by .1. Conditional on covering the target, the Slater has eight words of equal modulus, so only seven other ordered complementary entries can contribute, each with the same magnitude before applying the effect. Coverage probability is .4. Thus the normalized calibration error is ≤7ε⁴.

Write W for the individual complex score before batch normalization, including calibration sign or zero. In E W² every position differs from the doubled nominal character modulo five. Each nonzero term therefore pays ε^12, and |E W²|≤80ε^12 since the sum of absolute density entries on twenty words is ≤20 by positivity. In E|W|² the unconditional input diagonal is uniform in both batches. Dropping the matching filter only increases this moment. Any off-diagonal has at least two nonzero differences, giving suppression ε⁴. Its total pre-mask absolute mass is at most 7 for the eight-word Slaters and .3 for science. Hence E|W|²≤4(q_ij+7ε⁴), where q_ij is the second-moment effect trace divided by twenty. In any orientation the two projected variances are bounded by 2(q_ij+.0001) using the second raw moment identity.

## DR1303B · PROVED · Sufficient gain conditions

Require |g_ij|≥.99 on all shots. For each label let G_s,G_c be the averages of G_ij on its science and calibration schedules. Require |G_c|≥.985 and |G_s−G_c|≤.004. These constraints do not require knowledge of the common angle. They hold, for example, if the effective calibration arguments stay within .06 radians of a fixed direction and consecutive effective gains differ by at most .003. Indeed |G_ij|≥.99(1−ε²/2)^12 by the cosine bound. The calibration projection exceeds .985. Each group's science indices have distances 1,1,2 from its calibration index. Alternatively pure linear drift across a group can be removed by reversing alternate schedules for a globally affine trajectory.

By A the actual batch means have moduli at least .98 times .03 and .1 respectively. After removing the target phase, the unit directions differ by chord at most .005 since (.004+26ε⁴)/.98<.005. Here use |u−v|²=(|u|−|v|)²+|u||v|·|u/|u|−v/|v||². The label probabilities satisfy q_ij≤.109 and average over labels ≤.1 by AR1302D.

## DR1303C · PROVED · Finite risk with unequal trials

For each batch of size n divide its scores by the true complex batch mean for analysis. Write the normalized average as 1+X+iY. Subtract the individual trial expectations to get centered independent summands, each coordinate bounded by H=4/d where d is the batch modulus lower bound. Let q be that label's batch-average q_ij and v=2(q+.0001)/(nd²). Each averaged coordinate has variance ≤v. The fourth moment of either is at most 3v²+H²v/n² by expanding independent centered sums. Hence E X²Y² obeys the same bound by Cauchy–Schwarz. For the cubic only equal indices survive, so |E XY²|≤Hv/n.

Apply the polynomial bound and Bernstein tail in AR1302C, using total variance in the exponential argument (the individual log moment bounds add). The batch squared chord risk is at most

v(1+2H/n)+K(3v²+H²v/n²)+4 exp(−a²/(2(v+Ha/(3n)))),

where K=(3−2a)/(1−a)². For its angle error α, |E sin α|≤2v by the distance-to-line argument of AR1302E. If the normalized average is zero use a uniform independent fallback. Batch independence bounds the chord risk for the difference by the sum plus 8v_s v_c. The sine of that difference has expectation of modulus ≤2(v_s+v_c). Restoring the deterministic mismatch chord D≤.005 adds at most D²+4D(v_s+v_c), by the cosine addition formula. All statements hold conditionally on the trajectory, so also after averaging over admissible trajectories.

Take a=.38 and .22 respectively. In the polynomial terms average one factor v over labels and bound other factors at q=.109. Bound tails and mismatch corrections at peak v. The [rational certificate](checks/local.py) gives average risk <.00427 versus the AR1302B adaptive Slater floor 1/226, a guaranteed reduction above 3.4 percent. This uses stronger gain specifications than AR1302E and a different mask sequence. No comparison between those two upper bounds is intended.

## DR1303D · PROVED · Time cost and differential ambiguity

There are 100000 receiver runs, 200000 parallel mask slots and 1200000 individual mode commands. For principal phases |t|≤4π/5 a nominal sine-squared pulse with area t over duration τ has peak angular frequency ≤8π/(5τ) and derivative ≤8π²/(5τ²) per mode. Simultaneous diagonal controls commute. Leakage and noncommuting transitions during masks are excluded. The τ budget precedes the SI1300D receiver time and must leave adequate storage. Stable g≥.99 in modulus is consistent with the matched capture law, for example s≥.999 and additional signed observable error ≤.007 give s³−.007≥.99.

An unrestricted route-dependent phase shift is not calibratable even with infinite data. Consider two worlds with all target phases ±δ and a science-only change of analyzer basis canceling the respective angles by block rotations, leaving calibration untouched. More explicitly apply the inverse block phase to the incoming science state before the common receiver, after the diagonal masks. These operations commute with the masks. The worlds have equal transcripts. Their equal-prior mean chord risk per coordinate for any unit estimator is at least 2−2 cos δ for 0≤δ≤π/2 by maximizing its real part. At δ=.07 this exceeds 1/226 by the alternating cosine bound. This obstructs a guarantee below the passive floor under such differential uncertainty. It does not locate a sharp crossover or prove passive superiority.

## OPEN

Price command cross-talk and time overhead, test data-dependent drift and develop independent response checks. The prediction is conditional on the trajectory class. No empirical calibration or priority claim.
