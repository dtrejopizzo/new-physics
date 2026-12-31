# A finite orientation gap and pointwise collective attainability
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1998 A–F](../phase-1998-oriented-scores/LAW.md). The finite witness and the general asymptotic argument use independent upper bounds. All risks below are at a specified nominal point.

## AO1999A · PROVED · Experiment and claim
Use the two infinite products of 1998E, with b=1/20. For N fresh copies let R_N be the infimum of the summed variances of bounded classical outputs of joint POVMs that have mean zero and derivative matrix I at zero. The POVMs may act collectively in the spatial tensor power. The two directional entropy surfaces coincide by 1998A. For N=1024 we will show

    N R_N(balanced) < 12.4 < 12.6 ≤ N R_N(aligned).

Moreover the two scaled limits are exactly 12 and 12.6. The finite converse for aligned inputs follows from 1998C–E including the entire infinite tail. The upper bound uses only eight sites per copy.

## AO1999B · PROVED · Explicit finite collective readout
Keep the first four pairs of the balanced model. Put h₀=Σ w_i²=(1−4^(−4))/6, e=Σ w_i X_i/√h₀, f=Σ s_i w_i Y_i/√h₀ on them. Let E,F be their copy sums divided by √N. First use Kraus density
    K_x=(2πq)^(−1/4) exp(−(x−E)²/(4q)),    q=1/50,
then measure F sharply. Integration of K_x² gives identity. The first output has variance 1+q at zero and derivative row √(Nh₀)(1,0). Ignoring it conjugates subsequent observables by exp(ipE) averaged over centered Gaussian p of variance 1/(4q), since the spectral kernel on eigenvalues l,m is exp(−(l−m)²/(8q)).

At each p the rotated Y_i equals Y_i cos α_i minus Z_i sin α_i with α_i=2pw_i/√(Nh₀). Its signed sum has zero reference mean because the signs cancel within every equal pair. By product independence its normalized variance is Σ_i w_i²(1−b² sin² α_i)/h₀≤1. The Z terms have zero transverse derivative and the second response row is √(Nh₀)(0,G), where

    G=Σ_i (w_i²/h₀) exp(−w_i²/(2qNh₀)) ≥ 1−max_i w_i²/(2qNh₀).

These responses use the original full tangent restricted to the prefix, with no renormalization of the model. Divide each output by its respective diagonal response. Thus N times the summed variances is at most (1+q+G^(−2))/h₀, strictly below 12.4 by the [rational check](checks/control.py). The Gaussian first output is unbounded. Clip at ±M, center and invert the exact response matrix. As M increases, second moments converge by Gaussian tails and responses converge by integration against a finite signed mixture of shifted Gaussian laws (finite spectrum of E). The second marginal is unchanged. Therefore sufficiently large finite M preserves the strict inequality. This proves existence for bounded outputs without assuming a physically available coupler.

## AO1999C · PROVED · General local law and collective converse
Let A be any accessible von Neumann algebra, including a type III subalgebra, with a normal state family differentiable in predual norm at zero in p finite real coordinates. Write ω for the nominal state and ℓ_i for its derivatives. Assume bounded self-adjoint centered tuples T with ℓ_i(T_j)=δ_ij exist. For a tuple put Z_jk=ω(T_j T_k) and

    H = inf_T { Tr Re Z + ||Im Z||₁ }.

The trace and trace norm are on parameter matrices only. For the bounded-output risk of A show lim N R_N=H. Positive definite quadratic costs reduce to identity by changing parameters and outputs by the same invertible square root. Restriction from a larger algebra means restricting the state and tangent functionals first. This theorem does not impose a cost on implementing collective POVMs.

For any admissible N-copy measurement take its centered first moments M_j. Their complex Gram is dominated by the real outcome covariance C by matrix Schwarz. Slice M_j to site l by the product reference on the other sites, giving centered M_jl in A. These are the orthogonal projections in the product state inner product onto the centered one-site subspaces, as testing against a one-site observable shows. The subspaces are mutually orthogonal. Thus C dominates the sum of their complex Gram matrices. The tuple T_j=Σ_l M_jl on one copy is feasible by product differentiation. Matrix Cauchy–Schwarz gives NC≥Z(T). For any real symmetric D≥Z one has Tr D≥Tr Re Z+||Im Z||₁: rotate Im Z to real skew blocks, then in each block positivity forces the sum of the two excess diagonal entries to be at least twice the absolute skew entry. Remaining diagonal excesses are nonnegative. Hence NR_N≥H. No trace, spectral gap or inverse state density is required on A.

