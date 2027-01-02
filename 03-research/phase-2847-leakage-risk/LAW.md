# Guard robustness without a compliance test
## Record check
[Screen](bibliography/), [binary obstruction](../phase-2846-lossy-probes/LAW.md), [fault](../phase-2845-routing-ambiguity/LAW.md), [clock](../phase-2844-guard-clock/LAW.md), [comparator](../phase-2843-guarded-comparison/LAW.md), [moments](../phase-2842-polynomial-gain/LAW.md), [occupation](../phase-2812-tail-design/LAW.md), [marginal bound](../phase-2779-thermal-marginals/LAW.md). Reopen 2846-7. The offset path slope .386 was selected after a rational scan. The moment subdivision and pads were chosen after exploration. No fit to observed records.

## GL2847A · CONDITIONAL · Repriced comparison
Use GC2843A with the entire extended clock and exterior cap g=.000365 in Hilbert–Schmidt norm after loss for both sides. Additionally the cubic device is within g of its ideal LP2831 aperture pair on the full clock. Keep independent .8 transmission, fixed repeatable passive errors, common thermal model through .01 and the same 100000 trials. The ideal guard-clock implementation is within .000005320. RA2845C changes one terminal row by norm 2 sin(.0004/2) before transmission and composition with a contraction. Hence both devices in the testing obstruction are included. This does not stack another worst-case fault on top of that pair. The estimand is still x, not the fault label.

## GL2847B · PROVED · Direct perturbation
At either accepted endpoint TD2812F gives covariance trace norm change at most (.6+g)g<h=.00022. This bounds the change of nonzero probability by CO2826F. It also bounds the change of signed mean directly: the difference of the two occupation bits is the signed ternary and its mean pairs the covariance with diag(1,−1) of norm one. Therefore both affine incident slopes change by at most h, the ideal mass slope being zero. Rejection remains label independent. These are comparisons to the ideal aperture, without further perturbing the old transfer.

Use PG2842's physical replay, where the old slope limits before rounding are b_old>.03513 and a_old<.044008 including conservative transfer pads. The new lower command slope is at least .03513−.8h>.03495 (least visibility applied to the lower incident bound). The incident slope is at most .04423. Mass lies in [.060179,.060725]. Oriented mean gap is at most 2(.04423)·.16+2h<.0147. The pilot mass difference is at most 2Lh<.00036 by affinity and v≤1. Thus |e|≤1000·.46·.00036/2=.0828 in PG2842B.

## GL2847C · NUMERICAL · Unchanged estimator
The [check](checks/control.py) repeats PG2842C–F with these widened intervals. It keeps the gain centered at .03513 despite changing the variance bound's slope floor. With original N,G,H notation expand the bias directly, adding

    e_max² E G² + 2 e_max (|E NG²| + 350 |E GH|)

to the scaled bound before Young's inequality. The pilot second moment floor uses .0354 and .00735 for the half sum and half gap. The single-summand and cumulant bounds still pass. Rational cells of width .0125 cover t from −.2 through 9.2. Worst risk is below .002078762. The wide envelope does not certify the original .002028031 target.

## GL2847D · PROVED · A short passive dilation
For a competitor let K₀ be its central part and Δ the exterior part. Join them by K(t)=K₀+tΔ for 0≤t≤1. Disjoint supports give K₀Δ*=0 and KK*≤.8I throughout. Complete the rows to an isometry V=[K,S]* with two vacuum modes, S=(I−KK*)^(1/2). Restrict the input to the span of the four central and exterior row vectors and vacuum modes, since no other field direction enters. The square root is differentiable by the invertible linearization SX+XS at positive S. Diagonalizing S in SS'+S'S=−2tΔΔ* gives ||S'||HS≤√5 g². Consequently ||V'||HS≤g+2.24g² and ||V*V'||HS≤3.24g² by KΔ*=tΔΔ*.

Write D=(I−VV*)V', A=V*V'. The skew generator D V*−V D*+V A V* carries V along this path since its product with V is V'. Its lift to fermionic space has operator norm at most √2(||D||HS+||A||HS). Indeed the off-diagonal part has eigenvalues ±i times the singular values of D, at most two pairs. On exterior powers eigenvalues add over occupied indices, with maximum absolute sum at most the sum of those singular values. The internal block costs at most its trace norm by the same argument. Completing V by transport and using the inverse unitary to measure the two fixed outputs thus gives purifications at distance below .00052 by path integration. This bound holds for arbitrary input on the relevant modes by purifying before transport, including either successful endpoint. No spectral gap of the measured state is assumed.

## GL2847E · PROVED · Fisher stability
For any fixed POVM let r_i be the root densities at the two endpoints i=±1 with common dominating measure. Their L² distances between the two receivers are at most .00052 individually by D: for any finite partition apply reverse triangle to the vectors after each square-root effect and sum the squares. General records follow by approximating densities by simple functions on refining finite partitions. Write w_i=(1+iy)/2 where i denotes the real sign, l_i=i/(1+iy). The square root of the Fisher information is the L² norm of

    F(r)=Σ w_i l_i r_i² / √(Σ w_i r_i²).

Set F(0)=0. In variables √w_i r_i the squared gradient norm equals 4 E l²−3(E l)² under weights proportional to w_i r_i². Hence the Lipschitz constant is at most 2/(1−|y|), also across zero by continuity and line segments. Apply the triangle inequality and optimize the measurement at fixed y. The competitor quantum information at |y|≤u is bounded by

    J(u)=[√(I₀/(1−κu²))+.00104/(1−u)]²

with the old GC2843B thermal envelopes. J(0) also dominates the full-command marginal and restricted coincidence bounds. The estimate concerns the accepted state. The label-independent herald can only lower information.

## GL2847F · NUMERICAL · Matched lower bound
Repeat GC2843C with v=.8, z=−.386x. The offset stays within .16. At radius s the maximum per-trial path budget is the larger of .414²J(.414s) and .386²J(.64+.386s), respectively for targets and standards. Use all 100000 attempts on the rival side. [Output](experiments/control.txt) row 386 gives the lower bound in billionths by the same 100-cell radial prior with square roots rounded upward. The competitor minimax risk exceeds .002147799.

## GL2847G · CONDITIONAL · Decision
The unchanged statistic therefore saves over 3.2 percent in worst risk under the enlarged contract even without classifying the two RA2845 devices. This requires an engineering bound on row error, not a conclusion from off records. It neither verifies the original guard nor certifies arbitrary drift. Next distinguish common rotations of the signal-bearing columns from genuinely exterior errors and test whether the absolute target survives the specific fault.
