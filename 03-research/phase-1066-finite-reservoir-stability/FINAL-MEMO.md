# CLOSED · A finite occupied bank cannot remove the passive obstruction

## Record check

[Design](DESIGN.md), [search](bibliography/), [check](checks/reservoir.py), [receipt](experiments/reservoir.txt). Reopen [1065](../phase-1065-vacuum-click-ladder/FINAL-MEMO.md) route 1. The first clicks can now occur in the absence of any signal electrons. Replace sector exhaustion with a bound on cumulative exposure. Priority OPEN.

## FRS1066A · PROVED · Uniformity at fixed input dimension

At the projected common origin of [1063](../phase-1063-passive-access-rigidity/FINAL-MEMO.md) take N triples of transmission 0<d<1 and an arbitrary independent state on R additional fermionic orbitals. Allow unlimited extra vacuum modes, passive rotations, classical feedforward and destructive individual counts in any finite tree. No replacement of removed electrons except from the original bank. Put D=3N+R. For every fixed positive probability s of missing at least one partner there is a strictly positive lower bound on the full common Fisher deficit depending only on D,N,d,s. The statement is uniform over bank states, including certain occupations, and does not require any bound on expected depth.

Use the actual joint input ρ including the bank and the score L extended trivially. One may dephase auxiliary charge since the input signal and effects preserve charge. Condition on independent classical seeds. Write δ for the refined deficit for a seed, and δ_F for its nonnegative descendant contributions at prefix F, as in SPA1064B. Thus disjoint prefixes have total contributions at most δ. We bound the saving probability in terms of δ and then average.

## FRS1066B · PROVED · Vacuum compression and exceptional paths

Pull each count back along its branch to an orthonormal row as in VCL1065B. Write its projection to the D inputs as √t v with v unit, t in [0,1]. Ignore zero projections, whose counts are certainly empty. Along one path Σ t≤D. Put w equal to the product of t over clicks so far, initially one. Let F denote the input prefix effect, p_F=Tr ρ F. Then p_F≤w: dropping all vacancy conditions increases the effect, and the product of occupied projections compresses to a normally ordered product of the projected rows. Its norm is bounded by w using the CAR contraction bound for each creation and annihilation. More generally F/w is a signed sum of normal products containing the clicked unit rows and a subset of previous vacant unit rows weighted by their t. Expand each vacancy as identity minus occupation before normal ordering. Orthogonality before projection removes all cross contractions and the exterior vacuum kills every term with an external creation or annihilation. No orthogonality after projection is needed. The absolute weight sum is at most exp(D)≤G=3^D.

For thresholds τ,ε in (0,1), retain paths with p_F≥τw and δ_F≤εw at every visited prefix. The probability removed is at most

    τ W₀ + δ/ε,      W₀=Σ_{j=0}^D D^j.

Indeed first violations form antichains. The sum of w for any antichain is bounded by W₀: between successive clicks a fixed history has only one further no-click chain, and the possible next click weights sum to at most D times the current weight by Bessel. At a given click count each such chain contributes at most once. No positive path has more than D clicks. The second bound follows by p_F≤w. This pruning uses no hidden-direction choice.

## FRS1066C · PROVED · Accumulation along a retained deficient path

Fix a hidden direction as in PAR1063A and decompose every unit row v=α₀u+v₀ along its local accessible u, with α=|α₀|. All rows avoid its hidden partner. Assign weight h=1 to a click and h=t to a vacancy. Before the next count set

    U=Σ h α²,    A=Σ h α,    A²≤2D U,

using prior rows only. For an effect divided by w, replacing all prior rows by v₀ gives a rest-only operator F₀. Its distance from F/w is at most 2GA. The remainder after retaining all single mixed insertions as well is at most G(U+2A²). To see both bounds interpolate each row from v₀ to v by a common real interpolation parameter. Every intermediate row has norm at most one. In one normal product the first derivative costs twice the sum of included α. Half the second derivative costs at most the sum of their squares plus twice the sum over ordered distinct rows of their products. In the absolute expansion any specified rows occur with total weight at most G times the product of their h factors. This proves the estimates by Taylor integration. The same bounds hold with an extra fixed normally ordered row insertion, multiplying by the norms of its two factors.