## AO1999D · PROVED · Sequential pointer limit
Fix one feasible tuple and rotate both parameters and tuple by a real orthogonal matrix so Im Z is block diagonal with blocks (0,d;−d,0), d>0, and zeros. Denote the rotated tuple again by T. In this order measure each normalized sum F_j=Σ_l T_j^(l)/√N with the Gaussian instrument of B, variance q_j>0 fixed while N grows. This defines a single record. For arbitrary bounded self-adjoint F the nonselective identity in B follows by finite spectral approximation in norm with integrable Gaussian bounds for each fixed N.

For marginal j ignore earlier readings, hence average over independent earlier kicks p_i of variances 1/(4q_i). Conditional on these integration variables the jth observable is a normalized sum of the same rotated one-copy operator B_j on every site, obtained by successive conjugations by exp(i p_i T_i/√N) in Heisenberg order. Write P=Σ_{i<j}|p_i|. Taylor expansion along the common scale from zero to 1/√N gives

    B_j=T_j + i Σ_{i<j} p_i [T_i,T_j]/√N + O(P²/N)

in operator norm. Indeed the second derivative is bounded by 4||T_j|| (max_i ||T_i||)² P² by the product rule and isometric conjugations. All kick moments are finite. Thus √N ω(B_j) converges in Gaussian L² to −2 Σ_{i<j} p_i Im Z_ij. The nominal second moment of output j equals

    q_j + E_p[ω(B_j²)−ω(B_j)² + N ω(B_j)²].

Its limit is q_j+Z_jj+Σ_{i<j}(Im Z_ij)²/q_i. The mean tends to zero. Its derivative divided by √N is E_p ℓ_k(B_j)→δ_kj by boundedness of the derivatives. These are marginal calculations, requiring no independence of the actual pointer readings.

## AO1999E · PROVED · Calibration, limits and saturation
For the raw vector Y write D_N for its mean derivative divided by √N (rows index outputs). For large N use D_N^(−1)(Y−E₀Y)/√N, undoing the parameter rotation afterwards. This is exactly locally unbiased. The unscaled covariance has bounded trace by D, hence multiplication by D_N^(−1) tending to I does not affect the limiting scaled risk. To work with bounded outputs at each fixed N, clip all readings then recenter and recalibrate. Each marginal before clipping is a Gaussian convolution of a probability supported on [−√N||T_j||,√N||T_j||]. For a derivative the same holds with a finite signed spectral measure of total variation bounded by the N-copy derivative norm, by normality and contractivity of the preceding instruments. Tail convergence thus holds for responses and second moments, and mixed moments converge by Cauchy–Schwarz. Take clipping large enough for arbitrarily small scaled risk error at each N.

Choose q_i=d on the first index of each nonzero block, and q_i=δ>0 elsewhere. For each block the added limiting trace is d+d²/d+δ, and each null direction adds δ. Send δ down to zero only after taking the upper limit in N. Finally infimize over fixed feasible tuples. Together with C this proves the stated limit without assuming an optimizer or interchanging limits. For any fixed tuple and fixed positive widths the Taylor estimates above give convergence, not a uniform rate over all tuples. In particular the symmetric cost inf_T Tr Re Z is reached asymptotically exactly when some sequence approaching that infimum has ||Im Z||₁→0, by nonnegativity of both excess terms.

## AO1999F · PROVED · Consequence for the entropy counterexample
The score families of 1998A are affine in the predual and the bounded tuples of 1998D supply the variational optimizers. C–E and 1998D therefore give the two limits in A. Opposite site orientations remove the mean commutator contribution to collective noise even though the individual directional entropy data do not change. This separates actual local estimation risks, not merely the lower bounds. It does not establish a global minimax theorem, unknown-point calibration, a one-copy advantage or physical feasibility on an electronic platform. A faithful reference is compatible with the argument but the proof only uses normal states and bounded first moments.

## AO1999G · NUMERICAL · Controls
[Exact arithmetic](checks/control.py) checks the finite margin and block cost inequalities. [Output](experiments/control.txt) is not an experimental run or an independent priority review.
