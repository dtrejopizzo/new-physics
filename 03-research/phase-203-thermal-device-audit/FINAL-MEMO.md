# CLOSED · Replacing the sufficient thermal design

## Record check

[Compact test](../phase-202-finite-slew-test/FINAL-MEMO.md), [counting](../phase-201-single-sea-test/FINAL-MEMO.md), [detuned loader](../phase-121-detuned-windows/FINAL-MEMO.md), [experimental source](bibliography/). Route 202-1 reopens with physical units. Priority OPEN.

## TDA1 · CITED · An instrument comparison

Waldie et al. (2015 preprint 1503.07140, [GS record](bibliography/), TeX lines 113 and 149) report operation at 300 mK with a 12 GS/s waveform generator of 5 GHz analog bandwidth and a 12 GHz bias tee. The sampling period was about 83 ps. This is a pump and barrier experiment. Neither a calibrated temperature of our input electrons nor a transfer function of our couplers follows from those figures.

## TDA2 · PROVED · Scale mismatch

For a hypothetical electron temperature Θ=0.300 K, FST2's sufficient B≥3000 requires W≤h/(2π·3000 k_B Θ)<8.5 fs, taking h=6.62607015 × 10^(−34) J s and k_B=1.380649 × 10^(−23) J/K in SI. The FST1 specified pole in cycles per second then exceeds 18 PHz by the [check](checks/device.py). Even 17W is shorter than one quoted generator sample. This rules out direct identification of that particular pole and waveform schedule with the reported controls. It is not a universal detector speed requirement.

## TDA3 · CONDITIONAL · A different loading task with the same diagnostic

Replace the two inputs to the B register by DTW1 on one line, one window each of duration T=1 ns. Use the negative-frequency row as logical zero and the positive-frequency row as logical one. For each level take the indicated static offset of magnitude h times 40 GHz relative to the Fermi edge, with opposite signs, in the convention of DTW1. Drive a single pole with time constant T/(4 log 2) using the two holds 8 then −2 in dimensionless command units. Each level starts in an independent gauge-invariant quasifree state. The first level remains isolated during the second capture. Under the exact Markov model, four half-nanosecond holds cover a pair, the pole is below 443 MHz, and the peak tunneling rate is 36 per ns. Negative command brakes the coupling. These scales are distinct from the detunings. Six quoted generator samples fit each hold. A sampling comparison does not implement an ideal hold or establish the drive-to-tunnel map.

At temperatures through 300 mK the [DTW check](../phase-121-detuned-windows/checks/) bounds each wrong incoming occupation contribution by 0.0086 and initial-level intensity by 0.000005. Thus the per-mode defect probability is below 0.008605. The two-window modes need not be a compressed covariance eigenbasis. They are orthogonal by disjoint support, and the reduced memory over all trials is still quasifree before the gates. Tuning both isolated levels to degeneracy before the first Hadamard introduces at most input occupation phases if there is no residual mixing. Such phases preserve the diagonal ideal moment comparisons of SST1 and FST3, even if unknown. They need not be removed by a fast coherent π pulse. This requires charge preservation and isolation throughout the ramp.

Use the same local gate and 10000-trial score, now with equal analyzer transmission 0.96 and charge angle within 0.01 radian of π. SST2 bounds the chance of more than 250 defects of either kind by 2(1+0.008605)^10000/2^250. On the good strings at least 9500 pairs have the intended B occupation, giving ideal conditional mean above 0.61899. FST3 with λ=0.045 retains the exponential penalty for the imperfect gate and the square-root cross term for coherent strings. The [receipt](experiments/device.txt) gives miss probability below 0.000041 at cutoff 0.55. The SCTEST3 null calculation at deviation 0.05 and 10000 trials still gives false issue below 0.000004. The active loading time alone is 20 microseconds before ramps, gate, analysis and reset.

The replacement obtains a near-filled and a near-empty register by energy selection. It does not reproduce the original compact packet pair or measure pre-existing sea nonlocality. The charge gate generates the tested correlations. The comparison leaves the ±40 GHz electronic range, maximum tunnel rate, command errors, storage losses, charge gate, analyzer efficiencies, localization and causal separation unverified. Next test how far the scale mismatch can be reduced without changing the packet pair.
