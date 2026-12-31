# CLOSED · A calibrated separation at four-fifths common transmission

## Record check

[Design](DESIGN.md), [search](bibliography/), [MA1–2](../phase-088-matched-attenuation/FINAL-MEMO.md), [SC1–3](../phase-086-smooth-converter/FINAL-MEMO.md). The comparison fixes independent vacuum loss of probability 1/5 on each of four signal rails before either arm can access them. There are no heralds. All probabilities and estimates refer to the two-electron disk of [CD1](../phase-083-correlation-disk/FINAL-MEMO.md). This is not a comparison against an exempt passive arm.

## PC1 · PROVED · Reduction to one unknown complex gain

Identify t=(t_1,t_2) with z=t_1+i t_2. The two settings yield signs with stationary mean vector m(t)=a+A t. Such a vector is affine under any fixed measurement channel since the preparation density is affine. Assume an independent, accurately commanded phase on the first input rail. The phase unitary exp(i phi n_1) conjugates X to X cos phi+Y sin phi and Y to Y cos phi-X sin phi by CAR. Therefore it rotates t before measurement. This operation can occur at the source before the uniform loss because that channel commutes with rail phases. It is a control resource. A phase tag may not change detector behavior except through the prepared state.

For each requested coordinate j draw R uniformly from the four rotations by multiples of pi/2. Apply R at the source, measure the unique setting along the signed coordinate R e_j and multiply the observed sign by that coordinate's sign. Averaging gives

    E Y_j = e_j^T mean_R [R^T (a + A R t)] = e_j^T B t,
    B = [[u,-v],[v,u]],   u=(A_11+A_22)/2,   v=(A_21-A_12)/2.

This follows by writing out the four conjugations. Keep the corrected sign. In complex notation the means are g z with g=u+i v. The norm |g| cannot exceed one by the sign law on the full disk. No sign offset or symmetric trace-free component survives. Fresh independent tags and independent shots are assumed. This is not guaranteed by merely changing processing after the counts. An alternative requiring no source tags is a response already of the displayed form with zero offset.

## PC2 · CONDITIONAL · All trials charged

Assume |g|=s>=3/5 with arbitrary unknown phase. Assume exact independent standards z=1, and the same response on standards and unknowns. Allocate m=6000 trials per corrected coordinate to the standard and n=44000 per coordinate to the unknown. Denote by G and M the corresponding complex sample means. They are independent with expectations g and gz and mean squared errors at most 2/m and 2/n respectively. For |G|>=c=1/2 estimate by M/G clipped coordinatewise to the square |t_i|<=1/12. Below cutoff output zero. The square's squared radius is 1/72.

Condition on G. Independence and centering of M give, before clipping on the accepted event,

    E[|M/G-z|² given G] <= (2/n + |z|² |G-g|²)/|G|².

Put X=Re((G-g) conjugate(g)/s). Its mean is zero, variance at most 1/m by independence of the two coordinate samples. Hoeffding's inequality on the weighted independent signs (sum of squared ranges 4/m) gives Prob(|G|<c) <= Prob(X<c-s) <= exp(-m(s-c)²/2) <= exp(-30).

To keep the noise bound sharp use |G|>=s+X. The function f(x)=1/max(c,x)² satisfies

    f(s+X) <= 1/s² - 2X/s³ + 3 X²/c⁴.

Indeed subtracting 3 x²/c⁴ gives a concave function on the whole real line, since the derivative jumps down at c and the second derivative elsewhere is nonpositive. The tangent inequality gives the claim. On acceptance the reciprocal squared gain is bounded by f(s+X). On rejection charge the square radius. Thus uniformly over the square

    paired risk <= (2/n)(1/s²+3/(m c⁴)) + (1/72)(2/(m c²)+exp(-30))
                < 146/1000000.

For passive comparison allow 100000 unknown shots, exact calibration, full temporal access, first-count feedback and adaptive settings across shots as in MA1. The same source tags are allowed because they are passive rail rotations. The radius is below 3/25. At e=4/5 the MA1 trace bound on this disk is 384236/1594043. Using the product cosine-squared prior and integration by parts from XC1 (prior trace 288 pi²), any such strategy has worst joint risk at least

    4 / (100000 times 384236/1594043 + 288 pi²) > 148/1000000.

This is a comparison of risk guarantees, not estimates of the actual minimax constants. The threshold 0.60 is sufficient. The argument does not equate it to a sharp loss threshold.

## PC3 · CONDITIONAL · A finite-response point

Retain the half-sine orbitals, taper, initialization, stable phase and isolated converter of SC1–3 at WT=100. Insert the same 0.8 upstream transmission as above. Choose the memory efficiency parameter eta=0.98, no additional loss after capture and independent symmetric readout flips of probability 0.005 per counter. A common fixed phase error is arbitrary. The fourth-order coefficient is the only parameter-dependent one, so

    |g| = [0.8 times 0.98 times (1-16/10000) times 0.99]² > 0.60.

With d=1-eta=0.02, the SC2 derivative estimates scale as d^(-1/2) before squaring. They imply ||U^(-1)R'||<460 W^(3/2), C<210000 W² and M<=4 log(50)<16. Hence peak ||b||²<=100 W and ||b'||<=960 W^(3/2). A pole at 20 W gives tau=1/(40 pi W), peak command below 18 sqrt(W) and integrated squared command below 31. These are sufficient budgets for this model. The paired rotation still assumes the SC3 controls. This budget does not include an implementation of the rail phase tag.

For the more restrictive SC3 realization with an initially empty register, a thermal background projected onto the orthogonal complement of the real rails and the phase error applied only to the first measured Majorana, the sign offset actually vanishes. The kernel K has real spectral columns in its adjoint by the even taper and real S. The residual register vacuum contraction has real matrix I-KK*, irrespective of a unitary basis of vacuum ports. The remaining input outside the rails is quasifree with real spectral covariance. On the three unrotated real legs all antisymmetric two-point functions vanish. The exterior four-point term therefore vanishes by Wick, and mixed two-signal terms also vanish because their distinct signal rails have scalar one-body density after uniform loss. This gives the zero-offset alternative of PC1 if the ideal symmetry is trusted. Independent symmetric bit errors preserve it.

## PC4 · NO-GO · Reference and extra ports

Without any known orientation standard, the corrected data identify only g z. Replacing z by i z and g by -i g gives the same histories on the square. At z=1/12 the two alternatives have squared separation 2/144, so worst squared risk is at least 1/288 by averaging. This concerns the two corrected sign streams. An additional independently known reference could remove the ambiguity.

The passive ceiling uses two resolved occupations. A total charge herald or a third count changes the experiment. Nor do the calculations provide a device-level certificate for |g| or for the absence of response drift. Next test how far the comparison survives when standards and signal are interleaved over a changing complex gain.
