# One copy suffices on the improving side
## Record check
[Design](DESIGN.md), [screen](bibliography/), [MT1928A–D](../phase-1928-measurement-threshold/LAW.md), [WM1925A–B](../phase-1925-window-mass/LAW.md). Retain the full positive-energy state class, ideal aperture with recorded misses and trace distance. Write R for the zero-data radius, D=√(1−m) for the limiting floor. We prove that R>D implies strict improvement in worst expected distance with one copy. No numerical size of that improvement is assumed.

## OC1929A · PROVED · A center and pure decompositions
Work on the improving side so m<1, 0<D<R. Every admissible density is a trace-norm limit of finite mixtures of admissible pure states. Indeed α<A(x), so a state with strict slack in both constraints exists by continuity at a slightly smaller energy. Mix in arbitrarily little of this state and truncate the resulting density in its own spectral expansion, renormalizing. Both expectations converge by finite energy and bounded capture. In the resulting finite support all vectors have finite form energy. A mixed state there splits along a nonzero Hermitian perturbation on its support preserving trace, energy and capture (at most three real constraints). Move to the two positivity endpoints and recurse on smaller ranks.

A finite-rank projection captures at least m/2 uniformly by WM1925B. The normalized projection as constant guess has strictly positive uniform overlap with every admissible pure input. Thus R<1 by the pure-state trace-distance bound and convexity. To see attainment, minimize over positive trace-class σ of trace at most one the supremum of Tr E(ρ−σ) over admissible ρ and finite-rank effects E. This is lower semicontinuous on the weak-star compact ball tested by compact operators. Filling missing trace by any positive state multiple can only decrease it, and for trace one the effect supremum equals trace distance by finite-rank approximation of the positive spectral part. Fix such a minimizing state σ.

## OC1929B · PROVED · A finite signal in every worst pure input
For pure input projector ρ=|ψ⟩⟨ψ| write r for its distance to σ. When r>0 the difference has just one positive eigenvalue r (it is nonpositive perpendicular to ψ). Write P=|v⟩⟨v| for its positive projector. Then

    ρ=d (σ+r) P (σ+r),      d=1/(r+⟨v,σv⟩).

This follows from the eigenvector equation and |⟨ψ,v⟩|²=r+⟨v,σv⟩. Here scalar additions denote identity multiples. For any effect E with Tr E(ρ−σ) approaching R along a sequence, r tends to R. Moreover on every fixed positive-eigenvalue unit eigenvector e of σ we have

    ‖(E−P)e‖ → 0.

Indeed B=σ+rP−ρ vanishes on v. On v-perp the displayed identity and Schwarz for σ give B≥rd (1−P)σ(1−P) as forms on the whole space by compression. The test slack is r Tr (1−E)P + Tr EB. Thus (1−E)v and E(1−P)e tend to zero in norm since rd stays bounded below. This does not require a uniform lower bound on the spectrum of σ.

There is a finite real Hilbert–Schmidt orthonormal list of traceless Hermitian finite-rank matrices A_i giving coordinates z_i(P)=Tr A_i P with ‖z(P)‖ bounded away from zero for all sufficiently near-worst pure inputs. They can be chosen so Tr A_i(E−P) tends to zero in the preceding test limit and σ admits two-sided state perturbations with these derivatives.

* If σ has rank at least two, use a finite spectral subspace of positive eigenvalues of dimension k≥2 and all traceless coordinates on it. Indeed 1−r=⟨ψ,σ(σ+r)⁻¹ψ⟩=d⟨v,σ(σ+r)v⟩, by the eigenvector equation. Since R<1 and r stays positive this bounds ⟨v,σv⟩ away from zero. Compactness of σ therefore gives a fixed such subspace with projection F and ‖Fv‖ bounded below. The squared coordinate norm is (1−1/k)‖Fv‖⁴. Linear perturbations on F preserve positivity for sufficiently small amplitudes.
* If σ projects onto g, then |⟨g,ψ⟩|²=1−r² tends to 1−R²<m. A fixed finite projection containing g captures uniformly more than 1−R² by WM1925B. Hence the part of ψ in its complement to g within that projection has norm bounded below. Use all real and imaginary off-diagonal coordinates between g and an orthonormal basis of this finite complement. Their norm for P is bounded below by the formula for ρ and 0<R<1. The test limit follows from the column at g alone. Every such linear combination is |g⟩⟨w|+|w⟩⟨g| with w perpendicular to g and is the derivative at zero of the normalized projector on g+t w.

