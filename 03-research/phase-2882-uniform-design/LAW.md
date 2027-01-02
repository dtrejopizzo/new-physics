# From a pointwise comparison to an unknown input
## Record check
[Design](DESIGN.md), [screen](bibliography/), [interior proof](../phase-2881-interior-order/LAW.md), [center proof](../phase-2880-shared-matrix/LAW.md). Reopen 2881-7. Post-design additions include adaptive comparison and an aligned subcase. The arbitrary fixed-design problem remains open.

## UD2882A · CONDITIONAL · Model
Keep IO2881A, invertible B, known apparatus and arbitrary unknown interior Bloch vector u. Compare a given filled count basis to recorded random empty bases. The comparison is of per-copy classical Fisher matrices. A nonadaptive distribution may depend on the apparatus and comparator but not u.

## UD2882B · PROVED · Enlarged tangent inequality
At a physical S the directional inequality F≤H+G of IO2881 holds algebraically for any Hermitian derivative Y of S, without requiring tr(B⁻¹YB⁻*)=0. Here derivatives refer to the affine law obtained by extending b=det A+tr(adj A S) and the one-body means. This does not postulate a normalized incident path. Indeed all vertex estimates in IO2881D–F use only the base point restriction and the empty conditional bound (valid for any derivative of S/s). Thus Q−TH≤(T−s)G. Substitution in IO2881B gives TF≤TG+TH without changing coordinates. Every nonzero vertex used there has b,e positive and positive definite single block by det M=h+be. Empty double probability vanishes identically. Hence the derivatives and convexity step are legitimate even for formal directions.

## UD2882C · PROVED · Aligned global design
If A is diagonal in the count basis, the filled probabilities depend only on x=S11,z=S22. For derivatives X,Z of these entries put L=diag(X/x,Z/z) and replace the tangent by Y=(SL+LS)/2. This leaves every filled probability derivative unchanged. The single-sector empty SLD is now L itself, so B gives

    F ≤ X²/x + Z²/z + (X+Z)²/(1−x−z).

The right side is exactly empty Fisher in this same fixed basis. No state-dependent rotation is used. The replacement preserves the base coherence, essential since dephasing S need not preserve the determinant budget. Recorded mixtures of aligned settings inherit the comparison.

## UD2882D · PROVED · Uniform neighborhood without alignment
At the incident center put s=tr(BB*)/2<.1, a=.8, T=2a(1−a)+(1−2a)s and
κ=max(s/T,s(1−s)/((a+s)(1−a−s)))<1.
For A=aI, SM2880E gives C≤κH and the positive rank-one remainder F−C. To bound this remainder directly, the conditional single block is M=(a−b)I+S with trace T. Its Bloch numerator has derivative vector n from PA2878B and value m. The following stronger comparison instead uses the full matrix bound F≤κH+(s/T)gI from SS2875D. Since C≤κH, F−κH has at most one positive eigenvalue. Thus F≤κ E for some empty basis matrix E by SM2880B. Round general A as in SM2880E. The full vertex has weight p=det A/a². Averaging the dominating designs with that weight multiplied by κ, then normalizing, gives a fixed empty design E0 with F(0)≤c E0(0), c=1−p(1−κ).

For any fixed recorded measurement each cell is affine in u with gradient norm bounded by its center probability by positivity. Hence on |u|≤R<1 the matrix lies between its center value divided by 1+R and by 1−R. Therefore E0(u) dominates F(u) simultaneously for R≤(1−c)/(1+c). This radius is positive for definite A, but is not asserted optimal.

## UD2882E · PROVED · Uniform adaptive alternative
Fix R<1. Use m independent empty copies per Pauli axis to estimate the signed output means. Subtract the known nominal center and invert the known matrix of BC2879C, then project to the radius R ball. With λ=|det B|, mean squared coordinate-vector error is ≤3/(mλ²) by bounded outcomes and contraction of projection. Quantize to a finite net of covering radius ξ inside the ball, selecting the first nearest point. This makes design selection measurable. Precompute the IO2881 design at each net point for the fixed comparator.

For true point u and selected point v let t=|u−v|/(1−R). Affine cell probabilities at either point are at most 1+t times their counterparts, so the chosen empty matrix at u dominates F(u)/(1+t)². The pilot and conditional main scores add in Fisher information because each conditional score has zero conditional mean. With N>3m and Jensen convexity the full transcript thus dominates

    (N−3m) F(u) / [1+(√(3/m)/λ+ξ)/(1−R)]².

This is one adaptive protocol independent of the true input. It approaches the full benchmark uniformly on each compact interior ball when m grows sublinearly and ξ tends to zero. It gives no exact fixed-basis solution.

