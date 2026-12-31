# A pilot-free collective gain across the calibration singularity
## Record check
[Design](DESIGN.md), [screen](bibliography/), [OM2104B–F](../phase-2104-output-mixing/LAW.md), [CS2105B,E](../phase-2105-collective-scores/LAW.md), [CH2118](../phase-2118-charge-harmonic/LAW.md), [BT2119](../phase-2119-blind-tangent/LAW.md). The signed scalar extension, inverse-variance weights and extension to general shrinking radii were selected during analysis. Independent proof and priority review pending.

## BF2120A · CONDITIONAL · Minimax separation
Use the independent unknown inputs and stationary bath of BT2119, capture e in {.4,.9,1}, with the same allowed loader and filter choices for both classes. No known input or external calibration shot. One-copy measurements may adapt by classical history. The collective construction needs coherent score interactions on the retained triples with growing memory and ideal controls. Let R_N tend to zero with √N R_N tending to infinity, including N^(−1/4). Let risk denote worst expected squared trace norm error over |s|≤R_N and the entire bath box. Then

    lim N inf_one-copy risk = A = 9/J*,
    limsup N inf_collective risk ≤ AC/(A+C) < A,
    C = (45/8)(1/I+1/K).

The first line follows from OM2104D–F using the prior radius R_N, since 42/R_N²=o(N). The second line is constructive below. Neither infimum imposes an unbiasedness condition. The result concerns a continuous three-dimensional family. It is not a finite 100000-shot claim or an implementation with the earlier 30-qubit budget.

## BF2120B · PROVED · Three compatible-in-the-limit data streams
Fix the alternate filter α=0, β=1, loading L=.99, g₀=1/2, b₀=9/80, a=g/g₀ and d=b/b₀ in [1,2], z=ad. For a local Bloch vector write x for its longitudinal coordinate and u for its real transverse coordinate. Let T be OM2104E's longitudinal score fixed at the lower corner. Its mean is an intercept plus D(z)x, with D(z)=J*+2h₀o(z−1)≥J*, and its central second moment is at most J*.

Use E_ij=|i⟩⟨j|+|j⟩⟨i| for ordered occupation words. The following entries give the coefficient l of au or du in the expectation of each E by OM2104B.

| Stream | i | j | l |
|---|---|---|---|
| U | 100 | 010 | e g₀ L(1−e/2)/4 |
| U | 101 | 011 | e² L g₀/8 |
| W | 100 | 001 | e² L b₀/2 |
| W | 110 | 011 | e² L b₀/2 |

Let p_ij be the sum of the two central occupation probabilities from TI2103A. In each stream form the observable sum of (l/p_ij) E_ij over its rows. Define I and K respectively as the sums of l²/p_ij. Rows within a stream act in disjoint charge sectors, so the central variances are exactly I,K and the means are Iau,Kdu. T is block diagonal in first occupation while U,W are off diagonal. Thus their symmetrized central cross covariances with T vanish. All three matrices and the central state are real symmetric, so every central expected commutator vanishes. No independence between U and W is required.

## BF2120C · PROVED · Allocation and normalization
Set λ=max(R_N,N^(−1/4)). Spend an even number p asymptotic to Nλ of the unknown copies at opposite longitudinal settings on E_(010,001). Its balanced mean is 2e g₀ b₀ z(1−L/2−eL/4), with transverse terms absent. Divide by the known positive coefficient and clip to [1,4]. The resulting ẑ has uniformly bounded mean squared error O(1/p) by independence and bounded outcomes. This uses the same unknown state throughout. It cannot distinguish the individual factors at zero.

On n remaining copies rounded down to complete 24-setting blocks use the proper signed permutations P equally. If e_x and e_u denote the two local axes, attach local operators 3(Pᵀe_x)_j T, 3(Pᵀe_u)_j U, 3(Pᵀe_u)_j W for each j=1,2,3. Their nine sums divided by n have undisturbed mean vectors D(z)s, Ias, Kds by sign balance and the second moment of an axis. Let their ordered Gaussian pointer reports divided by n be Y_T,Y_U,Y_W, with position variance V=nλ per pointer. Use the estimators

    S₁=Y_T/D(ẑ),   S₂=Φ(Y_U/I,Y_W/K)/√ẑ,

with Φ acting coordinatewise as defined in D. Pointer implementation is the ordered one of CS2105E. Each finite n uses only finite spectra and admits SS2106B's finite translate spans. A continuous terminal report is allowed here.

## BF2120D · PROVED · Stable nonlinear inverse
For real y,w put f_t=(ty+w/t)/2 for t in [1/√2,√2]. Define

    Φ(y,w)=max(0,min_t f_t)+min(0,max_t f_t).

For positive same-sign arguments with ratio in [1/2,2] this equals √(yw) by minimizing at t=√(w/y). For negative arguments in the same cone use oddness. In particular Φ(au,du)=√z u even at u=0. Each linear form has squared Lipschitz constant ≤5/8. The entire expression is the median of the minimum, zero and maximum. Order statistics change by at most the largest change among their inputs, so Φ has the same Lipschitz bound globally. This also proves the vector bound by summation. Positive homogeneity holds, but differentiability at the origin is not needed. Clipping the ratio implicitly in the minimization avoids division by a noisy signal.

