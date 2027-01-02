# A thermal exclusion region for matched pulses

## Record check
[Design](DESIGN.md), [literature](bibliography/), [cold certificate](../phase-3021-parallel-transit/LAW.md), [units](../phase-3022-thermal-scale/LAW.md), [raw likelihood](../phase-3023-raw-likelihood/LAW.md). Route 3023-7 reopened by varying curvature and duration together. The two boxes and variance identity were chosen after exploratory estimates.

## SF3024A · CONDITIONAL · Family
Retain 3023A with positive variable curvature β and duration τ, matching packet width a=τ in moving coordinates. Rescale launch, encoding and exit as in 3021 with guides covering the translated packets. Retain the controlled static transit with its rescaled pulse, bath profile, spinless equilibrium, independent identical lines and all four classical clicks. Use identical settings across copies except for the original random labels. Keep the 100000-electron budget and known-channel signal comparator. Write r=β/τ and T for dimensionless temperature. Assume the same carrier cap and bath floor, measured from the same origins. Costs beyond the carrier can only narrow this design set.

## SF3024B · PROVED · Cold certificate forces a hot scale
Consider designs that would certify at least .181 gain by the specific positive-tag estimate in 3021C,E at zero temperature. This is a condition on a formula, even if additional requirements of that proof fail. Its prefactor is below .65 and .65(.527)²<.181. The tag must therefore exceed .527. Since twice the curvature error in that formula exceeds 5000r by substitution, necessity gives

    1260τ + 5000r < .046,
    r < 10⁻⁵,    β = τr < .046²/(4·1260·5000) < 8.4·10⁻¹¹.

The product bound follows by squaring the sum and subtracting the squared difference. By 3022B, T≥k_B(.030 K)/(4β·.100 eV)>72900 throughout. Even allowing β≤6·10⁻¹⁰ gives T>10000. In either box the equilibrium chemical potential is negative relative to the band bottom because the maximum occupation below is under one half. Thus a degenerate bath with nonnegative chemical potential cannot coexist with this cold certificate under the imposed dimensional prices.

## SF3024C · PROVED · Uniform recoil control
Use r≤10⁻⁵. For each row the entries after the temperature are upper bounds on occupation ν, square-root commutator norm s, local count m, first insertion f, √m denoted j and √ν denoted b.

| Minimum T | ν | s | m | f | j | b |
|---|---|---|---|---|---|---|
|10000|.020|.201|1.88|2.33|1.38|.142|
|72900|.0073|.074|.94|1.36|.97|.086|

Apply 3022B and 3023B with the row temperature, so s² need only dominate 200ν/√T and m dominate (.736+3.144s)². The second insertion costs at most f(m+2+3j). With h=3.144 the 3023C transit error is bounded by

    e=2r[24+32hf+8πhf+16h²f(m+2+3j)].

Launch costs 24r and encoder error c=48r. The free interval miss amplitude per line is at most 4·24r+c<.002, preserving the .248 probability factor of 3023D. The bounds require no small thermal perturbation of the zero-temperature state.

## SF3024D · PROVED · Exact bath variance
With the single-line notation of 3023C let y be free occupation, v=⟨A,EnB⟩, p=.01+.98y and x=|t|. The two raw interference amplitudes sum to t. Their squared norm weighted by inverse free probabilities is exactly

    |.01t+.98v|²/p + |.99t−.98v|²/(1−p)
      = x² + .98² |v−yt|²/[p(1−p)].

Cauchy gives |v|≤√y(b+e+24r). With this replacement and the triangle inequality the excess term is increasing in y because y/p, 1/(1−p) and (b+e+24r+√y x)² are nondecreasing. Evaluate at y=ν, replacing √ν by b in the numerator of |v|. Call this upper bound including x² S. This avoids combining a large rare amplitude with an independently minimized rare probability.

## SF3024E · PROVED · Disk risk
By 3023D the weighted two-line norm is at most W=1.005 S+.0015 since c(1+1/√.248)<.0015. The radial integration of 3023E and the direct estimator of 3022D give signal minimax risk divided by joint minimax risk at most

    (24+82500 W²)/(4(1+25000 d²)),    d=.707 max(0,x²−2c).

Use the largest r in the box throughout by monotonicity. This bound holds at fixed nuisance and for the shared nuisance set with the stated oracle.

## SF3024F · NUMERICAL · Continuum enclosure
The [exact replay](checks/control.py) uses 10000 cells on [0,1], right endpoints for W and left for d, with π rounded up in upper estimates. [Output](experiments/control.txt) gives ratios below 32.240 and 7.995 respectively. These are upper bounds only.

## SF3024G · NO-GO · Implication
No matched-width rescaling preserving the .181 cold guarantee restores 59 in this thermal raw experiment. The wider box excludes 59 even without that guarantee. The result leaves unequal width, higher recoil, different baths and other measurements unresolved. In particular it does not establish a universal ceiling or rule out an order-unity advantage. Next test whether the cold certificate itself constrains unmatched width strongly enough to control recoil.
