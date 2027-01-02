# Leakage, calibration and a finite translation grid
## Record check
[Design](DESIGN.md), [screen](bibliography/), [CC2536](../phase-2536-clock-crossover/LAW.md), [CA2534](../phase-2534-clocked-advantage/LAW.md), [PC2532](../phase-2532-parity-compiler/LAW.md). Grid slope and error radius were selected by deterministic screening. A first radius 1/20000 did not certify either mean ordering with the bounds below (crossover enclosure 1.218526 to 2.061609).

## LC2537A · CONDITIONAL · Perturbation class
Use CC2536's nominal signed records, including a distinct Walsh class for each species sum, sign attenuation .98 and survival of recorded hits .98, and independent physical readers. Let p₀(x) denote one reader's entire categorical distribution at species phases x on the two-torus, including miss. Each reader may have its own nominal class offsets. Its actual law p(x) is from a fixed channel acting on the four rails after trusted translation, within total variation ε=1/25000 of p₀ for every x. Errors may mix all available harmonics. Both roles see the same response, and trials are independent. Include unknown reader phase origins as nuisance, allowing infinitesimal translations of the whole response. The radius is a pointwise performance specification, not a constraint giving information about tangent directions. As in CC2536, signal phase x is displaced relative to the standard by (μ+ν,μ−ν); roles alternate equally on both readers. These are bounds for the specified coarse records only.

## LC2537B · NO-GO · Slope two can alias a nuisance
Per rail the possible frequency and charge-change triples are zero and ±(1,0,1), ±(0,1,1), ±(0,0,2) in units of two electrons. Independent group twirling leaves sums of four with zero third coordinate. The [enumeration](checks/control.py) finds eleven frequencies D. In particular (2,0) and (−2,2) agree on the old line (α,2α). The latter occurs by two opposite-species exchanges, with nonzero coherence since the first jitter moment is nonzero.

For an explicit challenge mix a reader with a small positive probability of a replacement measurement that reports fixed random signs in the Walsh (2,0) class. Perturb the two replacement effects from I/2 by opposite small Hermitian real or imaginary quadratures of the (−2,2) word coherence. Positivity holds in a neighborhood since the quadrature norm is bounded. Taking the mixing weight below ε permits arbitrary small perturbations. A second pair of directions using the (2,0) coherence is available in the same way. On the standard the two complex responses coincide after normalization. On signal their phase multipliers differ generically. Opposite coefficient perturbations can thus cancel the standard response while reproducing any infinitesimal complex change in that signal line. This defeats unique calibration of that line in the enlarged channel model. It does not annul all information or invalidate CC2536's no-leakage result.

## LC2537C · PROVED · Discrete metric comparison
Replace translations by (α,48α) modulo 2π, α=2πj/257. For h in {(1,1),(1,−1),(2,0),(0,2)}, a,b in D and |k|≤38, the only vector a−b+kh with first coordinate plus 48 times second divisible by 257 is zero, by exhaustive integer check. Thus for any real response derivative f with frequencies in D the grid integrates f² times every harmonic through order 38 in h exactly, also after arbitrary common translation of the grid.

For a nominal sign probability proportional to 1+R cos x (absorb the sign into x), its reciprocal apart from scale has Fourier coefficients (−ρ)^|k|/√(1−R²), ρ=R/(1+√(1−R²)), by multiplying the two geometric series for the conjugate linear factors. Across one architecture let Rmax be its largest R. We have ρ<.76 and √(1−R²)>.27. The sum of absolute omitted coefficients is at most 2·.76^39/(.27·.24). For the difference between grid and integral one could charge this twice. In fact the harmonics above 38 integrate to zero against f² continuously since each component of D−D has modulus at most four. Hence only the grid tail is charged, bounded by that sum times the exact average of f². Miss has constant nominal probability. Summing categories gives relative error at most
    E=2(1+Rmax)·.76^39/(.27·.24)
