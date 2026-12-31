# What the fixed-shift trace can witness

## Record check

[Design](DESIGN.md), [Q–T](FIXED-SHIFT.md), [1769](../phase-1769-gaussian-access/FINAL-MEMO.md), [screen](bibliography/). Reopen S with correlated separable controls. The comparison optimizes one-copy readout independently on each input. Parameters and rational margins were selected during analysis. Priority OPEN.

## EC1828U · PROVED · Sharp readout of the S trial

Use S's identical centered thermal marginals of mean occupations 1/2 and n in (.070,.071), with signal-only Weyl shifts. Put w=1/2+n. The S preparation has Gaussian covariance blocks I,wI and cross block diag(C,−C), C=AB(v₊+v₋) in R's notation. Its exact optimal trace lies in (1.804,1.805).

Indeed the upper test Q minimizes the weighted rational sum at the stationary point t=(1−q)/(qb−a), where q²=p|a|³/[(1−p)b³]. For the stated fractions (1+a)²/(1+b)²<q²<1, so 0<t<1. The stationary condition cancels the report commutator in R. In normal coordinates the position coefficients of the completed-square optimizer have opposite signs and equal magnitudes, and the momentum coefficients have equal signs and magnitudes by the same cancellation. Thus it is a rescaling of the commuting laboratory pair Q−Q', P+P'. These outputs have identity mean response and isotropic covariance (1+w−2C)I by direct substitution. Gaussian translation gives Fisher trace 2/(1+w−2C). This proves optimality, supplementing the earlier lower certificate.

## EC1828V · PROVED · Gaussian separability ceiling under arbitrary readout

For any separable preparation with these marginal states write x≥y≥0 for the singular values of the cross covariance. Then

    x ≤ √[(1−1/4)(w−1/(4w))] < .317,     x+y ≤ √(2n) < .377.

For a finite mixture of product states the cross covariance comes solely from the two conditional mean vectors. Their covariance matrices are the marginal variances minus the averages of within-component covariance matrices. The latter obey the weak canonical Gram inequality by convexity. A within-component average bounded by vI has smallest eigenvalue at least 1/(4v) by its determinant, and trace at least one. Apply scalar Cauchy to the means for the first inequality and vector Cauchy after an orthogonal alignment maximizing trace for the second.

For trace-norm closed separability first apply local number cutoffs keeping levels 0 through m and replacing the discarded part by vacuum. The finite output is separable by continuity and finite-dimensional compactness of the convex hull of products. Its thermal marginals after cutoff are diagonal with isotropic variances tending to 1 and w. Cross moments converge because compressed quadratures converge in state column norm: the omitted ladder transitions have squared norm bounded by a constant times the marginal tail sum of (k+1) times population for k≥m. Cross convergence follows by Cauchy. Hence the bounds pass to the limit.

Now assume the preparation Gaussian, with covariance V. The trace is bounded by the supremum over real 2 by 2 matrices M,N of

    2 tr M − tr [M N] V [M N]ᵀ − |det M+det N|.

Indeed the linear score rows are [I 0]V⁻¹ by differentiating the Gaussian Weyl characteristic function (the symmetrized quadrature insertion gives iVu times that function). The Weyl span determines normal derivatives and V is positive definite by the canonical Gram inequality. Apply the projection proof of 1769 A to these score rows and arbitrary real reports. Equivalently project the first-moment columns onto the real quadrature span, retaining the indicated linear pairing and paying at least the absolute commutator term for the orthogonal noise. No Gaussian measurement restriction enters.

Write m₁≥m₂ and l₁≥l₂ for singular values of M,N. The absolute cross term before the factor two is bounded by x m₁l₁+y m₂l₂. To see this split the cross matrix by singular decomposition into y times an orthogonal matrix and a rank-one remainder of norm x−y. The first term uses the singular trace inequality (in two dimensions expand the two diagonal matrices as scalar identity plus a rank-one projection and bound each trace separately), the second operator norms. Also tr M≤m₁+m₂ and |det M+det N|≥|m₁m₂−l₁l₂|.

The cross bound is increasing so use x+y=.377, extending ordered pairs within the bounds. A linear function there is bounded by the larger of its values at (.317,.060) and (.1885,.1885). For each endpoint replace the absolute term by 2t(m₁m₂−l₁l₂) with t=.347 and .381 respectively. Lower w to .57. Maximizing freely over l gives by square completion a cost matrix on m with entries

    d=.57²−t²,   A=1−.57x²/d,   B=1−.57y²/d,   C=t(1−xy/d).

