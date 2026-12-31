# A diagonal resolvent test for modular overlap
## Record check
[Design](DESIGN.md), [sources](bibliography/) and [MS1853B–C](../phase-1853-modular-support/SUPPORT.md). Reopen 1853-3 because the two labels now coincide. Work on any standard form, without separability, trace or gap assumptions.

## DS1854A · PROVED · Spectral difference tests
Keep the hypotheses of 1853. For two distinct ports let L=Δ_{s,r_j}, R=Δ_{s,r_k}, X=log L, Y=log R. They are defined by spectral calculus on the respective square-integrability domains, with zero kernel for L,R by faithfulness. Put

    a=(1+L)^(1/2)η_j(1),   b=(1+R)^(1/2)η_k(1),
    K_t(x)=√(1+exp x)/(exp x+t),   t>0.

These vectors exist since |(1−λ)/(1+λ)|≤1 and ||L^(1/2)ξ_{r_j}||=1, likewise for R. Then K_t(X)a=η_j(t) and similarly on the right. Joint saturation implies

    ⟨K_t(X)a, B K_t(Y)b⟩=0    for every B in A' and t>0.

Indeed the final dilation argument of MS1853C gives the equal-argument test by continuity. Even an accumulating set of diagonal points in the pairwise label support at a positive finite t suffices by real analyticity (local norm convergent resolvent series).

Use formal kernel notation [f(x)g(y)] for ⟨a,f(X) B g(Y)b⟩ with inner product linear on the right. For fixed B define brackets on smooth compact tests by Fourier inversion, using the bounded function [exp(iαx+iβy)]. In particular this is a distribution, without assuming a finite measure on the product. A factor h(d), d=x−y, for h smooth compact, replaces B by

    B_h = ∫ ĥ(w) exp(iwX) B exp(−iwY) dw

with Fourier convention h(d)=∫ ĥ(w)exp(iwd)dw. The weak integral has norm ≤||ĥ||₁||B|| and belongs to A' since both modular groups implement the same left action of s by the block construction in MS1853B. Hence

    [h(d) K_t(x) K_t(y)] = 0.

We detail the kernel calculus used below. Products of separated bounded continuous functions and Fourier factors with integrable coefficients are evaluated by linearity and integration when the product of the sup norms is integrable. All identities between the kernels used here pass to brackets. Indeed first compress both vectors to bounded spectral intervals, then round X,Y on these intervals to finite grids. The finite sums evaluate pointwise identities. Dominated convergence first removes rounding by the spectral theorem and then removes cutoffs. This also permits continuous changes of separated factors in uniform norm.

## DS1854B · PROVED · Excluding off-diagonal cancellation
Set q(x)=1/(1+exp x), W(x)=√(1+exp(−x)). We claim for every smooth compact φ and h,

    [h(d) W(x)W(y) (φ(x)−φ(y))] = 0.                  (1)

The kernel has compact support. To derive it, multiply the test in A by −2 sinh(d/2) via h. The resulting product apart from h is exactly

    W(x)W(y) [1/(exp x+t) − 1/(exp y+t)].

Differentiate at t=1 any number of times (uniform norm differentiability of K_t). This gives (1) with φ replaced by any polynomial in q. For clarity about the unbounded W, write φ(x)=F(q(x)) for F smooth supported inside (0,1). Its divided difference (F(z)−F(w))/(z−w) extends smoothly to the square. It is approximable by polynomial divided differences in the norm of sums of products of sup norms. Indeed extend F periodically with period two from a smooth zero extension. Each frequency exp(iπnz) gives divided difference

    iπn ∫₀¹ exp(iπnαz) exp(iπn(1−α)w) dα.

Fourier tails are bounded by the sum of π|n| times absolute coefficients, tending to zero. For each retained frequency the Taylor polynomials work since the monomial of degree m has divided difference of product norm at most m. Multiplying by h(d)W(x)W(y)(q(x)−q(y)) is bounded in this calculus by the t=1 factorization above. This proves (1) with the actual compact kernel.

Take h supported in d≥δ>0. Equation (1) says the bracket weighted by hWW is unchanged when φ(x) is replaced by φ(x−d). The same relation holds between φ(x−nd) and φ(x−(n+1)d) for every integer n≥0. Indeed (1) extends to smooth compact tests ψ(x,d) in place of h(d)φ(x) by smooth tensor approximation on rectangles (cut off a Fourier series on a larger rectangle). Distributional continuity applies since both pullbacks (x,d) and (y,d) are invertible linear coordinates. Therefore

    [h(d) W(x)W(y) φ(x)] = [h(d) W(x)W(y) φ(x−nd)].

The right side vanishes in the limit. On its support both coordinates exceed inf supp φ+(n−1)δ up to boundary. Insert continuous high spectral cutoffs equal to one there, zero one unit below. W times these cutoffs is uniformly bounded for large n and the two cutoff vector norms tend to zero. The remaining bound is ||B|| ||ĥ||₁ ||φ̂||₁ times the two weighted vector norms, independently of n, because the Fourier factors of φ(x−nd) are unitaries on each side regardless of n. For negative d use negative iterates, allowed by the same two-sided shift identity. Consequently the distribution vanishes off x=y by tensor density and local division by the strictly positive smooth WW. The high spectral moment in A is essential to this proof.

## DS1854C · PROVED · The diagonal and the contact law
Choose smooth compact h equal to one near zero and put h_ε(d)=h(d/ε). For compact smooth f,g the bracket of f(x)g(y) equals its bracket with B replaced by B_{h_ε}, since their difference has compact support away from the diagonal. The filtered operators are uniformly bounded by Fourier scaling. A weak operator subnet as ε decreases to zero converges to B₀ in A'. It intertwines X and Y in the unitary group sense. Indeed translating the averaging density ε ĥ(εw) by a fixed amount changes its L¹ norm difference by o(1). Thus exp(iwX)B₀=B₀ exp(iwY) and spectral projections intertwine by Fourier uniqueness.

Apply A to B₀. The finite complex measure ν(F)=⟨a,1_F(X)B₀ b⟩ integrates every K_t² to zero. Derivatives at 1 yield all positive powers of q, starting with q itself. Hence qν pushed through q annihilates all polynomials on [0,1] and vanishes. Since q>0 is injective, ν=0. This proves [f(x)g(y)]=0 for the original B, then by cutoff approximation also for K_t(x)K_v(y) with arbitrary t,v>0.

By MS1853B the commutant spans are therefore orthogonal. For every pair the argument applies whenever its joint label support contains a diagonal sequence accumulating at an interior diagonal point. In particular for synchronized uniform labels,

    C=0  iff  p_{r_j} p_{r_k}=0 for all distinct j,k.

Sufficiency follows from MS1853C for every coupling. Combining with [ES1852C](../phase-1852-entropy-star/STAR.md), total saturation for the original synchronized experiment on N is equivalent to common exact recovery fixing s and these orthogonality conditions computed on N. This is an exact zero test. The argument supplies neither a stable inverse for near saturation nor a claim about untagged measurements. The disjoint raw supports in MS1853D still incur strict loss with synchronized labels.
