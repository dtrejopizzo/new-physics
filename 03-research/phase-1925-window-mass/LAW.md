# Positive energy, time concentration and uniform reconstruction
## Record check
[Design](DESIGN.md), [screen](bibliography/), [ET1924B–C](../phase-1924-energy-threshold/LAW.md). This is the ideal one-particle chiral model, without a filled sea, finite bandwidth of the apparatus or unknown backgrounds. Trace distance is half the trace norm.

## WM1925A · PROVED · Minimum retained mass
On L²(0,∞) let H multiply by energy λ on its maximal domain (finite second moment). Energies of states use the positive form via spectral truncation. Let K be Fourier transformation of the zero extension with kernel exp(−iλt/ℏ)/√(2πℏ) followed by restriction to I=(−T/2,T/2), 0<T<∞. Put Q=K* K. The window probability is a POVM expectation, with no periodic boundary condition. Fix E>0 and a feasible detection requirement α>0. Define

    m = min {Tr A : A≥0, Tr A≤1, Tr HA≤E, Tr QA≥α}.

The optimization is over subnormalized trace-class operators. Then α<m≤1. A minimizer can be chosen rank one.

Indeed the positive trace ball is compact for testing against compact operators by trace-class duality and weak-star compactness. Trace and energy are lower semicontinuous, the latter by taking suprema of finite sums of expectations against vectors H^(1/2) e_j for orthonormal form-domain sets (first restrict to bounded spectral intervals, then increase them). On this energy sublevel the Q expectation is continuous. If P_B projects onto energies up to B, K P_B has square-integrable kernel, hence is compact. Replacing K by K P_B changes the squared Hilbert–Schmidt norm of K√A by at most 2√(E/B) by the tail mass bound and contraction. This proves existence. Take an extreme minimizer by successively maximizing a countable norm-dense family of self-adjoint compact tests on the compact minimizing face. The nested faces intersect in a singleton by separation. If two positive eigenvalues existed, on their two-dimensional span a nonzero Hermitian perturbation would preserve trace, energy and detection by four real variables against three equations. The vectors have finite form energy. Both small signs preserve positivity, a contradiction. Finally a nonzero wave cannot have all its time mass in I: a compactly supported inverse Fourier input in time has an entire energy transform, which cannot vanish on all negative energies without vanishing identically. Thus m>α.

## WM1925B · PROVED · Exact floor, even with ideal aperture access
For all normalized states obeying the same two inequalities, let M_N and R_N be the minimax distance to the mean returned state and minimax expected distance as in ET1924. Allow any collective measurement on N copies. Alternatively allow only single-copy window measurements on

    KρK* ⊕ (1−Tr Qρ)

with arbitrary mode choice and a recorded miss. In both models

    M_N ≥ √(1−m),       lim M_N = lim R_N = √(1−m).

For the lower bound assume m<1. Start with a rank-one minimizer. It can be approximated in mass by subnormalized pure waves with both constraints strict. To see this, time concentration divided by energy is unbounded. Use energy wave f_a(λ)=1/λ on [a,b] and zero elsewhere with bT/(2ℏ)≤π/3. Its unnormalized energy is log(b/a), whereas its window mass is at least T log²(b/a)/(8πℏ) by the real part of the integral. Choose a fixed such wave and scale to energy strictly below E and concentration strictly above α. Its squared norm may exceed one. Mix a sufficiently small positive fraction into the minimizer to get strict inequalities with trace arbitrarily close to m and below one. For strict thresholds between the original and improved values repeat A, giving a pure wave of no larger mass satisfying both strict original inequalities. Normalize its direction g, denoting its mass by p. Truncating g in energy and renormalizing preserves strictness for a sufficiently large cutoff by form convergence.

For every d choose a d-dimensional subspace at sufficiently small positive energies orthogonal to g,Hg,Qg. Then every superposition √p g+√(1−p) ψ for unit ψ in that subspace has energy at most E and window mass at least α. The cross terms vanish and the last window contribution is nonnegative. Apply the finite-copy argument of ET1924B with q=1−p and send d to infinity, then p down to m. No detector limitation is used. For m=1 the lower bound is trivial.

For the upper bound take increasing finite-rank projections P_j tending strongly to identity. For every ε in (0,m) some j captures mass at least m−ε uniformly. Otherwise a sequence failing at successive j has a weak-star cluster point satisfying both constraints by A. Every fixed P_k has expectation at most m−ε there by nesting, contradicting minimality on taking the supremum. Normalized compression therefore costs at most √(1−m+ε) in trace distance by ET1924A.

Even the window channel permits uniform learning of that fixed compression to arbitrary accuracy. First K is injective. For f in its kernel divide f by 1+iλ/ℏ to obtain an L¹ and L² function. Its Fourier transform F is continuous on the closed lower half-plane and analytic inside by exponential damping. In distributions (1−∂_t)F=0 on I (time measured in a fixed unit), so F=C exp(t) there. The difference extends by zero across an interior subinterval analytically: contour integrals on triangles crossing the interval vanish by splitting and continuity, hence Morera's theorem applies. The identity theorem forces F=C exp(t) throughout the lower half-plane. Boundedness forces C=0 and Fourier uniqueness gives f=0.

Thus ran K* is dense. Approximate each basis vector of the finite compression by K* applied to a window vector. Their matrix units are approximated in operator norm by pullbacks of bounded finite-rank window observables, using real and imaginary parts. These are measured on disjoint batches, assigning zero on misses. For fixed approximants the sampling error vanishes uniformly by bounded variance. First choose the approximation accuracy, then the sample size. Clip the estimated mass below at m−ε and project the normalized estimate to a finite-dimensional state as in ET1924C. This gives arbitrarily small additional expected distance, with no uniform bound on the cost of inverse continuation. Let ε decrease to zero. The conclusion concerns classical re-preparation, without exact preservation of a reference.

## WM1925C · PROVED · Boundary and scale
At fixed E the maximal window probability α_max over normalized inputs exists. Maximize over the compact subnormalized set of A. The maximum is positive, and a maximizer of trace below one would admit the strict mixture improvement in B. Thus the maximum is attained at trace one only. For α=α_max we have m=1. For 0<α<α_max scaling a maximizer gives m≤α/α_max<1. The floor is therefore strictly positive below maximum concentration even though window tomography is injective. Equivalently m is the smallest p in (0,1] with p α_max(E/p,T)≥α by normalization. Energy dilation λ=E x shows dependence on energy and time through ET/ℏ for fixed α.

For E=T=ℏ=1 in consistent units take f(λ)=exp(−λ/2). Its squared norm and energy are one and its time density is 1/[2π(1/4+t²)], giving window probability 1/2. At α=1/4 this proves 1/4<m≤1/2, hence 1/√2≤lim R_N<√3/2. The example brackets the limit without solving the concentration eigenproblem. A finite aperture alone does not grant bounded-cost inversion.

## WM1925D · NUMERICAL · Controls
[Exact script](checks/control.py), [output](experiments/control.txt). Check the squared bracket and finite-copy witnesses with p=1/2 using the exponential wave itself, which has energy slack and meets the required window mass after scaling. No prior-equivalence or experimental claim.
