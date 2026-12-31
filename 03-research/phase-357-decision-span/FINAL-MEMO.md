# CLOSED · Which linear measurements preserve a decision?

## Record check

[356-1](../phase-356-joint-conflicts/FINAL-MEMO.md) reopens with the complete table support function. [Search](bibliography/). Priority OPEN. Use the [GCO1](../phase-354-global-constellations/FINAL-MEMO.md) fixed deterministic code and Gaussian noise. The split calculation was added after the exposed-pair argument. All readings below are simultaneous fixed real linear projections, with unrestricted classical processing. This is not a count of trusted retrievals or of nonlinear output symbols.

## DSP1 · PROVED · Exact decision subspace for an arbitrary finite code

Work in H, the finite span of differences of the signal means m_z, after translating one to zero. For each table j form the analytic score

    F_j(y)=Σ μ_z c_zj exp(⟨m_z,y⟩−||m_z||²/2).

Merge identical functions. Distinct functions tie only on a null set. Indeed combine identical means and take a line direction separating all distinct means by projection (avoid finitely many proper hyperplanes). On every parallel line a nonzero difference is an exponential polynomial with distinct real rates and some nonzero coefficient. It cannot vanish identically by successive dominance at infinity. Its isolated zeros give the assertion by slicing. Let C_j be the open region of strict optimality.

For a measured subspace V of H, the exact reward is preserved iff the projections of distinct C_j onto V are pairwise disjoint. Equivalently no affine fiber parallel to the discarded space meets two strict cells. To see necessity, the projected open regions would overlap on an open set, where a conditional Gaussian with full support along the fiber sees two incompatible unique maximizers with positive probability. The conditional maximum of expectations is then strictly below the expectation of the maximum. Conversely the projected cell label is measurable and optimal almost surely when these open regions do not overlap. Equivalently on almost every fiber the convex hull of table payoffs has a common maximizing face in the sense that all posterior weight vectors there expose at least one common vertex.

Here is an intrinsic rank formula requiring no search over projections. Put p_j(x)=Pr(x+G in C_j) for a standard Gaussian G on H. Define

    B = Σ_j ∫ ∇p_j(x) ∇p_j(x)ᵀ dγ(x),

where γ denotes standard Gaussian measure. The smallest sufficient linear subspace is ran B. Indeed p_j is smooth with bounded gradient by differentiating the Gaussian density. A sufficient projection makes the cell indicators functions of that projection almost everywhere, so discarded translations leave all p_j unchanged. Conversely for any v in ker B the continuous derivatives along v vanish everywhere by full support. Thus for each such translation the Gaussian convolution of the change of any indicator vanishes. This implies the change is zero almost everywhere: multiply the change by the standard Gaussian density, whose resulting finite signed measure has zero bilateral Laplace transform by completing squares. Its entire extension vanishes by the one-variable identity theorem successively in each coordinate, hence its Fourier transform vanishes. To see uniqueness, convolution with every centered Gaussian of positive variance is then zero by the Gaussian Fourier integral and Fubini, and these convolutions converge weakly to the measure by dominated convergence on bounded continuous tests. If any two strict cells differed by a translation in ker B at one point they would do so on an open ball, a contradiction. Apply the fiber criterion to (ker B)⊥. Constant codes use zero dimensions.

Measurements extending outside H cannot do better with the same number of coordinates. Project their representing vectors into H and append independent correlated Gaussian noise reproducing the discarded orthogonal components. Thus rank B is also the minimum in the ambient aperture. This argument assumes no adaptive choice or noiseless encoding of arbitrary data in one scalar.

## DSP2 · PROVED · When preserving a single reward forces full discrimination geometry

Join two settings if no table can attain its individual maximum at both. For an exposed two-point face of the mean hull containing exactly these two setting indices, every sufficient V must contain their difference if they are joined. Otherwise some discarded direction changes their likelihood ratio. Move far along a common exposing normal so all other terms become negligible relative to both. Add fixed offsets in the discarded direction of opposite signs and sufficient magnitude that one of these settings dominates at each end. This works because the individual payoff gap is positive over the finite set of nonmaximizers and the priors are positive. Choose the offsets first and then the normal distance. At either endpoint all optimal tables must maximize the respective dominant setting. These requirements persist under small common perturbations and are disjoint. A common perturbation avoiding both finite tie sets therefore contradicts DSP1. For a hull consisting only of that pair omit the normal step.

The [check](checks/span.py) enumerates all 256 rows. Its [receipt](experiments/span.txt) finds a connected conflict graph with 18 edges on 12 vertices. For affinely independent means every pair is exposed: prescribe equal maximal values on that pair and zero elsewhere by affine interpolation. The differences along a connected graph span H by summing along paths. Consequently every sufficient projection contains all eleven contrasts. More generally the exposed conflict differences bound the required rank from below even in degenerate codes.

This holds for actual admissible continuum drives at every D>0. Use the zero command and eleven commands ε(t/D)^j, j=1,…,11, with 0<ε≤min(P,SD/11). All start at zero and obey both constraints. Linear independence survives the injective two-pole map. Hence eleven is sharp as a worst-case code-dependent measurement count even for arbitrarily weak nonzero drives. The loss for fewer projections is strictly positive for each fixed such code, also after optimization over rank ten: orthogonal projectors of fixed rank in H form a compact set and the reward is continuous by GCO1 applied to the projected means with independent Gaussian completion. No uniform positive gap as ε tends to zero follows. Nor is a globally optimal code proved to require eleven readings.

## DSP3 · PROVED · An obstruction without affine independence

A discarded direction cannot have exactly two different projected mean levels in the exposure range D≤4. Indeed partition the settings into the two levels. In the integer units of TRW1 let b(S) be the maximum total on subset S. The [enumeration](experiments/span.txt) computes all subset sums and gives

    min over proper nonempty S of b(S)+b(Sᶜ)=188,   b(all)=174.

Use the CWN1 midpoint as origin before projecting onto H. Each mean has norm at most P√D≤.18. At observation zero the two separate likelihood-weighted maxima sum to at least (1−.18²/2)188>174, whereas the joint maximum is at most 174. Thus the two groups have disjoint optimizing sets, with strict separation persisting in a neighborhood. Translation to either infinity along the discarded direction multiplies each group by its own common exponential. Each end eventually requires an optimizer of its dominant group. As in DSP2 a small common perturbation yields two different strict cells on the same fiber. In particular a nonconstant two-command experiment cannot discard its contrast. This test also covers hidden directions with large tied groups for which no individual exposed pair need suffice.

## OPEN

Does a code maximizing the unrestricted reward actually need all eleven contrasts? A sharp worst-case dimension is not an optimal-code rank theorem. Test whether splitting repeated means can force an increase in the full objective.
