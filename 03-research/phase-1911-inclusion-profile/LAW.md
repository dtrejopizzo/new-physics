# Point and integral losses for a normal inclusion
## Record check
[Design](DESIGN.md), [screen](bibliography/), [EC1828A–B](../phase-1828-entropy-curvature/CURVATURE.md), [UT1910A](../phase-1910-uniform-transfer/LAW.md). The passive spectral comparator is replaced by restriction of the same tangent. All entropies here are local curvatures.

## IP1911A · PROVED · One positive profile
Let N⊂M be any unital von Neumann inclusion with faithful normal state s. Let ℓ be centered Hermitian normal with −s≤ℓ≤s. For A=M,N use W_A for symmetric logarithmic derivative (SLD) Fisher information and K_A for Bogoliubov–Kubo–Mori curvature as in EC1828A. Complete M in the Hilbert norm given by q₀ where

    q_x(y)=[(1−x)s(yy*)+(1+x)s(y*y)]/2,   −1<x<1.

Let P project onto the closure of N. Polarization gives q_x from I+xT with T a self-adjoint contraction since the endpoint forms are positive. Let C represent ℓ in this Hilbert space (inner product linear in its second slot). Boundedness follows from EC1828B or the Cauchy inequality for the positive states s±ℓ. Define

    a(x)=dist²_{q_x}((I+xT)⁻¹ C, closure of N).

Completing the square gives a(x) as the difference of suprema over M and N of 2 Re ℓ(y)−q_x(y). Thus a≥0, and taking adjoints shows evenness. At x=0 the maximizer is the SLD in each completion, hence

    W_M−W_N=a(0),       K_M−K_N=∫_{−1}^1 a(x) dx/2.

For the second identity use EC1828A before spectral integration. The unnormalized quadratic cost s(yy*)+t s(y*y) equals (1+t)q_x for x=(t−1)/(t+1). Scaling the supremum leaves weight 2dt/(1+t)³=(1−x)dx/2, whose odd part cancels. Integrals are finite by EC1828A. This uses neither a trace nor a modular gap.

## IP1911B · PROVED · Quantitative reverse transfer
Write D=K_M−K_N and W=W_M. For every integer n≥0,

    √(W_M−W_N) ≤ √(n+1) [√(8D)+2^(−n)√W].

Indeed v(x)=(I−P)(I+xT)⁻¹C has squared norm at most 2a(x) on |x|≤1/2 by norm comparison. On that interval truncate its Neumann series at degree n to get a polynomial V with uniform error at most 2^(−n)√W and V(0)=v(0). The probability density 4√(1−4x²)/π there is at most 2, so the L² norm of v is at most √(8D). For that weight the polynomials U_k(2x) defined by U_k(cos θ)=sin((k+1)θ)/sin θ are orthonormal by substitution and sine orthogonality. The sine recurrence shows degree k and their values at zero have modulus at most one. Expanding V and applying Schwarz gives the stated bound.

For D=0 let n grow. For 0<D<W take n=ceil(log₂(W/D)/2), obtaining a bound of order D(1+log(W/D)) on the Fisher drop. For D≥W use the trivial W bound. The same proof in a finite Hilbert direct sum works for summed losses. For a shared classical record on N with Fisher sum F, add the nonnegative W_N−F to the squared bound to control W_M−F. This latter term is the shared-record residual of EC1828B for optimal F. It need not vanish for unrestricted access.

Moreover D=0 exactly when T^k C lies in the closure of N for every k≥0. Indeed continuity makes a vanish everywhere in the open interval, so all coefficients of v vanish, and conversely the series suffices. Thus the midpoint tests only the first vector of the required orbit.

## IP1911C · NO-GO · The midpoint misses a noncentral direction
Use M₂ with s of density (I+X/2)/2 in Pauli notation, ℓ of density Z/4 and N the Z diagonal. The densities of s±ℓ have Bloch length √(1/2)<1. The SLD is Z/2 in both algebras. In the X eigenbasis the reference weights are 3/4 and 1/4 and the two off-diagonal tangent entries have modulus 1/4. Their q_x coefficients are (1±x/2)/2. The full supremum is therefore 1/[4(1−x²/4)], versus 1/4 on N. Hence

    a(0)=0,    D=(log 3−1)/4 ≥ 1/48,

by integration or the first nonconstant term for the lower bound. There can be no upper control of D by SLD drop alone vanishing at zero. Measuring Z already attains W_M. This is a failure of the proposed benchmark transfer, not of entropy monotonicity.

Tensor both algebras with any type III factor carrying a faithful normal state and use its product extension on s and ℓ. The spectator slice preserves the linear term and can only reduce both quadratic terms by Schwarz (compress the product representation to the spectator state vector). Constant lifts give equality of suprema. Thus the obstruction persists for type III algebras.

## IP1911D · NUMERICAL · Control
[Exact script](checks/control.py), [output](experiments/control.txt). Rational profile samples and a geometric tail bound certify the illustrated drop. No claim of optimality of the logarithmic factor or of priority.
