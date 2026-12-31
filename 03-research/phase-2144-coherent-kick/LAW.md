# A coherent rotation separates the nine-pointer record at eighth order
## Record check
[Design](DESIGN.md), [screen](bibliography/), [weak envelope](../phase-2143-weak-envelope/LAW.md), [specified receiver](../phase-2142-lifted-record/LAW.md), [dual direction](../phase-2138-orbit-readout/LAW.md). The cosine generator and small rotation factor were selected during analysis. Independent priority and proof review open.

## CK2144A · CONDITIONAL · Decision comparison
Use WE2143A with h=√n s, |h|≤H. Write C_n for the minimax squared risk in h using arbitrary processing of LR2142C's exact nine positions and its entire classical product pilot, with R=H/√n. No access to postmeasurement quantum memory. Write V_n for the unrestricted joint risk on the same n input triples. For both captures we obtain

    liminf_{H→0+} H⁻⁸ (liminf_n C_n(H) − limsup_n V_n(H)) ≥ 10⁻¹⁵.

This concerns a particular record, with arbitrary quantum controls in the competing class. It gives no lower bound against other classical-output apparatus. WE2143 gives the reverse order bound O(H⁸).

## CK2144B · PROVED · No hidden fine-scale information in the positions
Fix the minimum bath and put a uniform prior on the sphere |h|=H. The pilot law differs in total variation from its central law by o(1), uniformly: each bounded finite-outcome H_45 measurement has probabilities perturbed by O(1/√n), with nonzero central probabilities bounded below by faithfulness. Its squared likelihood ratio has central mean 1+O(1/n), so independence and m=o(n) give the claim by Cauchy. This replacement leaves the conditional position kernel unchanged.

