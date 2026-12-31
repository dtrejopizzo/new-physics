# Precision of a serial receiver · CLOSED

## Record check

See [search](bibliography/README.md) and [SLR3–4](../phase-548-serial-label-routing/FINAL-MEMO.md). The reopening condition is a specified error model for the previously exact factors. No priority inference.

## SCE1 · PROVED · Event stability

Model one four-rail trial including dumps and all auxiliary systems. After each ideal delay factor allow one residual unitary exp(iH_j) with bounded self-adjoint generator on the full dilation space, in radians. This can aggregate associated mixer errors in the transported basis. Other controls are exact. Order the factors causally. Conditional on the past and input preparation, the classical generator law must act independently of the current quantum state. Assume weakly measurable operators on separable spaces and finite second norm moments. Remove any scalar identity term on the entire space before imposing bounds. A relative arm phase cannot be removed this way.

Let d_j bound the norm of the conditional mean generator and v_j bound the conditional mean squared operator norm, uniformly over histories. For any complete event the absolute probability change averaged over noise is at most

    min(1, Σ_j (d_j + v_j)).

Indeed telescope trials with the first j errors present and all later errors absent. Given the prefix, pull the event back through the ideal suffix to an effect E. The change is the expectation of exp(−iH) E exp(iH) − E. The first derivative at zero along tH averages to i[E,mean H], of norm at most d by replacing E by E−I/2. The second derivative has norm at most 2||H||² by applying the commutator estimate twice, uniformly in t. Integration with weight 1−t proves the claim. For purely deterministic errors use only the first derivative uniformly along the path, charging ||H|| instead. No dimension or spectral discretization enters. For a deterministic offset D plus centered noise use d=||D|| and v bounding the full second moment, including D.

## SCE2 · CONDITIONAL · Matched receiver

Under SLR3 and this one-residual-per-factor model the two signal and two reference rails cost at most 7166660 increments. The [SLR receipt](../phase-548-serial-label-routing/experiments/serial.txt) leaves 89 parts per billion below three ppm. The [exact check](checks/control.py) gives three alternative sufficient uniform budgets:

* deterministic norm at most 1.2 × 10⁻¹⁴ radians,
* conditionally centered rms norm at most 1.1 × 10⁻⁷ radians,
* mean norm at most 6 × 10⁻¹⁵ and full rms norm at most 7.7 × 10⁻⁸ radians.

Thus the same unconditional event guarantees apply under the inherited assumptions, with fresh noise per trial where independent repetitions are required. Wrong reports include abstentions in the denominator. These are conservative tolerances for aggregate residuals, neither necessary thresholds nor component specifications. No statement about a fixed realization follows from the averaged bound.

## SCE3 · NO-GO · Marginal centering

In a generic serial chain of N=7166660 identity operations choose one fair sign for the entire trial and set every H to that sign times 1.1 × 10⁻⁷ times Pauli X. From input zero the probability of output one is sin²(x), x=N times the angle, exceeding 0.45 by sin x ≥ x−x³/6 on [0,1]. The ideal probability vanishes. This also embeds on two orthogonal packet modes by extending generators by zero. Each error separately is centered. Hence the centered budget cannot be justified by single-layer histograms alone. This control does not predict the actual router response.

## OPEN

Measure or bound the effect of correlated path-length drift using the actual frequency response. The generic norm bound ignores spatial cancellation and common delay calibration.
