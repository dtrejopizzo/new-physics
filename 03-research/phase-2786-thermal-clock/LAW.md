# A thermal clock bound on isolated readout
## Record check
[Source](bibliography/), [exchange](../phase-2785-early-exchange/LAW.md), [guard](../phase-2783-guard-clock/LAW.md), [risk](../phase-2778-paid-visibility/LAW.md), [temperature](../phase-2772-thermal-retention/LAW.md). Reopen 2785-7. The information bound was added after identifying a clock conflict.

## TC2786A · CONDITIONAL · Proxy
MacQuarrie et al. report t_c/h of 9.2 and 5 GHz in a Hamiltonian with off-diagonal t_c, generator rise time 40 ps and right dot electron temperature 228±7 mK. Model a hypothetical line at Θ≥221 mK and a bright-to-memory block of operator norm ≤h f, f=9.2 GHz, taking the faster coefficient even for both slots. Separately test a minimum ramp duration of 40 ps. These are proxy assumptions, not device limits or a confidence interval. Detuning control is not hopping modulation. The line need not share the dot temperature.

## TC2786B · NO-GO · Dilation
With θ=k_B Θ T/h≤.01 one needs T≤2.172 ps. EE2785 nominal peak requires f≥200/T, hence T≥21.739 ns, while ramp T/800≥40 ps requires T≥32 ns and thus Θ<15 µK. Even granting a rescaled incident spectrum and all other controls, the proxy has no compatible dilation. A fixed physical band would require rechecking the source.

## TC2786C · PROVED · Arbitrary passive loading
Grant arbitrary time-dependent passive number-preserving single-particle dynamics on bright slots and two initially empty memory slots, with no direct memory port. Only memory is retained. End loading by 1.001T from first access, including any post-capture transfer. For any normalized incident waveform passivity bounds the bright amplitude by one throughout. Variation of constants in the memory equation with its own contractive homogeneous propagator bounds final norm by m=min(1,2π f·1.001T). Hence the capture map R has operator norm ≤m, here below .127. This holds even with unlimited slew and arbitrary internal rotations.

## TC2786D · PROVED · Endpoint distance
Use GC2783's continuous affine source and independent trials, with only the common success flag as side information. On success the two endpoint states are gauge-invariant quasifree. Their one-body covariance difference on the extended line has norm ≤.112 by GC2783C (.11134 plus r, checked below). Write A,B for memory covariances. Both are bounded by m²I and ||A−B||₁≤2m²·.112 by compression. Along their segment the derivative of determinant is trace pairing with the adjugate of norm ≤m². Thus |δ|=|det A−det B|≤m²||A−B||₁. In the vacuum, single and double sectors the state differences are −tr(A−B)+δ, A−B−δI and δ, up to basis convention. Their half trace norm is ≤(1+2m²)||A−B||₁. Use the looser D=2m²·.112(1+4m²). A common failed branch cannot increase this distance.

## TC2786E · PROVED · Information ceiling
For any measurement let a,b be the endpoint probabilities with respect to their sum. At mixture coordinate y, the Fisher integrand is (a−b)²/[2(a+b+y(a−b))] ≤ |a−b|/[2(1−|y|)]. Thus information is ≤D/(1−|y|). This also bounds symmetric logarithmic derivative information by measuring its eigenbasis at that point (the mixture has constant support in the interior). On the PV2778E nuisance path |y|≤.78 and |dy/dx|=.4. Independent fresh preparations, classical adaptive commands and collective retained readout obey the same additive information bound by PV2778E. Its cosine-squared prior yields minimax squared error at least

    1 / (16000 D/.22 + π²/.35²).

This prices unknown calibration even if all 100000 attempts carry information. It excludes coherent feedback into future preparations.

## TC2786F · NUMERICAL · Separation
[Exact SI arithmetic](checks/control.py) gives [risk above .002775](experiments/control.txt), excluding the .002035 target throughout this proxy even without the rise-time constraint. The calculation uses h and k_B in SI and bounds exp(5)>100 by its positive series. The risk threshold is the earlier design target, not an assertion that the comparator attains its lower bound.

## TC2786G · OPEN · Bypass
The clock bound disappears if bright registers can be read directly or transferred after line isolation outside the charged window. It does not cover a redesigned hotter source. Next test delayed readout with the bright coupling tail charged as actual field access, including the comparator and reset clock. No universal thermodynamic ceiling follows.