## OC1929C · PROVED · A single logged experiment
Define compact Hermitian tests B_i=(σ+R)⁻¹ A_i (σ+R)⁻¹ and b_i(ρ)=Tr B_i ρ. For near-worst pure inputs b(ρ)=d z(P)+o(1) by B and norm continuity of the inverse at R. For mixed inputs the following stronger uniform assertion holds. For any fixed finite number of effects E_j all satisfying Tr E_j(ρ−σ)→R along a sequence, write a(E)_i=Tr A_i E. Then

    min_j ‖a(E_j)‖ ≥ c₀>0 eventually,
    max_j ‖a(E_j)−a(E_1)‖ → 0,
    b(ρ)=d̄ a(E_1)+o(1),      d̄≥1/2,   d̄ bounded above.

Indeed approximate each input by A's finite mixtures with error tending to zero. For each effect the mean pure test slack from R tends to zero, and each slack is nonnegative. Discard components with summed slack above the square root of its mean (discard none for zero mean). Their weight tends to zero. On all remaining components B applies uniformly, since a failure would select a contradicting sequence. Thus every retained coordinate vector is close to every a(E_j). Average the bounded pure d on retained components with weights renormalized to obtain d̄. The discarded contribution to b is negligible by boundedness. This step avoids assuming that a data-dependent expected loss is convex in the input.

The ideal aperture permits a finite-outcome single-copy record with bounded real reports u_j (vectors) whose mean approximates b(ρ) uniformly to any fixed accuracy η. Indeed ran K* is dense by WM1925B, so approximate each finite-rank B_i in norm by a pullback of a finite-rank Hermitian window observable. Randomly select one coordinate uniformly, measure its finite spectrum, and multiply its report by the list length, reporting zero on a miss. Include the coordinate label. Fix η small enough that on the preceding sequences a(E_1) dotted into this mean stays strictly positive, for example η<c₀/4.

For each outcome j of probability p_j(ρ), return a state with expansion σ+t Σ_i u_ji A_i+O(t²) in trace norm using B. The remainder is uniform because the list is finite. Suppose arbitrarily small positive t fail to decrease the worst expected risk strictly. Choose inputs along such a sequence giving expected distance at least R−t². For each output take an effect E_j attaining its distance from the input by testing input minus output. The baseline weighted test slack tends to zero by bounded reports. Pass to a subsequence with convergent probabilities. Every outcome of positive limiting probability now satisfies the mixed-input assertion above. Others contribute o(1) to the weighted first derivative. Consequently Σ p_j a(E_j)·u_j is bounded below by a positive constant, since the active coordinates coincide up to o(1) and their common vector has positive pairing with the report mean. The expected distance is at most R minus t times that constant plus O(t²), a contradiction.

Thus one copy strictly improves both expected distance and distance to the mean by convexity. Extra copies can be ignored. Together with MT1928C, for either ideal access class and either risk the exact condition for strict benefit at any N≥1 is m<1 and A′(x/m)<b_crit, where b_crit is the residual aperture norm squared of MT1928A. This is an existence result with unrestricted precision and potentially very large reports. It does not certify a laboratory gain.

## OC1929D · NUMERICAL · Local controls
[Exact script](checks/control.py), [output](experiments/control.txt) check the column slack inequality and coordinate identity on rational two-dimensional witnesses. They do not compute the infinite-dimensional minimax center or a step size. Priority OPEN.
