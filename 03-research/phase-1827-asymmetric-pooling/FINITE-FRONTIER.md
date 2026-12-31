# A finite response constraint and a barrier to prior tuning

## Record check
[Design](DESIGN.md), [screen](bibliography/), [ED–EG](DISK-RISK.md). After testing deterministic axis balancing, the response threshold and fixed shrinkage were selected from the radial coefficient. This additional constraint is not a Grand Goal requirement. [Rational replay](checks/finite_frontier.py), [output](experiments/finite_frontier.txt). Priority OPEN.

## AP1827EH · PROVED · Finite frontier
Keep the EC receiver classes, m=5000 independent blocks, 100000 inputs, classical adaptation allowed across blocks. All traces here are physical as corrected by ED. Write A=6063/10000 for the Fourier trace cap and I=237722428/389501475 for the DX trace at p₀=.4. Let

    g(p) = Tr Dθ E_{θ,p}[estimate] at θ=0, divided by two.

This measures the average local slope of the reported coordinates. It does not require unbiasedness or equal slopes on both axes. Consider for each γ in [.986,1] the additional requirement g(p)≥γ throughout p in [.3999,.4001]. With worst squared Euclidean risk over this interval and the entire disk,

    m R_B ≤ 6.57 γ² < (4/A) γ² ≤ m R_A.

At known p₀, for the specific DX measurement with deterministic axis balancing, the exact constrained minimax risk over all estimators of its record is 4γ²/(mI). This last optimality is for a fixed measurement.

### Center lower bound
At nominal loss, the cross moment between the centered estimate and total θ score has trace 2g. The path score is the sum of conditional scores, so its expected squared norm is at most mA in A or exactly mI for the stated B measurement. Differentiation is valid for square integrable estimates since each block law is dominated by its center law with ratio polynomial of degree at most two and bounded coefficients by EF. Finite products retain domination for fixed m including randomized histories. Cauchy bounds center risk below by 4g² divided by the score second moment. Bias adds a nonnegative term.

### An explicit receiver
Allocate exactly half the blocks to each quadrature. Use the fixed nominal h and signed difference X from EF. Report each axis mean of hX multiplied by λ/I. In the notation G,V,H of EG the response is g=λG/I, and the exact scaled risk at radius r is

    4λ²V/I² + [4λ²H/I² − 2g² + m(1−g)²] r².

Indeed on each axis E[hX]=Gθ_j and E[(hX)²]=V+Hr². The negative coefficient from subtracting squared means is twice the randomized-axis contribution. For known p₀ take λ=γ. The radial coefficient is nonpositive since m(1/γ−1)²≤2−4H/I². The center bound is attained.

For unknown transmission use λ=γ/.99948, independent of p. Twenty closed intervals verify G/I>.99948. After division by λ² the bias term is m(.99948/γ−G/I)², bounded at interval endpoints in both arguments. The replay verifies the radial coefficient is negative and the constant below 6.57γ². No calibration shots or estimates of p are used. This controls a narrow specified nuisance interval only.

## AP1827EI · PROVED · Necessary attenuation to match this receiver
Without imposing any response constraint, λ=.987 yields scaled risk below 6.387 uniformly, with g>.986. Thus an A estimator matching this upper certificate must have |g(p₀)|<.984 by the center inequality. This is a necessary condition. It does not exclude a nonlinear rule that shrinks near zero and recovers response elsewhere. In particular it leaves the unrestricted finite-budget comparison open.

## AP1827EJ · NO-GO · A regular prior alone cannot repair the EF bound
Consider the particular trace van Trees calculation using the pointwise envelope

    f(r)=(√A+2r)²/(1−r)².

For any smooth disk prior vanishing at the boundary with finite Fisher trace J, let u=E r. The denominator of the scaled risk lower bound 4/(E f+J/m) satisfies

    E f+J/m ≥ A + 4.32u + 1/(m u²)
             ≥ A + 3(4.32²/(4m))^(1/3).

The first two Taylor terms give the linear bound on f and all omitted coefficients are positive. For the prior score integrate by parts against θ/√(r²+ε²), a field of norm at most one. Its divergence is (r²+2ε²)/(r²+ε²)^(3/2). Cauchy and Fatou as ε decreases to zero give √J≥E[1/r]≥1/u. Minimizing the scalar expression proves the claim. At 5000 blocks the denominator exceeds .899 for every such prior, so this lower certificate is below 4/.899, short of 6.387. Even at one billion blocks it exceeds I. The latter excludes certifying separation from the unshrunk EF estimator through that budget by this specific method. This says nothing about a different information bound or a physical impossibility.

## AP1827EK · PROVED · Smaller sufficient threshold at known loss
For comparison, nine billion blocks suffice for unconditional separation at p₀ by the same method. Take the EE radial prior with k=3000000. For a=.77866>√A,

    f(r) ≤ a² + (4a+2a²)r + (4+8a+3a²) r²/(1−r)².

Multiplication gives the inequality. Use E r≤1/√(k+2), and E[r²/(1−r)²]≤4 E[r²/(1−r²)²]=4(k+1)/[k(k−1)] by direct integration. Adding the prior price 4k(k+1)/[m(k−1)] gives a denominator below I for m≥9000000000. This improves EF's sufficient threshold but is still far outside the experimental budget. The decisive remaining task is a tighter history-uniform information bound away from the origin or a different risk comparison.
