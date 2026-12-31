# CLOSED · Uniform self-calibration through arbitrary two-score rank changes

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Use [CT1375](../phase-1375-calibration-transversality/FINAL-MEMO.md) throughout: fixed bounded noncommuting generators X,Y, zero mean commutator, unknown stationary affine null in the finite-dimensional uniformly dominated family of [BO1372](../phase-1372-bending-orbits/FINAL-MEMO.md), compact convex coordinate region, independent copies, ideal instruments. Require constant signal means (subtract them) and uniform tangent separation κ>0. Both signals remain on. Count all retained systems in the depth. No external calibration.

**Claim.** The optimal maximum efficient fractional loss with extensive nuisance Fisher information and depth cap N has order

F_N=min(N^(−1/2),1/(Nr²)),

omitting the reciprocal at r=0. Here r is the maximal unit-plane orbit derivative norm. Constants may depend on the fixed model, including κ, but not on the true null or smaller orbit response. This strengthens CT1375D from a schedule with logarithmic overhead to the known-point order. Necessity for uniformly vanishing efficient loss with extensive nuisance information is CT1375B. The result is local in the signal parameters and does not establish an efficient global estimator.

## US1378A · PROVED · A two-step correction at the sampling scale

Use the [PC1376A](../phase-1376-polynomial-calibration/FINAL-MEMO.md) coordinates (x,z) with null mean (θ,0). Use disjoint groups for the finitely many original projection expectations spanning those coordinates, then take the specified affine combinations. The two orbit columns at θ are (a_j,b_j), j=1,2, with

|Σ t_j a_j| ≤ C |Σ t_j b_j|

for all real coefficients by κ. Extend the columns to all x by evaluating at the nearest feasible θ, preserving this inequality and uniform Lipschitz bounds. Write R=max |b_j| at x. All derivatives below for Lipschitz maps can equivalently be read as local difference bounds.

Set σ=n^(−1/2), ε=Kσ with K≥1 a large model-dependent constant fixed later. For each pivot j let k be the other column and put

d=max(ε,R/4,|b_j|),   H=a_j b_jᵀ/d²,   P=I−b_j b_jᵀ/d²,
m=a_k−H b_k,   w=P b_k,   G=m wᵀ/(|w|²+ε²).

H,P,G are bounded uniformly because |m|≤C|w| by using the same elimination coefficient on both columns. H,P have local Lipschitz bounds C/(R+ε) by the quotient rule or the difference of the two fractions. Thus m,w have bounded Lipschitz constants and G has local Lipschitz bound C/(|w|+ε). Define

y=x−H(x)z,    f_j(x,z)=y−G(y) P(x) z.

Using y in the second correction protects it against the first rotation. Blend the f_j with weights proportional to (|b_j|−R/3)_+ for R>0. Multiply that blend by a piecewise linear cutoff zero below 3ε and one above 4ε and give the remaining weight to x. Call the result f. All weights have local Lipschitz bound C/(R+ε) where used. On an active pivot d=|b_j|, so H b_j=a_j and P b_j=0.

Here are the estimates needed for the meter. Constants in this part are independent of K. Write D=|x−θ|+|z| and L(x) for the weighted average of H+GP at x with zero for the identity branch. Then

1. |f−x|≤C|z| and |f−x+L(θ)z|≤C D²/ε by the Lipschitz bounds.
2. The local Lipschitz bound of f is C(1+D/ε)² by composition.
3. The local change per unit displacement along either true column at θ is bounded by C(ε+D)(1+D/ε)².

For the third bound it suffices to use the columns at x by item 2. Differentiating weights costs O(|z|) because the column size is O(R) and each correction is O(|z|). The identity branch contributes O(ε) when active. On a pivot the changes of y and Pz along the pivot column are O(|z|), and along the other column they are m and w respectively up to O(|z|). This follows by differentiating only the explicit variables first; variations of H,P cost O(R|z|/(R+ε)). In the second case |m−G(y)w|≤C(ε+|z|) by replacing m,w by their values at y and using |m(y)|≤C|w(y)|. The variation of G(y) times Pz costs at most

C |z| (|w(y)|+|z|)/(|w(y)|+ε)

in either case. This proves item 3 also at ties by difference bounds. No smooth eigenvector choice is involved.

Convolve f with a fixed smooth even probability bump supported on the ball of radius σ (rescaled from radius one), giving f_s. Items 1–3 hold with D replaced by D+σ in the upper bounds, since the bump preserves the affine part in item 1. Moreover derivatives of order l≥1 are bounded by C_l σ^(1−l)(1+D/σ)²: differentiate the kernel l−1 times against the bounded local first derivatives. These estimates allow the empirical fluctuations to be as large as the smoothing scale.

## US1378B · PROVED · Nuisance response and total disturbance

In each of two independent pools use one group of n copies per original projection. Let A be their commuting empirical frequencies and W=(x,z) their affine coordinate transform. Read only the vector n f_s(W) by independent Gaussian pointers of variance n. No sharp reading of A is made. Retain the preliminary labels. Use their normalized values to fit θ by rounding and projecting as in [RC1374](../phase-1374-reusable-calibration/FINAL-MEMO.md). Every fixed moment of D is O(σ to that power) by independence and bounded samples. The same holds for fit errors by item 1 and the Gaussian noise.

The mean Jacobian of the normalized labels differs from identity by O(1/K). At the evaluation point freeze L(θ) in the affine comparison x−L(θ)z, whose expectation at every parameter equals that parameter. The difference from f_s has root mean square O(σ/K) by item 1. Its mean derivative in any unit nuisance direction is bounded by this times O(√n) by Cauchy–Schwarz against the classical score of the hypothetical full empirical record. This score bound follows from the bounded commutant representatives in RC1374D. Taking K sufficiently large gives a uniformly injective Jacobian. Covariance O(1/n) then implies extensive nuisance information by the score covariance inequality.

