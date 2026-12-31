# CLOSED · An observable-specific transfer criterion

## Record check

[985](../phase-985-equal-gain-dispersion/) separates a particular filter pair. [983](../phase-983-rare-coincidence-exponent/) prices one imaginary coefficient. Here the observable can have infinite rank. [Design](DESIGN.md), [search limits](bibliography/). The tensor moment approximation and explicit three-way example were developed after design.

## OTC1 · PROVED · Three regimes

Keep the one-line experiment of EGD1 with fixed clocks, arbitrary gauge-invariant source on [1,3], quasifree negative-frequency occupation exp(−c x^p), c,p>0, independent of that source, two real passive rows per fresh trial and fixed calibrated loss and response. Replace the filter by any known stable causal rational scalar transfer T(ω), nonzero and finite at every real frequency, with |T|≤1, implemented as vacuum attenuation. Both real and complex impulse responses are allowed in the upstream filter. The receiver itself still uses real rows. No upstream access or time-window growth. Let C be the one-body source covariance on the band, extended by zero. The target is tr(B C) for any nonzero Hermitian test with time kernel B(t,r) smooth and compactly supported in the interior of I². In this pairing Fourier transformation of B is understood. The accessible output excess covariance is T C T*. All target traces exist: smooth compact kernels are trace class by absolute summability of Fourier-series coefficients on a containing square.

