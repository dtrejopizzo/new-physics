# Switched coupling and the optimized edge price

## Record check
[Screen](bibliography/), [Paper 02](../../04-papers/02-optimal-capture-modes/main.tex), [RMS comparison](../phase-1025-rms-aperture-frontier/FINAL-MEMO.md). Reopen the qualitative taper argument for an optimized score at fixed coupling derivative. Use the paper's certified zero-temperature optimum as input.

## ES2768A · CONDITIONAL · Physical class
Scale time to [0,1], coupling B to √T times physical coupling and Hermitian H to T times angular frequency. Use the passive two-register dynamics of Paper 02, empty initial registers and equal transmission η=4/5. Require the final capture row pair R to satisfy ∫RR*=ηI. Both B and H are Lipschitz, zero at both ends, with derivative norms ≤D almost everywhere (physical caps D/T^(3/2) and D/T²). Denote the supremal normalized score by f_D, with arbitrary final basis and count decision. The unconstrained f_* is the normalized value in the paper. Success loss equals ηd(f_*−f_D)/2. This is a peak slew model, not a hard Fourier cutoff.

## ES2768B · PROVED · Global quadratic comparison
For scores above b=(1+f_*)/2 the paper reduces the best decision on a plane to one of two conjugate graph branches. Indeed t,u≤1 and singular compression cannot score above one. Conjugate if necessary. In raw graph coordinates Y=[e,v]+X, the threshold identity at b gives

    (b−1)||X||² ≤ 2η||(r_e,r_v)|| ||X||,

using Hilbert–Schmidt norms and nonnegative penalty. Write K for the resulting norm bound. The paper's majorize inequality at the stationary maximizer X_* with μ=.079 gives

    f_*−F(X) ≥ μ ||X−X_*||²/(1+K²)²

since det(I+X*X)≤(1+K²)² (here X* denotes adjoint). Conversely near X_* the loss is O(||X−X_*||²): the threshold formula is twice continuously differentiable in the real Hilbert variables with square root argument ≥4 and vanishing first variation. Its second derivative is locally bounded by continuity. This inverse comparison concerns the best decision on that plane, implemented by rotating the final basis, which preserves both slew norms.

## ES2768C · PROVED · Edge criterion
In distance s from either endpoint the raw optimal row has form

    Y_*(s)=Σ_j s^(iω_j) a_j(s)

with distinct real frequencies after grouping and analytic two-component rows near zero. Indeed the stationary resolvent in equations linear and wind has two simple poles outside [0,1]. The log coordinate is ±log(s/(1−s)), and the remaining power series is analytic by the factorial coefficient bound and geometric Cauchy bound in the paper (uniform on each compact complex disk for the polynomial sums). Include frequency zero if needed. Consequently the row is bounded with derivative O(1/s).

If at least one a_j(0) is nonzero there, ∫₀ʰ ||Y_*||² ds ≥ c h for all small h with c>0. Substitute s=hu. The factors h^(iω_j) preserve coefficient norms. The Gram of u^(iω_j) on (0,1) is strictly positive by independence of exponentials on a log interval (differentiate at an interior point and use Vandermonde). Errors in the rescaled L² norm are O(h). If every coefficient vanishes at both ends the row extends by zero with bounded derivative, hence is Lipschitz. Constant invertible changes of columns preserve this test.

## ES2768D · PROVED · Converse for all controls
For the homogeneous propagator U, differentiation of squared norm gives −||B*x||², so ||U(1,t)||≤1. Hence ||R(t)||=||U(1,t)B(t)||≤Ds from either endpoint, regardless of Hamiltonian size. An orthonormal frame for the plane has row norm ||R||/√η. Multiplication by the raw frame change costs at most √(1+K²) by B. Thus on a strip of width h the raw competitor has squared norm at most (1+K²)D²h³/(3η). In the nonzero case of C choose h=α/D with fixed α>0 small enough that this is ≤ch/4. The reverse triangle inequality gives ||X−X_*||²≥ch/4. B gives a positive constant times 1/D loss, including the conjugate branch by symmetry. Scores below b already have a fixed gap. Taking a supremum cannot escape this estimate.

## ES2768E · PROVED · Feasible upper rate
Taper an optimal orthonormal frame by min(1,s/h) with s the nearer endpoint distance. Its Hilbert–Schmidt error is O(√h) by boundedness. Its derivative is O(1/h) even inside the strip by C. Restore orthonormality by right multiplication with the inverse square root Gram, I+O(h) by the lost mass. The graph is obtained by multiplying the frame by the inverse of its projection matrix onto the signal basis. That matrix stays invertible near the optimum, so the graph error is O(√h). B gives O(h) score loss.

Use the paper's passive realization W²=I−∫_t^1 RR*, B=W^{-1}R, L=−W^{-1}W', H=i(L−L*)/2. Uniform invertibility follows from η<1. The Sylvester equation WW'+W'W=RR* gives bounded W' independently of h. Differentiating again yields right side R'R*+R(R')*−2(W')² for W'', hence W''=O(1/h) almost everywhere by the same bounded inverse. Therefore both control derivatives are O(1/h), both amplitudes remain bounded and both vanish at the endpoints since R and W' vanish there. Choosing h=C/D for sufficiently large fixed C proves f_*−f_D=O(1/D). In the all-zero case of C apply the same realization without taper to attain f_* for finite D.

## ES2768F · CONDITIONAL · Dichotomy
Under A and the Paper 02 certificate, a nonvanishing grouped coefficient at either end gives Θ(1/D) optimized loss. Otherwise exact saturation occurs at a finite cap. No assertion about the numerical branch follows from boundedness or a profile plot. The next test is a rigorous nonzero coefficient enclosure at the stationary graph. Fixed smaller amplitude caps, nonzero temperature and a hardware advantage remain unresolved.

## ES2768G · NUMERICAL · Control
[Exact checks](checks/control.py) verify a two-frequency Gram determinant, strip constants for a synthetic instance and the inverse-slew scaling algebra. No Paper 02 endpoint data are estimated.
