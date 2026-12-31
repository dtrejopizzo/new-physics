# CLOSED · Rank changes do not cost an extra asymptotic factor

## Record check

[603-1](../phase-603-timing-budget/FINAL-MEMO.md) reopens the eigenvalue-floor hypothesis of [602](../phase-602-fixed-delay-rate/FINAL-MEMO.md). [Search limits](bibliography/README.md). The scale selection below is a subsequence argument, not an algorithm for selecting rank from noisy data. Constants and the unrestricted-rank control follow design. No priority inference.

## VWR1 · PROVED · Uniform central-block implication

Fix finite k≥1, M>π/2, and 0<h≤π in the normalized band of FDR1. Consider all trace-one states with rank **at most** k and rms time ≤M. There exist finite C,R₀ depending only on these parameters such that for R≥R₀ the following holds. If two such kernels differ by at most exp(−CR) on every complex slice (z,z−jh), 0≤j≤k, |z|≤3R, their entries at every real lattice pair (lh,ph) inside [−R,R]² differ by at most exp(−R).

Suppose otherwise. Take R tending to infinity with the antecedent true for C tending to infinity and the conclusion false. Call a norm super-small along this sequence if it is at most exp(−AR) eventually for every fixed A>0. A quantity bounded by exp(O(R)) will be called exponentially bounded. Products of a super-small error by exponentially bounded factors remain super-small, as do sums of O(R) such errors with uniform bounds. All estimates below are uniform in the indicated windows.

Factor K(z,w)=g(z)f(w) as in FDR1, padding with zeros to dimension k. Use primes for the second kernel. Each factor at imaginary height y has norm ≤exp(|y|)/√π. For j consecutive points starting at z with spacing h write F_j(z) for their column matrix of f values, B_j(z) for the corresponding row matrix of g values and G_j=B_j F_j. On the real axis G_j=F_j* F_j. Every minor here is a Fourier integral with frequency support and total variation bounded solely in terms of k, by expanding products of band functions. Define

    b_j(R)=max_{|t|≤R} det G_j(t),     1≤j≤k+1.

Pass to a subsequence on which all R⁻¹ log b_j have extended limits, using log 0=−∞. The last determinant is zero, and the first maximum is bounded below by a positive constant since at least 3/4 of the mass lies in [−2M,2M]. Choose the largest m with finite limit. Thus b_m≥exp(−cR) for some fixed c and b_{m+1} is super-small. The corresponding primed determinants differ by super-small amounts for |z|≤2R: all needed lags are ≤k, reversed entries follow by conjugate reflection, shifts are bounded by kh, and determinant cofactors are exponentially bounded. In particular the primed b_{m+1} is super-small as well.

### Two analytic estimates

First, each (m+1)-row minor of F_{m+1} and its primed analogue is super-small on [−R,R] by the real Gram determinant identity (sum of squared minors). For m=k the exterior product is simply zero. These minors remain super-small on |z|≤2R. Indeed interpolate at d+1 equally spaced points of [−R,R] for d=ceil(LR) with fixed L. At |z|≤2R the sum of absolute cardinal weights is at most (3d)^d/d!≤10^d by the spacing 2R/d and the binomial sum. On the radius 10R contour the remainder is bounded by 2 exp(O_k(R)) (3/9)^(d+1), using the nodal polynomial ratio and the bounded frequency support. The exponential growth constant is independent of L. Choose L large enough for each desired error exponent before taking R large. Hence the exterior volumes on the complex disk are super-small too.

Second, there is a closed set of heights in [0,R] of length at least R/2 with |det G_m(x+iy)|≥exp(−c'R) throughout |x|≤R for a finite c'. To see this, use the proof of FDR1 with the real maximizing point t₀ now anywhere in [−R,R]. Approximate the determinant on |z|≤2R by its Taylor polynomial of degree d=ceil(DR) with D>c sufficiently large. Its remainder is ≤C_k exp(4kR)(4ekR/(d+1))^(d+1)≤exp(−12d) eventually, by frequency support ≤2k. Its value at t₀ has modulus ≥exp(−cR)/2. For roots outside radius 4R the distance ratio to the distance from t₀ is ≥1/3 on the square. For other roots the ratio is ≥|y−Im root|/(5R). As in FDR1 the mean positive log loss per root is ≤4. At least half the heights have total loss ≤8d. Subtracting the Taylor error proves the assertion, taking the closed set defined by the final modulus inequality. The same heights work for the primed determinant after increasing c' by one. No lower bound on individual state eigenvalues entered.

### Moving subspaces on a good line

Use all lattice points lh+iy with |lh|≤R at a good height. Now subscript j denotes the **start index** of an m-point window. Write F_j,B_j,G_j for its matrices. Every G_j and G'_j has exponentially bounded inverse by the determinant estimate and the cofactor formula. Each F_j has exponentially bounded left inverse G_j⁻¹ B_j. Its Euclidean m-volume is therefore at least exp(−O(R)). The distance of the next column to its range equals the augmented (m+1)-volume divided by this volume, by orthogonal projection or Gram–Schmidt. It is super-small. The same holds for the preceding column and for the primed matrices.

Let P_j be the orthogonal projection onto ran F_j. Thus (I−P_j)F_{j+1} is super-small. Since the left inverse is exponentially bounded, (I−P_j)P_{j+1} is super-small as well (apply the left inverse to vectors already in the latter range). The reverse bound gives super-small ‖P_j−P_{j+1}‖ by subtraction and adjunction. Telescoping shows that **any** two window projections differ by a super-small amount. This holds separately for the primed family. The oblique projection F_j G_j⁻¹ B_j fixes ran F_j and has exponentially bounded norm, so it reproduces every F_l up to a super-small error.

### Comparing distant entries

Define S_j=F'_j (G'_j)⁻¹ B_j. For l=j,j+1 the measured blocks B_j F_l and B'_j F'_l differ by super-small amounts since the greatest lag is m. Thus S_j F_l equals F'_l up to a super-small error by the primed oblique projection estimate. It follows that (S_{j+1}−S_j)F_{j+1} is super-small. This statement on a subspace suffices: the left inverse gives the same bound on P_{j+1}, while every F_l is super-close to P_{j+1}F_l and both S matrices are exponentially bounded. Hence (S_{j+1}−S_j)F_l is super-small uniformly in l. Sum over adjacent starts to obtain S_j F_l=F'_l up to super-small error for all j,l. Since B'_j S_j=B_j exactly, all distant blocks B_j F_l and B'_j F'_l agree to super-small accuracy. This avoids multiplying O(R) inverse condition numbers.