When the preliminary labels of a pool are forgotten, its channel is exactly a mixture of V=exp(−in ψ·f_s(W)), with independent angles of variance 1/(4n). For T the pool sum of either generator, the product vector Ω satisfies

E ‖[V,T]Ω‖²=O(1).

To verify this expand V*TV−T in the binary frequency grid as in [SC1377C](../phase-1377-singular-calibration/FINAL-MEMO.md), now Taylor expanding from the **output** grid point. Each one-site transition changes A by at most 1/n in one coordinate. With g(A)=f_s(W), the leading sum is

i Σ_j (ψ·∂_j g)(A) [P_{j,sum},T]

where the P_j are the original projections. For each transition the error is bounded by C(|ψ|/(nσ)+|ψ|²)(1+D/σ)^4 using the Hessian and exponential remainder. The bound may be taken at the input point since the displacement is O(1/n). Factoring the input diagonal bound to the right of each bounded transition and summing O(n) terms costs O(1) in root mean square.

For the leading sum the scalar means of the commutators combine into the true orbit column times n up to a phase. Item 3 therefore bounds their root mean square contribution by O(nσ ε)=O(K). For the centered commutator sums the coefficient is on the left and cannot be treated as independent. Keep this ordering and use the following estimate: for any centered additive sum S of bounded one-site terms and fixed integer l, ‖(1+D/σ)^l SΩ‖=O(√n). Indeed dominate the squared weight by a constant times one plus the sum of even powers 2l of centered normalized frequencies. In each resulting expectation S* (centered frequency)^(2l) S, expand in site indices. A singleton index vanishes by product centering even if local factors do not commute. At most l+1 distinct indices remain before division by n^l. Thus the expectation is O(n). Together with the independent angle moments and the gradient bound this proves the assertion without a tracial assumption.

## US1378C · PROVED · Reuse at the full sampling frequency

Use each pool's fit to set a [PO1373](../phase-1373-paid-orbit-learning/FINAL-MEMO.md) receiver separately on every group of the opposite pool, n divisible by four. Sum raw reports in the original basis. As in SC1377D, first split the two pool residuals. For a particular pool its own preliminary labels are ignored and the opposite fit is independent in that marginal. Separate the total input kick of part B before splitting into group errors by the squared triangle inequality. The number of groups is fixed.

Let D_rec denote the linear residual map for a group's report against its uncentered score sum, including its measurement isometry. For any product vector with local state within distance e of the fitted state,

‖D_rec Ω_product‖ ≤ C √(n F_n) (1+√n e+√n e₀)^5,

where e₀ is the original fit error. This is the PO1373B raw report estimate: the fitted branch uses its own scales, its gradient cancellation changes by O(e) in functional norm, and the fitted scale is compared to the true one using e₀. Subtracting the product state's mean from both sides of the residual does not change it. No bounded likelihood ratio for the whole group is used.

Fix the angles and the empirical labels of all other groups in the input spectral decomposition. This gives an exact mixture for the group residual because V is diagonal in those other labels. Let y=√n(A_j−E A_j) for the remaining group, and let Z collect the other centered normalized frequencies. The residual input vector is multiplied by a scalar phase p(y) of modulus one. Its derivatives through order eight are bounded by a fixed polynomial in 1+|y|+|Z|+√n|ψ| by the smoothed derivative bounds of part A and nσ|ψ|=√n|ψ|. Unlike SC1377D a single compact cutoff in y cannot discard the tails at this scale.

Choose a smooth partition of unity χ_j on the real line with translates supported within distance two of integers j (normalize overlapping positive bumps). For each piece put t_j=sign(j). Fourier expand

χ_j(y) p(y) exp(−t_j y).

By eight integrations by parts its Fourier density is bounded by C exp(−|j|) times a fixed polynomial in 1+|j|+|Z|+√n|ψ| times (1+|k|)^(−8). Restoring exp(t_j y), each Fourier term acts on the group by a product of exp((t_j+ik)(P−ω(P))/√n) on each site, where P is the group's probe. The product vector norm is uniformly bounded: the squared norm is the n-th power of a one-site exponential mean with zero linear term and O(1/n) remainder. Its normalized one-site state differs from the initial one by O((1+|k|)/√n) in functional norm, by boundedness and the unitary difference bound. The real tilt is solely a proof device.

Apply the residual estimate termwise and integrate by the triangle inequality. The factor (1+|k|)^5 is integrable against the displayed Fourier envelope and the sum of polynomially weighted exp(−|j|) converges. For fixed n the raw residual is bounded as in SC1377D, so the Fourier identities apply to it by norm limits. All fixed moments of Z, √nψ and √n e₀ are bounded. Thus each expected squared residual is O(n F_n), including the correlations created by the preliminary meter.

As n F_n is bounded below, the O(1) kick cost is absorbed. Apply the nuisance projection argument of RC1374D to the retained labels. For p original projections take n=4 floor(N/(8p)), losing fewer than 8p launches. BO1372B supplies the matching lower bound. This closes the logarithmic gap under the stated assumptions, including partial and simultaneous rank drops. The [check](checks/local.py) tests [936 rational pivot identities](experiments/local.txt), not the functional estimates or device performance.

## OPEN

Quantify the constants and the cost of implementing the nonlinear meter with bounded control and finite resolution. The proof permits arbitrary functional calculus and quantum storage. Neither is free in a physical electron receiver. Priority and all grand gates remain open.
