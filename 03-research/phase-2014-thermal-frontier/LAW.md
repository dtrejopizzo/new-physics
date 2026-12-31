# A biased reference separates reading from returning
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2011](../phase-2011-shared-frontier/LAW.md), [2012](../phase-2012-directional-frontier/LAW.md). One measured copy, classical outcome and an arbitrary common state preparation. The term thermal refers to one specified bounded Hamiltonian.

## TF2014A · PROVED · Model and exact moment formulation
Keep the tracial Clifford chain, S_i, X_i and A of 2011A. Add a distinct accessible generator Z anticommuting with all signal and partner generators. Take density
    I+bZ+Σ θ_i S_i,     0≤b<1,   ||θ||≤s,    0<s<√(1−b²).
The reference is the normalized exponential of atanh(b)Z, faithful and nontracial for b>0. This is not a full thermal fermionic bath. Restriction keeps Z and X and replaces θ by Aθ in the X coordinates. The centered symmetric preparation Gram of S at zero remains I by anticommutation.

Let μ be the POVM outcome law under the trace. As in 2011B the Radon–Nikodym coordinates (u,w) along X,Z satisfy ||u||²+w²≤1 and have zero μ-mean. The actual law has density q+θ·Au with q=1+bw. Conversely every such law is realized by POVM density I+u·X+wZ against μ. Write ν=qμ and z=Au/q. Then
    F=∫zzᵀdν,    D(v)=∫|v·Au|dμ,    V_min=Tr F⁻¹
for Fisher information at zero, normalized delayed sign contrast along unit v, and best summed locally unbiased variance (infinite for singular F). The linear estimator F⁻¹z attains this by direct integration.

Include returned expectation coordinates (y,t) along S,Z, with ||y||²+t²≤1, as extra labels in the joint trace law. Define T=∫t dν, B=∫yzᵀdν. For any decoder the worst half predual error E satisfies
    2E ≥ √((b−T)²+s²||I−B||_op²).
Indeed test unit combinations of S and Z. Average the squared coordinate errors for θ and −θ: the transverse offset and longitudinal linear response add nonnegative squares. Maximize along a top singular direction. Conversely average the joint law with its reflection (u,y)↦(−u,−y) holding w,t fixed. This preserves F,D,B,T and removes both discarded terms. Return density I+y·S+tZ on each outcome. The half distance is exactly half the Euclidean error by the Clifford square. These moment conditions thus give an exact feasibility description for arbitrary directional floors. Requiring the reference returned exactly amounts to T=b in this construction and is necessary for any exact reference return.

## TF2014B · PROVED · Bias cannot improve the score budget
One has
    Tr(A⁻¹FA⁻¹) ≤ ∫(1−w²)/(1+bw) dμ
                   = 1−(1−b²)∫ w²/(1+bw) dμ ≤ 1.
This follows by division and ∫w=0. Equality forces w=0 and ||u||=1 almost surely. Also D(v)²≤vᵀFv. Thus the variance lower bounds and axis contrast constraints of 2011 survive unchanged. For any fixed POVM, delayed contrast is independent of b because the common midpoint cancels in the signed difference. This does not assert fixed Fisher information for every POVM.

For nonsingular F regression under ν gives
    Tr(BF⁻¹Bᵀ) ≤ ∫||y||²dν ≤ 1−T².
Consequently ||I−B||_op≥1−√(1−T²)/√(Tr F⁻¹) by the singular-value argument of 2011C. If F is singular there is a null input direction and ||I−B||_op≥1.

## TF2014C · PROVED · Sharp axis law
For a required minimum axis contrast d let C=C(d) be the allocation minimum in 2011A. Feasibility requires d≤1/√(Σ a_i^(−2)). The simultaneous minima are
    V=C,    E=½ min_{0≤T≤b} √((b−T)²+s²(1−√(1−T²)/√C)²).
For exact reference return use T=b only. Indeed B and Tr F⁻¹≥Σ1/F_ii imply the lower bounds. Negative T cannot improve upon |T|, and T>b cannot improve upon b. The sign POVM of 2011D has w=0 and estimator U of constant norm √C. Return density I+TZ+√(1−T²) U·S/√C. This attains both bounds and has the required contrasts. With no contrast constraint the same recovery optimum holds even without requiring estimation by the singular case of B.

Writing k=1/√C, the half derivative of the squared expression inside the radical is
    T−b+s² k T(1/√(1−T²)−k).
