# CLOSED · A boundary quotient for multiple modes

## Record check

[301-1](../phase-301-notch-law/FINAL-MEMO.md) reopens without simplicity or connected support. [Search](bibliography/). Priority OPEN. The cost is the alarm form comparison of [SPC1](../phase-299-spectral-monitor/FINAL-MEMO.md), not a universal decision deficit.

## BMQ1 · PROVED · Leading law

Use dimensionless time and frequency as in NCL1. Let D be a finite union of bounded positive-length intervals separated by positive gaps. Each endpoint j moves linearly by outward signed distance h v_j, with h positive tending to zero. Compress the fixed stationary deficit multiplier of NCL1 to D_h, with kernel C² near all difference lags. Assume the initial top eigenvalue λ=1/9. Its eigenspace E has finite positive dimension by compactness. On E put

    B(f)=Σ_j |f(j)|²,     A(f)=Σ_j v_j |f(j)|²,
    r=max(0, sup_{B(f)>0} A(f)/B(f)).

Then the least nonnegative cost constant for .9 collection, .8 alarm floor and first absolute spectral moment satisfies

    κ(h) = (π/16) r h/log(1/h) + o(h/log(1/h)).

If r=0 the stronger upper bound O(h²) holds. The quotient is over coherent superpositions, not a maximum over a chosen list of eigenvectors. Equivalently compress the diagonal velocity matrix to the range of the endpoint evaluation map and take its top eigenvalue clipped at zero. Some evaluation is nonzero: otherwise differentiating the eigenintegral by parts preserves E under differentiation, yielding a nonzero derivative eigenvector over the complex numbers. Such a vector is exponential on each component and cannot vanish at every end.

**Moving-domain expansion.** Write the piecewise affine map as x↦x+h u(x), with u(j) equal to the outward normal times v_j. Pull back by the unitary Jacobian square root. The resulting compact operator is K+hJ+O(h²) in norm by uniform Taylor expansion. The kernel derivative is

    (u(x)−u(y)) k'(x−y) + (u'(x)+u'(y)) k(x−y)/2.

For f in E its expectation is λ times the integral of 2 Re(conjugate(f) u f')+u'|f|², by differentiating Kf=λf inside each interval and using Hermitian symmetry. Integration gives λA(f). For a unit vector f+w with f in E and w orthogonal, the complementary gap γ>0 therefore bounds its excess over λ by

    hλ A(f) − γ||w||²/2 + O(h²),

absorbing the O(h)||w|| cross term by completing the square. For w=0 the expansion is equality up to O(h²). The numerator of the cost ratio multiplies the excess by 9/16.

**Uniform energy estimate.** All energies below are in actual moving coordinates after inverse transport and zero extension. They have a common positive lower bound on unit vectors: support measure at most M gives Fourier intensity at most M/(2π), so at least half the mass lies outside |ξ|<π/(2M). If r=0 this proves the claim. Otherwise put H=log(1/h). Positive excess forces ||w||=O(√h). When B(f)≤H⁻² the preceding estimates give o(h/H) for the ratio.

For B(f)>H⁻² restrict the weighted Fourier norm to H⁴≤|ξ|≤1/(hH⁴). The transported f has uniformly bounded piecewise C² norms by finite dimensionality and its endpoint sum is (1+O(h))B(f). Integration by parts twice gives the signed endpoint exponential sum divided by iξ√(2π) plus O(|ξ|⁻²). In squared weighted norm the leading sum contributes

    (1+O(h)) B(f) (H−8 log H)/π + O(B(f)/H⁴).

Indeed distinct endpoint distances stay bounded below and each oscillatory integral of exp(iξd)/ξ is O(1/(|d|H⁴)) by parts. The remainder has weighted norm O(H⁻⁴), and the transported w has weighted norm O(H⁻²) on this band by Plancherel. Both are negligible compared with √(B(f)H). Thus the energy is at least (1−o(1)) B(f)H/π uniformly, even near a singular trace direction. Combining with the excess bound yields the claimed upper coefficient since 9λ/16=1/16.

**Attainment to leading order.** Choose a fixed normalized preimage of a maximizing endpoint vector for r>0. Transport it and taper linearly to zero over width h/H² at every end, then normalize. This changes the vector by O(√h/H). The excess changes by O(h/H²+h√h/H) because the untapered vector has residual O(h) at λ. As in BAP2, through frequency H²/h the weighted norm difference is O(1), while the untapered truncated energy is (1+O(h))B(f)(H+2 log H)/π+O(1). Above that frequency the taper's derivative norm squared is O(H²/h), giving O(1) tail energy. This proves the reverse bound. SPC1 gives the same comparison constant in the many-particle lift.

## BMQ2 · PROVED · What remains invariant

Translating all intervals is unitary. Differentiating the expectation on any transported critical vector gives zero (the pulled-back kernel is unchanged), so the sums of right and left squared traces coincide. For one interval with total length increment h, r=1/2 regardless of multiplicity or translation. For several intervals each expanding symmetrically by length h the same holds. If instead a **total** increment h is split equally and symmetrically among m intervals the coefficient is π/(32m). The normalization of the resource matters.

For an explicit allocation contrast take a nonnegative real smooth compactly supported function b with integral one. Use the multiplier |∫ b(x)exp(−iξx) dx|², whose kernel is the compactly supported autocorrelation. The top concentration on one interval tends to zero with its length by the bounded kernel, and to one for long intervals by testing normalized dilations of a fixed smooth packet and dominated convergence. Continuity under dilation gives a length with top 1/9. Duplicate this interval with a gap larger than the kernel support. The blocks are identical and independent. Spending all h on one component gives π/32, versus π/64 for equal sharing. The same total added time can therefore have different leading costs.

## BMQ3 · PROVED · A singular trace is realizable

On [−1/2,1/2] take two unit-width frequency bands centered at ±w with w ranging from π/2 to 3π/2. Before scaling, π times the kernel is cos(wt) sinc(t/2) at lag t. Dropping the sinc factor changes the operator norm by at most 1/24 by the Taylor bound and unit interval length. The cosine operator has one eigenvalue in each parity sector, (1±sin(w)/w)/2, by the addition formula. Their ordering reverses between the endpoints even after perturbation, since 2/(3π)>2/24. By continuity some w gives equal top values. Each parity top is then simple since the common value is at least 1/2−1/24 and any second value is at most 1/24 by restriction orthogonal to the cosine or sine. The unscaled concentration exceeds 1/9 using π<4. Multiply the band indicators by a common factor below one to put this double eigenvalue at threshold. [Rational inequalities](checks/crossing.py), [receipt](experiments/crossing.txt).

The left and right trace functionals on this two-dimensional space have equal absolute value on every vector by BMQ2, hence the same kernel. At least one trace is nonzero by BMQ1. Their common null line gives a critical packet of finite first moment, yet it does not remove the logarithm. The same boundary cancellation kills its first-order aperture gain.

## OPEN

The proof requires fixed positive gaps. When two endpoints approach one another the oscillatory remainder is no longer uniform. Determine the crossover as a gap closes on the taper scale and distinguish it from a change of observation time alone.
