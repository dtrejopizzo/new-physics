# A restriction equality test for attainable collective estimation
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1999 C–E](../phase-1999-attainable-orientation/LAW.md). The claim concerns pointwise locally unbiased risk with bounded outputs and unrestricted collective measurements. It is not a global comparison of experiments.

## RE2000A · PROVED · Completed feasible spaces
Let N⊂M be unital von Neumann algebras with faithful normal nominal state ω on M, and a finite p-parameter predual differentiable family with derivatives ℓ_i as in 1999C. Assume local unbiasedness is feasible in N. Otherwise its value is infinite by the slicing argument there. Work in identity loss coordinates after an invertible change for any fixed positive definite weight. Use the common GNS vector Ω, inner product linear in the second entry. For A=N,M define the closed real affine set

    C_A = closure { (T_j Ω)_j : T_j centered bounded self-adjoint in A,
                                    ℓ_i(T_j)=δ_ij }.

Use Hilbert norm closure, not operator norm. Write L_A=C_A−C_A for the closed space of feasible differences. Equivalently close the real linear graph of the joint vector and response matrix of all centered bounded tuples, then take its identity slice. Indeed if responses converge to I, subtract the response errors using fixed feasible columns. The correction tends to zero in vector norm. This avoids assuming the derivatives are continuous in the state norm. If they are continuous, C_N equals C_M intersected with the p-fold real closed centered N space: approximate there and perform the same correction.

## RE2000B · PROVED · Unique completed optimum without a modular gap
For x a tuple put Z(x)_ij=⟨x_i,x_j⟩ and
    Φ(x)=Tr Re Z(x)+||Im Z(x)||₁=max_K Q_K(x),
    Q_K(x)=Tr Re Z(x)+Σ_ij K_ij Im Z(x)_ij,
where K ranges over real skew contractions. Trace norm duality here follows directly by rotating the skew matrix to two by two blocks and choosing the maximizing sign on each. Each Q_K is a nonnegative continuous real quadratic form: in block coordinates a pair contributes ||u||²+||v||²+2k Im⟨u,v⟩, |k|≤1.

These forms are strictly positive on nonzero tuples in the closed real self-adjoint M space. Indeed a zero block forces u=v=0 unless |k|=1, in which case equality requires u=±iv. The closed real space intersects its imaginary multiple only at zero. To see this, approximate u=iv by A_n Ω and v by B_n Ω with self-adjoint operators. Then D_n=A_n−iB_n tends to zero on Ω while D_n* Ω tends to 2u. Testing against any commutant vector C'Ω gives zero in the limit since D_n C'Ω=C'D_n Ω. These vectors are dense because the projection onto their closure belongs to M and fixes the separating vector Ω. This proves the assertion including the boundary of the skew ball.

The maximum is strictly convex: take an active K at the midpoint and use the strict quadratic midpoint inequality. It is weakly lower semicontinuous as a supremum of continuous convex forms, and dominates the squared tuple norm. Weak compactness of bounded closed balls and weak closedness of C_A now give a unique minimizer x_A. By norm continuity and 1999C–E its value H_A is exactly the limiting scaled attainable risk. The vector need not represent a bounded operator tuple.

## RE2000C · PROVED · Equality and a test using only the restricted optimizer
For each fixed loss,

    H_N=H_M  ⇔  x_M ∈ C_N  ⇔  x_N=x_M
             ⇔  some K active at x_N satisfies B_K(x_N,d)=0 for every d∈L_M,

where B_K is the real polarization of Q_K. The first equivalences follow by nesting and uniqueness. For the last, orthogonality makes x_N minimize the active quadratic on C_M and hence its maximum. Conversely at a minimum the right directional derivative of Φ is the maximum of 2B_K(x_N,d) over active K. This follows by testing fixed active K for the lower bound and taking a convergent subsequence of maximizing K at positive steps tending to zero for the upper bound. The active face is compact convex. Its image as functionals on L_M is norm compact convex by affine dependence on finitely many entries. If zero were absent, strict separation (or nearest point projection in the real Hilbert dual) would give one direction with all derivatives negative. This is impossible. It suffices to test bounded centered zero-response directions by A. A single common active K is required for all directions.

