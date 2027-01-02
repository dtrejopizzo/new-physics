# Soft opening under a slow pole
## Record check
[Screen](bibliography/), [2821](../phase-2821-slow-gate/LAW.md), [2820](../phase-2820-exterior-ramps/LAW.md), [2817](../phase-2817-pole-leakage/LAW.md). Reopen 2821-7. Choices after inspection: S=80, e=.042, h=.003 gave an insufficient 6.825 ppm upper bound. S=100, e=.034 passed even at zero delay (6.457 ppm). Test a slower command below. All claims use dimensionless time.

## SO2822A · CONDITIONAL · Experiment
Keep SG2821A at γ=1/4 except shift the entire nominal opening right by h=.0045, leaving the closing ramp starting at one. Use ER2820B slopes S=90 and rounding e=.038 on both ramps. Thus w=173/2250, Se<b and the peak and slope bounds are 26 and 12960/19. On [0,1] the nominal port is F=b−c(h−t)₊² with c=S/(2e). Retain both guards, drive uncertainty, pilot costs and gate mismatch 0≤ρ≤δ=10⁻⁵. No dead interval is discarded.

## SO2822B · PROVED · Exposure
The opening remains monotone so actual prehistory action is at most

    J=J_full−b²h+2bc h³/3−c² h⁵/5

by removing the last quadratic segment from ER2820B. The actual C obeys 0≤F−C≤bδ W where W=exp(−(t−h)₊/g), g=γ(1+δ), by the causal mixture and exponential relaxation. On the aperture the damping deviation (b²−C²)/2 is bounded by b c(h−t)₊²+b²δW. Its integral is at most bc h³/3+b²δ(h+g).

## SO2822C · PROVED · Propagation
For a unit bright launch let m=D+10⁻⁸ and u=m+bc h³/3+b²δ(h+g), with integrated drive error D of SG2821C. Compare the actual forward state with PL2817's nominal forward polynomial. Its pointwise discrepancy is at most u by contraction, B and the nominal residual (below 10⁻⁸ by integrating the replayed residual on the unit interval). For the backward dark transfer with perturbed internal drive but port b the bright column differs from trial q by at most m as in SG2821C. Duhamel with that backward transfer and the actual forward trajectory bounds the extra dark amplitude from damping. On forward cell i of M=128 use bounds r_i on ||q|| and x_i on the nominal polynomial bright modulus. The exponential part costs at most

    L=b²δ Σ_i (r_i+m)(x_i+u) W(i/M)/M.

The [replay](checks/control.py) uses degree-19 Bernstein control norms for r_i by convexity, sums of coefficient moduli for x_i on local [0,1], and the reciprocal degree-eight positive Taylor sum for an upper bound on W. Since u<.009 and nominal endpoint norm is below .011 (bright below .010938 and dark below 10⁻⁹), use .020U for post-window drift of this column, with U from ER2820C.

## SO2822D · PROVED · Interior cost
On the first cell reverse the local q polynomial by binomial expansion to obtain ||q||≤R(t)=Σ a_j(Mt)^j with a_j the upward-rounded vector coefficient norms. Since h<1/M, the remaining dark cost is bounded by

    H=bc ∫₀ʰ (R+m)(h−t)² dt.

Here the actual bright modulus is at most one. The direct field error for the nominal quadratic strip is at most E_s=c√(∫₀ʰ R²(h−t)⁴ dt). All moments use ∫₀ʰ (Mt)^j(h−t)^k dt = h^(k+1)(Mh)^j j! k!/(j+k+1)! by repeated integration by parts. For the two-row transfer, PS2819D therefore gives

    2·10⁻⁹+1.08D+E_s+H+.4[bδ√(h+g/2)+b²δ(h+g)].

Indeed the trial damping residual uses q alone, covered by H, and the remaining terms use the L² and L¹ integrals of W. Trial bright columns vanish on guards.

## SO2822E · NUMERICAL · Guard
Using ER2820C–E constants the squared guard norm is at most

    (8.441·10⁻⁶+E+.020U+L+H)²(1−exp(−J))+P².

The post impulse estimate P still uses only C≤b. With degree-13 lower Taylor bound for exp(−J), [output](experiments/control.txt) gives L below 3.855 ppm, H below .041 ppm and guard below 6.361 ppm. The same envelope with h=0 gives 6.757 ppm rounded up. That control is inconclusive. This is a comparison of sufficient bounds only.

## SO2822F · NUMERICAL · Risk
Substitution of D's response bound into the SG2821F computation gives endpoint variation below .000173804 and squared risk below .002019327 after drift. The unchanged internal controls and static error box are essential.

## SO2822G · CONDITIONAL · Interpretation
At T=2 ps the gate finishes opening 9 fs into the window with 76 fs slope transitions. The command Lipschitz certificate falls from 2358 to less than 683, a reduction exceeding 71 percent. This comparison does not establish minimal slew, necessity of overlap or a measured bandwidth. The internal controls still have time constant T/96. OPEN — can a common scaling of the aperture and physical temperature satisfy both the internal pole and thermal constraints at fixed shot count?
