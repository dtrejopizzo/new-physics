# A charged transverse standard changes the finite comparison
## Record check
[Design](DESIGN.md), [screen](bibliography/), [AF2165](../phase-2165-additive-flags/LAW.md). Local derivation. Independent priority open.

## PP2166A · CONDITIONAL · Resource
Use AF2165 ideal terminal and storage, known e=.98 and q=.99e, p in [.47,.53], fixed collision phase π+δ with |δ|≤.2, independent trials and unknown orbital vector |s|≤R=.15. Replace m of N=40000 unknown inputs by known unit +x orbital qubits. Both m and N−m are even. Pair like with like. Assume this coherent reference can be loaded at the same efficiency and experiences exactly the same collision, flag law and terminal settings. This is an added preparation capability. Both procedures use 20000 pairs, ten terminal gates per pair and at most 80000 electrons with spectators. Reference preparation fidelity and switching costs are not certified.

## PP2166B · PROVED · A scalar complex transfer
Write v=s_x+i s_y and Y=W/q² for the eight-direction report. For the two observed spectator clicks use J=1−(C₁+C₂)/e. Given bath occupations its mean is +1 on two vacancies, zero on mixed pairs and −1 on two occupied sites. By conditional independence and AF2165B,

    E[J(Y_x+iY_y)] = γ v,    γ=(1−p)²+p² exp(iδ),    E Y_z=s_z.

In particular double occupation adds signal. The real part of γ is at least G=.494 since cos δ≥.98 and p≤.53. Also

    E J² = 1/2 + 2p(1−e)/e + (1−2p)²/2 ≤ S,

where S substitutes .53 for p in the linear term and .06 for the absolute imbalance. These relations use neither p nor δ as fitted parameters.

## PP2166C · PROVED · Finite upper bound
Average the complex report on standards and project onto Re γ≥G, obtaining γ̂. Divide the unknown-sample complex mean by γ̂, use the ordinary unknown-sample axial mean, then project onto the ball. The reference has v=1. AF2165B and projection contraction give

    E|γ̂−γ|² ≤ (2/m)[8S/(3q²)−G²].

Condition on the independent standards. The unknown-sample noise is centered and the transverse bias is v(γ−γ̂)/γ̂. Thus at the center N times squared risk is at most

    P = [N/(N−m)] 2(1+2S/G²)/q².

On the full ball the bound becomes P(1+R²/3)+(R²/G²)(2N/m)[8S/(3q²)−G²]. The latter term shows why a center comparison cannot decide the global allocation. No claim of unbiasedness of the ratio is needed.

## PP2166D · PROVED · Finite cost of using estimated occupancy
For the original AF2165 estimator with all N unknowns let n=N/2, ℓ=.47, b=1−p, k=1+p(1−ep)/b²/e. At zero its oracle unprojected scaled risk is exactly V(p)=2(4k−1)/q². Conditional on flags, each component of Y has mean zero and variance 1/q². The actual transverse weight Ĥ_i differs from H_i by at most 2|b̂−b|/ℓ². Summing conditional variances over the two coordinates gives a scaled root difference at most

    E₀=2/(q ℓ² e √N),

using E|b̂−b|²≤1/(4Ne²). Hence the estimated unprojected scaled risk is at least (√V(.47)−E₀)² by reverse triangle inequality and monotonicity of k.

## PP2166E · PROVED · Projection loss
Consider the event |b̂−b|≤.02 and mean H_i²≤4. Its failure probability is bounded by

    f=2 exp(−2N(.02e)²)+exp(−2n(.5)²/121).

Indeed E H_i²=2k−1≤3.5 and both H_i² and Ĥ_i² are bounded by 11 from their allowed endpoints. Apply the bounded-variable exponential estimate derived in FB2164D. On the event the empirical mean of Ĥ_i² is at most (2+.04/ℓ²)²<5. Conditional on the flags the unprojected estimate Z has covariance trace ≤22/(Nq²) on this event and ≤46/(Nq²) always.

Each component of Y at zero equals a symmetric sign times 2/(√3 q²) with probability 3q²/4, otherwise zero. Its even moments through order eight are at most the Gaussian moments of the same variance since for j=1,...,4 the standardized moment (3q²/4)^(1−j)≤(2j−1)!!. Odd moments vanish. Independence across pairs and multinomial expansion give the same bounds for each weighted coordinate sum conditional on flags. The triangle inequality in fourth mean applied to the squared coordinates gives E|Z|⁸≤105(trace covariance)⁴ conditionally. Radial projection loses at most |Z|⁸/R⁶ in squared risk at zero, and at most |Z|² off the good event. Thus a lower bound for the actual projected additive estimator is

    N E|projected Z|² ≥ (√V(.47)−E₀)² −105(22/q²)⁴/(NR²)³ −46 f/q².

This argument covers the same-sample clipped weights, including their dependence across pairs.

## PP2166F · PROVED · Why the comparison changes
In the original no-reference record, any finite estimator locally unbiased at zero for every allowed phase has N-scaled risk at least V(p). Indeed average the AF2165F influence over n pairs. The result has identity covariance against the summed source scores and is in their joint linear span across phases, whose center law is common. Differentiating the finite outcome probabilities, any such estimator has the same score covariances. Its difference from that average is orthogonal to the average, proving the bound. The projected plug-in need not satisfy those exact derivative constraints, hence the separate finite proof above. The pilot law depends on phase even at zero unknown polarization, so the common-law argument no longer applies. Biased estimators can have zero pointwise risk by always returning zero. No pointwise lower bound for unrestricted estimation is asserted.

## PP2166G · NUMERICAL · Comparison
[Code](checks/control.py), [output](experiments/control.txt). Exact fractions, downward square root and positive partial exponential sums for upper tails. Output uses thousandths of scaled risk. At m=1600 the paid center risk is below 11.708 against an additive risk above 13.801 for every tested-model p and δ, giving more than 15 percent reduction uniformly at s=0. The full-ball upper bound is 17.507. Among the displayed choices m=4800 has the lowest ball upper bound, below 14.772. This does not prove ball-wide superiority.

## PP2166H · OPEN · Next
Quantify the preparation mismatch that destroys the gain and test whether the extra reference can be replaced by correlations internal to the electron stream. A real device, independent priority and all global gates remain unaudited here.

### Interpretation of the center comparison
The center upper bound uses only the lower modulus enforced by the projection. A fixed denominator G also satisfies that variance bound without any pilots. Its transverse population bias is (γ/G−1)v, generally nonzero away from zero even with infinite data. Thus the finite comparison is between complete procedures, not evidence that the reference itself caused the center reduction. Its demonstrable role is to control off-center bias uniformly when m grows proportionally to N.
