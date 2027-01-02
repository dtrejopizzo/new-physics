# A global exclusion of parity
## Record check
[Screen](bibliography/). Project and context search for mixed Pfaffian and parity branch located [2676](../phase-2676-counter-pencil/LAW.md) and [2745](../phase-2745-real-graph/LAW.md). Resume 2745-7 with a global matching bound. All derivations have open priority.

## PC2746A · CONDITIONAL · Access
Use RG2745A–B and its normalization, loss before rotation, unrestricted real four-plane. Compare parity p to f>1.11598 from [Paper 02](../../04-papers/02-optimal-capture-modes/main.tex). The midpoint skew contraction has cross block R from the real signal space to its complement. Its complex counterpart up to phase is 1.6 QAP since the injected terms are supported on the signal.

## PC2746B · NUMERICAL · Coupling
[Control](checks/control.py) reuses the interval moment routines of [2653](../phase-2653-quadratic-conversion/checks/control.py) and the same profiles and Taylor error budget. Paper 02 Appendix A beta integration gives the factors multiplying the logistic generating function for moments one and two as (1+t)/2 and (1+t)(2+t)/6. Squaring the first factor in a preliminary calculation gave a negative Gram diagonal and was rejected. Both actual spectral weights are bounded by one. In the orthonormalized signal basis the second moment minus the square of the first has [trace below 0.09394](experiments/control.txt). Thus ||R|| ≤ 1.6√0.09394 < .491 and its real Hilbert–Schmidt norm is below .694 by doubling the squared complex norm.

## PC2746C · PROVED · Angles
By diagonalizing the signal projection compressed to the plane, take orthonormal rows c_i e_i+s_i q_i with orthonormal signal and tail bases (complete zeros arbitrarily), cosines c_i and sines s_i of increasing angles in [0,π/2]. Put W=∏c_i and a,b,c,d the corresponding increasing tangents. Initially assume finite tangents. Set x_i=W tan θ_i and r_i=||R* q_i||. Then

    p ≤ Σ x_i r_i + W Σ_{i<j} tan θ_i tan θ_j |D'_{ij} N_{ij}|.

Here D' is the Euclidean Hodge dual of the signal D form and N the tail skew compression of M. Indeed the pure signal term vanishes by equal midpoint diagonals. Each one-tail term pairs R* q_i with a unit row of D' (the dual is ±D since its two canonical blocks are opposite). Two tails force both onto M. Higher tail terms vanish. The pure signal plane gives zero. A singular signal projection leaves at most one nonzero skew block of compressed D and thus p≤1 by contraction.

## PC2746D · PROVED · Matching
The squared upper entries of any four-dimensional skew contraction are inclusion probabilities of a random matching. Group opposite edges into three pairs. The sum of the larger weights per pair is at most one because choosing one edge per pair forms a star or triangle. A star uses a row norm and a triangle uses the squared norm of a three-dimensional skew compression (one skew block). Allocate disjoint intervals of the three larger lengths in a unit interval. Nest each smaller edge inside its opposite. Uniform sampling proves the assertion.

## PC2746E · PROVED · Cost
Write Y=W(ab+cd), Z=W min(cd/2,(c−b)d). For edge weights W tan θ_i tan θ_j the maximum matching weight is Y by sorting. Subtract Z per covered vertex among 3,4. The maximum becomes Y−2Z because perfect matchings lose exactly 2Z, single edges weigh at most Wab, Wbd−Z or Wcd−2Z according to coverage, and the empty matching weighs zero. Apply D to N. Its row sums of squares are at most 1−r_i² by midpoint contraction. Consequently the expected original weight is at most Y−Z(r₃²+r₄²). For D' use Y. Averaging these bounds via twice the absolute product bounded by the sum of squares yields

    p ≤ Y + x·r − Z(r₃²+r₄²)/2.

All weighted expressions extend by continuity using sines and cosines.

## PC2746F · NUMERICAL · Cover
[Integer certificate](checks/control.py) covers the sorted half-angle tangents in [0,1] using scale U=10⁶. Bisect a widest integer interval and propagate ordering. Sine increases and cosine decreases, so endpoint floors and floors plus one enclose both. Products give upper x,Y and lower Z in U⁴ units using Z=s₄ c₁ min(s₃ c₂/2,s₃ c₂−s₂ c₃). For each last coordinate majorize −Zr²/2 by Zh²/2−Zhr at any h. The solo bound uses h≤x/Z when Z>0 and r≤.491. Independently group the first and last two coordinates by Euclidean norms, upper bound the corresponding x norms by integer square roots plus one, and apply the tangent to the last group norm. Cauchy bounds the remaining linear expression by .694 times the norm of its coefficients. Both tangent choices are in thousandths. The code rounds the minimum upward and requires a strict bound below 1.115 on every leaf. All 9141 nodes including internal nodes completed. This covers continuous angles without discretizing the aperture.

## PC2746G · PROVED · Decision
Thus p<1.115<f everywhere under A and the certified inputs. Single-bit events are bounded by one. By RG2745B only a singleton or complement with t+u+p>2f could improve. In particular t+u>1.11696 is necessary. The global singleton comparison remains open.
