# CLOSED · Sharp leading span at one cut by fractional translation

## Record check

[Design](DESIGN.md), [screen](bibliography/), [DG1266](../phase-1266-dynamic-gram-rigidity/FINAL-MEMO.md), [PT1261](../phase-1261-prefix-translation/FINAL-MEMO.md), [QC1252](../phase-1252-single-qubit-cut/FINAL-MEMO.md). Fix n equatorial survivors, m prefix probes, α=m/n bounded away from zero and one, c=1−α, d/√n→D>0 with sine reference. Count the quantum register only between the two collective stages. Permit invariant instruments, sharp charge supplies, classical records and no external phase standard. Width W counts consecutive relative rail weights from 0 to W. No coherent bypass.

## FC1267A · PROVED · Single-cut construction

Let R=ceil(√n/log n), eventually ≥2. Set

    b(x)=√(4/(3R)) sin²(π(x+R)/(2R)) for |x|≤R, zero elsewhere.

For every real t, Σ_{s integer} b(t−s)²=1. Sum sin⁴ over 2R consecutive lattice points, using the vanishing first two nonconstant Fourier harmonics and zero endpoints. The first derivative is globally Lipschitz with constant O(R^−5/2), and bounded by O(R^−3/2).

For prefix total z=l+k (reference label and symmetric prefix weight), take outcomes integer s and φ on the uniform d-point circle grid. The single Kraus map per outcome is

    |l,D_m(k)⟩ ↦ d^(−1/2) exp(ilφ) b(z−cl−s) |z−s+R⟩.

The output lies in 0,...,W for W=ceil(c(d−1))+2R. The shift R−s is homogeneous. Different z remain orthogonal, and the grid cancels all distinct l at fixed z. This proves completeness on the promised space, extendible on its invariant complement by disposal. There are finitely many relevant s. Only one direction per weight crosses the cut.

At the end measure total charge including the suffix, recovering original total T using s. Conditional on s,T identify the ladder-suffix basis with integer z, since suffix weight equals T−z. Its vectors on feasible reference layer l have real amplitudes, apart from the grid factor,

    f_l(z,s)=a_l(z)b(z−cl−s),
    a_l(z)²=C(m,k) C(n−m,h)/C(n,J),
    k=z−l, h=T−z, J=T−l.

Take nonnegative roots and zero outside support. Fourier measure z with amplitude exp(−izω) on [−π,π) against normalized Haar measure. Report φ−cω modulo 2π. This is an invariant POVM within each total sector. The representative interval matters for the fractional multiplier. In the signal amplitude exp(i(T−l)θ) the coefficient of l is −θ. For continuous covariance use an independent uniform rotation of the entire φ grid recorded with it. Equivalently use Haar φ from the start with no grid normalization. Then the error law is independent of θ.

With the Fourier convention above let U_c be the unitary on the bilateral integer lattice multiplying Fourier transforms by exp(−icω). This is only a norm comparison for the terminal POVM. There is no physical fractional charge shift. Integrating φ in the cosine reward gives the exact excess over collective risk

    Σ_{T,l} a_{T,l}^{edge} Σ_s ||f_{l+1}(·,s)−U_c f_l(·,s)||²,

where the positive edge weights are those of DG1266A and sum to at most one. Indeed the interference term between l+1 and l contains exp(i(φ−θ)), canceled by the conjugate error character with residual exp(icω). Each endpoint has total squared norm one over s,z.

## FC1267B · PROVED · Fractional shift estimate

Write S f(z)=f(z−1). For |ω|≤π, Taylor expansion and |1−exp(−iω)|≥2|ω|/π imply

    ||(U_c−(1−c)I−cS)f|| ≤ C ||(S−I)²f||.

We show both the second difference of f_l and the residual f_{l+1}−(1−c)f_l−cSf_l have norm O(log² n/n) over (z,s) for |J−n/2|≤√n log n. Restrict first to |k−αJ|≤2√n log n and write u=k−αJ. All counts and complements are then of order n. Exact ratios are

    (a_{l+1}(z)/a_l(z))² = k(n−J+1)/[(m−k+1)J],
    (a_l(z−1)/a_l(z))² = k(n−m−h)/[(m−k+1)(h+1)].

Expanding the square roots at half populations gives respectively

    1 + 2u/m + O(log² n/n),
    1 + 2u/(mc) + O(log² n/n).

Indeed the linear terms are twice the differences of the corresponding occupied fractions, with unit offsets costing O(1/n), and second derivatives in fractions bounded on the central box. At z−1 the second expansion changes u to u−1, hence a_l(z−2)/a_l(z)=1+4u/(mc)+O(log² n/n).

For x=z−cl−s the corresponding packet factors are b(x−c), b(x−1), b(x−2). Expand each as b(x)−t b'(x)+O(R^−5/2) with t=c,1,2. Both residuals cancel all constant and first-order terms, since c·2u/(mc)=2u/m. For each z the remaining ℓ² norm in s is bounded by a constant times

    a_l(z) [log² n/n + (log n/√n)/R + 1/R²],

using O(R) possible terms and the derivative bounds. Summing squares in z gives the claimed bound. Outside this box every shifted term has negligible squared mass by the sampling bound in [NB1262A](../phase-1262-neutral-block-routing/FINAL-MEMO.md), since its count and mean move by at most a constant. Noncentral J edges have superpolynomially small total weight by binomial concentration and Cauchy-Schwarz. Thus worst chord excess is O(log⁴ n/n²), uniformly for α in compact interior intervals.

## FC1267C · PROVED · Sharp leading width and failure of a one-cut leading obstruction

Any saturating sequence must have liminf W/√n ≥ (1−α₀)D along m/n→α₀ in (0,1). Indeed on a bounded-width subsequence refine the prefix instrument into homogeneous shifts as in DG1266A. If its output charge is l+k−Y, then Y is a classical net shift, possibly signed. PT1261 uses only causality and 0≤l+k−Y≤W, so its support intersection with offset zero applies. The limiting interval for the shift statistic has length w−(1−α₀)D and must be nonempty. This refinement is legitimate even when the decoder ignores the additional labels. FC1267A attains the bound with multiplicity one.

For m=o(n) one can instead discard the prefix and keep the original reference unchanged. By the exact signal bounds of SR1241 in the [shared optimum](../phase-1241-shared-reference-risk/FINAL-MEMO.md), replacing n by n−m costs O((m+1)/n²). In particular at the very cut m=floor(d/2) of DG1266C, exact equality forces growing multiplicity while leading efficiency allows multiplicity one. For n−m=o(n) measure collectively before the cut and ignore the suffix at the same leading precision. Thus independent one-cut constraints at input-scale width cannot by themselves prove an order-1/n loss from bounded multiplicity.

## OPEN

The two collective stages may use large internal memory. The instrument depends on the chosen cut. Test whether fractional translations can be composed across successive cuts in one streaming implementation. No gate-accuracy or bandwidth conclusion follows. [Checks](checks/cut.py) verify finite ratios and first-order cancellations only. Priority pending.
