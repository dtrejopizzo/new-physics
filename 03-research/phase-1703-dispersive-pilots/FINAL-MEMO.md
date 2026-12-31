# CLOSED · Spectral phase and the two-return minimax law
## Record check
[Screen](bibliography/). Reopen [1702 D](../phase-1702-linked-moments/FINAL-MEMO.md) with dispersive transport. The extremal phase profile and variance refinement were selected during analysis. The range-only variance estimate failed the factor-four test. Priority OPEN.

## DP1703A · CONDITIONAL · Continuum experiment
Use the independent two-rail disk experiment of [1699 A](../phase-1699-sea-calibration/FINAL-MEMO.md), with signal capture p∈[a,3/4], a=1/2, and optional blanks of [1700 A](../phase-1700-drift-radius/FINAL-MEMO.md) with δ=1/10. Use the finite gate g and normalized positive-band projection f of 1698 A with band mass β≥15/16. Attenuation p/β makes the undistorted power p. For pilot length j the same spectral phase multiplier exp(iφ(ω)) acts j times on f, identically on both rails after nominal delay correction. The normalized spectral weight ν is |ĝ|² on the band divided by β. The gate overlap squared after attenuation is
    z_j=p R_j,   R_j=|∫exp(ijφ) dν|².
This follows by inner product with g. The multiplier is unitary on the band. Exact temporal locality or a causal hardware realization of an arbitrary profile is not assumed.

Within each pilot, the phase profile and dephasing parameter λ∈[l,1], l=3/4, are fixed and may be correlated. Their joint law is shared by lengths and refreshed independently each trial. Use the conditional sign channel of 1702 A. The observed pilot spin is v_j=p E[λ^j R_j]. Residual modes are symmetric as in 1699, with otherwise free word probabilities per setting independent of the injected electron. Only the captured pair is retained. This adversarial preparation class allows residual preparation in the orthogonal mode of each realized compression. At fixed setting even the word probabilities can be chosen independent of the realized profile in the lower bounds below. It does not require a single stationary background covariance across settings.

## DP1703B · PROVED · Sharp return range
Assume |φ|≤α after subtracting a common phase, 0≤α<π/2, S=sin²α≤1/50. Set s=1−R₁. Then 0≤s≤S by taking real parts. For independent frequencies from ν the identity 1−R_j=E[1−cos(j(φ−φ′))] gives 1−R₂≥4(1−S)s by the double-angle formula. Conversely, for Z=exp(iφ), |E Z²−(E Z)²|≤E|Z−E Z|²=s, giving R₂≥(1−2s)².

For every realization write W=(1+l)λ R₁−λ² R₂. Then
    l ≤ W ≤ M=(1+l)²(1−S)²/[4(1−2S)²].
Indeed W≥(1+l)λ−λ²+sλ[4(1−S)λ−(1+l)]≥l by concavity of the first two terms and nonnegativity of the bracket. For the upper bound maximize (1+l)λ(1−s)−λ²(1−2s)² over real λ by completing the square. The maximum increases with s. Equality occurs for equal ν mass at phases ±α and λ*= (1+l)(1−S)/[2(1−2S)²], between l and one by monotonicity and endpoint substitution. The band can be bisected since ν is nonatomic. Zero phase at either endpoint λ=l,1 attains the minimum.

## DP1703C · PROVED · Exact asymptotic risk
For lengths one and two, the limiting minimax squared disk risk equals
    [(M−l)/(2M)]².
Indeed (1+l)v₁−v₂ lies between lp and Mp. The clipped midpoint estimator of [1701 A](../phase-1701-pilot-envelope/FINAL-MEMO.md) therefore has population error norm at most (1−l/M)/2. Its empirical version converges uniformly in mean square by the same Lipschitz estimate and independent bounded sign means.

For sharpness take signal captures a and B=aM/l≤2/3 with target vectors (1,0),(a/B,0). In the low world use the maximizing pilot of B. In the high world use zero phase with probabilities 1/(1+l), l/(1+l) on λ=l,1. The first spins match since aλ*(1−S)=B·2l/(1+l). The linear combinations also match, aM=Bl, hence so do second spins.

To check the complete states, for any conditional capture z≤3/4 choose residual h=1/2 and c=1/2−(3/4−z)/[2(1−z)²]. This is admissible since z+(1−z)²≥3/4. It yields mean charge one and single probability 3/4. For random z at a given length one can instead use the constant c obtained by replacing the numerator and denominator of the fraction by their expectations separately. This matches averaged charges, and spin is unaffected. Apply also to signal. Blank states match by 1700 B with gap B−a≤1/6: its blank construction only uses h and the two captures. Thus the entire states agree by 1699 A. Induction over adaptive choices gives the midpoint lower bound at every sample size. At S=0 the risk reduces to 1/98² as in 1702.

## DP1703D · NO-GO · Unrestricted phase can erase every length advantage
Keep the same captures range and blank model. Take a and B=2/3, same target construction, and λ=1. The low world has zero phase. The high world has zero phase with probability a/B and otherwise a profile uniform modulo 2π under ν (use 2π times the continuous cumulative spectral mass). Its return vanishes for every positive integer length by Fourier integration. All pilot spins therefore equal a in both worlds, with the same full-state matching as C. Even an arbitrary menu of positive lengths has risk at least 1/64. The blank estimator of 1700 attains that limit. This uses fluctuating profiles, not a claim about a fixed quadratic dispersion.

## DP1703E · NUMERICAL · Finite comparison
At S=.01 take 40000 split-axis signal uses, 38000 first and 22000 second pilots (82000 pilot passes). Use the clipped estimate of 1702 C with coefficients k(1+l),−k where k=2/(M+l), and relative bias at most (M−l)/(M+l). The variance of a single scaled pilot sign is exactly 16/9−v_j². Use v₁≥al(1−S), v₂≥al²(1−2S)² in the independent variance sum. The range-only bound rounds up to .003915. The refined risk bound rounds up to .003816, below one quarter of 1/64. Every single fixed length still admits the zero-phase lower bound of 1702 D with captures a and 2/3. [Replay](experiments/local.txt) checks the extremizers on 201 rational S values. These comparisons price trials, not the preparation of a common reservoir or the required causal control. Next test the collision against one fixed continuum background across lengths. Priority and all gates OPEN.
