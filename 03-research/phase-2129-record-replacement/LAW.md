# What a corrupted record does to the optimal use of orientation
## Record check
[Design](DESIGN.md), [screen](bibliography/), [FR2128](../phase-2128-finite-risk/LAW.md), [UB2127](../phase-2127-unknown-bath/LAW.md). The attack directions, prior weights, fits and extension to an interval of budgets were selected after exploration. Priority open.

## RR2129A · CONDITIONAL · Model
Keep the finite raw families of FR2128, including 83 batches of 1200 preparations, 30 logical pointer qubits, 30-bit midpoint offsets, unknown stationary bath and translation multiplier, Gaussian diffusion and the paired phase allowance of seven microradians. After those errors allow any distribution within total variation ε of the full record law, with TV defined as supremum over events. This includes replacement of frame, offsets, labels and tags by any syntactically valid record. No preservation of auxiliary randomization marginals is imposed. This is one budget per experiment, not an independent failure probability per arrival.

For each known capture efficiency separately the estimate before undoing the frame is

    B⁻¹ Σ_i (α + k H_{−i}) Y_i − λ T.

Here Y_i is the three-coordinate pointer report divided by 1200, H_{−i} the tag fraction outside batch i, and T the all-site average of signed loader longitudinal axes times tags. Minimize worst unprojected squared Bloch error over all real α,k for the baseline and α,k,λ for the joint family. The baseline fixes λ=0. Risk includes the outer rotation. Comparisons below do not impose an artificial coefficient cap.

## RR2129B · PROVED · A finite range formula
Put a=.48(1−1/(1024·2³⁰)), the largest absolute coordinate label after normalization. For a six-bit vector b indexed by ± directions define p=Σb/6 and d_j=(b_{+j}−b_{−j})/6. The exact maximum squared norm of any reported estimate is

    max_b Σ_j (a |α+k p| + |λ| |d_j|)².

Indeed the absolute gain on a leave-out average is bounded by the leave-out average of absolute gains, by convexity. Averaging over batches gives the ordinary mean of |α+k H_i|. Each batch has six equally populated signed directions. Apply the coordinate triangle inequality and then the Euclidean triangle inequality to bound the norm by the largest single-batch expression with the six tag fractions in [0,1]. The norm of the six-variable expression is convex since the nonnegative components are convex and the norm is coordinatewise increasing there. Thus some vertex attains its maximum. Conversely repeat one vertex in every batch and choose the extreme label sign on each axis so the two contributions reinforce. The frame preserves norm. The check replaces a by .48 only in the upper bound.

The worst squared error over targets and records is the square of this maximum norm plus the outer radius, with the sum taken before squaring. The target can oppose a maximizing report. For any nonnegative loss bounded by this number W, total variation increases expectation by at most εW by integrating its level sets. This is an upper bound even when the adversary removes only the cheapest outcomes.

## RR2129C · PROVED · Attacks on both families
For a lower bound choose the UB2127 point A (minimum bath factors, multiplier .997), outer radius, maximal diffusion and no extra paired errors. Replace the entire record with probability ε by the vertex above with all three labels positive at a and identity frame. The signal points opposite a chosen positive direction n. The replacement loss is the sum over coordinates of the squares of

    a α + a p k − d_j λ + R n_j/|n|,

where R=100000^(−1/4). This is a valid attack regardless of the signs of the fitted coefficients. Its mixture with the nominal law has TV at most ε. The adversary can choose a different target direction in each component of a lower-bound prior: the supremum over targets and attacks dominates their average. For the uncontaminated component, FR2128's matrix lower bound is independent of direction at this fixed radius, even though the exact finite law need not be isotropic.

Use two attacks per prior. First take no marks and n=(1,1,1). For the baseline the other attack has every tag set and the same n, with weight h₀, the central tag probability at A. For the joint family the second attack sets just the positive first direction, with weight .23554368 and n=(32,17,17) at .9 capture or .28580128 and n=(28,17,17) at unit capture. The remaining weight always goes to the empty pattern.

## RR2129D · PROVED · Lower certificate
Subtract 2.01·10⁻¹² I from the computed common-coordinate nominal matrix as in FR2128C. For each attack the code approximates R/|n| from below using two downward square roots and verifies an upper bracket of width 10⁻⁹⁰. Only the last column of the three-row report matrix changes, by norm below 100·10⁻⁹⁰. Both report matrices have Frobenius norm below 3. Subtracting 10⁻⁷⁵ I from the approximate Gram matrix therefore suffices. Form the weighted sum with nominal weight 1−ε and attack weight ε. Exact elimination verifies positive pivots on the free block and minimizes the quadratic over all real coefficients. This lower bound is concave in ε as the infimum of affine functions for a fixed prior.

## RR2129E · PROVED · Uniform upper certificate
Use FR2128's finite transfer with the full UB2127 Bernstein enclosure. For each fit let U be the nominal upper bound and G=max(|α|,|α+k|). The gain is bounded by G on all records. FR2128F thus applies with both gain bounds set to G and ideal RMS bounded by an upward square root of U. In particular, with q=15·1200·(7·10⁻⁶)²/4, add

    3G²(.31² q/83+q²) + 2√U·1.74 G·.31 q.

Finally add εW from B. This feasible bound is affine in ε. Consequently the lower-minus-upper gap is at least its smaller endpoint value throughout any budget interval with the same fits and priors.

## RR2129F · NUMERICAL · Witnesses and countertest
[Check](checks/control.py), [results](experiments/control.txt). For the baseline use (α,k)=(5.18,0) or (4.70,0). For the joint fit use (α,k,λ)=(4.809549,−7.642344,−9.009112) or (4.411329,−5.593724,−6.818008), respectively. These are feasible rational choices, not claimed exact optimizers. They lower the gain with increasing tag count while adding the oriented signal. Large positive slopes from UB2127 are fragile: at ε=.00002 the all-tag attack alone contributes over .01155 and .00736 respectively to the old joint fits, before any ordinary acquisition loss. Both exceed the zero estimator's worst risk .003163 rounded upward. This is a counterexample to carrying the old coefficients unchanged into this error model.

## RR2129G · NUMERICAL · Matched robust comparison
At ε=.00002 the following are outward intervals in trillionths of squared Bloch error. The relative saving uses the baseline lower and joint upper before rounding.

| Capture | Baseline minimax | Joint minimax | Relative saving at least |
|---|---:|---:|---:|
| .9 | 640563225–640609159 | 603086073–603191863 | 5.83% |
| 1 | 525089643–525127355 | 499425625–499489492 | 4.87% |

At ε=.000015 and .000025 the same certified gap exceeds .000014 at both captures. By D–E strict improvement holds throughout the intervening interval. The lower attacks use only random complete replacement, so the separation also holds if the TV adversary is restricted to that mixture model with arbitrary record law for replacements. This is robustness of an estimator class. It does not measure a percentage increase in Fisher information or a change to preparation uncertainty.

## RR2129H · OPEN · Why projection matters
Projecting onto the incident ball changes the comparison. Indeed the old joint witnesses of FR2128, projected only at the end, have upper loss below .000195 at both captures even at ε=.000025: projection cannot increase clean squared error, the pre-residual FR2128 bound is below .000194150, and the TV charge is at most 4R²ε < .000000317. This already beats both raw families at ε=.00002. A large relative saving between unprojected fits therefore does not establish a practical advantage over bounded estimators. Next compare projected families under the same adversary, pricing projection at the boundary on both sides.
