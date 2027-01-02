# Thermal transfer over a full adaptive experiment
## Record check
[Design](DESIGN.md), [screen](bibliography/), [readout](../phase-2924-readout-budget/LAW.md), [transfer](../phase-2740-causal-memory/LAW.md). Reopen 2924-7 with a specified emission channel. Numerical drive choices are post-design.

## TE2925A · CONDITIONAL · Interface
Assume CM2740A in four synchronized lossless chiral lanes with calibrated common delay. Use disjoint retarded windows of duration T. Each starts with independent source preparations as in [2919](../phase-2919-finite-pair-risk/LAW.md) in four levels (pair enabled with fixed probability p in [.9,1], otherwise empty), fresh independent quasifree receiver levels of covariance λI, 0≤λ≤.001. Replace the projected single-line frame by these slots. Only the captured levels feed passive counting with vacuum helpers. No taps, emission remnants, bath access, loss flags or intertrial quantum storage. Keep the comparator's extra source information in [2923](../phase-2923-sequential-counts/LAW.md). Assume a single stationary gauge invariant free input sea per lane with ordinary frequency occupation 1/(1+exp(h_P ν/(k_B Θ))), k_B Θ≤h_P/T, including the sharp limit. Use positive exponential synthesis. This is a wide-band model with both frequency signs.

## TE2925B · PROVED · Emit
Set u=t/T, F=C sin^16(πu), C²=4^16/binom(32,16) by the constant Fourier coefficient. Let f=F exp(2πi512u)/√T, G=1−r∫₀ᵘ F², r=.8. For k=√r f/√G the homogeneous amplitude is √G. Variation of constants yields a(T)=√(1−r)a(0)−√r ψ_in(g), g=√(1−r) f/G, normalized by integrating (1/G)'. The input-output map preserves norm by differentiating the level intensity and subtracting output flux from input flux. Its initial-level column is (√(1−r),√r f). Taking the inner product with this column gives ψ_out(f)=√r a(0)+√(1−r)ψ_in(g). Since G varies, testing f alone misidentifies the noise.

## TE2925C · PROVED · Receive
Use c=.8, H=1−c+c∫₀ᵘ F² and k=−√c f/√H. The propagator from u to 1 is √H, so b(T)=√(1−c)b(0)+√c ψ_out(f). Both drives integrate to log 5 in squared norm by logarithmic differentiation. Since C<3, denominators squared ≥.2 and |G'|,|H'|≤7.2, peaks are ≤6/√T and slews ≤6(1024π+16π+18)/T^(3/2). The endpoints permit zero extension. These finite costs include a high carrier.

## TE2925D · PROVED · Vacuum comparison
With vacuum on g and equal detector efficiency q∈[25/32,1], the linear mode formula gives independent gauge invariant attenuation η=qrc∈[.5,.64] with offset h=q(1−c)λ≤.0002. Uniform vacuum loss commutes with passive rotations by rotating its vacuum auxiliaries. Moving loss backwards through each conditional subtree on surviving ports and adding it on fresh vacuum ports gives the same count law by induction. Thus RB2924 applies, retaining its redundant aperture allowance. The hard point η=.5, λ=0, p=.9 remains available. The unknown phase is still estimated.

## TE2925E · PROVED · Joint bath bound
Let D_n bound the supremum of derivative n of F/G. For n=0 through 16 use

    D_n = [3(16π)^n + r Σ_{j=1}^n binom(n,j) C² (32π)^(j−1) D_{n−j}]/(1−r).

Indeed differentiate G(F/G)=F and bound the exponential expansions of sine powers by the sum of absolute coefficients before combining terms. Endpoint zeros through derivative 15 give a square integrable weak derivative of order 16 after zero extension. Plancherel on the demodulated envelope bounds mass at ν≤64/T by (1−r)(D₁₆/(2π·448)^16)². Above that threshold occupation is ≤exp(−64). Sum these two bounds over 400000 orthogonal lane-window modes. Expected number dominates nonvacuum probability by the number spectrum. Projecting a purification onto vacuum and normalizing gives trace distance (half norm) at most the square root of this sum, also after tracing out the purification. No product approximation across windows occurs. All possible slots are indexed before feedback. By B–C only these bath modes enter, so contraction through the entire adaptive record applies even with early stopping.

## TE2925F · NUMERICAL · Residual separation
[Rational replay](checks/control.py) and [output](experiments/control.txt) use 3<π<22/7 and a positive partial sum for exp(64). Slew is below 20000/T^(3/2) and record TV below 10^−8. Project decisions to the radius .12 disk without increasing squared error. Each risk changes by at most .0576 times TV uniformly, hence also under infimum and supremum. At 100000 attempts and 290000 binary readings, the four-port procedure has risk below .000200525055 and the three-query-per-pair passive class has minimax risk above .000201122995. This small difference depends on the per-pair restriction.

## TE2925G · OPEN · Loading
Initial pair coherence and fresh resets remain inputs. Test bounded number-conserving preparation and imperfect replacement before interpreting the separation as a device prediction. This calculation establishes neither priority nor a general interaction witness.