Finally interpolate each entry difference as a function of common imaginary shift at ceil(20R)+1 good heights as in FDR2. The cardinal weight sum ≤24^ceil(20R) preserves super-small errors and the contour remainder ≤2 exp(16R)7^(−ceil(20R)−1) is o(exp(−R)). This contradicts the chosen real entry discrepancy and proves the uniform implication. The [arithmetic checks](checks/frame.py) illustrate constants and [oblique residuals](experiments/frame.txt), not the compactness argument.

## VWR2 · PROVED · Minimal delays, variable rank, fixed timing blur

In the [TMB2](../phase-603-timing-budget/FINAL-MEMO.md) aperture experiment keep the common calibrated phase, fixed known timing laws meeting TMB1, and kh<2a with room for the selected bin supports. For all ranks up to k, including unknown rank, the optimal expected trace-distance risk with B fixed-catalog scalar generators and N copies has order

    Θ( max{ 1/(B+1), log log N / log N } ).

For the upper bound repeat TMB1–2 with 200D replaced by C from VWR1, using a fit over the full compact rank-at-most-k class. Calibration still has a uniform signal by MMR2. The continuation radius can be reduced by a constant depending on C. Equivalently the fit itself only needs n of order min(B,log N/log log N) as there, since the radius is used only in its error analysis. FDR2 sampling bounds the central trace norm by √(2k) h(2R/h+1) exp(−R) and the tail by 4M/R. Thus the same upper order holds with just k fixed positive delays plus zero. The constants are nonconstructive. The pure subclass supplies both lower bounds without a mixed-state slack assumption.

## VWR3 · NO-GO · Why a fixed rank cap matters

For any m fixed positive delays, the [FRP1](../phase-600-finite-rank-packet/FINAL-MEMO.md) invisible pair has ranks m+1 and finite time moments because its orbitals are smooth compact-band functions after Fourier transformation. Mix each with the same first sine mode at weight 1−δ. For every M>π/2 a sufficiently small fixed δ>0 puts both mixtures in the moment class. They remain distinct with trace distance δ since the original positive and negative parts have orthogonal supports. Every measured slice, including any timing average of it, still coincides. Thus a fixed finite lag list fails for unrestricted rank. This does not decide the exact minimum lag count inside every small moment ball of rank m+1 since mixing can raise the rank by one.

## OPEN

Determine whether the extra rank in VWR3 can be avoided at arbitrarily small moment slack. Test how the information law changes under nonideal excess filtering and unknown electronic backgrounds. An asymptotic risk order does not yet price the number of launches needed for a specified laboratory error.

## VWR4 · PROVED · Post-design resolution of the extra-rank issue

The following refinement resolves the first question above. For m arbitrary distinct positive delays put k=m+1. Choose the real-time envelope u of FRP1 with unit norm and rms strictly below M. Indeed in centered spectral coordinates smoothly cut off the real even first Dirichlet mode near both endpoints and renormalize. Its linear boundary vanishing bounds the contribution of a cutoff derivative O(1/ε) in strips of width ε by O(ε) in squared L² norm. Thus the approximation converges in H¹ and the inverse Fourier transform is real. A common carrier can be restored at the end.

On the real span of the 2k vectors t^j u the FRP1 operator D is i times a real invertible skew operator A. Write the real space as the unit direction u plus its orthogonal complement. The compression of A to the complement has a one-dimensional kernel: Ax must be proportional to u, and A⁻¹u is orthogonal to u by skew symmetry. Its remaining skew rank is 2k−2. Choose orthonormal pairs e_j,f_j there putting the compression in two-dimensional skew blocks with coefficients s_j>0. This follows by taking an eigenvector of the positive symmetric minus square on its range and pairing it with its normalized image, then iterating on the invariant orthogonal complement. Consequently

    A = v uᵀ − u vᵀ + Σ_{j=1}^{k−1} s_j (f_j e_jᵀ − e_j f_jᵀ),     v=A u.

For δ>0 form positive operators R_± by adding the outer product of u ± iδv to the sum of δs_j times the outer products of e_j ± i f_j. All outer products here are ket times conjugate bra. Direct expansion gives R_+−R_−=2δD. Both traces equal 1+δ²‖v‖²+2δΣ s_j. Each has rank exactly k by independence (only the first vector has a component on u). Normalize by the common trace. The states are distinct and agree on every chosen slice. In this fixed finite span all time moments are finite and the second moment is continuous in the matrix entries. Both approach the projector on u, hence satisfy the rms bound for small enough δ. The argument includes m=0. Therefore fewer than k fixed positive delays cannot give injectivity even at arbitrarily small positive moment slack in the rank-at-most-k model. This necessity concerns the slice receiver with no extra energy data.
