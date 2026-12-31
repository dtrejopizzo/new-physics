# A summed bound with independent local weights

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [AP1827AK–AL](ROUTING.md) with heterogeneous donor coefficients. The tested strips and fee were selected after exploration. The [rational certificate](checks/traffic.py) reuses the reviewed [endpoint calculation](checks/regular.py). See the [transcript](experiments/traffic.txt).

## AP1827AN · PROVED · Heterogeneous traffic
In the center experiment of ROUTING replace common x,y by x_i,y_i. The active missed compressions are x_i |u_i⟩⟨u_i| + y_i |v_i⟩⟨v_i|, with the same two matched plus directions in local bases. Allow arbitrary intersite routing. Suppose all active x_i belong to **one** of the following intervals:

    [0.94,0.97], [0.97,0.99], [0.99,1].

The y_i may vary independently throughout [0,1] subject only to projection feasibility. The u and v labels may be chosen locally before applying the test. With the block notation of ROUTING let A be the flag-to-flag block. Then

    J ≤ 5/9 − Σ_{i≠j}|A_ij|²/(25N).

This estimates the normalized two-axis mean, with wholly omitted copies allowed and retained rank 2N. It does not require a sitewise bound on the fraction of partner traffic entering flags.

### Accounting
Put X_i=x_i(1−x_i), Y_i=y_i(1−y_i). By idempotence the squared exterior flag and partner column masses are X_i and Y_i. Let b_i Y_i be the squared mass of the partner column entering flags, setting b_i=0 for Y_i=0. By Hermiticity

    Σ_i (b_i Y_i−X_i) = −Σ_{i≠j}|A_ij|².

Use the left endpoint l of the common strip for all endpoint repairs. The charge argument of AP1827AK only needs x_i≥l and a vanishing local flag-partner cross entry. Consequently after separate reciprocal domination each donor has flag cost M₀ and partner cost M₁+b_i T, T=M₀−M₁, in the notation of REGULAR. Indeed the uncorrected fraction of the partner column is exactly b_i, while the corrected fraction is 1−b_i. Summation of these priced rows yields a global upper bound. No averaging of x_i or y_i occurs.

### Fixed trial at a reference fraction
Suppress the site index. Fix r=1/3 and use the UNEQUAL programs with flag matrix M₀ and partner matrix M₁+rT. Use the resulting dual tests even when b differs from r. Call the two-axis average optimum F_r. The trial then costs

    F_r + (b−r)c,
    c = y/[4(1−y)] Σ_axes w* T w,
    w = (M₁+rT)⁻¹ (l₂,z₂,h₂)ᵀ

where the three forms are evaluated at the optimizing primal vector of that axis. To see this, the partner term in the primal is −y/[2(1−y)] times the inverse-matrix quadratic. Its derivative in the matrix direction T is positive y/[2(1−y)] times w*Tw. The positive definite normal equations remove the optimizer derivative by stationarity. Equivalently complete squares in the dual and differentiate its minimized cost at r. The dual cost of fixed tests depends affinely on b, so this first derivative gives the exact trial cost throughout the interval. The orthogonal rotations of the two local axes preserve their sum separately at each site. Unit eigenvalues use the limit from below, as detailed below.

The certified local comparison is

    (5/18)(4−x−y) − F_r + (r−b)c + (bY−X)/25 ≥ 0.

Only b=0 and b=1 need checking by affinity. Summing and using the accounting identity and the retained rank proves the result.

### Exact polynomial proof
For each axis let d be its positive normal determinant multiplied by (1−x)³(1−y)³. Both d and all optimizer coordinates multiplied by d have separate degrees at most three by the rank-three updates and Cramer's rule. Multiply the comparison by (1−y) times both d squares. The extra factor clears the explicit denominator of c. Separate degrees are at most 14 and 15, including the fee. The replay solves the tensor Bernstein interpolation systems at 15 by 16 distinct nodes in each strip for each endpoint. It verifies an independent off-grid value, both reciprocal signs, and positive definiteness of T. Nonnegative Bernstein coefficients after exact subdivision on 18 leaves in total prove the inequalities throughout. At q=1 the corresponding row forms vanish under the constraint. More precisely a positive definite base matrix plus a diverging squared-constraint penalty converges in the optimizer to the constrained solution by boundedness and uniqueness. If y tends to one with x fixed below one, the partner forms are O(1−y) by the normal equations and full row rank of the partner forms (or restriction to their range). Thus c tends to zero there. At x=1 take the x limit first with fixed y<1 and then apply the same argument on the flag constraint kernel. This justifies the trial at corners with no division by a zero exterior mass.

## AP1827AO · PROVED · Saturating the cross fraction
Take 51 active sites. Let U be the uniform flag-plus vector on sites 2 through 51. Miss flag-plus site 1, the 49-dimensional complement of U on those 50 flag modes, and 15 orthonormal Fourier partner-plus modes on sites 2 through 51. Also miss √(7/10) U + √(3/10) v₁. These subspaces are mutually orthogonal. The local cross diagonals vanish because U avoids site 1. The weights are x₁=1, x_i=0.994 elsewhere and y_i=0.3 everywhere. The first partner column sends all its exterior mass 0.21 into flags, hence b₁=1. The total unused flag mass in the accounting identity is 441/5000. Missed rank 66 on the active sector leaves 138 modes. Add 18 wholly omitted copies for N=69. The theorem gives a strict upper bound below 5/9 without estimating an attained value.

## AP1827AP · NO-GO · One worst-endpoint price
Using l=0.94 throughout [0.94,1] with the same r fails at x=0.999, y=0.1, b=0 even before charging the fee, by the exact negative gap in the replay. Every nonnegative fee only lowers this local gap. Such a local pattern is feasible by separate Fourier projections, for example with 2000 active copies and ranks 1998 and 200, retaining 5802 modes in 2901 total copies. This defeats the fixed local trial, not the physical bound. Next price each endpoint by its own x_i and test joint domination across strips. General four-orbital compressions remain open.
