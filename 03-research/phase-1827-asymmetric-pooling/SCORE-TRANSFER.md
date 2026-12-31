# Signal scores on a shared sharp field

## Record check

[Design](DESIGN.md), routes 251–252, [IP–IQ](PARITY-DIVERGENCE.md), [II–IK](CAUSAL-DRAIN.md), [HH](SWITCHED-COUNTS.md), [screen](bibliography/). Reopen IQ by comparing local information before applying the prior. Tail cutoff and periods selected after analysis. Priority OPEN.

Use the same bare causal experiment as IQ, n=50000, independent receiver class and local even records. Denote shared and product-window probability by μ and ν. The formulas below apply separately at every point of the HH prior disk and for every real unit parameter direction. All settings, including adaptive choices, must be functions of records and private randomness independent of the unknown parameter.

## AP1827IR · PROVED · Directional comparison by regression

Suppose a record Y has a common auxiliary random variable X under two experiments, with the same marginal law, such that its conditional means f=Eμ[X|Y], g=Eν[X|Y] are the respective directional scores divided by √n. Let χ²(μ_XY||ν_XY)≤c and let ε² bound E[(|X|−M)₊²]. Assume bounded X, allowing M below its bound. Then

    (Iμ−Iν)/n = (Eμ−Eν)(2Xg−g²) + Eμ(f−g)²
               ≤ sqrt(4 E X⁴/3 + 4M³ ε) sqrt(c) + (sqrt(8c) M + ε)².       (*)

The identity follows by conditioning. For the first term the ν second moment of the integrand equals 4Eν X²g²−3Eν g⁴ ≤ 4E X⁴/3 by completing the square. Thus the leading signed term tests a specific component of the likelihood change. It is zero if only an independent ancillary record changes while the ideal predictor and its joint law with X stay fixed.

For the second term truncate X to [−M,M], with predictors f_M,g_M. Put r=dμ_Y/dν_Y. On r≥1/2, the joint chi-square decomposition includes the integral against ν_Y of r² times conditional chi-square. Conditional Cauchy-Schwarz bounds (f_M−g_M)² by M² times this conditional divergence, so its μ contribution is at most 2M² times the corresponding part of c. On r<1/2 use 4M²r≤8M²(r−1)², charged to the marginal part of c. This proves the bounded predictor estimate. To transfer it to the unclipped g under μ, simply using ν contraction would be invalid. Instead use the exact identity with the clipped predictor g_M throughout:

    (Iμ−Iν)/n = (Eμ−Eν)(2Xg_M−g_M²)
                 + Eμ(f−g_M)² − Eν(g−g_M)².

Here ||f−f_M|| under μ is at most ε. The leading integrand second moment under ν is at most 4E X⁴/3 + 4M³ ε: its cross term uses Eν[X|Y]=g, with Eν|g−g_M|≤ε. Discarding the final negative term proves (*).

## AP1827IS · CONDITIONAL · Realizing X without a receiver oracle

Move the mandatory .8 uniform loss to the inputs as in IK, adding loss to discarded outputs of each passive contact. For each fixed history, every retained row then has its original attenuation and independent vacuum noise by isometry of the extended rows. This dilation works simultaneously on disjoint windows. The incident sea can thus be treated as the original IP input followed by a fixed local attenuation. The source dot registers carry independent attenuated logical states. Each logical pair of electrons survives intact with probability .64. All lower charge sectors are parameter independent since the two determinant words have disjoint occupied orbitals.

At the operating point write ρ for the intact Bloch state and D for its directional derivative. Resolve L=ρ^(−1/2)Dρ^(−1/2) spectrally. For each projector E_l use the fixed state ρ^(1/2)E_lρ^(1/2) normalized by its trace, with that trace as weight and local slope multiplier l. Indeed summing the unnormalized states with coefficients 1+tl recovers ρ+tD. Give the lost sectors slope zero. This construction is local to the chosen direction and point. It does not give a common classical representation of incompatible derivatives.

For each of 2n source copies draw this label independently. Let X be the sum of slope multipliers divided by √n. The derivative of the mixture weights proves the two posterior score identities. The labels are mathematical variables only. For every fixed list, the source inputs remain even, hence IP applies to the conditional record. Its chi-square bound survives adjoining the list by averaging and reducing to X by conditional Jensen.

Each multiplier is centered, bounded by 5/4 from the eigenvalue floor .4, and has variance .64 tr(Dρ⁻¹D)=.64/(1−||θ||²). Thus E X²≤v=4/3 and E X⁴≤3v²+25v/(16n) by independence. For M=10 one may take ε=10⁻⁸. Indeed at either sign of 7, log E exp(±7X)≤49v/[2(1−35/(12√n))]<34 by bounding each exponential series with j!≥2·3^(j−2) for j≥2 and summing log bounds. Tail integration gives ε²≤4 exp(−36)/49. The clipped leading coefficient is below 2.67.

### Field and prior certificate

Tighten IP without changing its hypotheses. For Z=X_field D_sign X_field D_sign, log |det(I+Z)|≤Re tr Z+||Z||_HS²/2 by taking the log determinant of (I+Z)*(I+Z) and using log x≤x−1. Also H_ij≤2/[(P−1)|i−j|]² off diagonal by IP, so tr H²≤8n ζ(4)/(P−1)^4. Thus with IP's b,h take

    t=n[h b²/2 + 8ζ(4)/((P−1)^4(1−2h))],   c=t/(1−t)  for t<1.

This still bounds the entire field change. Only the regression comparison tests how that change enters estimation. The [certificate](checks/score_transfer.py) uses ζ(4)≤1+1/16+1/24 by integral comparison and the conservative excess

    E=2.67 sqrt(c)+(29 sqrt(c)+2·10^(−8))².

Adding two directional penalties to HH's normalized prior information gives scaled shared minimax risk at least 4/(4·2546/10125+2E). At P=900 this exceeds 3.94, while IJ remains below 3.94. The [receipt](experiments/score_transfer.txt) records failure of this sufficient test at 800 and 12. These are not lower bounds on the required spacing.

OPEN. The first variation and posterior shift still use worst-case joint divergence. Determine whether the accessible signal rows constrain their correlation with the field perturbation sufficiently to avoid accumulation with train length.