Here A,B are the diagonal and C the off-diagonal. In both cases d>0 and this matrix is positive definite. The unrestricted maximum over m is (A+B−2C)/(AB−C²)<1.761. Thus the S trace witnesses entanglement **given Gaussianity**, fixed calibrated shifts and the two marginal constraints. The bound is sufficient, not asserted sharp.

## EC1828W · NO-GO · The same inference fails for general separability

Use a number-diagonal preparation. Let s_k=2/3^(k+1) be the signal thermal populations and r=n/(1+n) the probability that the spectator is nonvacuum. Since r<s₂=2/27, allocate mass r of signal level 2 to that event, leaving unnormalized populations s_k−r 1_{k=2} on spectator vacuum. Within the event use the actual spectator thermal conditional distribution. Mix this joint table with one percent of the independent thermal product. The state is faithful, separable and has exactly the stated marginal density operators. No latent label is granted. Both stimulus coordinates act only on the signal after preparation.

Measure spectator vacancy. On the nonvacuum branch the signal populations are q_k=.99 1_{k=2}+.01s_k. Use four equally spaced phases φ=0,π/2,π,3π/2 and effects |vφ⟩⟨vφ|/4 with

    vφ = |2⟩ + exp(iφ)|3⟩ − exp(−iφ)|1⟩.

The phase sum gives the projection onto levels 1 to 3. Include the complementary effect. Each phase probability is (q₁+q₂+q₃)/4 at zero. Differentiating the Weyl shifts by the ladder generators gives the gradient

    √2 [√2(q₂−q₁)+√3(q₂−q₃)] (cos φ,sin φ)/4.

The other outcome has zero slope. Thus the trace is twice the square of the bracket divided by q₁+q₂+q₃, at least twice the square. Both axes receive half. Thermal tails and the finite perturbation give finite generator second moments.

On spectator vacuum use the coherent POVM with real coordinates scaled by √2 as in 1768 C. The mean derivative is identity by displacement covariance. Each coordinate variance is conditional occupation plus one, at most 1.5/(1−r) by total expectation. Therefore conditional Fisher trace is at least 2(1−r)/1.5 by the score covariance inequality. Equivalently test the variational payoff on scaled coordinates, approximated by bounded truncations in second moment. The distribution is a Gaussian thermal density plus a polynomial times the vacuum Gaussian, so differentiation of moments is justified by Gaussian domination locally. Rotation symmetry gives isotropy.

The spectator probabilities are constant under both shifts. The unconditional trace is consequently at least

    2r [√2(q₂−q₁)+√3(q₂−q₃)]² + 4(1−r)²/3 > 2.4426.

[Exact check](checks/separable.py) and [receipt](experiments/separable.txt). This exceeds even the optimal S measurement. It also permits matching the S Fisher matrix exactly by a recorded random mixture of this isotropic experiment with an uninformative one. This does not simulate the full S likelihood or its fixed joint quadrature detector. The source requires number correlations and the receiver requires a phase-sensitive, non-Gaussian projection. Equality of local energy does not establish equality of control costs. OPEN. Determine the sharp separable trace under the same marginals or a detector-specific separation, and audit priority before any attribution.

## EC1828X · PROVED · Sharp fixed-detector witness without Gaussianity

Post-analysis control. Keep the same commuting reports Q−Q', P+P' as U and use their summed variance, instead of optimizing Fisher trace. For every separable state with the specified marginals it is at least

    2(1+w−√(2n)) > 2.386.

Indeed the reduction from 2(1+w) is twice the signed cross trace, bounded by 2(x+y) by V. Equality in the analytic bound is attained by drawing one circular complex Gaussian α with E|α|²=1/2 and preparing the product of coherent states with amplitudes α and √(2n) conjugate(α). Each marginal is thermal by integrating its Poisson weights over the exponential intensity law and averaging phase. Quadrature mean vectors are related by the corresponding scaled reflection, so their signed cross trace is √(2n). The S detector instead has summed variance 4/F_S<2.218 by U. Thus the fixed second moments exclude every separable preparation with these marginals, although the optimized Fisher trace does not. This is a population witness under trusted canonical calibration, with no finite-sample confidence claim. The variance bound is closely related to classical continuous-variable separability criteria and is not assigned novelty.
