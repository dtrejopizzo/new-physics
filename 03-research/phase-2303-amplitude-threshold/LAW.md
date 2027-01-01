# Coarse digital control by signed replica interference

## Record check
[2302 C–E](../phase-2302-clock-threshold/LAW.md) charged six fractional logarithms in the sufficient design. [2301](../phase-2301-digital-slew/LAW.md) supplies the statistical converse. [Screen](bibliography/) remains preliminary. Integer strength factors and shared random thresholds are analytical design choices.

## AT2303A · CONDITIONAL · Hardware convention
Keep 2302A with J=n^(1/10), L=ceil(J), n matched blocks including every setting, fixed positive slew ceiling S in aperture units, and one fixed absolute DAC range [−V,V] per quadrature, V>0. Codes are multiples of Δ including zero, with exact piecewise linear interpolation and zero endpoint codes. Require a fixed-range uniform device, so bit depth per real channel is log₂(1/Δ)+O_V(1). No unknown analog miscalibration, channel noise or saturation beyond this contract. The source class, independent sea backgrounds and loss assumptions are unchanged.

## AT2303B · PROVED · Resolution threshold
For sufficiently small constant c>0, Δ=c/L attains the sharp n^(−1/10) risk. Conversely Δ>S/L leaves no nonzero drive: by induction from the initial zero the next code must be at distance at most S/L, while distinct complex codes are at least Δ apart. Both records then have the same law for any two inputs. For example take the fixed separated pair of 2300E at m=1. The triangle inequality gives a constant lower risk bound. Thus the minimum fixed-range uniform word length at this clock is

    (log₂ n)/10 + O(1)

per real quadrature, up to integer rounding. The exact threshold constant is not determined. The same leading lower bound follows at any common uniform clock attaining the power by 2302G. Finer hardware can use a sublattice of comparable spacing.

## AT2303C · NO-GO · Direct stochastic rounding
A real target halfway between 0 and Δ rounded fairly to those codes has mean Δ/2 but mean square Δ²/2 instead of Δ²/4. Hence replacing vectors by unbiased rounded vectors does not by itself preserve outer products, even before the nonlinear survival factor.

## AT2303D · PROVED · A finite random command
Use 2302's strip allocation with R=J i^(−3/4) and the same local fourth-root polarization setting w (a sum of two grid probes). Let z=γ w/R on each rail with sufficiently small fixed γ. For each nodal real component z_l use its floor code k=floor(z_l/Δ) and fractional part θ. Choose code k+1 with probability θ rounded to the nearest multiple of 2^−b, b=ceil(6 log₂ L), otherwise k. Equivalently precompute z_l on the subgrid Δ·2^−b and use its fractional code. An additional subgrid unit of precomputation error is harmless. Use a single uniform b-bit threshold shared across all nodes and quadratures of one replica. Set exact zeros at endpoints. With piecewise linear interpolation the resulting vector X satisfies

    ||X−z||∞ ≤ CΔ,     ||E X−z||∞ ≤ CΔ L^−6.

Use an independent replica Y and a fair independent sign σ. Use independent seeds and signs across rails and fresh ones across matched blocks. Command the conjugate of k(X+σY), now k=1,2,3 a strength multiplier. Replay exactly the same command for the blank. These are legal lattice values. Each row before attenuation has sup norm O(1/R), since R≤L. Its slope is bounded by Cγ+C LΔ, using the nodal difference and the ideal slope bound of 2302C. Taking γ then c sufficiently small ensures the required slew, peak, range and action ceilings for every realization. Constants may depend on hardware ceilings. No averaging of an illegal command is required.

## AT2303E · PROVED · Remove both biases
For fixed realizations write W=X+σY. The identity

    E[(σ/2) |W><W|] = |E X><E X|

follows by expanding, averaging the sign, then factoring the two cross terms by replica independence. Within-replica dependence across nodes is immaterial. Both replicas enter one physical drive, not two electron copies. Multiplying the two-rail matched product by σ₁σ₂/4 implements this identity independently in each rail once attenuation has been removed.

Precisely, divide the product also by η² k⁴(γ/R)⁴. Conditional on commands the signal mean before the sign weight is the quadratic form from 2302D on the normalized probes W R/γ attenuated by exp(−s H), where s=k² and H(t)=∫_t^1 |W|²/2. The normalized probes are uniformly bounded and H=O(R^−2). Hence the third derivative in s is O(R^−6) through s=9. Combine the three strength means at 1,4,9 with respective weights 3/2,−3/5,1/10. Their moments through degree two are 1,0,0. Taylor gives the zero-strength mean up to O(R^−6). Independent samples at each strength are valid because the pre-multiplier distribution is identical, and the matched means are background independent. The sign identity now yields the desired polarized entry up to O(R^−6+R Δ L^−6), by telescoping the four normalized mean vectors. Apply the original finite polarization sum. No signal-free infinitesimal limit is sampled.

## AT2303F · PROVED · Risk and communication
The conditional second moment of the unscaled matched product is O(R^−4) by 2301D uniformly over the random commands. Thus unconditional standard error after scaling and averaging m blocks is O(R²/√m), including command randomness. This uses fresh randomness and independent preparations, or centered conditional increments with the same mean. Splitting the original budget three ways costs only a constant. The bias in E is within 2302E's bound, so its summation and positive normalization give O(1/J). The 2301 Haar lower bound still applies to these randomized local settings.

A direct implementation needs four independent b-bit thresholds and two signs per matched block, beyond deterministic settings. Given the initial zero each real code increment has magnitude at most floor(S/(LΔ))=floor(S/c) in lattice units. Thus constant-size signed increments suffice for streaming, with a local accumulator of order log L bits. The full-scale lower bound in B concerns output resolution, not bits transmitted per tick. Precomputed tables and exact analog interpolation remain resources.

## AT2303G · NUMERICAL · Exact controls
The [control](checks/control.py) enumerates a small two-coordinate signed interference experiment with shared thresholds, negative values and dependent rounding errors. It also checks extrapolation moments and failure of replica reuse. It does not calibrate a physical DAC.

## AT2303H · OPEN · Next distinction
Can a shrinking full-scale range and a genuinely fixed number of voltage levels retain the power? The first-step obstruction is then silent if Δ is small enough. Reduced capture probability still has to be paid. A constant-size increment alphabet with an accumulator does not answer this question.