## UD2882F · NUMERICAL · Scale
[Replay](checks/control.py) tests the center formula at s=.05,A=.4I and the adaptive guarantee at N=100000,m=10000,R=.5,λ≥.053584,ξ=.001. The latter guarantees over one quarter of the comparator information. This conservative fraction is not an experimental prediction. [Output](experiments/control.txt).

## UD2882G · OPEN · Missing test
For arbitrary nonaligned bases the formal tangent replacement in C would also have to preserve tr(adj A Y). This is a third constraint. The adaptive bound cannot certify exact state-independent order. Next test a fixed distribution on a noncommuting two-axis family, looking for incompatible information requirements at separated states.

## UD2882H · PROVED · Tilted score representation
Reopen 2882-7 under the two-axis test in [design](DESIGN.md). First take A=aX with X a rank-one projector, 0<a<1, Z=I−X, n=X−Z. Write S=BρB*, x=tr XS, z=tr ZS, s=x+z. The filled analyzer measures M=c n+t P on the single sector where P is a transverse Pauli axis, t²+c²=1. Use payoffs zero for vacuum, γ for double and α±β for singles. Subtracting a common constant makes this convention unrestricted. Set h=α+cβ and j=α−cβ (local symbols). By Wick and affinity double probability is az and single block is A+S−azI.

In the empty experiment record the setting. With probability a measure n, assigning clicked payoffs 2h on X and γ on Z. Otherwise measure the eigenbasis of

    L = c n + t P/(1−a)

and assign the eigenvalues of αI+βL. Always give vacuum payoff ah. The basis depends only on A and M. The empty mean is

    (1−s)ah + a(2xh+zγ) + (1−a)(xh+zj) + tβ tr(PS),

equal to the filled mean ah+xh+zj+tβ tr(PS)+az(γ−2α). Thus all directional derivatives match. Subtracting empty second moment from filled gives exactly

    a [ (1−a+as−3x−z) h² + (1−2z−s/(1−a)) t²β² ].

Indeed the empty tilted term uses L²=(c²+t²/(1−a)²)I and the two transverse cross terms cancel. Whenever both coefficients are nonnegative the empty Fisher matrix dominates. For any tangent use its filled score as payoff after subtracting the vacuum value. Its variance equals its mean derivative when the payoff is held fixed at the evaluation point. The transferred payoff has that same derivative and no larger variance, so classical Cauchy gives the claim, including zero scores. This is a signed payoff transfer, not a stochastic map.

## UD2882I · PROVED · Apparatus-only sufficient condition
Write a≥b for the eigenvalues of A and m=‖B‖². For a>0 interpolate A between aX and aI with weight b/a on the latter. Endpoint laws interpolate exactly because the increment has rank one. We require

    m ≤ (1−a)/(3−a),    m ≤ .2.

Then the first coefficient in H is at least 1−a−(3−a)m and the second is at least 1−2m−m/(1−a)≥0. Also a+2m≤1. At the scalar vertex the filled analyzer is aligned. For clarity, even if this auxiliary vertex exceeds the original .8 joint budget, the directional estimate of B holds there directly. In IO2881B use Q/T=d²/[(a+s)(1−a−s)]≤H_sector and T≥s, then apply the diagonal tangent substitution of C. The auxiliary vertex is physical since a+m≤1. Fisher convexity now gives a fixed design with at most three settings including the original analyzer. Zero filling needs no change. The same test applies separately to each logged setting of a prescribed schedule.

## UD2882J · PROVED · Application and strengthened comparison
For BC2879 at the center the actual filled single mass is at most .075357+4·.000272<.077 by BC2879E. For either pure circular input the two covariance eigenvalues lie in [0,.8] by the joint cap. Their sum minus twice their product is at least .2 times their sum. Averaging thus bounds tr A by .077/.2=.385. Since (.615)/(3−.385)>.2, I applies over the entire incident ball. This uses a known common rotation-covariant transfer, not independent implementation errors on each rotation. It requires no knowledge of the incident point. Identical command costs follow under DS2877B–C.

For any two interior inputs ρ₀,ρ₁ take the segment ρ(t) between them. For an affine finite law p(t), the second derivative of Σ p log p is the directional Fisher score. Integrating with weight 1−t yields D(p(1)‖p(0)) by Taylor's integral remainder. Identically zero cells are omitted. Thus the very same empty design dominates classical relative entropy for every ordered pair. This does not order finite-sample error probabilities.

## UD2882K · NO-GO · Limit of this proof
At x=.17,z=.015/35,a=.62 the h² coefficient is negative. This is feasible in the abstract budget with BB*=diag(.175,.015), diagonal input weights .17/.175 and its complement. With β=0 and α=1 the specific payoff map increases variance. This does not refute the design or uniform domination by another map. The full weak-capture question remains open for larger fillings.

