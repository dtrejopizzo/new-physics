> **Correction 2027-01-01** · [Physical derivative audit](../phase-2791-priced-response/LAW.md). RETRACTED original control certificates in 2782B, 2782C, 2782D, 2782F. Historical text below. Use the revised assumptions in PC2791B–C.

# Continuous command with uncertain pole and charged exterior capture
## Record check
[Screen](bibliography/), [transfer](../phase-2781-transfer-budget/LAW.md), [source](../phase-2777-source-geometry/LAW.md), [closure](../phase-205-braked-loading/FINAL-MEMO.md). Reopen 2781-6 with finite endpoint transitions. Numerical budgets were chosen after analytic sensitivity estimates.

## PT2782A · CONDITIONAL · Interface
Keep TB2781 including independent fresh inputs, θ≤.01, worst wrong-port probability .002, zero internal Hamiltonian and 39600 target, 50400 pilot and 10000 off attempts. Time is normalized by T. A first-order actuator starts at zero, with common fixed pole τ satisfying |τ−τ₀|≤.000004 for τ₀=.02. Its constant pilot gain differs from one by at most .00005 and target gain differs from the pilot gain by at most .00002. Use a common final read time 1+g for any finite g≥0 on independent lines. No feedthrough or signal reset within a trial. Only the output at read time is scored. For g=0 the aperture matches the original oracle exactly. For g>0 the risk upper remains valid but an oracle enlarged to the guard interval requires a separate comparison.

## PT2782B · PROVED · Switch smoothing
Let B be the original CP2770C complex coupling for SG2777. We have ||B||≤√12 and ||B'||≤40+3.5³/2<61.5. On the two end strips of length h=.0016, ||B||≤62h<.1 so ||B'||≤40+.1³/2<41. In the first strip replace t by

    φ(t)=t−t(1−t/h)^4.

Use the reflected version at the far end and identity elsewhere. For u=t/h, φ'=1−(1−u)³(1−5u) ranges from zero to 1+.6³ (maximum at u=.4), and |φ''|≤8/h. Each strip maps into itself. The warped pulse C=B∘φ has zero endpoint derivative and ||C'||≤61.5. Extend by zero. Integrating the squared displacement on both strips gives

    ||C−B||₂² ≤ 41²·4h³/990 < .00017².

Indeed the unit integral of u²(1−u)^8 is 2/990.

## PT2782C · PROVED · Drive bounds
Use u=C+τ₀C' as the drive. It vanishes continuously at the endpoints with peak ≤4.74. For the nominal capture row R, ||V^{-1}R'||≤40 and ||V^{-1}||≤√5 by CP2770C and SG2777D. The degree 23 row has derivative Bernstein coefficients after four subdivisions bounded by √(η·389) from the SG2777 certificate. Differencing once more gives ||V^{-1}R''||≤2·22·16·40≤2·22²·40. Differentiating B'=V^{-1}R'−B||B||²/2 and using V'=VBB*/2 bounds ||B''|| by 2·22²·40+6·40+18·62<41000. Hence the drive is Lipschitz with derivative bounded by 62+.02(1.22²·41000+41·8/h)<6000. This is a finite derivative cap, not compact spectral support.

## PT2782D · PROVED · Uncertain pole
Let Kτ be convolution by the causal normalized exponential of time constant τ. The unit-gain delivered pulse is

    D=Kτ u=C+(τ₀−τ)Kτ C'=(τ₀/τ)C+(1−τ₀/τ)Kτ C.

The first form gives ||D−C||₂≤62|τ₀−τ| over the full time axis. The second bounds both peak and slew by the nominal warped bounds times 2τ₀/(τ₀−.000004)−1. Even including gain these stay below 3.5 and 62. By the determinant action ||B||₂<1.8. Apply TB2781B to zero-extended nominal and delivered pulses on the entire read interval. The pilot capture error in Hilbert–Schmidt norm is ≤.0011 and target-to-pilot difference ≤.0001, including propagation after switch-off. The residual delivered amplitude at 1 is bounded by 1.00007·62·.000004 and decays exponentially. Since the remaining propagator contracts, the portion of the capture row supported after 1 has Hilbert–Schmidt norm below .000026 by integrating its squared exponential. No exact robust terminal cancellation is assumed.

## PT2782E · PROVED · Exterior correction
TB2781C's second moment and target bias estimates use only contraction and the nominal endpoint traces, so hold on the extended space. Its contrast estimate needs repair: .112 bounds the compression to the nominal aperture only. Split pilot error into interior and exterior columns. With e=.0011 and exterior bound l=.000026, the interior contribution costs at most .112(1.8e+e²). The full contrast of two positive contractions has norm ≤1. Expanding cross and exterior terms costs at most (1.8+2e)l+l² in signed slope since half the signed output matrix has trace norm one and nominal row norm √.8<.9. Thus use b=.04835·.996−.112(1.8e+e²)−(1.8+2e)l−l² in the clipped estimator.

## PT2782F · NUMERICAL · Simultaneous box
The [rational control](checks/control.py) gives [risk](experiments/control.txt) below .002026, preserving separation from the original .002044 comparator floor. For T=100 ps the endpoint strips last .16 ps and the assumed 2 ps pole tolerance is ±.4 fs. Gain deviations are 50 ppm and 20 ppm respectively. These are sufficient assumptions, not measured tolerances or necessary minima. At g=0 an ideal instantaneous sample is required. Independent trials exclude contamination of the next pulse by the residual.

## PT2782G · OPEN · Equal clock
The result does not price a storage readout swap, reset or repeated use of a single channel. Increasing the comparator aperture changes its contrast span. Next bound the matched oracle with a guard, or construct finite isolation before the end of the original window. An arbitrarily precise pole specification is not evidence of hardware realism.