For any sequence of fitted products tending to the true z and h converging, LR2142C–D give conditional weak convergence of the positions scaled as total divided by √N to N(F(γ,z)h,V(z)), with h in the limit understood. At these radii the center shift error is O(H|z'−z|). In fact convergence is in total variation. Here are details since arbitrary decision rules require it.

In the pointer momentum representation the characteristic function at t integrates the overlap of initial profiles at p and p−t/√N times the product over sites of expectations of U_i(p)* U_i(p−t/√N), where U_i is the ordered product of the nine local rotations. This follows by translation of the momentum argument. Absolute profile overlap integrates to at most one. Both arguments must lie in the pointer cube of width L/√N, L≤N^(1/8). For |t|≥1 in this overlap the unitary difference product equals

    I + i t·A_i/√N + E_i,     ‖E_i‖≤C L²/N,

by bounded generators. Its squared centered state norm is one minus squared modulus of its expectation. The averaged centered variance of t·A_i is at least c|t|² for large N by LR2142B, continuity and positive limiting V. The triangle inequality in the direct sum of centered state norms gives averaged squared norm at least c|t|²/(4N), since L²/√N→0. The product modulus is therefore at most exp(−c|t|²/8). Outside overlap it vanishes. Fourier inversion and dominated convergence give uniform density convergence, then L¹ convergence by tightness. This argument applies along all such sequences, so compactness and pilot consistency permit replacing the joint experiment by the independent central pilot and this Gaussian uniformly in h. Clipping decisions to the ball bounds the loss by 4H².

## CK2144C · PROVED · Classical floor
For the limiting Gaussian at that corner the likelihood relative to zero is exp(h·X−a|h|²/2), X=FᵀW x, with x the lifted observation. Thus X has mean a h and covariance aI. Write g(x) for the sphere posterior mean given X=x, the gradient in x of log(sinh(H|x|)/(H|x|)). This follows by integrating the polar cosine uniformly on [−1,1]. Let B_H be its sphere Bayes risk. Then liminf C_n≥B_H. We use the exact bounded g, with expansion

    g(x)=H² x/3 − H⁴ x |x|²/45 + O(H⁶ |x|⁵).

Taylor expansion gives the bound for H|x|≤1 and |g|≤H suffices outside. Spatial derivatives of every fixed positive order are bounded by constants times H to one plus that order, by differentiating the tilted sphere averages.

## CK2144D · PROVED · A realizable limit of ordered rotations
Use all n sites. Let X_j now denote the normalized sums (divisor √n) of the three fixed scores of WE2143B and P the same normalization of L(e_z × O e₁) from OR2138B. Choose an independent uniform orthonormal frame of proper orientation in signal coordinates, replacing each e_j on the input side of O by that frame vector and rotating the final estimate back. The output-side e_z stays fixed. Write Y=X₁+P. Before reading X apply exp(−i ε cos Y), ε=−k H², k=10⁻⁵. Read the three positions by the LR2142C pointer scheme on X alone with L=n^(1/8), then use g. Every operation is a finite-size unitary or a pointer measurement. No bath input is used.

For clarity the following limit calculus follows directly from products. For a fixed finite word of exponentials of i times real linear combinations of normalized sums, the limiting expectation is the classical Gaussian characteristic function of their sum multiplied by

    exp(−i Σ_{l<j} Ω(b_l,b_j)/2),

where Ω is the averaged central expectation of the local commutator divided by i, b_l are the linear forms, and the Gaussian uses averaged centered real covariance and signal response. Indeed expand each site word to second order in 1/√n, take its scalar expectation and logarithm, and sum. The first-order central means sum to zero by loader balance. The squared first term in the logarithm centers the covariance. Ordered cross terms contribute the stated phase. Remainders cost O(n^(−1/2)) in total for fixed frequencies, uniformly on compact parameters.

The three X have zero mutual Ω for every bath by balance. Their real covariance is v_c I with v_c≤v from WE2143B (subtract individual means) and response r h in frame coordinates. P has zero real cross covariance with X: the transverse real Gram of the fixed L_x,L_y under the true real central state is scalar by occupancy blocks (the two off-block matrices differ by a phase), with zero longitudinal cross terms. Rotation averaging contracts this Gram with a skew matrix. Likewise P has zero signal response since the transverse response has zero off-diagonals by reality. Ω(X_j,P)=d δ_{j1} by averaging, with d=2 tr σ[L_x,L_y]/(3i) at the bath in question. At the base corner v_c=a, d>0 and the variance p of P is ≤1 by the unit score bound of OR2138B. All covariance and phase parameters are smooth in the bath and both variances stay positive by faithfulness and nonconstant local scores.

To justify actual pointer readout after the kick, expand exp(−iε cos Y) in exponentials exp(i lY). Its power series has absolutely summable coefficients even with any fixed polynomial weight in l, since order j has frequencies ≤j and absolute coefficient sum ≤|ε|^j/j!. For each fixed right-hand frequency the input is rotated by site angles O(|l|/√n). The LR2142C–D Duhamel comparison of the position characteristic function with exp(i t·X) still applies on this vector, since the additional rotations change the site states by O(|l|/√n). Left frequencies are unitaries of norm one. Truncation and the word limit prove convergence for the kicked outputs, including along convergent parameter sequences. Bounded continuous losses therefore transfer to the large-n limit.

## CK2144E · PROVED · Risk kernel and worst case
In that limit write x,p' for independent classical Gaussians with means r h,0 and covariance v_c I,p. For any bounded continuous test f of X, the ordered term with left exp(i lY) and right exp(i jY) evaluates to

    E exp(i(l+j)(x₁+p')) f(x+(l−j)d e₁/2).

This is the preceding phase rule on characteristic functions. The extension follows by Fourier inversion on smooth compact tests and approximation, with tails controlled by Cauchy on the two shifted diagonal laws. Equivalently the absolutely convergent sum of these complex measures has the measured characteristic function. Use f_h(x)=|g(x)−h|². Frame averaging makes risk radial. The worst case for sufficiently small H is the sphere at the base corner, as follows.

Write |h|=H q, 0≤q≤1. Uniformly including first derivatives in q and bath factors, the risk is

    H² q² + H⁴(v_c/3 − 2r q²/3) + O(H⁵).

Indeed the constant term of f is unaffected by conjugation. The remainder is O(H³) with polynomial growth in x, so terms from the kick cost O(H⁵). For the unrotated term insert C and integrate. The derivative bounds follow by differentiating Gaussian densities and shifted tests under the series: variances are bounded away from zero and polynomial frequency weights are summable. For the expansion of first spatial derivatives of g use Taylor on the unit scaled ball and the global derivative bound outside. Thus q<1/2 cannot maximize and the derivative on [1/2,1] is positive. At q=1 the fourth-order disadvantage relative to the base is at least (r−a)/3 since v_c≤v≤r. By WE2143G bilinear interpolation r−a dominates a positive multiple of the distance from the base vertex. The derivative remainder O(H⁵) cannot reverse this for small H. This proves the corner and sphere reduction, also for ε=0.

## CK2144F · PROVED · A strict signed correction
At the base average over the sphere. Write y=x₁+p', δ=d e₁/2. Differentiating the risk at ε=0 gives the expectation of i[cos Y,f_h(X)], hence by E

    −E sin(y) [f_h(x+δ)−f_h(x−δ)].

Conditional on x the mean of h is g(x), independent of p'. The bracket after conditioning becomes

    (g(x+δ)−g(x−δ)) · (g(x+δ)+g(x−δ)−2g(x)).

The first factor starts with H² d e₁/3. The first component of the second starts with −H⁴ d² x₁/30 by C. Thus the derivative divided by H⁶ tends to d³ a exp(−(a+p)/2)/90, using the centered Gaussian sine moment. Reversing the commutator sign would reverse the required rotation. At d=0 this test gives no improvement.

The coefficient of ε² divided by H⁴ tends to d² E₀ sin²(y)/9. Indeed the linear term in x from −2h·g has zero second commutator since [Y,X₁]=−i d in the phase calculus and the first commutator is a function of Y. For the quadratic term H⁴|x|²/9 conjugation replaces X₁ by X₁−ε d sin Y, leaving other axes fixed. These polynomial identities follow by differentiating the word rule at zero frequency. Remaining terms are O(H⁵) in Gaussian integrals. Terms of degree ≥3 in ε cost O(|ε|³ H³) by the series estimate after removing the constant loss. With ε=−k H² we therefore improve over B_H at order H⁸ by at least

    k d² (d a exp(−(a+p)/2)/90 − k/9).

## CK2144G · NUMERICAL · Certificate
[Code](checks/control.py), [output](experiments/control.txt). OR2138F's root mesh, central solve and 10⁻⁶⁵ allowance certify d from below and a>.15. Since a,p≤1 the exponential exceeds 1/3. Both resulting rational coefficients exceed 10⁻¹⁵. This is a conservative asymptotic coefficient, not a finite shot prediction. B–F establish A.

## CK2144H · OPEN · Interpretation
The first-order score readout can preserve local information yet lose bounded-prior decision performance. The strict comparison uses no interaction-induced violation of Wick or of preparation uncertainty. Determine the optimal eighth-order coefficient and whether a feasible device can exploit the effect. Independent proof and priority audits remain open.
