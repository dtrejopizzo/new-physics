# Learning the nuisance on the same feedback trials
## Record check
[Design](DESIGN.md), [screen](bibliography/), [feedback model](../phase-2065-feedback-time/LAW.md), [immediate ceiling](../phase-2064-score-messages/LAW.md), [packet](../phase-2027-calibrated-clocks/LAW.md). Survival, nuisance clipping, grid and estimator were selected during analysis. Independent priority and device review open.

## SC2066A · PROVED · Finite local comparison
At θ=0 take N=100000 independent preparations, unknown stationary background b in [.028,.054] and gain G in [.9,1]. Use FT2065F with one remote bit, the same split and pulse caps, but equalize register survival to e=.9997. A lifetime of 2834T or longer suffices since elapsed time is .85T. On each shot choose σ=±1 independently and fairly. For the minus setting conjugate all complex measurement coefficients of the plus setting, preserving labels. The endpoint amplitudes have real coefficients of 1 and exp(iθ), hence the minus law at θ equals the plus law at −θ. Control phases can be reversed under the same magnitude and slew caps. All records are used.

For a real statistic define local sensitivity as (∂θ E statistic)²/Var(statistic) at zero. Sections B–G exhibit a single nuisance-independent statistic with sensitivity per preparation exceeding the best immediate receiver's per-preparation Fisher information by more than 0.000000091 inverse radians squared throughout this box. Immediate receivers have the same captures, either sign, all remote outcomes for inference and arbitrary register POVMs fixed before seeing the current remote bit. They may use true nuisance values and classical histories. Joint quantum storage across shots and redesign of the captures are excluded. This concerns local slope, not finite-angle squared error.

## SC2066B · PROVED · Eight conditional cells
Write s=G(A_packet+C_packet)/2 in [.0967,.1075], a=G S_packet/4>0. At zero the register excess has zero slope, transverse tangent a and the late port has excess s/2 and slope a for the plus setting. These follow from FT2065F by linear scaling since the clean gain path there has zero derivative at zero. The bright direction is independent of gain. Set p=eb, j=1−p. For remote click sign t=+1 or absence t=−1 let P=b or 1−b respectively, L=P+ts/2. Set r=−.37 or .04 respectively and k=(1+r²)^(−1/2). Write p_x for the joint cell mass given σ at zero and σa q_x for its derivative. The pairs (p_x,q_x) are
    vacuum   (j(jL−esP), t j²)
    double   (p(pL+esP), t p²)
    single i (pjL+esP(1−2p+i r k)/2, t pj+i e P k),  i in {−1,1}.
Indeed remote conditioning adds ts/2 times the thermal register density to P times the register marginal. Its derivative adds ta times that thermal density, with the register derivative confined to the singles off-diagonal eaP. Project onto the two antipodes of slope r. Thus q depends only on b. Under the null, σ is independent of x. The score σa q_x/p_x is orthogonal to all nuisance scores, which are functions of x. This orthogonality alone would not give a usable statistic with unknown nuisance.

## SC2066C · PROVED · Calibration without extra shots
Let Q be the mean register occupation count divided by 2e, and D the probability of a double divided by e². Rotations preserve total number even when chosen from the remote bit. Thus Q=b+s/2 and D=b(b+s). Estimate Q by the sample counterpart clipped to [0,.108] and D by its sample counterpart. Set
    b_hat = clip(Q_hat−√max(Q_hat²−D_hat,(.0967/2)²), .028,.054).
The population version equals b. Also 2(Q_hat−b_hat) estimates s and hence G by the known packet factor, though this scale need not enter the statistic. The number distribution is the sum of independent Bernoulli variables with probabilities eb and e(b+s) by diagonalization. Thus the per-shot variance for Q is at most .108/(2e)<.233² and for D at most b(b+s)/e². Clipping Q cannot increase its squared error. The displayed root map is continuous and piecewise differentiable with coordinate Lipschitz constants 1.24 and 1/.0967, from 2·.108/.0967−1<1.24. By the triangle inequality in mean square,
    E(b_hat−b)² ≤ [1.24·.233+√(b(b+s))/(e·.0967)]²/N = R.
No independence between calibration and the measured cells is assumed.

