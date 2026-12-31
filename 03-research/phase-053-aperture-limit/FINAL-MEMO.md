# CLOSED · What disappears when the window expands?

## Record check

[Design](DESIGN.md), [screen](bibliography/), [M1 and M4](../phase-003-fermionic-readout/TWO-MODE-SUFFICIENCY.md), [MDA2](../phase-052-modular-access/FINAL-MEMO.md). Post-design improvement uses restriction of the full experiment instead of a covariance continuity estimate.

## AL1 — PROVED · A tail budget

Let F project onto negative frequencies on the line, with energy convention exp(−iEt/ℏ). Use normalized distinct rays f± in a compact positive energy band with identical time densities and identical energy densities. Each line covariance is F plus its signal projector, an orthogonal sum. Write the projector difference as d times the difference of orthogonal eigenprojectors onto e and v, where d is the square root of one minus squared overlap. Let Q restrict to (−T/2,T/2), identified with its zero-extension projection. Let τ be either incident pulse's probability outside. Define r as the sum of the two outside probabilities for e and v. All scores below are TV after common transmission η, with the same priors as M1.

The full line has score ηd by M1. Indeed F annihilates both signals, the midpoint is reducing on their span and the signal midpoint has equal diagonal entries there in the difference basis, since its trace pairing with the difference vanishes by equal norms. Restriction commutes with attenuation. Every local test is a line test by CAR inclusion, hence its score is at most ηd.

Let D be the compression of Q to the ordered basis e,v. It is strictly positive by the entire-function argument of M4. Write W for the column map with columns Qe,Qv. The restricted difference has trace zero by equal time densities. Using the isometry W times the inverse square root of D, its nonzero block is d times the congruence of diag(1,−1) by the square root of D. Its positive eigenvalue is therefore d times the square root of det D. M1 lower bounds the plane score by η times this eigenvalue. With V₂ the best two-counter supremum and Vlocal the unrestricted local score, M4 gives
$$
0<V_2-V_S\le V_{local}-V_S\le
\eta d(1-\sqrt{\det D})\le \eta d\min(1,r).
$$
Indeed det D equals 1−r plus det(I−D), and a square root on [0,1] dominates its argument. The last estimate is strict for finite T since both eigenvalues are strictly inside (0,1) by analyticity on the exterior too. For a bound in preparation coordinates, let Z have columns f±. The plane projector is Z times the inverse Gram matrix times Z adjoint. Taking its trace against I−Q gives r at most 2τ divided by (1−absolute overlap). The conditioning factor matters near identical rays. Success increments are half these bounds.

For fixed pulses r tends to zero by integrability. If e and v have finite second time moments, r is at most four times their summed second moments divided by T squared by integration on the exterior. Thus both scores converge to ηd. What vanishes is the extra gain from changing the reader, while sign discrimination survives. On the full line the sea is a projection and the faithful modular hypothesis fails. No convergence of unbounded modular logarithms is asserted.

## AL2 — PROVED · Failure of uniform decay

Fix a reference length T₀ and apply the unitary dilation f(t) ↦ a^(−1/2) f(t/a), a=T/T₀. Frequency amplitudes become a^(1/2) times the original at aE. Hence F is unchanged and Q at T₀ is transported to Q at T. The two local covariance pairs, plane projectors and admissible counter sets are jointly transported, so the entire score difference equals its strictly positive reference value. MDA2's group is transported by functional calculus too. Equality of both marginal laws between hypotheses survives. This defeats uniform decay over the stated class even with a common upper energy ceiling for a≥1. The energy scale relative to the edge shrinks as 1/a. It is not a fixed positive lower band edge or fixed duration comparison. The two readers within each comparison use exactly the same preparation and efficiency.

## AL3 — PROVED · Preparation control

On L² of the interval use bounded coordinate X and momentum −iℏ times the derivative on periodic H¹. This operator is self-adjoint by the periodic Fourier basis with real diagonal 2πℏn/T and square-summable weighted coefficients. For a normalized smooth compactly supported interior vector both products are defined and their commutator is iℏ. The Gram determinant of centered vectors gives
$$
\mathrm{Var}(X)\mathrm{Var}(P)\ge
(\mathrm{Re}\langle X_c\psi,P_c\psi\rangle)^2+\hbar^2/4.
$$
Equality requires linear dependence since the first variance is positive. The resulting first-order scalar ODE has only the zero solution if the function vanishes on an open subinterval, so equality is excluded here. Even a single-particle preparation at finite T therefore exhibits this bound independently of F. A constant periodic vector has zero momentum variance but multiplication by X takes it outside the periodic domain. The displayed commutator cannot be used there. This control concerns canonical preparation, not a self-adjoint arrival time conjugate to semibounded energy.

## Decision

053-1 and 053-2 rule out a necessary infinite-window origin for this preparation inequality and a uniform disappearance of excess gain. Ordinary restriction suffices for AL1. Next test whether a nonzero physical temperature permits the same scaling argument with valid fermionic excitations.
