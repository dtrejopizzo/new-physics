# A two-scale obstruction to spectral tightness
## Record check
[Design](DESIGN.md), [sources](bibliography/) and [MD1863A–C](../phase-1863-modular-defect/DEFECT.md). Reopen 1863-2 by retaining a second smoothing scale before taking limits. No invariance of the raw states or uniform continuity of the raw classifier is assumed.

## ME1864A · PROVED · Regular limit
Consider any sequence of the faithful stars of 1863 at M=5,L=1,T=6 with C tending to 12/5. Use that phase's notation componentwise. Define a positive functional and displacement by

    W=9Y+5SYS,    W(1)=7/2,    d(r)=√[W((S−S_r)²)/(7/2)],

where S_r is the Gaussian modular average of variance 2r, r>0. The family d(r) is unchanged by faithful independent spectators by MD1863C. The subscript n below denotes models.

Take any free ultrafilter limit of the sequence (equivalently extend the ordinary scalar limit by a multiplicative state on bounded scalar sequences annihilating null sequences). Such limits exist by the ultrafilter lemma. On the C*-algebra of bounded sequences x with sup_n ||α_t(x_n)−x_n|| tending to zero at t=0, the component flows give a norm continuous action. Bounded functionals below denote their scalar ultralimits there. Products with raw S are always evaluated componentwise before taking limits. In particular raw S need not belong to this algebra.

For every fixed r>0 the sequence S_r belongs to the algebra, with entire translates, by the uniform L¹ translate bounds for the Gaussian. For any Gaussian smoothing of any element of the algebra, imaginary translation by i/2 has uniformly bounded norm. The residual δ tends to zero by MD1863A, so H(x)=ν(α_{i/2}x) and G(x)=ψ(α_{i/2}x) on these tests and their complex translates. Hermiticity and the periodicity proof of MD1863B imply H=ν is an invariant state here. Gaussian averages converge in norm on this algebra, so no normality of the limit is needed. Also G(α_{−i/2}S_{t+r})=ψ(S_{t+r}) for positive t,r by the same componentwise test. In particular the latter has modulus at most one.

## ME1864B · PROVED · Short-scale displacement forced by any coarse anchor
Fix t>0. Write D(r)=lim_ultra d_n(r). For every r>0,

    1 + (21/2) exp(1/(16t)) D(r)
      ≥ (2√90/7) [1 − (7/2)(D(r)+D(t)+r/t)].

To prove this let R=S_r in the regular algebra and x=α_{−i/2} S_{t+r}. This equals the shifted t-average of R by Gaussian convolution, with norm at most exp(1/(16t)). In the expression for G(x) replace raw S by R on both sides of H. Each product error before the coefficients is at most (7/2)D(r)||x|| by Schwarz separately for 9Y and 5SYS followed by scalar Schwarz. The coefficient sum is 3. For the resulting expression apply the spectral argument of MD1863B to R in the regular algebra. The positive spectral measure now has mass H(R²) and is obtained from the norm continuous action in the invariant GNS representation. The modulus is at least (2√90/7) H(R S_{t+r}), since the unshifted average inserts exp(−tλ²).

Finally H_n(S²)=1. Replacing the two factors by R and S_{t+r} costs at most (7/2)(D(r)+D(t)+r/t) in the limit by the same Schwarz estimate. Indeed ||S_{t+r}−S_t||≤r/t since the derivative of the Gaussian kernel at variance parameter t has L¹ norm at most 1/t by its second moment. This proves the inequality.

If d_n(t)≤1/20 eventually, then for every 0<r≤t/20,

    liminf_n d_n(r) ≥ exp(−1/(16t))/30.

For this bound the left would be at most 1.35 and the right at least (2√90/7)(1−3.5·(1/10+1/30))>1.35. The ultrafilter may be taken along any subsequence realizing the lower limit. A preliminary attempt with denominator 25 gave only a lower estimate below 1.42 against an upper estimate of 1.42, insufficient for contradiction.

## ME1864C · PROVED · Uniformly continuous families have a gap
Consequently every approaching sequence has

    liminf_{r↓0} limsup_n d_n(r) > 0.

If there is no t with limsup_n d_n(t)<1/20 the assertion holds directly. Otherwise B gives an explicit positive floor depending on that t, independent of the finer scale r. In particular no family with uniform continuity at zero of the modular orbits of S in the W-weighted vector seminorm can have supremum 12/5. Otherwise choose a sequence approaching it. The Gaussian integral and Schwarz would give uniformly vanishing d_n(r), a contradiction. This includes a common operator norm modulus and, for matrices, uniformly bounded condition numbers of the common density (subtract a scalar from log P and bound the commutator norm by the log condition number).

This is displacement in a specified state-dependent seminorm. It is not automatically a probability tail for a stationary spectral measure of the original model, because W need not be invariant. The order of limits is essential. Each fixed normal model has vanishing d(r) by strong continuity. A single positive floor independent even of the coarse anchor and the existence of an approaching sequence remain OPEN.