For any such full-space certificate K_M at x_M the loss satisfies
    H_N−H_M ≥ Q_{K_M}(x_N−x_M)
             ≥ (1−||K_M||) dist(x_M,C_N)².
The first inequality follows by retaining the active quadratic and canceling the mixed term. Even when the second estimate degenerates, the first is strictly positive for unequal minimizers. No uniform spectral gap is assumed.

## RE2000D · PROVED · Recovery implies equality
A normal channel returning the restricted nominal state and all its first derivatives exactly gives H_N=H_M for every positive definite loss. Pull any full collective POVM back by the tensor power of that channel. At the nominal point the entire distribution and its derivatives agree by the product rule, so the same bounded estimator works at every copy count. The reverse risk inequality follows from inclusion. This requires only local recovery. Exact recovery of a differentiable neighborhood implies it.

## RE2000E · NO-GO · Even all weights and all sample sizes do not imply recovery
Use p≥2 independent spins with ρ_t=(I+bZ+tX)/2, 0<b<1, |t|<g=√(1−b²), one parameter per spin. Restrict each site to the X diagonal algebra. Optionally tensor both levels with any common von Neumann algebra carrying a faithful normal spectator state, including a type III factor. The spectator can be supplied or discarded. The nominal scores X_j have real Gram I and zero imaginary Gram. Every feasible tuple has real Gram ≥I by orthogonal projection onto these scores (the symmetric derivative is the real state inner product with X_j). Thus for weight W>0 the scaled risk is at least Tr W by 1999C after a coordinate change. Simultaneous X sample means attain this at every copy number on both levels.

Fix other parameters at zero and vary one by ±s, 0<s<g. For any reference-preserving return, discard all but that spin at output. At input the remaining systems are fixed, so the marginal return prepares two qubit states conditioned on X=±1. Their Bloch vectors are bẑ±v by preservation of the midpoint. Positivity of both implies ||v||²+b²+2b|v_z|≤1. Hence ||v||≤g<1 and the recovered derivative cannot equal the unit X direction. The worst and mean half trace errors on this pair are both at least s(1−g)/2 by the qubit distance formula. Taking v=g x̂ and supplying untouched nominal systems attains the bound for the pair. This is an exact reference-preserving pair optimum, not a simultaneous optimum on the entire parameter ball.

## RE2000F · PROVED · Explicit entropy and decision losses in the same experiment
Write f(u) for the binary entropy in nats of (1+u)/2. At displacement s the full divergence to midpoint is f(b)−f(√(b²+s²)) because the Z diagonal is unchanged. The restricted divergence is f(0)−f(s). Their difference vanishes at zero and has derivative
    s [atanh(√(b²+s²))/√(b²+s²) − atanh(s)/s] > 0
by the positive power series. Thus the relative entropy loss is strictly positive despite complete preservation of the estimation costs.

For binary priors (1±δ)/2 with 0<δ<s the signed weighted density difference is (δI+δbZ+sX)/2. Its trace norm is √(s²+δ²b²), versus s under restriction. Maximizing over effects by the positive spectral projection gives success gap (√(s²+δ²b²)−s)/2>0. At equal priors the gap vanishes, an explicit check against overgeneralization. Fixed ancillary states leave these values unchanged by supplying and discarding them. Even a return not preserving the midpoint must incur at least this gap in prior-weighted half trace error by pulling back the optimal decision and bounding the change of each effect probability. These are single-question decision losses. They do not yet characterize shared records for arbitrary question families.

## RE2000G · NUMERICAL · Controls
[Rational checks](checks/control.py) test the recovery radius, strict decision margin and boundary skew behavior. [Output](experiments/control.txt) does not certify the infinite algebra proof.