## SC2066D · PROVED · Observable statistic
Let K_x be the unsigned cell count, l_x a strictly positive lower bound for p_x over the whole box, and H_x a uniform bound on |∂b q_x|. Use the exact constants floors and lips from H. Define
    f_x=q_x(b_hat) N/max(K_x+1,N l_x),    Z=Σ_trials σ_i f_{x_i}.
The weights depend only on unsigned counts. Under the null the signs remain independent fair coins conditional on these counts. Consequently Z has mean zero for every nuisance value. For fixed b,G the full score is S=aΣ σ_i q_{x_i}/p_{x_i}. Differentiating the finite probability sum gives ∂θ E Z=E[ZS]. The squared projection of S onto Z is the local sensitivity. Its loss from E S² is at most E(S−aZ)² by testing the multiplier a, with cross terms vanishing conditionally. Thus its loss per shot divided by a² is at most
    E Σ_x (K_x/N)(q_x/p_x−f_x)².

## SC2066E · PROVED · Same-sample cost
Bound this last quantity by
    2 Σ_x q_x²/(N p_x²) + 2 R Σ_x H_x²/l_x.
For the calibration part, (K_x/N) times the squared reciprocal-frequency factor is at most 1/l_x, so C applies directly. For the frequency part clipping moves the reciprocal toward 1/p_x whenever it acts. Put K=K_x, μ=N p_x and h=E[1/(K+1)]. The binomial identity h=[1−(1−p_x)^(N+1)]/[(N+1)p_x] follows by shifting the index. Then
    μ E K(1/(K+1)−1/μ)² ≤ μh−μh²−1+2h ≤ 1/μ.
The first inequality uses the nonnegative variance of 1/(K+1). The second follows by maximizing the quadratic on [0,1/μ], where it is increasing. Rescaling gives the frequency term. Combining the two squared errors costs the factor two.

## SC2066F · PROVED · Uniform immediate ceiling
Use FT2065B divided by a², so the normalized transverse and remote derivatives are both one. At survival y put j_y=1−yb, z=t/P, L₀=1+sz/2. The unrestricted feedback information divided by a² is the sum with weights P of
    z² [j_y/(L₀−ys/j_y)+yb/(L₀+s/b)] + 2y/[b(j_y L₀+s/(2b)−ys)].
Differentiating gives an upper bound on its derivative
    z² [s/(j_y(L₀−ys/j_y)²)+b/(L₀+s/b)] + 2(L₀+s/(2b))/[b(j_y L₀+s/(2b)−ys)²],
dropping a nonpositive term. Multiply the interval upper bound by 1−e to charge waiting. Add the exact antipodal mismatch at e from FT2065B and the cost E. Subtract these three costs from the immediate deficit lower bound at y=1 in FT2065B. For stability compute its two-by-two determinant as the product of the two weights P(A−t_core) times the squared wedge of the two score vectors, with t_core as in that phase. This difference lower bounds our advantage divided by a². For adaptive immediate readouts, conditional scores center at each history, so the same per-shot ceiling holds on averaging. Cauchy bounds any statistic's sensitivity by this information.

## SC2066G · PROVED · Scope and falsification
The interval certificate gives a normalized advantage above .005. Since a≥.9·.019048/4 this implies A. An exploratory coarser bound with survival .9995 failed to separate the designs. This does not show that that survival is insufficient. The null sign symmetry would fail for uncontrolled sign-dependent background. Even an exactly centered test statistic is not a globally unbiased phase estimate. The next question is whether the separation survives sign-dependent drift or a nonlocal loss on a specified phase interval. No macroscopic gain, optimal architecture or experimental realization is claimed.

## SC2066H · NUMERICAL · Certificate
[Code](checks/control.py), [output](experiments/control.txt). The checker encloses the two nuisance variables b,s in 160 by 16 closed rectangles using exact fractions. The inverse square roots for the two pulse slopes use integer square roots with outward padding. Global cell bounds enter the estimator even when local rectangles sharpen its proof. The lowest certified margin is reported in millionths of normalized information. The displayed component diagnostics are floored after interval comparisons. The assertion uses exact endpoints. Survival and packet inequalities are checked separately using [TC2059H](../phase-2059-trine-cost/checks/control.py).
