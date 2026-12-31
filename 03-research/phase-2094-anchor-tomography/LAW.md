# Recovering mixed packet states with no long pilot replicas
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2093-3,6](../phase-2093-shared-gains/LAW.md), [2092-6](../phase-2092-random-rails/LAW.md). Change the source and measurement constraints together. The approximate-rank modulus and adaptive converse were developed after design. Priority open.

## AT2094A · CONDITIONAL · Accessible data
Consider a positive trace-one single-excitation operator ρ on an aperture. Take r trusted local modes and d remote modes. In this decomposition write
    ρ = [ A C ; C* B ],   A ≥ a I > 0,   p_j=B_jj.
Initially these modes span the state. Measure all anchor matrix entries locally and each remote population, then the two quadratures of each anchor-to-remote pair. The observed complex column is D_j=g_j C_j with unknown g_j in [g,1], g>0. The same gain must apply to all r rows and both quadratures within one column. Gains can differ arbitrarily between columns. Independent randomized settings and fresh draws from the same environment distribution per column suffice if the conditional gain is positive, common to its settings and independent of the source. Correlations among latent gains are allowed. This is a restriction on the measurement, not a deduction from rail symmetry.
A realization uses orthonormal temporal envelopes in a local subinterval and disjoint later packets. Smear the CAR field with these functions. On the single-excitation sector a balanced count difference after a selectable phase gives twice the selected matrix component. Random differential phase with mean phasor g_j realizes the attenuation. Local occupation counts give the diagonal. This permits a continuum of input coefficients, but assumes calibrated local access and no uncontrolled background contribution. Strictly time-supported modes are measurement modes, not strictly positive-energy input wavefunctions.

## AT2094B · PROVED · Exact fibre
Set Z=A^(−1/2)D. For any trial gains h_j in [g,1], set W_j=Z_j/h_j. All compatible states and only these have the form
    ρ = F* F + (0 ⊕ S),   F=[ A^(1/2)  W ],   S ≥ 0,
    S_jj = p_j − ||W_j||² ≥ 0.
Indeed subtracting the anchor component by invertible triangular block elimination gives diag(A,S) with S=B−C* A^(−1) C. Thus rank ρ=r+rank S, and every nonnegative residual diagonal is feasible by taking diagonal S. This describes the full ambiguity, including remote correlations. A gain on a zero column is invisible.
If rank ρ=r then S=0. In that class for p_j>0 one must have
    g_j=||Z_j||/√p_j,    W_j=√p_j Z_j/||Z_j||.
For p_j=0 take W_j=0. Nonzero p_j with zero Z_j or inferred gains outside the allowed interval exclude this model. Conversely these tests and zero columns at zero populations suffice to construct the unique rank-r state. Passing them does not certify the rank. This resolves a mixed source for r>1 even when no single anchor row sees every remote direction.

## AT2094C · PROVED · Stability against hidden weight
Let δ=tr S. Apply the same direction rule even for zero Z_j, using an arbitrary fixed unit direction at zero. The resulting factor F₀ has squared Hilbert–Schmidt norm one. Its squared distance from F is at most δ because (√p_j−||W_j||)²≤S_jj. For rectangular factors U,V the trace norm of U*U−V*V is bounded by (||U||₂+||V||₂)||U−V||₂ by factoring the difference and applying Hilbert–Schmidt Cauchy against arbitrary norm-one test operators. Here subscript 2 means Hilbert–Schmidt norm. Thus the trace error is at most 2√δ+δ.
For sharpness take r=d=1, A=1−p, C=√(p(1−p)), g_1=1/2. Replace C by C/2 and g_1 by 1. Data are identical, δ changes from zero to 3p/4, and trace separation is √(p(1−p)). Even the actual two-port count laws agree since there is one electron. Any estimator on this experiment incurs at least half this separation in worst expected trace norm by the triangle inequality. Thus the square-root order cannot improve uniformly as δ decreases for g≤1/2.

## AT2094D · PROVED · Finite data
Use m independent shots per setting. There are r²+d+2rd settings, counting r diagonal anchor populations, two quadratures per unordered anchor pair, one population per remote mode and both quadratures for each cross entry. Estimate diagonal entries by occupation frequencies and complex entries by two count-difference averages divided by two. Denote estimates by hats. Each complex entry has mean squared error ≤1/(2m), each diagonal ≤1/(4m). Project the Hermitian anchor estimate in Hilbert–Schmidt norm onto A'≥aI. The projection cannot increase distance to A by the first-order minimum condition along the segment to A. Put E=||A'−A||₂, so E has RMS ≤r/√(2m).
Set Z'=(A')^(−1/2) Dhat. For P=√A', Q=√A, the equation P(P−Q)+(P−Q)Q=A'−A gives ||P−Q||₂≤E/(2√a) by expressing each side in left and right eigenbases. As D=QZ and ||Z||₂≤1,
    ||Z'−Z||₂ ≤ ||Dhat−D||₂/√a + E/(2a).