Use frequency kernel convention exp(−iξt+iζr)/(2π). Write T#(ξ)=conj(T(conj ξ)). Form

    D(ξ,ζ) = B̂(ξ,ζ) / [T#(ξ) T(ζ)].

Removability means analytic cancellation, including multiplicity, in both variables. For every zero of T# of order m check that the first m Taylor coefficients of B̂ in ξ there vanish identically as functions of ζ; use T in the second variable. Hermiticity makes one side sufficient. The receiver risk R_N is minimax expected absolute error. With α=min(1,1/p)/2 and L=log N/log log N:

1. Any nonremovable pole gives R_N=exp[−Θ(L)].
2. If all poles cancel and the inverse Fourier kernel of D is real, R_N=N^(−1/2+o(1)).
3. If all poles cancel and the time kernel of D has a nonzero imaginary part, R_N=N^(−α+o(1)).

The last two exponents agree when p≤1. This classification is for fixed targets, not a uniform guarantee over a family approaching cancellation. The reality test can equivalently use D(−ξ,−ζ)=conj D(ξ,ζ) on real frequencies. It must be applied after inversion.

## OTC2 · PROVED · Locality of the inverse test and slow upper bound

In time coordinates each rational inverse multiplier acts by a finite differential operator plus convolution with a finite sum of exponentially decaying one-sided polynomials. Indeed the inverse transform of a simple off-real pole is a one-sided exponential by direct integration, and differentiation in the pole gives higher orders. The second coordinate uses the opposite Fourier sign. Applying both to B gives a smooth integrable kernel with exponentially decreasing tails in either coordinate, including products of tails. Pairing it against the output excess recovers tr(B C) by bounded inversion on the signal band.

When a pole cancels, its tail beyond the support is zero: expansion of the translated polynomial times exponential outside the support uses exactly the Fourier derivatives at that pole through order one less than its multiplicity. Vanishing for all frequencies of the other coordinate implies vanishing in that time coordinate by Fourier uniqueness. Equivalently divide first in one variable, then in the other; simultaneous divisibility follows by the local double Taylor series. Hence in cases 2 and 3 the inverse test is smooth and supported in the original containing interior rectangle.

In all cases [EGD3](../phase-985-equal-gain-dispersion/FINAL-MEMO.md) estimates the complex output excess kernel on a square of radius proportional to L with exponentially small expected sup error in L. Its real part comes from tapered real moments, the imaginary part from Gaussian sign separation on the positive band. Integrate against the transposed inverse test there. The tail costs exp(−Ω(L)) since the excess kernel is uniformly bounded by the band length divided by 2π and the test has exponential tails. This proves the upper bound in case 1.

## OTC3 · PROVED · A single uncancelled pole suffices

By Hermiticity take a first-variable pole at ξ₀. There is a unit band vector g such that F=(B̂ g)/T# retains a pole there: a nonzero analytic coefficient function in ζ cannot vanish throughout the band, so integrate against its conjugate there. Write 1/T#=P/Q in reduced polynomial form. For some j below the multiplicity of ξ₀ in Q the jth derivative of P B̂ g at ξ₀ is nonzero.

The distance of F from degree <n polynomials on [1,3] is ≥exp(−O(n)). To verify this, replace P B̂ g by its Taylor polynomial of degree n+deg P+deg Q at zero, using compact time support to bound the error on the band and in the fixed derivative at ξ₀ by exp(O(n))/n!. Subtract Q times any approximating polynomial. The jth derivative there remains bounded away from zero. Its evaluation costs at most exp(O(n)) times the interval L² norm by the Legendre coefficient bound in SPB2 (fixed-order differentiation adds polynomial factors). On the band the difference has norm at most ||Q||∞ times the approximation error plus the Taylor remainder. This proves the claim.

Let h be the normalized projection residual and f=h/T on the band. Then |〈f,B̂ g〉|≥exp(−O(n)), ||f|| is uniformly bounded, and the output wave of f on I has norm at most exp(O(n))/n! by moment cancellation. The Hermitian signed one-body block exp(iθ)|f〉〈g| plus its adjoint has target gap twice the modulus for a suitable phase. Compensate the trace in vacuum and split into physical states as in EGD4. The output single and coincidence differences are uniformly ≤exp(O(n))/n! by the sea cross identity and zero excitation pair sector. For n=ceil(2L), adaptive transcript variation tends to zero. This proves the lower bound in case 1 without requiring a finite-rank test.

## OTC4 · PROVED · Local tests can be measured at polynomial rates

In the cancellable cases let D₀ be the time kernel of D. Approximate it on I² by a sum of products of tapered real Legendre rows w(t)L_j(t), w=(1−4t²)^3, j≤k=ceil(2L), and their counterparts in r. Choose the Hermitian coefficient matrix to match tensor moments against L_j(t)L_l(r) for j,l≤k. The two Gram inversions of [CST3](../phase-975-concentrated-slew-tomography/) cost polynomial factors in k, as do row derivatives through order two. A real kernel yields real coefficients. The error paired with the output excess is ≤poly(k) 3^(k+1)/(k+1)!: subtract its total-degree k Taylor polynomial, which pairs to zero against the difference, then use FSR2 and the polynomial L¹ bound on the approximate test. This is N^(−2+o(1)).

Estimate each of the polynomially many output matrix elements in this sum with separate fixed-size setting lists, splitting the budget evenly up to rounding. For real parts use real singles and sums with stable blank subtraction; inverse polynomial loading gives error N^(−1/2+o(1)). For imaginary parts use [STT2–3](../phase-982-spectral-tail-transition/FINAL-MEMO.md). Those identities allow overlapping real targets; normalize rows to bounded norm first, undoing only polynomial factors. Derivative bounds and the common response synthesis still cost only powers of k. The background now has factor |T(−x)|², bounded below by an inverse polynomial on x≥0 by rationality and no real zeros. Thus the sign-definite probe lower estimate loses only polynomial factors in k on the selected probe interval. The blank anchor has a positive fixed floor. The resulting error is N^(−α+o(1)) after summation. In case 2 the imaginary part need not be measured.

Nonzero B has nonzero compression to the band by analyticity. There is a normalized packet of nonzero target expectation by Hermitian polarization. Mixing this packet with vacuum and granting the component labels gives the N^(−1/2) lower scale by OSR4. This finishes case 2 and the p≤1 branch.

## OTC5 · PROVED · All nonzero imaginary directions incur the spectral lower bound

Suppose p>1. The imaginary part of D₀ is real antisymmetric and nonzero. Polynomial density on the square implies there exist fixed nonnegative integers j,l such that

    K(t,r)=i(t^j r^l−t^l r^j)

pairs nontrivially with D₀ under the trace pairing. Indeed otherwise all its antisymmetric moments, hence all moments, vanish. Replace the affine direction in RCEG2–5 by K. Here are the needed changes.

* The wedge F of RCEG2 gives |K_xy| by the modulus of its mixed derivative of orders j,l at the corner times 2π. The factor follows by integrating the two row moments and taking absolute values. The tensor Taylor truncation reproduces that derivative for n≥max(j,l). The evaluation bound remains exp(O(n)) by fixed-order polynomial derivatives. Thus |K_xy|≤exp(O(n))(√d+1/n!) for the blank determinant d.
* Each time monomial t^j is approximated on I to exp(O(n))/(2n)! by a band wave of cost exp(O(n)): in SPB2 prescribe the polynomial functional √(2π)i^(−j) times the jth derivative at zero for degree ≤2n. Fixed derivative order costs only polynomial factors on top of exponential evaluation. Take i times the difference of the two outer products in opposite orders. Its compressed covariance differs from K in trace norm by the same factorial order.
* For the output background use the same cutoff as RCEG5. Its extra factor |T|² is ≤1, and the floor on [0,1] stays positive. Build the signed output pair block as in RCEG3. Pull covariance and pair variations to the source by congruences with 1/T and its exterior square before the one-particle and vacuum corrections as in EGD2. The band inverse is bounded. The target before normalization tends to the nonzero pairing above, since D₀ is supported in I².

All four-cell square-root bounds and adaptive tensorization in RCEG4–5 now apply with changed constants. Thus R_N≥N^(−1/(2p)+o(1)) in the sense of a lower bound with log correction o(log N). This completes the classification.

## OTC6 · Worked design test and limits

For T₁ of 985 choose two independent real smooth interior bumps u,v with disjoint supports. Write S for convolution by the transfer. Choose source tests A=S* u and B₁=S* v only after arranging compact support: take u=(1−∂_t)² u₀ and v=(1−∂_t)² v₀ on arbitrary nonzero disjoint real interior bumps u₀,v₀. Then A=(1+∂_t)u₀ and B₁=(1+∂_t)v₀ by the adjoint symbol. Source occupation in A is case 2. The imaginary coherence of A,B₁ is case 3 because the inverse test uses the independent real u,v. Occupation in the unmodified positive bump u₀ is case 1 since its transform at i is nonzero. These are different physical questions for the same detector; replacing the observable does not restore fast recovery of the original one.

The result excludes real spectral zeros, unknown filter parameters, unpriced blank drift, coherent cross-shot storage and interacting propagation. Next test how close a target must be to exact cancellation at a finite budget. Independent proof and priority audits remain open.
