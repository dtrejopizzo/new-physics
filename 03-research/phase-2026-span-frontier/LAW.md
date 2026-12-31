# The price of two detection clocks
## Record check
[Design](DESIGN.md), [screen](bibliography/), [passive delay](../phase-2024-passive-delay/LAW.md), [captured covariance](../phase-2025-two-ports/LAW.md). The dual, the strict memory test and rational comparison points were developed after design. No priority claim.

## SF2026A · PROVED · Payoff for a common span
Keep TP2025 with delay cap one and clocks h₁,h₂ in [0,1], |h₁−h₂|≤s, 0≤s≤1. Thus the allowed observation span is T(1+s/2), independent of the number of arms. Keep gate duration T, minimum bandwidth, two identical converters with common off probability b and one incident packet. Shorter protocols can idle. No charge here for source preparation or memory lifetime beyond this span. The partner comparator is the fixed simultaneous 2022 protocol throughout, not a reoptimization of that architecture.

Normalize all single-use distances by δ=2G(1)sin θ for 0<θ≤π/2. Let F(s),Q(s) denote optimal normalized count and coherent distances. For normalized diagonal changes x,y of the two-mode covariance, TP2025D gives
    TV/δ = max(|x|,|y|,(1−b)|x+y|).
Indeed by reversal and exchange take x≥|y|. The 00 difference is nonpositive, 11 nonnegative, and 10 nonnegative. Adding positive entries gives x if y≤b(x+y), otherwise (1−b)(x+y). Since |x|,|y|≤1 and the first can attain one, F(s)=max(1,(1−b)S(s)) where S is the supremum of x+y. Complex conjugation of the rows after absorbing splitter phases reverses both signs. By TP2025B, Q is the supremum of the operator norm of the normalized covariance difference.

## SF2026B · PROVED · Exact finite reduction for both frontiers
Use k from PD2024A, real column convention. For fixed clocks form the four-vector
    v(d)=(k(|d−h₁|),k(|d−h₂|)),   0≤d≤1,
by stacking. Let G range over the convex hull of v(d)v(d)ᵀ in real symmetric four by four matrices. Let C be a complex two by four matrix with C* C≤G. Let A_j,B_j be the pair of entries in row j of C at columns 2j−1,2j. Write A,B for the resulting two-vectors. The normalized covariance difference is
    H = 2i (BA*−AB*) / D,    D=|det(k(0),k(1))|.
This follows by signal outer-product expansion, since δ=γrD sin θ/Z. Thus Q(s) is the maximum of ||H||op over these clocks, G and C. S(s) is the maximum of Tr H over the same set.

Proof of feasibility in both directions. The four real arm columns are v(d) weighted by splitter amplitudes with phases absorbed into the rows. Their Gram matrix is G under the splitter probability distribution. The two recombiner rows act as a contraction, giving C* C≤G. Conversely write the four columns as a matrix V with V*V=G. On their span define Vz↦Cz. The inequality guarantees a well-defined contraction, even for singular G. Extend by zero on the orthogonal complement to a two-row matrix L. Append the two columns of √(I−LL*) to L, with zero incident splitter amplitudes on these extra arms. The resulting rows are orthonormal and extend to a unitary. Hence every such C is physically attainable in the parallel idealization.

Each G needs at most eleven delays. For a finite convex representation with more terms, affine dependence in dimension ten allows changing weights along a nonzero dependence preserving sum and matrix until one weight vanishes. Iterate. The set of eleven-point representations is compact by continuity, so the bound holds for arbitrary probability measures by finite discretization. All feasible variables including clocks therefore form a compact set. Both optima are attained with at most thirteen arms including empty inputs. This is a reduction of the full continuum of delay choices, not a restriction to a sampled interferometer.

## SF2026C · PROVED · Positive matrix law and dual for counts
Define T_j as zero except on the jth pair of coordinates, where it equals (2/D) times the Hermitian matrix with diagonal zero and off-diagonal entries −i,i in that order. For row c_j of C, Tr(T_j c_j* c_j)=−4 Im(conj(A_j)B_j)/D=H_jj. For each fixed clock pair the optimal sum equals
    max Σ Tr(T_j X_j),    X_j≥0,   X₁+X₂≤G,   G in the hull of B,
    = inf_{Y≥0, Y≥T₁, Y≥T₂} max_{0≤d≤1} v(d)ᵀYv(d).
To check the sign, the upper off-diagonal −i multiplies conj(B_j)A_j in the trace. For exactness of the relaxation, each √X_j T_j √X_j has at most one positive eigenvalue by the inertia of T_j. Sandwich its positive spectral projection by √X_j. This gives rank at most one, decreases X_j in positive order and does not lower its objective. Factor these two matrices as row outer products and apply B.

For duality each feasible Y bounds the objective by taking traces. For any t strictly above the maximum separate (0,t) from the closed convex set of pairs
    (X₁+X₂+Z−G, Σ Tr(T_j X_j)−r),   X_j,Z≥0, r≥0.
Closedness follows since a bounded first coordinate bounds all positive summands by trace and a convergent second coordinate then bounds r. A separating functional bounded above on the set has form (−Y,α), Y≥0, α≥0, Y≥αT_j. Strict separation requires α>0 since the set contains (0,0). Divide by α to obtain a dual upper bound strictly below t. Taking t down proves the formula without a nonsingularity assumption. Maximize over admissible clock pairs outside this fixed-clock equality.

## SF2026D · PROVED · Continuity and a flat count interval
Use the determinant kernel K(a,b')=det(k(|a|),k(|b'|))/D on signed relative delays. It is the positive weighted average, over 0≤u<t≤1, of
    [cos(au)cos(b't)−cos(at)cos(b'u)]/[cos u−cos t]
