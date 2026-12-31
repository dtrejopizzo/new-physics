# CLOSED · Information loss along an arbitrarily long moving reference

## Record check

[807](../phase-807-moving-reference/FINAL-MEMO.md) MVR2 gives the short-window construction. MVR3 has a growing constant. [806](../phase-806-block-phase-drift/FINAL-MEMO.md) BPD3 permits a fresh independent offset at a reset. Here internal resets would violate the step bound. [805](../phase-805-collective-phase-frontier/FINAL-MEMO.md) supplies the one-shot likelihood. [Search limits](bibliography/README.md), [check](checks/knots.py), [receipt](experiments/knots.txt). The continuous tent prior was added during analysis. Priority OPEN.

## LRF1 · PROVED · Uniform minimax order

Under MVR1 with m≥2 and 0≤d≤d₀<π/2 put

    B = N T min(1, mT, T/d),

omitting the last term at zero and using constant risk at T=0. The minimax squared chord loss for a single unknown phase and the minimax integrated loss modulo rotation for the β-Hölder field respectively have orders

    min(1,1/B),    min(1,B^(−2β/(2β+1))+1/(B h²)).

Constants depend at most on β and d₀. The assignment is private and the path predetermined. The relative phase can wind indefinitely without resets, including m=N. All attempts including pilots count. MVR2 already gives the upper bounds. For the converse the constant-block subclass in BPD3 suffices at d=0 or m≤L=ceil(π/d), since L≤(π+d₀)/d. For m>L it also suffices if LT>1/64 since then T/d≥1/[64(π+d₀)]. It remains to handle m>L, b=LT≤1/64.

## LRF2 · PROVED · A hidden binary knot cannot carry unlimited calibration

In each block sample independent fair signs at knots spaced L shot intervals apart. A sign means phase 0 or π. Join equal signs by a constant and opposite signs by a positive half-turn at speed π/L. A segment takes samples at steps 0 through L−1, the next knot belonging to the next segment. Truncate the last segment. This prior is independent of every control. It obeys the cap, and at each local time the uniform pair of signs has zero first harmonic by simultaneous sign reversal.

Use a smooth vector parameter for the unknown field. At each realized transcript prefix the queried angle θ has gradient of norm ≤D, uniformly across the chosen design. A pilot has zero gradient. All information below is trace Fisher information, the mean squared Euclidean score. Differentiate at fixed transcript, so control kernels have no derivative. Midpoint laws dominate all transcripts. The finite products and sums of smooth bounded trigonometric likelihoods allow differentiation under the integral for finite N and bounded gradients. At a zero of a nonnegative differentiable probability the first derivative vanishes. Use score zero on null cells. Identities involving posteriors are on positive prefixes.

At a segment entrance, conditional on the past, let p be the probability of the incoming sign being positive and I=||∇p||²/[p(1−p)] (zero at either endpoint). The outgoing sign is independent and fair. Denote by K₊,K₋ the laws of the segment transcript **and outgoing sign** given the incoming sign. In each comparison condition on the same outgoing sign. One-shot squared Hellinger distance in the convention ∫(√P−√Q)² is ≤π²T/2 by CPF3. Indeed pointwise angle Fisher is ≤2T and integration along the shorter arc gives this bound, including isolated zeros by piecewise integration. Adaptive affinity recursion gives H²(K₊,K₋)≤π²b/2.

The derivative through p alone in the mixture pK₊+(1−p)K₋ costs at most π²b I. For densities a,c use

    p(1−p) ∫ (a−c)²/[pa+(1−p)c] ≤ ∫ (a−c)²/(a+c) ≤ 2 H²(K₊,K₋).

For the derivative through the two kernels hold p fixed and reveal both signs. The conditional score increments are centered and have second moment ≤2TD² by CPF3. Information decreases on forgetting by conditional Jensen. Adding derivatives by squared triangle gives the outgoing posterior information I' averaged over segment observations at most

    2π² b I + 4 b D².

Here joint information equals observation information plus mean conditional posterior information by centering. Starting with I=0, taking expectations and using b≤1/64 proves E I≤8 b D² at every entrance. This step controls rare nearly certain posteriors as well as typical ones.

## LRF3 · PROVED · Visible information is second order per weak segment

