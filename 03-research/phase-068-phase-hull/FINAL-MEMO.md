# CLOSED · Exact reduction for a common coupling phase

## Record check

[Design](DESIGN.md), [sources](bibliography/), [RDT1–2](../phase-067-robust-test/FINAL-MEMO.md), [RPC1](../phase-060-robust-planes/FINAL-MEMO.md). Reopen 059-2 with random gate switching. The two-point numerical test of 067 is a control, not an optimization input. The informed threshold expression below is post-design.

## PHU1 — PROVED · An effective coupling and a pure optimal reader

Use the three-mode matrices of RDT1 with fixed 0<d≤1 in place of 3/5, replacing 3/10 by d/2. Take 0<η≤1 and a nonempty compact set Z of couplings satisfying d²/4+2|z|²≤1/4. This disk condition is necessary and sufficient by the centered eigenvalues 0 and ±√(d²/4+2|z|²). At binding equality use the covariance formulas without assuming faithful input densities. The same z applies to both hypotheses. There is one copy and no background training. Success is one half plus ηd/2 times the normalized signed advantage.

Let z₀ be the unique nearest point to zero in the convex hull of Z and s=|z₀|. For nonnegative a,b put
$$
 D=1+a^2+b^2,\quad
 t=\frac{b^2-a^2+\sqrt{(b^2-a^2)^2+4D}}{2D},
 \quad F_s(a,b)=t+\frac{η}{D}\left[2s(a+b)+(a^2-b^2)/2\right].
$$
The robust normalized optimum for one fixed pair, and also for arbitrary private random switching with the setting recorded, is exactly
$$
 f(s)=\max_{a,b\ge0} F_s(a,b).
$$
When s=0 the value is one. When s>0 it strictly exceeds the retained optimum.

**Upper bound.** Every fixed binary effect on a fixed two-mode plane has affine signed advantage in the real and imaginary parts of z. Indeed the difference of the two compressed determinants cancels the quadratic term in their common midpoint. All other block differences are affine by G1. The same holds upon averaging a private setting. The convex hull is compact since any finite convex combination in the plane reduces to three points by eliminating affine dependencies while maintaining nonnegative weights. Thus an adversary can average actual couplings to z₀. Worst performance cannot exceed this average, equal to the signed score at z₀. The individual state probabilities need not equal those for z₀.

At that effective coupling [RPC1](../phase-060-robust-planes/FINAL-MEMO.md) reduces the optimum above one to the word 10 in the ordered compression eigenbasis on a graph. Conjugation with e and v exchanged handles the opposite branch. The two graph columns are multiples of w of lengths a,b. Their Gram determinant after adding the identity is D independently of their phases because the complement is one-dimensional. The generalized eigenvalue equation is Dt²−(b²−a²)t−1=0. The determinant contribution is maximized for graph vectors
$$
 e+a\,u w,\qquad v-b\,\bar u w,\qquad u=z₀/s,
$$
by aligning each signed cross term separately. This gives F_s. At zero use a=b=0 and the scalar midpoint bound. At positive s an optimizer exists by RPC1, and both columns are nonzero by its strict comparison.

**Lower bound.** Use this same graph and its fixed compression eigenbasis across all z. Its score is the formula with s replaced by Re(conjugate(u) z). This number is at least s by the derivative of squared distance along convex segments from z₀. Since the coefficient is positive for a maximizing pair at positive s, the worst cases are exactly the supporting-line contacts. At least one contact lies in Z since a convex combination giving z₀ has all positive-weight terms on the supporting line. For s=0 reading e alone gives one throughout. These arguments exhibit a saddle against a distribution on backgrounds. A single physical worst background need not have coupling z₀. The proof does not extend the saddle to the general multi-spectator problem of 060.

## PHU2 — PROVED · Phase threshold and informed benchmark

For z=R exp(iθ), |θ|≤α≤π, R>0, the distance is R times the positive part of cos α. For α<π/2 the endpoint average realizes the smallest real part. Otherwise the arc contains opposite imaginary points. For arbitrary compact phase sets on the circle the strict gain condition is containment in an open semicircle, by strict separation from zero. This criterion concerns the full admissible set, not just its largest pairwise angular distance. Three equally spaced points have zero gain without any antipodal pair.

The informed retained-reader normalized score at modulus R is
$$
 g=1+\big(\sqrt{(η/2)^2+4η^2 R^2}-η/2\big)/2
$$
by FRC3 since η/2≤1−η/2. The free robust reader beats this informed ceiling exactly for s>s_c, where
$$
 s_c=\min_{a,b\ge0,\ a+b>0}
 \frac{D(g-t)-η(a^2-b^2)/2}{2η(a+b)} .
$$
Indeed f is continuous since the slopes 2η(a+b)/D are bounded by √2η. It is strictly increasing at positive s by testing the optimizer at the smaller s, and f(s)>1 there. Since f(0)=1<g<f(R) by RPC1, a unique crossing lies in (0,R). A maximizing graph at the crossing has nonzero slope and attains the displayed minimum by rearranging F_s≤g for every graph. Equality at the crossing is therefore exact, with no numerical root assumption.

For the [067 test](../phase-067-robust-test/FINAL-MEMO.md) R=1/4 and α=arccos(4/5). The same predeclared graph guarantees success above 0.76087 for every phase in the closed arc against the informed retained ceiling below 0.75989. This follows directly from the signed slope and the endpoint calculation. It is a lower bound on the attained optimum, not a claim that those graph columns maximize it. Endpoint validation extends to the arc conditional on the common conjugate coupling model. Phase-dependent efficiencies, sign-correlated drift or source changes would invalidate that extension.

## Decision

068-1 and 068-2 resolve switching and continuous phase uncertainty in this model. Equal marginal spectra do not fix the robust score. The physically marked direction relative to the source and the nuisance set both matter. No claim about all interacting states, geometric horizons or simultaneous sharp canonical values follows.
