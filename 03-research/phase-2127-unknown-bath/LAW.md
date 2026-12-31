# A strict minimax gain without a bath oracle
## Record check
[Design](DESIGN.md), [screen](bibliography/), [JM2126](../phase-2126-joint-minimax/LAW.md), [SB2112](../phase-2112-short-batches/LAW.md), [DR2122](../phase-2122-dark-record/LAW.md). The priors, fits and interpolation implementation were chosen after exploration. Independent proof and priority review pending.

## UB2127A · CONDITIONAL · Decision experiment
Use JM2126A–C including its three scores and proper balanced loaders, 83 batches of 1200 unknown incident preparations each, independent Gaussian line pointers and diffusion variance 1/4. Compare expected squared Euclidean error of the raw Bloch vector over all directions and squared radii x in [0,1/√100000]. Both classes optimize over the same unknown stationary bath factors γ in [1/2,1], β in [9/80,9/40] and common translation multiplier c in [.997,1.003]. The supremum is taken after fixing the estimator, separately for each known capture setting.

    estimator = mean_i (α+k H_{−i}) Y_i − λ T.

H_{−i} is the fraction of dark tags outside batch i, Y_i its three pointer positions divided by 1200, and T the all-site mean of signed loader longitudinal axes times their binary tags. Undo the common rotation. The baseline allows any real α,k and fixes λ=0. The joint family also optimizes λ. No extra samples or state labels are used. The maximum diffusion is least favorable by JM2126A. The result concerns these two families, not arbitrary processing of the record.

## UB2127B · PROVED · Common coordinates and continuous radius
Write u=2γ−1, v=80β/9−1. Then z=(1+u)(1+v) and h=h₀−d_tag(z−1) by DR2122D. Let L be the augmented risk matrix of JM2126C. The common vector w=(α,k,λ,1) is mapped by R_h to (α+h k,k,λ,1). Thus risk is wᵀR_hᵀ L R_h w. The transform is inside each nuisance evaluation, including the prior. Averaging before this transform would grant an unavailable nuisance-dependent gain.

The averaged local responses and h are bilinear in u,v because each density block is. The mean pointer second moment K is at most biquadratic, including all sixteen ordered corner products. The three covariance coefficients b_j of JM2126B are biquadratic. Consequently D has degree at most three in each bath coordinate, E at most four, and S at most two. The gain transformation increases the degrees of K by at most two and of D by at most one. V already has degree at most four and is unchanged. The remaining terms have degree at most four by direct multiplication. Radius degree in x is at most two. These statements apply to the computed polynomial obtained by interpolating the corner contractions, even when a contraction was rounded. The response expansions through order 34 and outside multipliers c give degree at most 70 in c.

## UB2127C · PROVED · Uniform perturbation
Use the JM2126E arithmetic at all four bath corners. The Taylor norm uses the same L=1.005001005 for every c. Corner density and derivative entries have magnitude at most one and trace norm at most one for the central state and the half-difference of opposite input states, respectively (the root mesh allowance is included in SB2112C). Thus the scalar RMS and product errors of SB2112C apply to mixed corner pairs by Cauchy. Interpolation weights are nonnegative with sum one, also for ordered pairs. No interpolation norm penalty is needed for these pointwise errors. In particular K error stays below 10⁻¹³ and each response error below 2·10⁻¹⁵. The same bounds |a_j|<2, |b_j|<.001 and h<.1 hold throughout. By JM2126E the matrix error in local coordinates is bounded by 10⁻¹² in operator norm, including the downward squared-radius endpoint approximation scaled by the normalized radius. Since ‖R_h‖≤1+h, and prior evaluation truncates each local entry toward zero at 22 decimals (norm cost ≤4·10⁻²²), the common-coordinate error is bounded by δ=2·10⁻¹². This is an error on values before taking the supremum. It is never applied as an error on individual Bernstein coefficients.