## UD2882L · PROVED · Offset score
Reopen 2882-11 by changing the setting probability AND the click scores. Keep H's notation for a rank-one vertex aX, now with p>a, q=1−p>0, y=tr(PS). Use n with probability p and the eigenbasis of c n+(t/q)P otherwise. Vacuum always scores ah. On n assign X the value (1+a)h and Z the value

    k = [aγ+(p−a)j−qah]/p.

On the tilted setting score the eigenvalues of (α+ah)I+β[c n+(t/q)P]. The empty mean is (1−s)ah+x(1+a)h+z[pk+q(j+ah)]+tβy, exactly H's filled mean. The empty second moment is

    (1−s)(ah)²+x((1+a)h)²+z[pk²+q(j+ah)²]+s(tβ)²/q+2tβ(α+ah)y.

Subtracting this from the filled second moment of H and completing the γ square gives the difference divided by a as

    H₁ h² + D₁(tβ)² − 2h tβ y + z(p−a)/p [γ−j+qah/(p−a)]²,
    H₁=1−a−2x−(1−a)(1+qa/(p−a))z,
    D₁=1−2z−sp/(aq).

Hence H₁,D₁≥0 and H₁D₁≥4xz suffice for every analyzer because |y|²≤4xz by positivity. The payoff comparison in H applies without knowledge of the incident state.

## UD2882M · PROVED · Apparatus test including noncommuting transfers
Let actual A have eigenvalues λ≥b, top projector X, complement Z. Set U=tr(XBB*), V=tr(ZBB*) so U+V≤.2. For .15≤U<.2 take a=.8−U≥λ and p=a+.05. Suppose

    B* (2X + 6.67 Z) B ≤ (1−a) I.

Here .6≤a≤.65, aq≥.195 by concavity, z≤.05 and s≤.2. Hence D₁≥1−.1−.2·.70/.195>.18. The z coefficient subtracted in H₁ is at most .4(1+.35·.65/.05)=2.22. The displayed test gives H₁≥4.45z, so H₁D₁≥.801z≥4xz. No simultaneous diagonalization was used.

First interpolate between zero and aX to get λX. Then interpolate λX with λI as in I (if λ=0 use empty directly). All auxiliary laws are positive because a+‖B‖²≤.85. For the scalar vertex λ+2‖B‖²≤1 is needed for I's proof. Under the displayed test, 2‖B‖²≤1−a, as required. Averaging the fixed designs uses at most three axes since both the empty and scalar comparisons use the filled analyzer. J's relative entropy conclusion follows.

## UD2882N · PROVED · Commuting family and repair of K
If [A,BB*]=0 choose a common eigenbasis. For U≥.15 the test in M holds since 2U≤.2+U and 6.67(.2−U)≤.3335≤.2+U. In particular K has U=.175, V=.015, λ=.62, a=.625, p=.675. The variance failure does not obstruct uniform information domination there.

For .07≤U≤.15 take a=.8−U, p=a+.02 and use H's unshifted tilted payoffs with tilt t/q. On n assign (1+a/p)h and [aγ+(p−a)j]/p, retaining vacuum ah. The mean still matches. Expanding as in L, the second moment difference divided by a is

    [1−a−(2+a/p−a)x−(1−a)z]h² + D₁(tβ)² + z(p−a)/p (γ−j)².

Here x/U+z/V=1 since the normalized rows are orthonormal. The first coefficient is nonnegative at both endpoints because .2>.15(1+.73/.75−.65) and V<1. For D₁ use p/(aq)≤.75/(.73·.25) since a(.98−a) decreases on [.65,.73]. Then both U p/(aq) and V(2+p/(aq)) are below one. Interpolation as in M is allowed since 2 max(U,V)≤.2+U. This covers every commuting transfer with U≥.07, regardless of the analyzer.

## UD2882O · NUMERICAL · Checks and remaining case
[Exact checks](checks/offset.py) compare 486 offset moment pairs and the rational margins ([output](experiments/offset.txt)). These are algebra controls only. OPEN: remove the sufficient transfer test for general noncommuting BB* and A, and cover high filling on the weaker captured row. A failed sufficient inequality alone cannot refute a fixed design.

## UD2882P · PROVED · Two-point budget for every fixed empty design
Reopen 2882-14 on the weaker row. Set B=diag(√U,√V) in the incident orbital basis, X the first output, Z the second. At diagonal input ρ(p)=diag(1−p,p) define s=U(1−p)+Vp and t=Vp/s. The normalized clicked state has Z probability t. Pair this point with ρ(q) having clicked Z probability 1−t and total capture w. Take t<1/2. Compare the population derivative ∂p at the first point and the transverse derivative σ_y/2 at the second. Both are local paths in the full open ball.

