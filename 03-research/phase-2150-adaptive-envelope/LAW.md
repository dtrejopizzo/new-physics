# A finite ten-percent separation against adaptive individual measurements
## Record check
[Design](DESIGN.md), [screen](bibliography/), [central comparator](../phase-2104-output-mixing/LAW.md), [bias barrier](../phase-2108-radial-bias/LAW.md), [finite receiver](../phase-2128-finite-risk/LAW.md). Shell thresholds selected after exploratory evaluation. Independent review pending.

## AE2150A · CONDITIONAL · Matched comparison
Use N=99600 independent preparations of the same unknown incident qubit, squared Euclidean loss on its Bloch vector s, |s|≤R=100000^(−1/4). The scaled radius √N R exceeds 17, versus at most .5 in WC2149. Fix each capture separately. Keep the stationary bath rectangle and device assumptions of UB2127A and FR2128A. The individual benchmark allows OM2104's programmable incident rotations, one arbitrary normalized second-lead filter per shot, arbitrary three-mode POVMs and classical feedback without inter-copy quantum memory. It may use perfect controls and the least favorable bath supplied at the converse point. This includes direct counting and marginal strategies within that interface. It excludes joint processing of discarded ports or a different source. Compare minimax expected squared errors, not success probabilities or pointwise errors.

## AE2150B · PROVED · Sharp moment envelope
Condition on any history at the minimum bath. Let v be the relative probability slope under the central outcome measure, so the probability density at s is 1+v·s. Affinity, normalization and positivity on the unit ball give E v=0 and |v|≤1. OM2104C–D give E|v|²≤J for J the corresponding central upper bound. Put r=|s|<1, x=−v·s/r and z=|v|². Then

    E z/(1−rx) ≤ J/[(1−r)(1+rJ)].

For r>0 put A=1/[(1−r)(1+rJ)²]. Choose B,C by the polynomial identity

    (1−rx)(A x²+B x+C)−x² = r A (1−x)(x+J)².

They exist by division since the cubic and quadratic coefficients after solving agree (equivalently evaluate x²+rA(1−x)(x+J)² at 1/r to get zero). For z between x² and 1, the difference (1−rx)(A z+B x+C)−z is affine in z. At the lower endpoint it is nonnegative by the identity. At the upper endpoint it equals

    r A (1−x)[(1−J)²+(1+x)rJ(2−J+rJ)] ≥ 0.

Taking expectations gives A J+C. Evaluate this expression on the law x=1,−J with probabilities J/(1+J),1/(1+J), z=x². Both contacts are exact and the stated bound follows. This proves sharpness with only these moment constraints, without assuming that this law is physically attainable by the comparator. At r=0 use the central bound. The envelope is increasing in J and r on the stated range.

## AE2150C · PROVED · Adaptive barrier
The trace of transcript Fisher information is at most K(r)=NJ/[(1−r)(1+rJ)] by conditional score addition as in RB2108A. The slope law may vary arbitrarily with history. Uniform RMS ≤t would imply for the inward spherical bias y of RB2108B that |y|≤t and

    (r²y)' ≥ r²[3−√(K(r)(t²−y²))].

This uses the trace of the mean derivative, Cauchy against the centered estimate and spherical averaging. Projection into the ball allows bounded estimates. For a shell [a,c] with certified y(a)≥Y≥0 and positive forcing at zero even at c, y(r)≥(a/c)²Y throughout the shell by monotonicity of r²y. Reinserting that bound z gives

    y(c) ≥ (a/c)² Y + (c³−a³)/(3c²) [3−√(K(c)(t²−z²))].

Starting at zero, crossing t excludes the hypothesized RMS. No assumption of unbiasedness, regularization or symmetry of the comparator enters.

## AE2150D · CONDITIONAL · Receiver and perturbation
Take the dimension-three witness of FR2128G, with the same 83 batches of 1200, three finite Fourier pointers (30 persistent logical qubits), midpoint readout and tags from the data. No extra pilots. The common translation gain lies in [.997,1.003], with independent translation diffusion variance at most 1/4 per batch and pointer, the specified paired seven-microradian phase model and the inherited total variation allowance 10⁻¹¹. Project the final estimate into the known ball. This only reduces the cited raw risk. Allow an additional total variation distance .00002 on the complete record, uniformly in parameters, after the preceding perturbations. Extend invalid outputs by zero. Projected loss lies in [0,4R²], so additional risk is at most 4R²·.00002 without any independence assumption. This bound is for the entire acquisition, not per gate. No measured device parameters are inferred.

## AE2150E · NUMERICAL · Certified comparison
[Code](checks/control.py), [output](experiments/control.txt). Use the upward billionth bounds .337543940 and .384759805 from [OM2104](../phase-2104-output-mixing/experiments/control.txt) and robust upper trillionths from [FR2128](../phase-2128-finite-risk/experiments/control.txt). Follow RB2108D with the improved denominator, radius rounded down to 10⁻¹⁵ for the shells and up for perturbations. Integer square roots plus one round the adverse term up. Each grid independently certifies a crossing. Divide the upper risk by the squared excluded RMS and subtract from one, rounding savings down.

| Capture | Individual RMS lower | Collective squared upper before extra stress | Saving lower | Saving lower with extra stress |
|---|---:|---:|---:|---:|
| .90 | .014508 | .000194149972 | 7.7593% | 7.6391% |
| 1 | .013741 | .000169630405 | 10.1605% | 10.0265% |

The two individual lower bounds concern optimal worst-case RMS. The savings concern squared risk. No impossibility result at .90 follows from a lower certificate below ten percent.

## AE2150F · OPEN · Frontier
The separation uses quantum memory across preparations. It does not isolate a passive background advantage over every collective signal-subspace benchmark, certify realistic capture or establish order-unity Fisher gain. The larger ball and the receiver differ from the narrow-ball coherent kick experiment. Next compare a memory-matched signal-only channel and assess survival under nonideal capture and a priced full acquisition. Priority and independent audit remain open.