It is strictly increasing since k≤1/m, negative at zero and positive at b if b>0. Hence there is a unique optimum strictly between zero and b. Releasing exact reference preservation strictly improves minimax error. At b=0 the formula reduces to 2011. The finite planar designs in 2013B at equal access also attain the thermal companion costs after scaling their returned transverse coordinate by √(1−T²) and adding TZ.

## TF2014D · PROVED · Continuous endpoint and decoder optimization
Use h(u)=||A⁻¹u||, L=E h(U) for uniform sphere U. By A the all-direction optimum remains κ_m/L. Equality forces ||u||=1 and w=0 by the averaging proof in 2012C, and the even law of the score is z=U/h(U) with tilted measure h(U)dσ/L by 2012D. Thus F and V at the endpoint are unchanged. Any odd component can be removed by A. Next average over simultaneous coordinate sign flips of z,y. This preserves the score law, T and all contrasts, diagonalizes B and cannot increase ||I−B|| by convexity. Each diagonal entry is at most one, so maximize the smallest one.

For fixed T∈(−1,1) define K(T) as the greatest such minimum. With Λ=diag(λ_i), λ_i≥0, Σλ_i=1,
    K(T)=min_{λ in simplex, β∈ℝ} { E √(||ΛU||²+β²h(U)²)/L − βT },
where λ is restricted to the simplex above. Indeed the attainable diagonal and mean pairs are compact convex by joint laws on the sphere and closed return ball with fixed sphere marginal. At fixed T minimax for a bilinear form exchanges maximizing the diagonal vector with minimizing its λ-average. For fixed λ the best average as a function of T is concave and has a supporting slope β at every interior point. Its support value after adding β times the mean is the integral of the pointwise Euclidean norm displayed above, since one may align (y,t) with (ΛU,βh(U)), taking zero at a vanishing vector. This proves the formula. A minimizing pair exists by continuity and coercivity ≥|β|−βT. At |T|=1 necessarily K=0. The function is even and concave by convex mixing, so nonincreasing on [0,1]. Thus the optimal full-sphere return error is
    ½ min_{0≤T≤b} √((b−T)²+s²(1−K(T))²).
Again exact reference return fixes T=b. Compactness ensures attainability. The same POVM attains the stated estimation and delayed decision endpoints.

## TF2014E · PROVED · Strict advantage of adapting the longitudinal coordinate
If t must be constant T, the largest minimum diagonal is K_const(T)=√(1−T²)/(mL). Indeed Tr B≤√(1−T²)/L and y=√(1−T²)U attains equality. At T=0 even unrestricted t cannot improve this trace bound. For equal access h is constant and the dual choice λ_i=1/m with β chosen to align the pointwise maximizing vector with (√(1−T²)U,T) proves equality for every T.

For unequal access and 0<T<1 the inequality K(T)>K_const(T) is strict. Otherwise the constant strategy attains the minimizing dual support value because all its diagonal entries coincide. It must then align pointwise almost everywhere with (ΛU,βh(U)). Since all components of U are nonzero almost surely, alignment of the transverse part forces λ_i=1/m throughout. The longitudinal ratio now forces h constant, a contradiction. In particular for b>0 the adaptive strategy strictly improves even the optimized constant-t minimax error: the latter has an interior positive optimum by C with k=1/(mL). The advantage also holds under exact reference preservation at T=b. It is a gain in return accuracy, not in raw discrimination. The full sphere and separate return optima remain different for unequal access because the strict variance penalty in 2012E enters the regression inequality of B for every T≤b.

## TF2014F · PROVED · Entropy and benchmark
Let f(r) be binary entropy in nats at probabilities (1±r)/2. For θ=sv the full divergence to the reference is f(b)−f(√(b²+s²)) and the restricted divergence is f(b)−f(√(b²+s²||Av||²)). Indeed the logarithm of the reference is affine in Z whose expectation is unchanged. The two spectral projections of each normalized Clifford direction have equal trace. Thus the entropy drop changes with b although directional sign contrast does not. For ||Av||<1 and b>0 strict increase follows by differentiation and strict increase of atanh(r)/r. This gives a direct control against identifying the decision curve with the entropy loss.

For m=2, a=(1,1), b=3/5, s=1/2, the unconstrained and spherical companion designs have k=1/2. The calibrated error is 3/20. The unique uncalibrated optimizer is bracketed in the controls. This thermal law is for a finite set of transverse generators in an infinite tracial representation with one biased generator. It does not identify a continuum Fermi detector.

## TF2014G · NUMERICAL · Controls
[Exact rational checks](checks/control.py) bracket the stationary point by comparing squared rational quantities and check a strictly improving trial value. [Output](experiments/control.txt) does not solve the anisotropic sphere dual numerically.
