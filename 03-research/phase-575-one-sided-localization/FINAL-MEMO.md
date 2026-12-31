# CLOSED · Charge remote clicks to the outside population

## Record check

[574-1](../phase-574-frequency-separated-terminal/FINAL-MEMO.md) reopens for the actual binary audit. [Search limits](bibliography/README.md). Parameters and taper chosen after design. This result does not estimate every event to the same accuracy.

## OSL1 · PROVED · Two commutator estimates

Use the full-line dilation and analytic ideal suffixes of BTL1 and FST2. Set K=50000, R=2·10²⁰ and T=10¹⁶. For b>0 smooth a finite interval indicator by convolution with three normalized centered boxes each of width b/3. Call the result m. For a Lipschitz Fourier multiplier f the commutator with m has norm at most 10 Lip(f)/b. Indeed in Fourier variables the kernel is bounded by Lip(f) times |ξ| times the modulus of the unnormalized Fourier transform of m divided by 2π, with ξ the frequency difference. The latter weighted kernel without Lip(f) is at most min(1,(6/(b|ξ|))³)/π by the interval sine formula. Its integral is 18/(πb)<10/b. Integration of translated L² norms gives the claim also for vector-valued data.

Use this taper on [−1.5R,1.5R] with b=R for the actual charge mask. It equals one on the plateau and vanishes beyond 2R. Let W be the actual full isometry through the query before terminal measurement, including record registers. For any momentum multiplier of Lipschitz constant ≤64/K,

    ‖f W−W f‖ ≤ c_s = 232π (10/R)(64/K).

Only charge pulses fail to commute. Integrate the commutator against their absolute coupling, using the norm-two number product and 116 pulses. This bounded perturbation argument follows by moving to the free interaction picture where f commutes with the propagator. All other spatial controls remain global.

For analysis only use the smoothed time interval [−T−b/2,T+b/2] with b=10¹⁵. The resulting effect Q in energy representation by Fourier conjugation majorizes the actual sharp time projection and is supported in times |t|≤T'=1.1·10¹⁶ before conjugation. For the FST cutoff χ on [K,2K] and a linear ramp l rising from zero at 3K/4 to one at K, viewed as functions of E=k²/64 on k>0 and continued constantly below E=0, both commutators with Q have norm ≤c_t=(10/b)64·32/K². This follows by differentiating in E and using the same lemma.

## OSL2 · PROVED · Soundness without a common high-frequency error

For a purified unit input g write z for the accepted bin vector from W in forward energy normalization, multiplied by the terminal A and flight phase before time gating. Thus ‖z‖≤1. Let H project onto k≥3K/4. Expanding the difference of forms and commuting χ once gives

    〈z,Qz〉 ≤ 〈χz,Qχz〉 + Re〈(1−χ²)z,Qz〉 + c_t
             ≤ 〈χz,Qχz〉 + ‖Hz‖² + 2c_t.

For the second step the first factor is supported above K. The contribution against (1−H)z costs at most c_t by inserting l on the left and commuting it through Q, since l(1−H)=0. This controls interference even for coherent contamination. The H term uses contraction.

Let λ rise linearly from zero at K/2 to one at 3K/4, defined on signed momentum. By terminal survival and OSL1,

    ‖Hz‖² ≤ [132/(3K/4)] ‖λ Wg‖²
           ≤ [132/(3K/4)] ‖λ g‖² + 2c_s.

The last inequality uses the difference of squares of two norms at most one. This step charges high output only to an input population and a commutator error.

For χz use [FST2](../phase-574-frequency-separated-terminal/FINAL-MEMO.md) with T', D=10¹³, small cutoff scale a=4·10⁻⁷ instead of 0.001, and complex radius 64/(4·10¹⁹). The small-cutoff exterior term is bounded by (2+64/a+1.1·10⁸+2a(T'+D)/32)/R. The analytic term uses support square root ≤400, Fourier supremum ≤1.1·10⁸ and the same order 64 argument. The [check](checks/split.py) verifies the exponential and cutoff inequalities. Duhamel therefore replaces the actual low map by the ideal low map at amplitude cost η<1988·10⁻¹². Multiplication by the square root of the time taper is contractive. Enlarge the ideal low probability to all time.

The ideal full-time effect is diagonal. Below K/2, λ=0 and the [SCB1](../phase-567-streaming-clock-budget/FINAL-MEMO.md) outside acceptance bound is 0.012. Above K/2 the low term is at most 132/(K/2) pointwise by absorption. Adding the charged high coefficient 132/(3K/4) still gives less than 0.012 there. On the enlarged nominal cells the sum is at most one since λ vanishes. Hence for outside mass e the sharp-window acceptance is bounded by

    1−0.988e + 2η + 2c_t + 2c_s.

This argument uses the analytic control class for the suffix and the SCB acceptance bound for the ideal global device. Unrestricted energy-dependent gate errors need not satisfy the former.

## OSL3 · CONDITIONAL · Power and resource transfer

The clean input satisfies χg=g. Hence ‖(1−χ)Wg‖≤c_s and the ideal high component vanishes. For the unchanged sharp time window the full amplitude difference is bounded by η+c_s. Thus both the one-sided soundness slack and clean probability cost fit the [receipt](experiments/split.txt) upper bound 3976 trillionths. This is below the 9 ppb allowance in [BTL3](../phase-573-backward-terminal-localization/FINAL-MEMO.md). Apply the same collective survival, generator perturbation, monitor and pilot conditions to transfer HMA2. A spectral alarm is the complement of a completed acceptance before the separate heralded branch.

The sufficient plateau radius shrinks by 2500000 relative to FST3, with outer support at 2R. This is not a uniform two-sided bound for arbitrary incident states. The proof exploits that reduced acceptance is harmless for soundness and requires a lower bound only for the calibrated source. The radius remains enormous and other controls are not localized.

## OPEN

Test whether a calibrated spatial entrance and a shared physical time reference can reduce the radius further while maintaining the one-sided population guarantee. The detector model and priority remain unaudited experimentally and externally.
