# CLOSED · Collective recovery of two incompatible local sensitivities

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Use the two [RI1362](../phase-1362-radial-information/FINAL-MEMO.md) experiments at the same null, each with fresh independent rotations and product inputs. Signs in the radial mixture are independently refreshed. Information is per launch, including pilots, relative to all launches devoted to a single task with known reference. This concerns two directional Fisher informations, not regular estimation of two independent parameters or fixed-sign global risk. The reference z is stationary and unknown. At the null the data state ρ is independent of z. All instruments are ideal.

## CS1363A · NO-GO · Fixed coherent depth

Let S be the radial symmetric logarithmic derivative and T=T_z the signed one. For b data copies the two derivatives are their sums over sites by the product rule. Use direct sums over excitation tuples with square-summable images, so every computation reduces to finite blocks. In the tuple with the first site in the conflicting sector of RI1362C and all others at excitation zero, the commutator remains nonzero. The block is faithful. Thus even a collective POVM cannot saturate both exactly.

In fact any fixed cap B on coherent batch size leaves a strictly positive normalized deficit for independent batches linked by classical feedback. In the indicated tuple of size b let μ be the smallest eigenvalue of its unnormalized null state. For each rank-one refined effect of weight w and unit vector u, the two information losses summed are at least μw times the sum of the two variances in u by the squared residual identity of RI1362C. Refining cannot hurt. In this tuple there are no common eigenvectors if the first sector is two dimensional. In three dimensions any common eigenvectors span a proper subspace L since the operators do not commute. In either case take L to be their span and Q its complementary projection of rank k>0. For tuple dimension d, effects with ‖Qu‖²≥k/(2d) have total weight at least k/2 by completeness. The variance sum there has a strictly positive minimum by compactness. This gives a positive block loss even for continuous effects (diagonalize their finite trace densities). Minimize the resulting loss divided by b over 1≤b≤B at fixed z. Conditional Fisher informations add since conditional scores are centered. Hence the obstruction persists under classical adaptation even granting z. A retained coherent memory across batches is outside this restriction.

## CS1363B · PROVED · Collective instrument and disturbance

Let N=m+n. Use m known c=1 pilots as in [FA1357A](../phase-1357-finite-access-gap/FINAL-MEMO.md), giving E V=z and E‖V−z‖²≤57/(4m)≤P x with x=‖z‖²≥1/256, P=3648/m. Write D=48/37, so tr ρ T_v²=D‖v‖². On n unknowns measure the radial sum S_n with [CPO1](../phase-385-collective-pointer/FINAL-MEMO.md) Kraus density

K_y=(2πw)^(-1/4) exp(−(y−S_n)²/(4w)),

then measure T_V on each copy. These are invariant within each excitation tuple. Spectral integration normalizes the first instrument. The radial output is the sharp sum plus independent Gaussian noise of variance w. Ignoring y damps a gap g by exp(−g²/(8w)), equivalently conjugating all sites by one common rotation with angle φ normal of variance 1/(4w).

For a POVM and real report f the Fisher deficit against derivative L is at most the integrated residual tr ρ (L−f) E(dy) (L−f), by completing the square in f. One may discard labels for lower bounds. For the radial report y this costs w. For the signed report λ times the sum of the second readings, 0≤λ≤1, the residual after ignoring y equals

n E ‖λ T_V(φ)−T_z‖²_ρ,

where T_v(φ)=exp(iφS)T_v exp(−iφS) and ‖A‖²_ρ=tr ρ A* A. Indeed the rotated measurement conditional on φ is sharp. All site cross terms vanish even conditional on φ and V because reference parity diag(1,−1,1) fixes S and ρ and reverses every T_v. Without this cancellation a common random angle could contribute order n².

There is a finite constant K below with Eφ ‖T_v(φ)−T_v‖²_ρ≤K‖v‖²/(4w). Set e=√(K/(4wD)). Split V=z+(V−z) after rotation. The cross term vanishes by pilot unbiasedness. The triangle inequality in mean square bounds the relative deficits against N J and N D x respectively by

m/N + w/(NJ),

m/N + (n/N)[(1−λ+λe)² + λ² P(1+e)²],

where J=tr ρ S². Both marginal data reports are centered for every z at the null, conditional on pilots. In the full record the conditional data scores are orthogonal to pilot-only nuisance scores because the null data law given pilot readings is z-independent. No oracle setting enters the construction.

## CS1363C · PROVED · Uniform control for the infinite oscillator

Use RI1362A notation q=5/7, a=7/2, A=h(h−1), B=(h−2)(h−3), β=3/(32a⁴(1+q⁴)). The corner of S is −β√(AB). If G denotes expectation under geometric mass (1−q)q^j then

J=G[r_j²]+(1+q⁴)β² G[(j+4)(j+3)(j+2)(j+1)]/3.

On sector h≥2, the squared Hilbert–Schmidt norm of [S,T_v] is bounded by C(h)‖v‖², with

C(h)=4(12/37)²[A(r_h−r_{h−2})²+B(r_{h−2}−r_{h−4})²+β²AB(A+B)].

Indeed the two endpoint-to-middle entries each sum a diagonal difference times a link and the corner times the other link. Bound their squares by twice the sum of squares and include their adjoints. Missing terms vanish for h=2,3. Integrating the conjugation derivative in each block bounds the squared difference by φ² times this norm. Weight by the largest null eigenvalue in each block to obtain

K=(G[C(j+4)]+(1−q)(C(2)+q C(3)))/3.

The [check](checks/local.py) evaluates polynomials through degree six by forward differences since G[binom(j,k)]=(q/(1−q))^k by the geometric series. These finite moments justify the block sums. The [output](experiments/local.txt) gives J and K exactly.

With N=100000, m=18000, w=100, λ=4/5, e<1/20, retained fractions exceed 0.80099 radial and 0.65550 signed. Settings were selected after comparing bounds. An exploratory unscaled calculation that treated pre-rotation pilot variance as unchanged was discarded because S need not commute with ρ. Only the rotated noise bound above is used.

With m=ceil(√N), w=√N and λ=1 both relative deficits are O(N^(−1/2)) uniformly. Thus every nonnegative weighted sum of the two per-launch informations has limiting supremum equal to the same weighted sum of the individual optima by the separate upper bounds. Growing coherent depth suffices even arbitrarily slowly by applying the construction independently to growing sublinear batches and discarding a vanishing remainder. Fixed depth fails by CS1363A.

## OPEN

Bound the depth needed for a prescribed deficit using typical sectors instead of rare conflicting tuples. Price a physical collective coupling and compare finite budgets. Neither an experimental protocol nor a sharp finite-depth frontier follows.
