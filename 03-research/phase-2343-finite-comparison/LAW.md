# Finite risk separation with a shared witness
## Record check
[Design](DESIGN.md), [screen](bibliography/), [ST](../phase-2342-shared-tilts/LAW.md), [FR](../phase-2340-fixed-rank/LAW.md), [OA](../phase-2339-occupied-aperture/LAW.md), [LP](../phase-2245-loss-parity/LAW.md). Record and context searches covered directional Fisher, tangent families and worst directions. Unlike [2134](../phase-2134-radial-equalizer/README.md), compare finite estimator risk directly. Shrinkage and thresholds are post-design analytic choices.

## FC2343A · CONDITIONAL · Common experiment
Use ST2342A with W≥10^6, N=100000, independent trials, visibility v in [.8,.95], unknown complete survival w per probe in [3/8,1] independent of signs and settings. Use the same idealized synthesis budget per trial, not identical hardware: switching is extra. Write φ₀=1, φ_j=√2 cos(jπu), j=1,...,4. For real ||θ||₂≤.04 let h=Σθ_j φ_j and z=√(1−h²)+i h. Then |h|≤.12 and |h'|≤.04π√60, so arcsin h is 1-Lipschitz. Risk is expected integrated squared phasor error on uniform u. The first station uses two modes per copy. The five others use ST's ten matched modes. No source side information.

## FC2343B · PROVED · Fixed-pair floor
For any deterministic common first-station space of dimension two, impose FR2340B's P_S U B(Fh)=0. Four real linear equations leave a nonzero direction in five variables. Scale to norm .04. Opposite vectors have identical physical normalization by demodulated conjugation and identical restricted states by FR's polynomial argument. All other stations, quantum memory and collective decoding cannot separate them. Take identical nuisance values. Squared phasor distance is 4(.04)², forcing worst risk ≥.0016 by the parallelogram identity. The pair may depend on the receiver; this does not cover a random initial space evaluated in expectation over that draw.

## FC2343C · PROVED · Physical amplitudes
Use ST's lower matched mode and replace its upper tilt by normalized P G, G=F(.6±.8φ_j), with 12500 shots for each of the eight choices. Denote x=.6θ₀±.8θ_j. Use d from ST and b=〈PG,p_z〉/||PG||. After demodulation P preserves real functions since OA's H is centered symmetrically at the carrier and J is real. Thus d is real in [.999,1].

The demodulated derivative norm of G is ≤π·2+2·.8√2·4π<36 by |u'|≤2. For the bound use 40. By Plancherel ||(1−H)G||≤40/W+ε. Also ||(1−J)G||≤8D^(3/2) by OA since |G|≤2|F|. Expanding 1−HJH as in OA gives ||(1−P)G||≤2(80/W+2ε+8·47/W)<.001. Hence ||PG||≥.999999. By OA, ||Pp_z−Fz||≤409/W. Therefore |b−〈G,Fz〉|≤.00042. The ideal imaginary part is x, |x|≤.04. The real part differs from .6 by at most ||h²||₂≤.12·.04. Consequently Re b≥.59 and .59≤|b|≤.61.

## FC2343D · PROVED · Estimator with unknown survival
Temporarily remove thermal background. Given odd Y-count and complete reports, use the sign Im R/2 from LP. Its mean is 2v d Im b/(d²+|b|²): the two surviving branch amplitudes are d⁵ times d and b, and the odd-setting signed parity extracts the imaginary cross term. Selection probability is p=w d^10(d²+|b|²)/4≥.12. For K selected shots use their average divided by λ=1.75/1.36, returning zero if empty. Conditional on nonempty selection the estimate has mean ρ Im b where ρ=2v d/[λ(d²+|b|²)] lies in [.89,1.11]. Thus the eight individual biases are bounded by .11|x|+.00047, including empty probability (1−p)^12500≤exp(−1500)<10^(−12).

For n=12500 the unconditional variance is below .00041. Indeed conditional variance is ≤1/(λ² K) when K>0, and the variance of conditional means is ≤10^(−12). For k≥1,
    1/k ≤ 1/(k+1)+3/[(k+1)(k+2)].
The binomial expectations of these reciprocal products are ≤1/[(n+1)p] and ≤1/[(n+1)(n+2)p²] respectively by shifting the binomial coefficient by one or two.

Recover θ₀ from the mean of the eight estimates divided by .6 and each θ_j from the corresponding difference divided by 1.6. The real design matrix has diagonal Gram entries 2.88 and 1.28 (four times). Its least squares inverse has norm 1/√1.28. The vector bias is at most
    (.11√2.88·.04+√8·.00047)/√1.28 < .008.
By independence the variance trace is ≤.00041(1/2.88+4/1.28). Multiply the estimated vector by .4, then project onto the closed radius .04 ball. Projection cannot increase distance to the true vector by the nearest-point inequality. The phasor map has squared Lipschitz factor ≤1/(1−.12²) on this ball by the scalar derivative and orthonormality. Thus worst risk is at most
    [(.6·.04+.4·.008)²+.4²·.00041(1/2.88+4/1.28)]/(1−.12²).
Restoring the thermal complement costs at most 16Nμ in risk by OA's per-shot variation ≤4μ, telescoping product laws and loss ≤4. Here μ≤10^(−24) by ST. The total is below .001, less than five eighths of the fixed floor.

## FC2343E · PROVED · Raw test on the same sample
Use Re R−5C_full/24 on every trial, including failures. Its mean is at least
    (3/8)[.8·.999^11·.59−(5/24)(1+.61²)/2]−16μ > .12
by C and the complete probability w d^10(d²+|b|²)/2. The LP local and trusted convex paired Gaussian bounds are at most 7/96 for each public probe. At threshold .096 both gaps exceed .023. The range-four exponential bound gives each error ≤exp(−100000·.023²/8)<.002. No conditioning of risk on rejection. Odd complete trials estimate the phase parameters; the witness uses all trials.

## FC2343F · PROVED · Limits
This separates a switched schedule from every deterministic fixed pair for this five-real-parameter subfamily. It does not order minimax risks over the entire Lipschitz class, establish a benefit over every signal-plane scheme with equal switching privileges, or price synthesis of the eight probes and seven block changes. Two first-station modes per trial plus ten others remain necessary for this implementation; no minimum hardware count is asserted.

## FC2343G · NUMERICAL · Controls
[Rational checks](checks/control.py) round bounds outwards. Proof and priority await independent review.