## UB2127D · PROVED · Adversarial lower bounds
At the outer squared radius take the three points in (u,v,c)

    A=(0,0,.997), C=(0,0,1.003), Z=(1,0,1.003).

For each fit form the mixture (1−s)[(1−r)A+rC]+sZ of their common-coordinate matrices. The letters in this expression denote matrices, not averaged physical settings. Subtract δI. The resulting quadratic is a lower bound on worst loss at every coefficient vector, including unbounded coefficient choices. Minimize it exactly in the two or three free coordinates by rational elimination. Every pivot is checked positive. The priors can differ because each is only a lower certificate. No assumption that these points exhaust the active set is required.

## UB2127E · PROVED · Continuum upper bounds
For a fixed rational w, evaluate the computed risk as a polynomial in c at the 5×5×3 equally spaced nodes in u,v and normalized squared radius. Invert the degree 4,4,2 Bernstein evaluation matrices along their respective axes. They are nonsingular since a degree n polynomial vanishing at n+1 distinct points is zero and the Bernstein basis is independent by division by (1−t)^n. This reconstructs exact control polynomials, not sampled upper bounds.

For each control polynomial evaluate Horner's rule homogeneously. At stage i use formal barycentric coordinates p,q with p+q=1. Multiply the preceding homogeneous polynomial by (997p+1003q)/1000 and add the next scalar times (p+q)^i. With denominator scaled by 1000 each stage this gives the integer recurrence in bern(). Divide each final monomial coefficient by its binomial multiplicity and the common denominator. The largest resulting number bounds the polynomial throughout the multiplier interval. The other three Bernstein bases are also nonnegative partitions of unity. Hence the maximum over all controls plus δ‖w‖² is a feasible worst-risk upper bound over the entire box.

## UB2127F · ARGUED · Search history
Balancing only A and the opposite high-gain corner missed a larger loss at Z. Replacing that corner by Z still left a larger loss at C. Nested bisection on the two prior weights with unconstrained quadratic minimization suggested the following rational choices. Search diagnostics are not used as proof. The [check](checks/control.py) independently tests the displayed witnesses from scratch.

| Capture | Dimension | r | s | α | k | λ |
|---|---:|---:|---:|---:|---:|---:|
| .9 | 2 | .629203736 | .001037913 | 5.12155312 | 24.89419056 | 0 |
| .9 | 3 | .631504952 | .001027459 | 5.13112493 | 23.71205976 | −.43212877 |
| 1 | 2 | .701114594 | .000983223 | 4.39592008 | 19.50115040 | 0 |
| 1 | 3 | .703339993 | .000973655 | 4.40465166 | 18.61500499 | −.37436374 |

## UB2127G · NUMERICAL · Certified strict inequalities
[Output](experiments/control.txt). Bounds are outward in trillionths of squared Bloch error. The printed maximizing control index is a polynomial control, not a claim about an exact least favorable state.

| Capture | Baseline minimax ×10¹² | Joint minimax ×10¹² | Saving lower ×10¹² |
|---|---:|---:|---:|
| .9 | 194152258–194154905 | 194089609–194092021 | 60238 |
| 1 | 169636443–169638067 | 169579465–169580952 | 55491 |

The saving uses the unrounded baseline lower minus joint upper before flooring. Each upper uses a single fit over every nuisance value. In both cases adding a fraction of the signed orientation record beats every affine leave-out gain without that term in worst raw risk. This is compatible with [OR2125G](../phase-2125-orientation-risk/LAW.md), which fixed the gain and required pointwise improvement. The magnitude is small. It does not establish a macroscopic gain or a fundamental uncertainty principle.

## UB2127H · OPEN · Physical scope
The argument compares unprojected Gaussian-line records. For finite Fourier readout one needs a two-sided transfer for the comparator as well as a feasible upper bound, including possible unbounded coefficients. The projected loss is no longer a quadratic form. Test finite memory first and keep projection, drift and residual faults separate.
