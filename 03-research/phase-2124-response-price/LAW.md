# The cost of restoring the response
## Record check
[Design](DESIGN.md), [screen](bibliography/), [TC2123](../phase-2123-tag-covariance/LAW.md), [BT2119](../phase-2119-blind-tangent/LAW.md). The first-coordinate restriction and product-two test were selected after opening. No priority claim.

## RP2124A · CONDITIONAL · Experiment
Use the balanced loaders, dark tags D, orientation statistic T averaged over batches, bath product z, h=a−dz>0 and common multiplier c of TC2123. The raw estimate receives a correction −λT+F. Here λ is a fixed nonzero real number. Ask that its contribution to the Jacobian of the mean at zero vanish for every c in [.997,1.003]. T contributes hI/3 before weighting. The original estimator and its calibration noise are shared between the two alternatives and cancel in this comparison. The test concerns raw response, before radial projection.

## RP2124B · PROVED · Analytic obstruction
For any finite acquisition let F be a fixed linear combination of the pointer coordinates with matrix coefficients depending arbitrarily on the entire tag pattern and the loader frame. Allow same-batch tags. Use the ideal Gaussian-line model. For any fixed bath the response of F is real analytic in c and vanishes at c=0. Indeed insert the commuting pattern projection before the gates without dividing by its probability. In the position expectation the centered initial position contributes zero and the translated term is c times a sum of scores conjugated by earlier couplings. At fixed momenta these are finite matrix exponential products with inverse conjugators. On any compact complex c disk their norms are bounded by a constant times exp(K sum |p_j|) for finite K. Gaussian integration therefore preserves analyticity. Incident differentiation just differentiates finite tensor products of affine densities. Finite sums over patterns and frames preserve these facts.

Equality on the interval would continue to zero, contradicting λhI/3 there. This also excludes exact restoration of the whole mean on any ball around zero. Increasing the finite training count or estimating bath factors perfectly cannot remove the obstruction while c remains unknown.

## RP2124C · PROVED · Nonlinear extension
For finite Fourier memories and a finite sequence of controlled rotations with angles proportional to c, probabilities at fixed offsets are finite exponential sums by spectral expansion. Thus even a bounded nonlinear correction has analytic response (integrate offsets independently of c). The same contradiction holds whenever its conditional mean at zero coupling given tags and frame is zero, for every pattern. This includes postprocessing odd under simultaneous reversal of centered reports with reflection-symmetric readout at zero coupling. It excludes corrections that simply add back the tag statistic. Use the ideal submodel with no drift or residual faults. A guarantee uniform over faults must cover this submodel. Analyticity alone gives no useful positive tolerance uniform in circuit size.

## RP2124D · PROVED · A quantitative first-pointer experiment
Keep only the first coordinate for F. Undo the common uniform outer rotation O and form Z=3 Oᵀe₁ Y₁ from a balanced batch. Its mean is c t s for incident vector s, where

    t = sum_j Tr(H_j ρ_j)/3.

Here ρ_j is the derivative in loaded coordinate j and H_j its nominal implemented score. Indeed for a fixed assigned axis, averaging the proper signs kills the intercept and every cross term. The three assignments are equally frequent. The outer average of 3 Oᵀe₁e₁ᵀO is identity. No earlier gate acts. Use F=K Z with scalar K learned on independent tags. On a fixed product fiber at zero, k=EK is common to every bath since the tags have identical law. Its incident derivative multiplies EZ=0. The compensation slope is therefore k c t. More generally even a matrix based on independent tags cannot beat the scalar minimax price in operator norm for this isotropic experiment, since normalized trace is a contraction (take the effective matrix after frame averaging independent of bath and c).

## RP2124E · PROVED · Sharp residual
Let L and H be the positive minimum and maximum of c t over this fiber and gain interval. Normalize by the removed slope λh/3. For a scalar coefficient b=3k/(λh), the maximum error is max(|1−bL|,|1−bH|). Its unique minimum is

    b*=2/(L+H),     residual=(H−L)/(H+L).

The difference H(1−bL)−L(1−bH)=H−L proves the lower bound and forces opposite endpoint errors at equality. A constant realizes it on the specified fiber. With known t only the .003 gain uncertainty remains. With both t and c fixed the price vanishes. No known product is granted for the broader experiment.

## RP2124F · NUMERICAL · Hidden bath penalty
At z=2 write the bath factors as g and (9/80)/g with 1/2≤g≤1. In the rational implemented model the transverse entries are linear in the two factors and the longitudinal ones depend only on the product. Hence t=l+p g+q/g. The [check](checks/control.py) uses the TC2123 block conventions including the rational roots and nominal scores. Imaginary Hermitian entries contribute positively in the real Hilbert–Schmidt pairing of their imaginary coefficients. Recover q as six times the midpoint chord gap, then p from the endpoints. A preliminary factor three failed the independent interpolation assertion and was corrected before certification. Both coefficients are positive. The maximum is at an endpoint and the minimum at the clipped square root of q/p. Enclose the interior minimum by rounding √(pq) down at 110 decimals and adding one last place before doubling. Include both gain endpoints.

[Output](experiments/control.txt) bounds the irreducible fraction of the removed slope by 5.5269–5.5270 percent at .9 capture and 4.4139–4.4140 percent at unit capture. These are neither percentages of total information nor lower bounds on the three-pointer risk.

## RP2124G · PROVED · Calibration price
For n independent training tags at the center, K has a binomial sufficient count. If a single rule must have central expectation k(h)=βh on a nonempty open h interval for fixed β, its minimum variance is β²h(1−h)/n. Conditional on count the patterns are uniform and parameter independent. The conditional means are uniquely determined by their Bernstein polynomial (divide by (1−h)^n and compare coefficients in h/(1−h)). They equal β times count/n. Total variance gives equality only for that statistic almost surely. For independent Z the corresponding extra central second moment over a deterministic mean coefficient is exactly Var(K) E|Z|². This concerns the correction alone. A single known fiber needs no random coefficient. The optimal β of E need not be constant across fibers.

## RP2124H · OPEN · Decision
Exact uniform restoration fails. The priced subexperiment shows why identifying only the product matters even for approximate compensation. It leaves open the uniform squared-risk comparison when response error is allowed. Test the full joint covariance of a deliberately biased three-axis rule against the zero-subtraction rule at the same resource count.
