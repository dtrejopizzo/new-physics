# Thermal window and static clock distortion
## Record check
[Design](DESIGN.md), [GS comparison](bibliography/), [uniform schedule](../phase-2854-uniform-clock/LAW.md), [thermal source](../phase-2772-thermal-retention/LAW.md), [guard](../phase-2844-guard-clock/LAW.md), [paid risk](../phase-2848-coupled-slopes/LAW.md). Reopen 2854-7 with physical units and nonuniform timing. After a successful 6·10⁻⁸ trial increase the normalized skew allowance to ε=10⁻⁷. Illustrative budgets chosen after inspection.

## TC2855A · CONDITIONAL · Device
Keep UC2854 including its separate common translation. In addition move each knot of its rounded cubic table by at most εT with the same errors on all trials. Play the unchanged polynomial in each actual cell's fractional coordinate. Require sufficient guard space for this displacement. Hold the other controls fixed in normalized time. This models static clock distortion, not stochastic shot noise. Scale source bandwidth and energy as 1/T, the preparation above the sea as in TR2772, drift and slew as in GD2844B. Hold dimensionless loss, nuisance, routing and reset assumptions fixed. T is the central aperture only.

## TC2855B · PROVED · Warp bound
Let ψ carry nominal to actual normalized knots by linear interpolation, continuing by translations outside. Its derivative lies between 1±1280ε and its displacement is bounded by ε. For nominal command u extended by zero, actual u∘ψ⁻¹ has the same peak and slew at most the old slew divided by 1−1280ε. Integrate the norm difference by bounding it by the integral of |u'| between t and ψ⁻¹(t). For fixed integration point s, the contributing t lie between s and ψ(s), a set of length at most ε. Tonelli gives ε times total variation with no factor two. The derivative Bernstein triangle bound on each normalized cubic is the sum of the three adjacent control distances. Apply UC2854D including uncertain gain to this additional integral.

## TC2855C · NUMERICAL · Paid guarantee
The [replay](checks/control.py) tightens the pre-warp derivative test to 3515(1−1280ε) on every cubic. Variation below 145.818 gives [post-loss error](experiments/control.txt) below 364.235 ppm using unrounded intermediate bounds. CS2848 thus retains risk below .002021337 under A for 100000 trials. Earlier diagnostics refer to unwarped stages. No assumption of independent clock errors is made.

## TC2855D · PROVED · Dilation test
For temperature Θ>0, maximum instantaneous knot rate R, nominal pole cap B in cycles per second and required fixed absolute skew tolerance J, this timing and thermal certificate applies exactly when

    max{640/[R(1−1280ε)], 500/(2πB), J/ε} ≤ T ≤ C/Θ,
    C = .01 h/k_B.

Indeed adjacent opposite displacements attain the minimum interval for the full normalized error class, the nominal angular pole is 500/T, J must fit εT, and CS2848 assumes θ=k_B Θ T/h≤.01. This is an intersection of design specifications only. Hardware allowing only a smaller error class can use a different rate test. C lies between 4.799 and 4.800 times 10⁻¹³ K s by exact SI definitions.

## TC2855E · NO-GO · Direct playback
At 10 mK, T<48 ps. Even zero skew needs R>13⅓ trillion updates/s. The [2823 source](../phase-2823-command-clock/bibliography/) reports a 20 GS/s PRBS7 eye at 4 K (GS TeX line 210). Borrowing only that clock requires T≥32 ns and hence Θ<15 µK. This excludes direct one-knot-per-update uniform playback at 10 mK under the certificate. Neither the cited stage temperature nor its eye diagram measures the electron temperature or establishes cubic synthesis.

## TC2855F · NUMERICAL · Nonempty examples
At 10 mK, T=47 ps, R=14 trillion/s and B=1.7 THz pass with 4.7 attoseconds static skew tolerance. At 14 µK, T=32.01 ns, R=20 billion/s and B=2.5 GHz pass with 3.201 fs tolerance. The [check](experiments/control.txt) uses π>3.14. The 70.1T schedule repeated 100000 times takes 329.47 µs or 224.3901 ms respectively before measurement and reset. These examples price only the command channel and thermal scaling. The 23601-slot bank and separate guard controls remain assumptions.

## TC2855G · OPEN · Next physical gate
Test preloaded autonomous waveform generation with a slow external trigger. Include internal bandwidth, timing and passive storage costs. Merely buffering the table without a faster internal interpolator does not change E. No macroscopic or universal conclusion.