Let V and W be the vacuum commutator functional and the difference between filled-a and vacuum commutator functionals of [1064](../phase-1064-stable-passive-access/FINAL-MEMO.md), applied to the input operators. Their norms are at most 2N and 4N. For occupied next child F₊, define η₊=√(δ_F₊/(wt)), η=√(δ_F/w), m=min(d,1−d). Cauchy–Schwarz on descendant residuals as in SPA1064B, now retaining the prefix probability factor, gives

    |W(F₊/(wt))| ≤ 4η₊/m,    |V(F/w)| ≤ 2η/m.

Indeed the reference block state is bounded by ρ/m, and the two factors before normalization are bounded by the square roots of prefix probability and descendant deficit divided by √m each.

The following estimate has no term proportional to √U alone:

    |W(F₊/(wt)) − α² V(F/w)/2 − i α² p_F/(2w)|
        ≤ C (U + α√U),    C=1000 N(D+1)G.

For the next rest-only insertion, zero and single mixed prior terms vanish under W by the local parity calculation of PAR1063A: a single local field can contract only with the b-to-s exchange and leaves an a-independent block. Normal ordering changes at most the signs of rest factors in this argument. The remainder costs 4NG(U+2A²). For the two next mixed insertions the all-rest prior term also vanishes and the first derivative bound costs 16NGαA. For the next pure u insertion the all-rest prior term is exactly α² n(u)F₀. Its W value is α² times (V(F₀)+i Tr ρ F₀)/2 by the two-mode identity. The prior replacement error costs at most 8NGα²A, and restoring F/w in the two scalar terms costs at most (2N+1)Gα²A. These terms fit the displayed C by A≤√(2DU). The numerical check samples individual coefficients only. This analytic bound uses their sum.

Since p_F/w≥τ, absorbing Cα√U by τα²/4+C²U/τ yields

    α² ≤ B (U+η+η₊),    B=32 C²/(m τ²).

Iterate U_next=U+hα² from zero. The product of the growth factors is at most exp(2DB). On the retained path Σ hη≤2D√ε. For actual clicks η₊≤√ε. For vacancies group by no-click chain. From each chain start of weight w the counterfactual occupied children are disjoint, so Σ t η₊²≤ε there, even if those children were pruned. Thus Σ tη₊≤√(Dε) per chain. There are at most D+1 chains. In total

    U_final ≤ B exp(2DB) (3D+(D+1)√D) √ε.

## FRS1066D · PROVED · Closing the estimate

At a retained deficient leaf, F₀ is positive: it is the vacuum compression on u of F/w extended by identity on u. The hidden partner was already absent. By the hole argument of SPA1064C and the leaf bound of CHB1055A with r=(1−d)/3 and b as there,

    ε/b ≥ r τ − (1+r) 2G √(2D U_final).

The leaf inequality still holds with an independent bank since the hidden annihilator identities tensor with its state. Take τ=s/(2W₀) and then choose ε sufficiently small that ε/b and the last subtracted term are each strictly below rτ/2. This is possible at fixed parameters by the preceding bound. There are no retained deficient paths. Averaging the exceptional mass over seeds now gives original deficit at least εs/2, as desired.

The estimate is qualitative in practice. Its constants deteriorate rapidly with input dimension. The rational check illustrates why multiplying compressed count probabilities would be incorrect and tests coefficient bookkeeping in small dimensions. It is not numerical evidence of measurable scale. A sequence at fixed positive saving and vanishing projected deficit must leave this finite-supply class, for example by increasing the occupied bank dimension or reusing electrons. For arbitrary non-Gaussian ancillary states a mean particle bound alone remains open.

## FRS1066E · PROVED · Mean particle budget for a thermal supply

For any independent mixture of finite Slater determinants of mean auxiliary particle number at most H, the dimension condition can be removed. Reveal the mixture label for bounding information. On a component of charge j rotate its occupied orbitals to the first j ports and absorb this rotation in the allowed passive network. All remaining ports are vacuum. This argument uses the same original protocol in rotated coordinates, so component saving probabilities average to the actual one. With J=ceil(2H/s), components above J have total weight at most s/2 by Markov. Apply the antichain estimate on every remaining component padded to R=J, choosing τ=s/(4W₀) and the corresponding ε from FRS1066D. Averaging gives s≤s/2+s/4+Δ/ε by classical Fisher convexity, hence Δ≥εs/4. This includes a finite gauge-invariant thermal free bank by diagonalizing its covariance and independently sampling each orbital occupation. It does not cover an infinite filled sea of unbounded mean charge, or arbitrary bounded-charge entangled resources of growing orbital support.