Construct Fhat from P and the directions of Z' scaled by √phat_j. The population square-root vector has RMS error ≤√(d/m), since for p>0 the squared error is ≤(phat−p)²/p and zero populations never click. For a nonzero vector z, normalized direction error is ≤2||z'−z||/||z|| by the triangle inequality, including arbitrary direction at zero estimate. Compare first to the true lengths ||W_j|| and then to √p_j. Since ||W_j||≤||Z_j||/g, the RMS factor error relative to F is bounded by
    R = r/(2√(2ma)) + √(d/m) + √δ
        + (2/g)(√(rd/(2ma)) + r/(2a√(2m))).
Project the whole factor onto the Hilbert–Schmidt unit ball, which contains F. The Gram estimate then has RMS trace norm error ≤2R+δ by C. It may be subnormalized. Adding missing trace in a fixed state gives a density estimate with at most twice this bound. For r=1 and δ=0 use the phase of D directly, so no estimated inverse enters. In this case the Gram estimate before trace repair has RMS error at most
    2[√((d+1)/m)+(2/g)√(d/(2ma))].
All bounds price local samples. No blank subtraction is hidden in their constants.

## AT2094E · PROVED · Adaptive rate benchmark
For fixed r,a,g the preceding upper bound for δ=0 scales as d/√N for N total shots, capped by a constant using a fixed state. For a matching lower order in the bounded binary score experiment take r=1, a=1/2 and g=1/2. Use pure amplitudes 1/√2 and exp(iσ_j h)/√(2d), σ_j=±1. Population laws are unchanged. A cross shot is a binary sign with mean twice a rotated component times 1/2. It can be implemented by replacing a no-click difference of zero by a fair sign. This converse is for these coarsened scores and local populations only.
Flipping bit j changes the mean by at most h/√d on that column, zero elsewhere. Since |mean|≤1/2, the conditional relative entropy is at most the chi-square distance ≤2h²/d (use log x≤x−1). Factoring adaptive transcript likelihoods and averaging over sign vectors and bits bounds average neighbor relative entropy by 2Nh²/d², since each trial addresses at most one column. Total variation is at most the square root of relative entropy by Cauchy on square roots of densities and Jensen giving D≥−2 log affinity. Set h=min(1/2,d/(4√N)). Average variation is below 1/2, so pairing neighbors under uniform signs gives expected bit errors ≥d/4 for any decoder.
Decode a state estimate by the closest sign state in trace norm. Two candidate states at Hamming distance k have trace separation at least √(2k/d) sin h by the Hilbert–Schmidt norm of their anchor cross entries. The estimate's distance to truth is at least half this separation for its decoded state. Since √(k/d)≥k/d, expected loss is at least √2 sin(h)/8. This proves the matching order in the specified pure subexperiment. It does not lower-bound arbitrary joint POVMs.

## AT2094F · NO-GO · Independent row gains
Even exact rank does not suffice if each row has its own unknown gain. Use A=I₂/4, p=1/2, W=(3,4)ᵀ/√50 or (4,3)ᵀ/√50. Both have squared norm 1/2. Row gains (1,3/4) or (3/4,1) give identical D. The Gram states differ. Thus local rank information alone cannot replace gain matching across the anchor.

## AT2094G · CONDITIONAL · Aperture limit and cost
For a countable complete remote basis and fixed full rank anchor with rank ρ=r, apply B to finite principal compressions, retaining the absolute populations. D holds unchanged with trace ≤1 before trace repair. The trace tail of the compression vanishes since F is Hilbert–Schmidt and omitting columns changes its squared norm by the omitted population. Thus d=o(√N) growing to infinity yields pointwise consistency with uniform gain and anchor floors. No assertion about inaccessible modes follows. In the pure case with a=.5, g=.6 and two remote modes, 99995 preparations give RMS trace norm ≤.107867 before repair. These are separate preparations, with no simultaneous replicas. This cost cannot be directly compared to the single quadrature bound of 2093.

## AT2094H · NUMERICAL · Replay
[Control](checks/control.py), [output](experiments/control.txt). Rational rank-two directions, five indistinguishable pairs and four outward pure-case bounds. The first check failed by using the Schur residual as the determinant. The determinant is A times the residual, corrected in the retained test. Independent audit open.