with weights proportional to (H₀(t)−H₀(u))(cos u−cos t)dμ(u)dμ(t), H₀(t)=7t²−1. The denominator is ≥(5/12)(t²−u²) by sinc≥5/6. The numerator with m=(a+b')/2, l=(b'−a)/2 is
    −sin(m(t+u))sin(l(t−u))−sin(m(t−u))sin(l(t+u)).
Consequently moving one clock for a single row shifts both arguments together and changes K by at most (12/5)|a−b'| times the clock displacement, using |sin z|≤|z|. For independent argument changes each partial derivative is bounded by 18/5. Indeed add and subtract the common cosine factor in the derivative, use |t sin(at)−u sin(au)|≤t²−u² by differentiating in t, and |cos(b't)−cos(b'u)|≤(t²−u²)/2.

A normalized diagonal difference equals −2 times the imaginary part of the double integral of K against the conjugate row measure and the row measure. Their total variation masses are ≤1. For two draws from the same variation measure on [0,1] the integral of |d−d'| is ≤1/2 by integrating twice the product of left and right masses over the cut point. Thus each diagonal change is Lipschitz with constant 12/5 in its own clock. Compressing a gap by h moves each clock by h/2. The sum optimum S is nondecreasing and Lipschitz with constant 12/5. At zero S=1: the upper bound follows from TP2025B–C since the trace of a rank-one difference is bounded in modulus by its operator norm. Achieve one by adding a dark port. Hence
    1≤F(s)≤max(1,(1−b)(1+12s/5)).
By EC2020C the lowest gate has band mass ≥(16/π³)(25/36), so b≥0.8·0.1 times this mass >0.028. Thus F(s)=1 through s=0.012. This is a sufficient flat interval, not the asserted exact end.

For a normalized coherent projection with coefficients z₁,z₂ apply the same double-integral formula to the weighted sum of row measures. In a gap compression by h, same-row terms cost at most (6/5)h times the sum of squared coefficient moduli. In cross terms the two clocks move oppositely so m is unchanged and l changes by h/2. Differentiating the sine identity in l bounds the numerator derivative by 2|m|(t²−u²). Since |m|≤1, each normalized kernel changes by at most (12/5)h. The two ordered cross terms therefore cost at most 4·(12/5)h |z₁z₂|≤(24/5)h. Maximizing the absolute quadratic form shows Q is nondecreasing and Lipschitz with constant 6, with Q(0)=1.

## SF2026E · PROVED · Immediate coherent gain and a count lower bound
Use the balanced splitter and quadrature rows of TP2025D with clocks 0,s. The two row feature pairs are (k(0)+i k(1))/2 and (k(s)−i k(1−s))/2. In B the first diagonal has modulus one. The off-diagonal modulus is proportional to the absolute determinant of the first feature pair and the conjugate of the second. Four times the real part of that determinant is
    det(k(0),k(s))−det(k(1),k(1−s)).
It is strictly negative for every s>0: for 0≤a<b'≤1 the determinant is negative by the sine product identity in D since both products have positive sine factors inside the ordered triangle. Thus the norm of the first column of the Hermitian H exceeds one. This proves Q(s)>1 at every positive s. In particular even when the optimal count distance is still exactly flat, retaining coherence strictly helps.

For s≥1/2 the second diagonal has the same sign as the first with relative magnitude at least 2s−1. Indeed in the sine identity for a=1−s and b'=s, m=1/2 is unchanged from the endpoints, and l is multiplied by 2s−1. Concavity of sine on [0,π] gives the bound term by term. Therefore
    F(s)≥max(1,2s(1−b))   for 1/2≤s≤1.
At s=1 this recovers the exact count optimum of 2025. No assertion of optimality of the endpoint arms for intermediate s is needed.

## SF2026F · PROVED · Certified comparison regimes
Use [the exact controls](checks/control.py) with δ/sin θ between 0.019 and 0.0192, b between 0.028 and 0.0536, and the partner bounds from TP2025F. At s≤0.12 the two-count optimum is strictly below the fixed partner distance. At s≤0.045 even the coherent optimum is below it. At s≥0.71 already the two counts strictly exceed it. Thus in observation lengths the partner wins against counts through 1.06T and against coherent processing through 1.0225T, and loses to counts from 1.355T through 1.5T. These are shared maximum spans. The partner may idle but cannot change its 2022 settings. The statements compare single-use distances only.

By continuity and monotonicity each equality set is a nonempty closed interval, possibly a single point. The count set lies strictly inside (0.12,0.71), the coherent set inside (0.045,0.71), in s units. Neither uniqueness nor the exact first equality is certified. The optimized partner frontier is a distinct problem.

## SF2026G · PROVED · Finite approximation without a gap assumption
For fixed clocks the dual in C gives an upper certificate when its scalar inequality is verified for every delay. Alternatively restrict every delay and clock to a uniform grid of mesh 1/m. Order clocks by size and round the lower one up and upper one down, using the same neighboring grid point if they cross. The gap cannot increase and each clock moves by at most 1/m. Round arm delays independently within 1/m, retaining distinct parallel arms even if their delays coincide. Hence each signed relative argument moves by ≤2/m. The partial bounds in D give kernel error ≤72/(5m). The total variation mass of any combined row is at most √2, so every normalized coherent quadratic form changes by ≤288/(5m). The same bound holds for the count objective by A since each diagonal costs ≤144/(5m). These bounds compare attained grid optima and continuum optima, without inverting a singular Gram matrix. They do not certify a numerical optimum from a local search.

## SF2026H · NUMERICAL · Scalar controls
[Output](experiments/control.txt) checks 4851 rational signed tables, the plateau inequality and the three comparison margins. No continuum optimization software was used. The variational equalities and Lipschitz estimates are analytic.