For any one-copy count design write J₁,J₂ for those two Fisher values and define

    H=(V−U)²/[s(1−s)],   G=UV/[s p(1−p)],
    R=(J₁−H)/G,          L=J₂ w/(UV).

Here H is the empty click-flag information. G=s(dt/dp)²/[t(1−t)] by dt/dp=UV/s². For a projective empty basis with unit Bloch vector n, put k=1−2t. Conditional outcome probabilities at the two points are (1±k n_z)/2 with signs exchanged. The second tangent has zero total derivative and normalized Bloch derivative √(UV)/w in direction y. Thus

    R=(1−k²)n_z²/(1−k²n_z²),    L=n_y²/(1−k²n_z²),    R+L≤1.

Equality holds throughout the yz great circle. This is an exact support bound for any fixed probability distribution over projective bases with setting logged, since the same weights must be used at both points. Discarding the setting can only reduce Fisher information by Cauchy. A fixed nonadaptive schedule on independent copies obeys the same bound per shot. This argument does not cover general nonprojective single-sector POVMs, feedback or changes of the captured subspace.

## UD2882Q · PROVED · Filled violation robust to leakage
Take U=.005,V=.19,a=.79,t=.001 and A=aX+E with 0≤E≤εI, ε=10⁻⁹. Use just the σ_y analyzer. At the first point double occupation has probability b=det A + A11 Vp + A22 U(1−p), derivative A11 V−A22 U. Since det A≤(a+ε)ε and a+ε+s<1, b≤aVp+ε. Its cell alone gives

    J₁ ≥ [aV−ε(U+V)]²/(aVp+ε).

At the second point the signed single difference has derivative √(UV), regardless of any constant offset. Its variance is at most the single mass tr(A+S)−2b, bounded by a+w−2aw(1−t)+2ε since b≥aVq. Pairing the centered statistic with the score gives J₂≥UV/[a+w−2aw(1−t)+2ε]. These lower bounds require no approximation of an inverse rare probability by its limiting value.

## UD2882R · PROVED · Finite temporal realization
Use the two positive-frequency SG2777B profiles as columns 1,2 and a translated negative-frequency A₁ as column 3, with disjoint positive and negative bands. Call the isometry from these three columns W. Use frequency coordinate q in cycles with Fourier kernel exp(2πiqt), translating the positive band to center 21/20 and the negative to −2. The window is much longer than the unit aperture. For Q restricting to |t|≤3000 let D=W*QW. The [2874](../phase-2874-matched-sea/LAW.md) integration by parts bound gives amplitude ≤10/(2πt²) for each column (the largest effective cosine index is (7+24·9)/25). Integrating both tails and using π>3 yields

    ‖I−D‖ ≤ tr(I−D) ≤ δ=300/(54·3000³).

Let C have rows (√U,0,√a) and (0,√V,0). Form K=C D⁻¹ W*Q. Then KW=C exactly and KK*=C D⁻¹ C*≤.795 I/(1−δ)<.8I. Passive vacuum completion is possible by the positive square root of .8I−KK*. In particular tr BB*=.195. Write K=CW*+N. Since NW=0 and the sharp Fermi projector F preserves the column space, KFK*=aX+NFN*. Moreover NN*=C(D⁻¹−I)C*, bounded by δ/(1−δ)<ε. This produces Q's model with precisely the same signal columns for vacuum and sea. No finite slew or temperature claim is made.

## UD2882S · NUMERICAL · Rational separation
[Exact replay](checks/opposite.py) gives p=1/37963, q=999/1037, R>.789595 and L>.267858, hence R+L>1.057453 against the fixed empty supremum one. See [output](experiments/opposite.txt). This percentage refers to the normalized sum after subtracting the fixed flag baseline. It is not a success probability or an equal percentage increase in raw Fisher information. At the first point 100000 shots have fewer than .4 expected doubles by Q, so the local comparison is not a finite-sample reconstruction certificate.

## UD2882T · NO-GO · Quantifier reversal
No single state-independent randomized empty output basis dominates this fixed filled basis on the open ball under the weak budgets. The pointwise theorem IO2881 remains intact. The obstruction also rules out uniform classical relative entropy domination since taking the second derivative along a local path would imply Fisher domination (all nonnull cell laws are uniformly comparable in a neighborhood of an interior input by input positivity). The counterexample concerns the general budget class, not the specific short control of BC2879 where J still applies. Open next: can a finite-budget, non-rare operational separation survive a broader receiver class?
