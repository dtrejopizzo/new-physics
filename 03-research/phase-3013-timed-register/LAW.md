# Timing and differential diffusion

## Record check
[Design](DESIGN.md), [screen](bibliography/), [3012](../phase-3012-rail-compression/LAW.md) and [3011](../phase-3011-reference-drift/LAW.md). Reopen 3012-7 with bounded timed interactions. Retain all failures.

## TR3013A · CONDITIONAL · Schedule
Use exact 3012 folds. For each commuting layer allow independent signed rates g_i with |g_i|≤G and sum g_i²≤P². This is an amplitude budget. Electrical power needs a device conversion. Pad each fold to h seconds including all passive and counting operations (budget b seconds per fold, including final readout overhead). Use a first interval for register initialization. Model noise by kicks after prefix t=1,…,M before the next fold or final Fourier transform. At each boundary apply a common angle to the register count plus remaining bit count, and an independent excess angle to the register count alone. These centered Gaussian angles have variances 2D_c h and 2D_r h, independent across steps and of source, loss flags and graph. No other drift. This is discrete diffusion in the count basis. Continuous noise during noncommuting transforms is outside this contract.

## TR3013B · PROVED · Layer times
For fixed target phases α_i represented by shortest signed angles, minimum rectangular layer time is max(||α||∞/G,||α||₂/P). Each integrated component must have at least its shortest magnitude. Integrating the two norm bounds proves necessity, and constant rates α_i/time attain it for nonzero layers. No rise-time constraint here.

In units of π the shift distances are min(k,512−k)/256 for k=0,…,511. Their sum is (256+2 sum_{k=1}^{255} k)/256=256, correcting the failed 128 check of 3012C. Their sum of squares is 43691/256. Thus at P=G a shift takes less than 14π/G in parallel versus 256π/G serially in this compilation. Rotation phases 2θ_j have norm at most √500 π<23π. Hence h=b+37π/G suffices at P=G and h=b+2π/G at P≥√500 G. Counts and control selectivity remain as in 3012. No optimization across other compilations is implied.

## TR3013C · PROVED · Exact harmonic kernel
For fixed flags and erased string consider adjacent survivor weights j,j+1, 0≤j<M. Let U,V be independent uniform bit strings of length M with these respective weights and write U_t,V_t for their prefix counts. The ideal contribution to the first harmonic is multiplied by

    exp(−M D_c h) E exp(−D_r h sum_t (V_t−U_t)²).

Indeed for any input string of weight j, the accepted fold amplitude without phases is the product of square roots of prefix fractions for the arriving bit. The squared product telescopes to j!(M−j)!/M!, including the trivial first step. Multiplying by the input Dicke coefficient gives exactly uniform string mass. Kicks only add phases along these accepted paths. The common charge stays j and the register charge is U_t. Fourier adjacency multiplies two independent string sums, one conjugated. Gaussian averaging gives the displayed factor by 3011C. This uses unnormalized accepted amplitudes because failures have zero harmonic. M=0 contributes zero. Every factor is real and independent of the signal angle.

## TR3013D · PROVED · Uniform penalty
For weight j the bit mean is p=j/M. Exchangeability and fixed total give covariance −p(1−p)/(M−1) between distinct bits by expanding total variance. Thus prefix variance is t(M−t)p(1−p)/(M−1) for M>1. The difference of prefix means is t/M. Summing both variances and squared mean differences gives

    E sum_t (V_t−U_t)²
    = (j(M−j)+(j+1)(M−j−1))(M+1)/(6M)
      + (M+1)(2M+1)/(6M)
    ≤ C(M)=M(M+1)/12+(M+1)(2M+1)/(6M).

For M=1 the left side is one directly. C increases on positive integers by expansion. Jensen and nonnegative signal weights give a global score multiplier at least exp(−500D_c h−21042.167D_r h). This bounds the first harmonic, without replacing differential noise by common phase noise.

## TR3013E · NUMERICAL · Nominal comparison
[Replay](checks/control.py) enumerates every adjacent pair through M=9 and checks monotonicity to 500. With five percent independent loss and P=G, insert h=b+37π/G. If D_c h≤10⁻⁸ and D_r h≤6×10⁻¹⁰, [output](experiments/control.txt) gives nominal disk risk below .001601112 using exp(−x)≥1−x in 3012E. With D_c=0, D_r h≤9×10⁻¹⁰ also suffices. These post-design budgets assume ideal mixing and no additional storage. They are dimensionless sufficient conditions, not measured rates.

## TR3013F · NO-GO · Common drift substitution
For M=2,j=0 the differential exponent multiplier averages exp(−x) and exp(−2x) equally for x=D_r h. Common noise alone with the same rate gives exp(−2x), strictly different for x>0. At M=10,j=4 the differential exponent has mean coefficient 49×11/60+231/60>10, so differentiation at zero reverses the ordering for small positive x. Neither substitution direction is uniformly conservative.

## TR3013G · OPEN · Hardware
Remove the boundary-kick assumption by propagating time-dependent noise through the driven shift and rotation layers. Include slew and passive-network times. The result does not establish a physically available control rate.