between grid and continuous nominal weighted squared norm ∫Σ f_i²/p₀,i with normalized torus measure. Writing m for the minimum nominal category probability, replacement of the grid denominator by p scales the bounds to (1−E)/(1+ε/m) and (1+E)/(1−ε/m). This argument controls every nuisance tangent, not just nominal angular scores.

## LC2537D · PROVED · Projection and stability
For one reader and direction u=(uμ,uν), set v=(uμ+uν,uμ−uν), d=∂_v p. On the two grids the derivatives are f+d and f, where f is the same nuisance response in local torus coordinates. All these functions have frequencies in D. After C's comparison, the sum of the continuous nominal squared norms minimizes at f=−d/2 by completing the square. That direction is available by the common unknown phase origin. The lower bound needs only matching, not availability. With two equally swapped readers and information normalized per bundle, the reference continuous quadratic form is one quarter of the sum of their squared derivative norms. For identical nominal gains it is half the one-reader norm squared.

For δp=p−p₀ we have Σ_i |δp_i|²≤2ε² pointwise by equal positive and negative masses. Parseval and max_{a in D}|a·v|≤4||u|| give
    ||∂_v δp||_{p₀} ≤ 4√2 ε ||u||/√m.
For a nominal efficient matrix bounded below by λI in the continuous comparison each nominal reader derivative norm is ≥√(2λ)||u||. The two readers have equal continuous information despite different offsets. The relative norm perturbation is therefore ≤s=4ε/√(mλ). Multiply the CC2536 continuous nominal lower and upper matrices by
    (1−E)(1−s)²/(1+ε/m),    (1+E)(1+s)²/(1−ε/m)
respectively. The same series enclosures as CC2536 apply to the integral; its angular velocities are minimized by the common phase shift above. The certificate uses separate Walsh offsets, not its linked-offset variant. Directional bounds imply scalar bounds with the other coordinate nuisance by minimizing the diagonal comparison forms.

## LC2537E · NUMERICAL · Timing verdict
The [rational certificate](experiments/control.txt) gives the following per-bundle simultaneous matrix bounds, with columns denoting the diagonal entries of the bounding matrices.

| Receiver | Mean | Half-difference |
|---|---|---|
| Parity | [.073337,.081469] | [.276268,.306900] |
| Walsh | [.041619,.057109] | [.020809,.028555] |

The mean crossover lies in [1.284168,1.957479] using unrounded quantities. At cycle ratio 5/4, 152 versus 190 swapped cycles give parity higher information in every direction, even after calibration. At ratio two, 95 versus 190 cycles favor Walsh for mean and parity for contrast. These schedules remain below 100000 trials. The numbers are robust intervals, not fitted device timing or global risk bounds.

## LC2537F · CONDITIONAL · Control interpretation
Relative to CC2536's postprocessing noise, a sufficient example is independent symmetric area deviations bounded by .0012 radians on each of 106 density phases per reader, all other parity operations ideal. The PC2532E telescoping budget is 106·.0012²/4=.00003816. For a Walsh reader with 48 two-port gates, a sufficient conservative operator norm error per lifted gate is 8·10⁻⁷ by trace distance telescoping, giving .0000384. These are separate sufficient tolerances, not measured precision. The translation schedule takes the same number of settings but can require faster slewing. In natural index order consecutive wrapped changes on the second species are 96π/257 radians per step instead of 4π/257. Extra latency must be included in the assumed cycle ratios. Unknown setting-dependent translation errors break the common shift model. Physical feasibility and priority remain open.

## LC2537G · PROVED · Post-design slew correction
Visit indices 11j modulo 257. This permutes the grid, with wrapped step (11,14) in units of 2π/257 because 48·11=2·257+14. The largest coordinate step is 28π/257. Every difference between distinct grid points is, up to sign, (k,wrap(48k)) for 1≤k≤128. The exact check minimizes the maximum absolute coordinate over all such differences and returns 14. Thus even a nonuniform reordering cannot lower that maximum on this grid. This concerns wrapped control distance, assuming continuous phase winding is available, not a minimum time over arbitrary pulse hardware.