## BF2120E · PROVED · Joint Gaussian limit with disturbance
Here are details because marginal variances alone do not justify nonlinear fusion. Denote the nine bounded site operators by H_ij and their totals by T_j. Let Z be the vector of reports centered at the undisturbed total means and divided by √n. Along any sequence of baths converging in the compact box, Z tends in distribution to a centered Gaussian with covariance the limiting average of the single-site symmetrized covariances. Its squared norm is uniformly integrable along that sequence.

To prove convergence fix real Fourier arguments t_j and put h_j=t_j/√n. Integrating a Gaussian position Kraus operator on both sides of an effect with factor exp(ih_j y) gives the Heisenberg map

    A ↦ exp(−Vh_j²/2) E_θ [ exp(i(h_j/2+θ)T_j) A exp(i(h_j/2−θ)T_j) ],

where θ has variance 1/(4V). This follows entrywise from completing the square in the T_j eigenbasis. Compose these maps on the identity with independent angles. Conditional on the angles the result factorizes over sites, with the same angles at each site. Each site trace has modulus at most one. Expand its logarithm near h=0, where the trace equals one for all angles. At zero angles the first derivative is i times the local mean and the Hessian is minus the symmetrized covariance: the two half insertions of an earlier operator give the two orders with equal weights. At nonzero angles the linear coefficient uses the local observable conjugated by all earlier angle rotations. Its first angular derivatives at zero are expected commutators, O(R_N) uniformly by B and affinity. Its deviation is therefore O(R_N |θ|+|θ|²). The Hessian deviation is O(|θ|) and the cubic remainder is O(|h|³). Uniform constants exist by bounded matrices, fixed dimension and a neighborhood where the trace differs from one by less than 1/2.

Write θ as a fixed standard normal vector divided by 2√V. After summing logs and removing the undisturbed mean phase, the linear error for each fixed normal vector is O(√n R_N/√V+√n/V)=o(1). The quadratic and cubic errors vanish as well. The external Gaussian factor tends to one since V/n=λ→0. Bounded convergence gives the stated characteristic function limit.

For second moments ignore all earlier reports for each marginal. Conditional on their angles the observed total is a sum of independent spectral draws plus the pointer noise. Its centered normalized conditional mean displacement has mean square O(nR_N²/V+n/V²)=o(1) by the same derivative bounds (unitary conjugation gives bounded derivatives for all real angles). Its normalized intrinsic variance differs in expectation from its undisturbed value by O(1/√V). The added variance V/n vanishes. Thus the sum of coordinate second moments converges to the Gaussian second moment. Weak convergence together with this convergence gives uniform integrability by truncating the squared norm. The limiting longitudinal vector is independent of the two transverse vectors by B and Gaussianity, even if the latter are mutually correlated.

## BF2120F · PROVED · Uniform risk and cross term
First use true z. E and axis balance give longitudinal scaled risk at most 9J*/D(z)²≤A in the limit. Each transverse stream has limiting total normalized variance 9I or 9K before division. D gives scaled nonlinear risk at most C since z≥1. Replacing z by ẑ changes both estimates by o(1/√n) in RMS. Indeed the reciprocals are Lipschitz on the clipped interval, calibration is independent, and the squared sizes of the numerators are O(R_N²+1/n). Multiplying by n/p gives o(1).

For the cross risk, along any convergent bath subsequence the scaled nonlinear error with true z is a function of the transverse noise vector of the form

    [Φ(a√n s+Z_U/I,d√n s+Z_W/K)−Φ(a√n s,d√n s)]/√z.

These functions vanish at zero and are uniformly Lipschitz. From any subsequence extract one with uniform convergence on each compact set by diagonal extraction on rational points and the Lipschitz bound. This includes sequences where √n s diverges or approaches a cusp. By E and uniform integrability the expected inner product with the scaled longitudinal error converges to the corresponding Gaussian expectation. It is zero by independence and the zero mean of the longitudinal part. Compactness and the subsequence argument give uniform o(1) for the scaled cross term.

Return (1−w)S₁+wS₂ with w=A/(A+C), projected to the unit Bloch ball. The scaled upper risk is (1−w)²A+w²C=AC/(A+C). Since n/N tends to one, A follows. The response regularity of BT2119 cannot hold for this sequence at every bath. A favorable bias is permitted here, not assumed in the proof.

## BF2120G · NUMERICAL · Constants
[Replay](checks/control.py), [output](experiments/control.txt). The first two numbers after capture are I,K rounded down in millionths. A is rounded down, the collective upper constant up, both in millionths. Final column is the guaranteed relative reduction in the limiting squared-risk comparison rounded down in parts per million. This is neither a success probability nor an RMS percentage. The arithmetic reuses the OM2104 vertex formula and checks positivity. No optimality of the collective estimator is asserted.

## BF2120H · OPEN · Boundary
The construction uses nine ideal pointers and unknown-state training. It does not import the previous finite gate budgets or show a macroscopic physical advantage. Next bound finite nonlinear cross risk and disturbance at 100000 preparations, or sharpen the transverse inverse using its joint covariance. The exact unrestricted collective minimax constant and independent priority remain open.
