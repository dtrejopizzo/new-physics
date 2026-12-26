# A numerical comparison from spherical sections and score pairs

## Record check

12 December 2026. Read the [design](DESIGN.md), [rules](../../GUIDELINES.md), [current assessment](../../05-meta-and-planning/02-STATUS.md), [backward plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [ledger](../../05-meta-and-planning/CLAIMS.md) and [routes through 014-20](../../05-meta-and-planning/ROUTES-INDEX.md). Searched the project and context for Zak, source-off, decision problems, zonotopes and spherical caps. The relevant inputs are [JR17](../phase-012-joint-register/TRANSFER.md), [CY2](../phase-013-charged-record/FRONTIERS.md), [BF1](../phase-014-background-floor/FIXED.md), [BG1](../phase-014-background-floor/DUAL.md) and the [BR2 table](../phase-014-background-floor/experiments/certificate.txt). The change of target tests the calibration from 014-13 and the question about the number of scores reopens 014-15. This is a numerical control of that design. See the [prior comparison](../phase-014-background-floor/bibliography/PRIORITY.md) and [phase bibliography](bibliography/) for literature scope. No additional external result, device proposal or priority claim is used here.

**Control.** Compute an entire cost curve twice, without supplying either calculation with the expected transitions, active words or candidate scores. Use all seven charged rows, with veto of 000, at visibility $v=0.133$ and mass $m=0.8q$. The fixed physical calibration is shared. The [program](checks/direct.py) starts from the word rows and does not rerun the pulse or sea calculation. Compare the breakpoints, endpoint, affine prices and loads. The interior checks $q=0.4,0.6,0.7$ were chosen during analysis to sample the anticipated regimes. They do not determine the curves.

## SI1 · NUMERICAL · Integrated polygons

Use coordinates $w,x,z,y$. Let F, A, G denote 111, 110, 001 and let B and C denote the pairs (101,011) and (100,010). Use row sums and off-cost sums for pairs, and mean densities within each pair. At a direction $n$ on the sphere the normalized target is $(1,vn)$. Take $u=(k_F,k_G)$ free. Solve the first three coordinates for $k_A,k_B,k_C$ using the corresponding three projected rows. The five nonnegative densities and two remaining inequalities
$$
 2(e_{101})_y k_B+2(e_{100})_y k_C \pm v n_y\ge0
$$
give seven constraints $h_i\cdot(1,n)+r_i\cdot u\ge0$. Their normals are fixed. The last two normals coincide. This projected problem is sufficient for the integrated calculation. Average any allocation with its reflection in $n_y$, exchanging the members of each pair. The resulting means are even. To lift, make the two half-differences proportional to the means, with factor $v n_y$ divided by the sum of the first two terms in the display, or zero if the denominator vanishes. This gives the requested fourth coordinate and odd differences with zero integral. Capacities must hold for each member separately.

For each independent pair of active constraints, compute its affine intersection $u(n)$ and retain the spherical patch where the five other inequalities hold. Integrate $(1,n)$ over each patch, with uniform sphere probability. At fixed $y=n_y$, cut the azimuth at all plane crossings, test each angular interval at its midpoint and integrate $1,\cos\phi,\sin\phi$ exactly by antiderivatives on accepted intervals. Subdivide $[-1,1]$ in y at the extrema of each boundary circle and the heights of circle intersections. On each interval $[l,r]$ use
$$
 y=\tfrac12(l+r+(r-l)\sin(\pi t/2)),\qquad -1<t<1,
$$
with Gauss–Legendre quadrature in t. The vanishing derivative at the endpoints reduces sensitivity to tangencies.

Between successive outward normals, choose one interior objective. For this objective the maximizing vertex in a fibre comes from the pair whose outward cone contains it and whose patch contains n. Summing its contributions over pairs gives one vertex of the polygon of mean loads. Check the patch moments sum to $(1,0,0,0)$ for each objective. The same choice works throughout the angular sector because the fibre normals are fixed. Thus the convex hull of these integrated vertices gives the mean polygon by equality of support functions, with convex mixtures attainable by randomization. This argument uses nondegenerate vertices almost everywhere, checked numerically here by the patch sums. A redundant normal selecting a single vertex creates no edge.

Scale that polygon by $m$ and intersect it with all five unit capacities. In unconditional $(F,G)$ coordinates each inequality has a fixed normal and a right side affine in q. Enumerate intersections of every independent pair, solve their scalar feasibility inequalities in q and retain the largest feasible endpoint. For minimum price keep the pieces whose outward cones contain the negative price gradient. The resulting slopes and intercepts come from summing the off probabilities times the integrated loads. This procedure avoids choosing a particular favorable pair or a cap allocation in advance.

## SI2 · NUMERICAL · Unrestricted two-score search

Use the original **individual** words for this calculation. For scores $a,b\in\mathbb R^4$, divide their eight-dimensional space by the 21 planes
$$
 a\cdot e_i=s_i,\qquad b\cdot e_i=s_i,\qquad (a-b)\cdot e_i=0,
$$
where $s_i$ is the off probability. On each closed cell the sum of raw penalties $\sum_i\max(0,a\cdot e_i-s_i,b\cdot e_i-s_i)$ is affine. The target reward is convex and the cell has no line because the rows span four dimensions. For a finite supremum it suffices to test vertices. Indeed a convex function bounded above along a ray cannot increase there. Decompose a point into a convex combination of vertices plus a recession direction and use convexity on the combination.

To check boundedness as well, replace $s_i$ by zero and test both signs of each line cut out by seven independent homogeneous planes. These include the extreme rays of the cells. The homogeneous objective is the limiting slope along a ray. A positive slope gives divergence by scaling. On any one recession cone the homogeneous penalties are linear and the target reward is subadditive, so nonpositive slopes on the generating rays suffice. Along such directions a convex objective cannot increase if its limiting slope is nonpositive. This check also tests whether a score pair sees the feasibility endpoint independently of the primal calculation.

For $N=8$ vertex equations or $N=7$ homogeneous equations, no word contributes three independent rows. Any two equations at one word can be replaced by making both scores equal its cost there. With d double words there are $N-2d$ singles, each with three choices. This leaves
$$
 \sum_{d=N-7}^{\lfloor N/2\rfloor}
 \binom{7}{d}\binom{7-d}{N-2d}3^{N-2d}
$$
systems before rank testing. Integer elimination tests each system and verifies solutions by substitution. It finds 9,934 full-rank systems out of 15,533 for vertices and 15,870 out of 18,483 for rays. Different systems can give the same point. The common-score subset includes all single-score vertices and rays. Four independent tight words suffice for a vertex, each imposed twice. For a ray use three independent double words and one further equality between scores on a row completing the basis.

Each candidate gives a line in q. For $h=|a_0-b_0|$ and $t=v\|\vec a-\vec b\|$, the mean absolute score difference on the sphere is $h$ if $h\ge t$, otherwise $(t+h^2/t)/2$, by uniformity of the axial projection. Add this to $a_0+b_0$ and multiply by $0.8/2$ for the slope. The intercept is minus the raw penalty. On rays the first positive value occurs beyond the smallest zero among lines of positive slope. Up to that threshold take the upper envelope of the vertex lines. No restriction to symmetric scores, a prescribed score norm or a particular decoder enters the enumeration.

## SI3 · NUMERICAL · Comparison and replay

The [output](experiments/direct.txt) gives these common prices per source-off trigger, written as $p+tq$. The slopes include the 0.8 efficiency.

| q interval, rounded | p | t | Change at the right endpoint |
|---|---:|---:|---|
| 0 to 0.571133224369 | 0 | 0.742399485419 | Both B words reach capacity |
| to 0.627997130952 | −0.013514332311 | 0.766061797003 | The minimum A load becomes binding |
| to 0.752525834002 | −0.019356556782 | 0.775364744712 | G reaches capacity |

The primal and pair calculations agree at the two transitions, the endpoint and the three interior samples within $10^{-11}$. At $q=0.6$ they give 0.446122745891, exceeding the one-score value 0.445699465872. At maximum yield they give 0.564125444388. A single score detects infeasibility only above approximately 0.762139997833. The failure of that weaker test to diverge on the intervening interval does not supply a decoder. A pair of scores is a decision test of the decoded experiment, with no reduction to two hardware outcomes.

**Reproduction and limits.** Run `python3 -I -S -B -W error checks/direct.py` in this phase and compare stdout. The reviewed script uses the standard library, no seed or input files. It was run under Python 3.9.6. A preliminary local run used the newer `zip(strict=True)` syntax and stopped before producing results. The final calculation uses ordinary zip on arrays of matched length. Inputs are the lower printed endpoints in units of $10^{-19}$ with exact zeros and reflected partners restored. Integer rank and substitution tests pertain to those rounded data. The section integrals, envelope and comparisons use binary64. An initial order 16 moved the second transition by approximately $10^{-9}$ relative to order 32. Orders 32 and 72 agree to the twelve decimals printed. Near-parallel tests, patch cutoffs and short-interval exclusions are explicit in the code. The numerical agreement cannot rule out unresolved small regions or changes in rank under perturbation. It supplies a check independent of the analytic allocations and leaves certification of the physical data and exact equalities to interval and analytic arguments.
