# Three hypotheses suffice on the sphere

## Record check

12 December 2026. Reviewed the [design](DESIGN.md), [rules](../../GUIDELINES.md), [status](../../05-meta-and-planning/02-STATUS.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [routes through 017](../../05-meta-and-planning/ROUTES-INDEX.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [brief](../../01-context/RESEARCH-BRIEF.md), [BG1](../phase-014-background-floor/DUAL.md), [AF1–AF3](../phase-017-asymmetric-records/FINITE.md), [AN3](../phase-017-asymmetric-records/TERNARY.md), [AZ3](../phase-017-asymmetric-records/ZAK.md) and [prior comparisons](../phase-017-asymmetric-records/bibliography/PRIORITY.md). Project searches covered spherical overlays, jumps, affine maxima, hinges and ternary tests. The arc jump in AN3 gives a lower bound against binary tests. Here the question is how to synthesize all the jumps together.

**CITED.** Web and arXiv screen on representations of continuous piecewise linear functions, restriction to a sphere, generalized hinging hyperplanes, ReLU depth, spherical balancing and jumps. [Koutschan, Moser, Ponomarchuk and Schicho, arXiv:2305.16933v1, abstract](https://arxiv.org/abs/2305.16933v1) give the ambient $n+1$ bound using existing affine pieces and its worst-case sharpness on $\mathbb R^n$. That obstruction alone leaves the surface question open. We allow extra affine forms and need equality only at the unit directions. See the [phase search](bibliography/) for the wider comparison. This geometric argument introduces no hardware. No priority inference.

## HS1 · PROVED · Jump data on a sphere

Let $f$ be continuous on $S^2\subset\mathbb R^3$, taking at each point the value of one of $m$ fixed ambient affine forms. This includes the maximum or minimum of a finite list. We will recover $f$ up to an affine form by a finite sum of signed jumps.

Remove duplicate forms. The pairwise equalities give at most $C\le\binom m2$ distinct proper circles, where a proper circle has positive radius and need not be great. Ignore empty intersections and single points of tangency with the sphere. Away from the equalities the choice is locally constant by continuity, and removing finitely many isolated points does not disconnect an open connected surface patch. Hence a single form works on each open region cut out by the circles. It is unique because no plane contains such a patch.

Mark all intersections of distinct circles, including tangencies. Along an oriented open arc between consecutive marks, record the **affine form** on the left minus that on the right, using the outward orientation of the sphere. Call it $h$. Continuity makes $h$ vanish on the arc and hence on its plane, since the arc contains three noncollinear points. Reversing orientation negates the label. Allow subdivision without changing a label. Add such formal arc data by taking common subdivisions, splitting at crossings, identifying coincident pieces with matching orientations and using zero where absent. A single labelled arc need not come from a function.

Two properties of the jump map will be used.

* At a vertex, orient all incident germs outwards. Their labels sum to zero **as ambient affine forms**. A sufficiently small positively oriented loop about the vertex crosses each germ once from right to left. The differences telescope. Round circles have smooth regular germs, with distance from the vertex strictly increasing sufficiently near it on each germ. This also handles several tangent branches. A new crossing made by subdivision contributes opposite labels for each unchanged arc.
* A function with zero jumps is the restriction of an affine form. Any two open regions can be joined by a path crossing the finite arrangement transversely away from all vertices. The forms agree across each crossing and continuity fixes every remaining value. This includes values at isolated coincidences and at tangencies, even when the direction law charges them.

A constant jump around one oriented full circle is the jump of a scalar multiple of a binary hinge $[l]_+=\max(0,l)$, with $l$ defining its plane. Indeed $l$ can be signed positive on the left and the jump is a multiple of it. A circle with no marks or only one mark contributes only such a jump. Put these aside. Retain the $E$ nonzero open arcs on the remaining circles, each with two distinct endpoints. Then
$$
 E\le 2C(C-1)
$$
because every other circle contributes at most two marks. The retained arcs are still balanced at every endpoint.

## HS2 · PROVED · A finite signed decomposition

Every $f$ in HS1 is an affine form plus a real linear combination of at most $C+20E$ maxima, each of at most three affine forms. The identity holds pointwise on $S^2$.

**Arc relations.** Work in the vector space of formal arc data modulo the span of the jumps of binary and ternary affine maxima. For distinct $p,q$ put $P=(1,p)$, $Q=(1,q)$, and write $\operatorname{ann}(P,Q)$ for the two-dimensional space of affine forms vanishing at both points. For nonzero $h$ in that space, write $J_{pq}(h)$ for the class of an arc from $p$ to $q$ in the circle $h=0$ with oriented label $h$. The two choices differ by a constant full-circle jump. The circle is proper even for antipodal endpoints. Set $J_{pq}(0)=0$. Reversal gives $J_{qp}(h)=-J_{pq}(h)$. For three distinct points on the circle, concatenation gives
$$
 J_{pu}(h)+J_{uq}(h)=J_{pq}(h)
$$
by choosing a path through $u$.

The map $J_{pq}$ is linear. Scaling and addition for proportional forms follow using the same oriented arc. For independent $h,k\in\operatorname{ann}(P,Q)$ consider
$$
 F=\max(0,h,h+k).
$$
Its three open switching arcs are
$$
 \{h=0,\ k<0\},\qquad \{k=0,\ h>0\},\qquad
 \{h+k=0,\ h<0\}
$$
on the sphere. The planes intersect pairwise in the chord line through $p,q$, which cuts the sphere transversely at both ends. Each strict condition therefore selects one arc between those ends. Orient all three from $p$ to $q$. The labels are $\pm h,\pm k,\pm(h+k)$. Balance at $p$ and independence force the first two signs equal and the last opposite. Passing to the quotient gives
$$
 J_{pq}(h)+J_{pq}(k)=J_{pq}(h+k).
$$
Each use of addition thus costs at most one ternary maximum, together with full-circle adjustments.

**Two auxiliary points.** When $E>0$, choose distinct $a,b$ on the sphere away from all original circles and endpoints, with $p,q,a,b$ noncoplanar for every distinct pair of retained endpoints. Choose $a$ first, then exclude also the finitely many circles through $p,q,a$ when choosing $b$. Three distinct points of the sphere cannot be collinear.

For an oriented arc $p\to q$ with label $h$, decompose uniquely
$$
 h=h_a+h_b,\qquad h_a\in\operatorname{ann}(P,Q,A),\qquad
 h_b\in\operatorname{ann}(P,Q,B),
 \qquad A=(1,a),\quad B=(1,b).
$$
These two lines span $\operatorname{ann}(P,Q)$ by noncoplanarity. Use linearity once and route the two parts through $a$ and $b$ by concatenation. At each original endpoint $p$ orient the resulting terms from $p$ toward the auxiliary points, collecting them by linearity as
$$
 J_{pa}(H_p)+J_{pb}(K_p).
$$
Here $H_p+K_p=0$ by the original balance. Hence $H_p$ vanishes at both auxiliary points and at $p$. The last display equals $J_{ab}(-H_p)$ by taking the path $a\to p\to b$. Finally $\sum_p H_p=0$ since each original arc contributes $h_a$ and $-h_a$ at its ends. Linearity on $a,b$ finishes the cancellation.

**Reconstruction and count.** With $V$ retained endpoints there are at most $E$ additions to split the labels, $4E-2V$ to collect the two lists at each endpoint, counting even zero summands, and $V-1$ to combine the last terms. Thus at most $5E$ signed ternary terms suffice modulo binary jumps. Subtract those actual ternary terms with the signs given by their oriented jumps. The residual has only constant full-circle jumps because it belongs to the binary jump span. Only the original circles and at most three circles per ternary term can support these residual jumps. A constant jump on any other circle vanishes by checking an open subarc outside all intersections. One hinge per remaining circle therefore suffices, at most $C+15E$. The case $E=0$ needs only the original circles. Recover the last affine form on any open region by HS1. This construction allows new crossings and coincident arcs throughout. Common subdivision preserves all the relations, including at new tangencies.

## HS3 · PROVED · Application to the calibrated frontier

Use [HR1–HR3](REDUCTION.md) for a fixed finite parent, with its vetoes, individual capacities and off costs. Fix $v=0.133$ and restrict the [design](DESIGN.md) to $\|n\|=1$. The pointwise feasibility tests are affine equalities or inequalities checked almost surely by integrating positive parts, using both signs for equalities. These require at most binary decisions. If they pass, each remaining required integral has a finite affine envelope on the feasible directions. Use its formula as an extension to the whole sphere and apply HS2. All choices can be made from the calibration and the given visibility before the law is supplied.

For clarity, use the same coordinate order for $n$ and the input Bloch vectors. Given a maximum $\max_j(a_j+d_j\cdot n)$ with at most three terms, choose $D$ large enough that $q_j=D+a_j>\|d_j\|/v$. Set $Q=\sum_j q_j$. Use priors $q_j/Q$ and states with Bloch vectors $d_j/(v q_j)$. At a known baseline mass $\tau>0$ the single-use success on the target, including failure, satisfies
$$
 Q P_{\rm correct}
 =\tau\left(D+\int\max_j(a_j+d_j\cdot n)\,d\nu\right)
 +\max_j\big((1-\tau)q_j-\tau d_j\cdot\bar n\big).
$$
The supplied total effect fixes $\bar n$. The last term is the optimal decision on failure and affine means need no experiment. Signed coefficients enter the arithmetic on the successes only. Thus a fixed finite menu with at most **three hypotheses per decision** determines both the maximum mass and the minimum off cost at every feasible mass. Implementation of the decoder still uses the label law. No regularity, centering or symmetry of the direction law enters the reduction. In particular it applies at the temporal mean whenever the labels have unit directions. For the class including BR2 the worst-case bound is sharp already among centered laws by [AN3](../phase-017-asymmetric-records/TERNARY.md) and [AZ3](../phase-017-asymmetric-records/ZAK.md).

The arithmetic identity on a surface does not extend by this argument to a solid ball. Decomposing a mixed direction into unit directions and revealing the component would supply a refined target record. Its guessing probabilities can differ from those of the specified target.

## HS4 · PROVED · Binary sufficiency at rank at most three

Let the allowed nonzero effect columns have real span of dimension $r\le3$ in the four effect coordinates. With no such columns the only feasible mass is zero. Otherwise their section at center coordinate one has affine dimension $r-1$. Hence after the feasibility tests the directions lie almost surely in the intersection of a fixed affine space of dimension at most two with the sphere. An empty intersection precludes positive mass. On one or two points any function agrees with an affine form.

The remaining case is a proper circle in an affine plane. On the plane merge identical affine restrictions. On the circle every continuous selection among them is affine on each interval between finitely many switches, since any pair of distinct forms agrees at at most two circle points. Orient the circle. At each switch $p$ let $h_p$ be the next plane form minus the previous one, so $h_p(p)=0$ and $\sum_p h_p=0$ by telescoping.

Choose two distinct points $a,b$ off the switches on that circle. The space of plane forms vanishing at $p$ splits as the two lines of forms vanishing also at $a$ or also at $b$, by noncollinearity. Each component $l$ of $h_p$ can be realized as the jump at $p$ of $\pm[l]_+$, with opposite jump at its other zero. A nonzero component changes sign at both ends of its chord. After subtracting these hinges only two possible jumps remain, at $a,b$. They are opposite and vanish at both points, so one more signed hinge removes them. The remainder is affine. Extend the plane forms affinely to the ambient space and apply HS3. This uses at most twice the number of switches plus one binary decision per envelope, in addition to the feasibility tests.