Before any shot inside the segment let J be the current posterior information of the two signs jointly. By revealing both signs throughout the prefix and using the score chain rule, E J≤E I+2b D²≤10b D².

Write z for the conditional mean of the unit offset phasor before that shot. We also need E|z|²≤C b. At entrance E(2p−1)²≤8b: the previous outgoing sign was fresh and fair before its segment. Compare its joint law with that sign times the sequential midpoint law, conditionally on the past at the previous entrance. Squared Hellinger distance is ≤b by mixing over the incoming sign and telescoping the one-shot bound E_mid (√(1+f)−1)²≤E_mid f²≤T. For a joint law P of labels and data and a comparison Q with independent labels of a prescribed prior, the mean under P of conditional squared Hellinger distance to that prior is ≤4H²(P,Q). Indeed insert the product of P's data marginal with that prior and apply triangle and marginal contraction. A bounded unit phasor mean changes by at most twice Hellinger distance. For the entrance estimate use the binary comparison directly. For joint densities a,c of the two signs the contribution is (a−c)²/(a+c)≤2(√a−√c)²≤4[(√a−√q)²+(√c−√q)²] for any common comparison density q, giving even 4b.

Within the current segment apply the same midpoint comparison to the pair prior at entrance and the prefix. The mean squared phasor change is ≤16b. The prior phasor has modulus at most |2p−1| by sign reversal. Thus E|z|²≤48b.

The next outcome density relative to midpoint has form 1+a Re(z exp(i(θ−φ))) with E_mid a²≤T. For |z|≤1/2 its visible conditional information is ≤4T(J+|z|²D²), since ||∇z||²≤J by conditional Cauchy–Schwarz. To bound the remaining histories one must retain the factor T on J. For a fixed posterior let U be its centered score vector. The derivative through that posterior is the mean of U f over labels, with |f|≤a. For a≤1/2 its squared contribution divided by the density is ≤2a²J. For a>1/2 write it as the mean of U(1+f). Weighted Cauchy–Schwarz bounds the same quotient by 2J≤8a²J. The derivative through θ alone costs ≤2TD² by revealing labels. Hence on |z|>1/2 the sum costs ≤16TJ+4TD². This event has probability ≤4E|z|². Combining the regions and summing centered conditional scores gives total visible trace information ≤C N T b D²≤C' B D². All bounds allow controls selected by previous classical outcomes.

## LRF4 · PROVED · From adaptive information to spatial risk

For clarity use a parameter in [−1,1] with density cos²(πx/2), vanishing at the ends and of Fisher information π². For a product of M such priors every estimator of the vector has integrated squared Euclidean error at least

    M²/(π² M + E trace Fisher).

Indeed integrate each coordinate error against the corresponding joint log derivative by parts to get one, sum, then apply Cauchy–Schwarz. The prior and experiment scores are orthogonal. Clipping to the cube suffices. This avoids any uniform score claim at isolated null outcomes.

For a single phase in [−1,1], D=1. Projection to the nearest point of this arc costs at most a factor four in squared chord loss and chord distance dominates parameter distance up to constants. For the range obstruction take fields exp(i x sin(2πt)/(4π)), D≤h/2. They satisfy the Hölder bound and quotient distance dominates |Δx| up to constants by the real positive overlap and 1−cos y≥y²/4 for |y|≤1.

For spatial resolution take M=ceil(max(1,B)^(1/(2β+1))) and the [779](../phase-779-local-pair-minimax/FINAL-MEMO.md) tents of peak A=M^(−β)/8 on the central halves of M cells, now multiplied by independent real coordinates in [−1,1]. The same slope and height bounds give admissibility. D≤2A because only the two endpoints enter. Squared quotient separation is ≥A²||Δx||²/(24M): the ratio equals one on half the circle, so its variance is at least half the integrated squared distance from one, and the squared tent integral per cell is A²/(6M). Project any field estimate to the nearest cube field in quotient distance (or use finite grids and take the limit). The information bound gives trace ≤C BA²≤C M and hence risk at least a constant times A². Combining the two obstructions proves LRF1.

The rational receipt samples the binary mixture inequality, recursion constants and block counts. The analytic proof supplies the uniform estimates. Constants in the upper bound still deteriorate as d approaches π/2. Next determine the joint dependence on distance to the threshold and observation length. This is a passive, independent-shot result and does not constrain protected coherent multi-shot receivers.
