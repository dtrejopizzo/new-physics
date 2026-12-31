# What a mixed-plane improvement must measure

## Record check
[Design](DESIGN.md), [screen](bibliography/), [EY–EZ](DIRECTIONAL.md), [ET](PORT-DUAL.md), [DY](PLANE-READOUT.md), [EC](ALL-SEPARATIONS.md). EZ reopens via two different choices of anchor plane. The first calculation used a projection without family splitting. The mixed-flag deficit cap was .489. Splitting the tangent improved it. The second anchor was selected after inspecting residuals. Priority OPEN.

## AP1827FA · PROVED · Singular-plane localization
Keep EZ's center experiment and notation. Every optimal site-tree leaf satisfies v≥.904 for equal flags or v≥.578 for mixed flags. The global physical Fisher trace is at most 8225093/14062500. [Check](checks/graph_overlap.py), [output](experiments/graph_overlap.txt).

Relative to the leading pair E, decompose the normalized plane wedge into components with two, one and zero legs in E, of squared lengths v,h,w respectively. Put R=1−v. If t₁≥t₂ are the squared sines of the principal angles, the principal basis expansion gives w=t₁t₂, t=t₁+t₂=R+w and √v+√w≤1 by Cauchy. Write Δ=√(t²−4w). In EC units,

    C ≤ [Δ+k(t+Δ)/2]/2,
    S ≤ J = 1−(1−k)t+(1−k)²(t²−2w)/2.

Indeed in the summed response direction the leading block has eigenvalues ±1 and the plane projection restricted to it has eigenvalues 1−t₁,1−t₂. The complementary response has only one positive eigenvalue k and the complementary projection block has norm t₁. For S apply EC's squared slope bound to each output. Their outside masses sum to t and have product at least w by the Gram determinant.

Resolve the tangent (one leg in E) into same-family and opposite-family parts with squared lengths xh and (1−x)h. The additive two-body lift T⊗I+I⊗T of the normalized directional response preserves the three leg sectors and interchanges family parity. It vanishes on the leading wedge, has norm ≤1+k on the tangent and ≤k on the normal sector by summing distinct eigenvalues. Its wedge expectation is twice the normalized half-trace, so

    C ≤ (1+k)h√(x(1−x))+kw/2.

The local minor map W kills same-family wedges. Let H,N be the squared tangent and normal projections of W*Wξ₀/√d₀. Then

    √d ≥ √(d₀v)−√(Hh(1−x))−√(Nw).

For leading unit arms a,b, contraction onto one fixed leg yields the retained projections of a|b|² and b|a|². Thus H is the sum of their squared norms divided by d₀ minus 2d₀. N is the remaining squared norm after subtracting d₀ and H.

The replay partitions R in thousandths through EZ's caps and w as 64 fractions of its maximum. At fixed C,J the EC bound B J+(A−B)C² is convex in d since J≥C² for the actual slopes (use actual S,C for convexity before upper bounding the endpoints). At EZ's upper d endpoint use the first C bound. At the projected lower endpoint use both. Reflect x above 1/2 to 1−x to weaken the lower d constraint while preserving the C bound, then split [0,1/2] into eight cells. For each cell use its common lower d bound and the highest allowed C. Leaf upper bounds .687453 and .164015 yield the stated aggregate by EZ. Cells below the overlap thresholds fail the achievable ET scores.

## AP1827FB · PROVED · Exact global optimum when total occupation is first-order insensitive
At nominal center impose ∇Tr M_plane=0 on each site-tree leaf in DW notation. Allow any two-mode plane, including mixed ones, and arbitrary POVMs. The exact best physical trace is ET's .57881525476111969 to displayed precision. Every maximizing leaf plane is the ET plane, modulo site symmetries. More generally, on adjacent sites the following determinant bound holds for **every plane**. [Check](checks/charge_gap.py), [output](experiments/charge_gap.txt).

Anchor now at the ET optimizer E with unit arms f,g, phased so f*Bg=√a. Use EY's normalized B, squared residual R, squared Hilbert–Schmidt norm T and arm minor mass d₀. Let M=a/(1+λd₀), λ=2/3, and b=√(T−a). For any parameter direction let X be the Hermitian off-diagonal response with upper block B times a unit phase, before multiplication by √F. For a plane P with unit wedge ξ, split ξ=√v ξ₀+y+z as above about this **different** E, fixing global phase and writing h=||y||²,w=||z||². Then for d=||Wξ||²,

    M(1+λd) + det(X compressed to P) ≥ γ h,

with γ=.067 for equal bits and .0027 for mixed bits. Equality at zero deficit requires P=E.

### Cancellation and remainder
Let D=−∧²X, whose wedge expectation is minus the compressed determinant. At ξ₀ it has expectation a. The function

    ⟨ξ,Dξ⟩−M(1+λ||Wξ||²)

has zero first derivative in every tangent direction there. For opposite-family variations this is stationarity of the optimal separate-arm quotient, since the determinant is minus squared amplitude on every separated plane. Same-family variations have zero derivative because D preserves family parity and W kills them. Every tangent vector is a sum of these single-leg variations. Thus the entire √v times tangent cross term cancels exactly, for every phase.

The diagonal blocks of X relative to E and its complement have norms √a and at most b. The connecting block has squared Hilbert–Schmidt norm R. Expanding X⊗X on the antisymmetric subspace bounds the tangent diagonal block of D by √a b+R, the leading-to-normal block by R/2 (product of the connecting singular values), and the normal diagonal by b². The tangent-to-normal block has norm at most √(2R)b by splitting the two ordered tensor components of equal norm and using triangle.

For the minor term drop the squared norm of W(y+z). The normal wedge z is decomposable by projecting both legs. For any orthonormal complementary pair its local minor modulus at i is bounded by half its local squared mass, at most (1.5−|f_i|²−|g_i|²)/2 by the retention diagonals. Hence |⟨Wξ₀,Wz⟩|≤(.75−d₀)√w by EY. Use 2√(vw)≤h and absorb the remaining 2√(2R)b√(hw) against (M−b²)w by completing the square. This proves the bound with any γ at most

    M−√a b−R−Mλ(.75−d₀)−2Rb²/(M−b²).

The replay repeats EY's enclosures and verifies strict margins and M>b². If h=0 then vw=0. A wholly normal wedge scores at most b²<M, which proves rigidity.

### Consequence and remaining obstruction
For each direction the squared traceless eigenvalue of the compressed response is minus its determinant plus its squared half-trace. At zero trace gradient DY therefore yields at most 2FM/(pq), attained at ET. Nonadjacent references already lose by EL even with unrestricted decoding, with EC's first-bit proportionality. This proves the constrained optimum. For arbitrary adjacent planes let C be half the norm of the trace gradient in X units. With c=pq+p²d and A as in EY, any strict improvement over the ET leaf requires

    (1+2Ac) C² > γ h.

Indeed DY's charge term is 4FA C² and the directional half-trace squared is at most C². This necessary condition concerns a plane's total occupation, independent of the output basis. It does not exclude a charge-sensitive optimum, and does not establish a finite-shot risk comparison.

## AP1827FC · PROVED · Exact equal-flag optimum including charge

### Record check
Reopen FB via the FA and ET anchors together. [Design](DESIGN.md), [screen](bibliography/). Preliminary bounds using the independent EY residual and the original FB normal bound left surviving cells. Thresholds were selected after testing the sharpened bounds. [Anchor check](checks/anchor_equal.py), [output](experiments/anchor_equal.txt), [cover](checks/anchor_cover.py), [output](experiments/anchor_cover.txt). Priority OPEN.

At the nominal center, on either equal-bit branch of an optimal EC site tree, the unique plane is ET up to site symmetries. Arbitrary conditional two-mode POVMs and charge-sensitive planes are included. For mixed flags, any maximizing plane different from ET must have squared chordal distance greater than .006 from ET. Consequently the combined center trace is below 328427/562500 by ET and FA. The general mixed-flag optimum remains open.

### Improved determinant and charge bounds
We only need planes at least matching ET on the given leaf, with adjacent sites by EZ. In particular d≤1375/3072 and 1+2Ac<3 by direct substitution in EY (write Ac=c/(1−d)+c/(1−4d/9)+.02). EZ and FA use strict thresholds below ET, so their adjacent restrictions apply to ties as well.

In FB replace .75−d₀ by the norm of the projection of W*Wξ₀ orthogonal to ξ₀. Its square is ||W*Wξ₀||²−d₀². The replay bounds that norm by .245 and .225 for equal and mixed flags respectively. It evaluates the first squared norm via EC's product kernel. ET gives arm errors below 10⁻⁵ after rephasing, hence wedge error below twice that and squared-norm error at most .00004 by contraction. The sum of the two squared actions ||Bg||²+||B*f||² has the same error bound since ||B||≤1. Using this sum directly minus 2a for mixed flags and EY's residual cap for equal flags gives FB margins γ=.092 and .015 respectively. The replay also gives √R below .027 and .039, and (√a+b)/2 below .73 and .37 respectively, in FB notation.

Write T' for the sum of squared sines of the two principal angles to ET, the squared chordal distance. Then h≥T'−(T')²/2 by the product bound on the two squared sines. In FB units,

    C ≤ √(R T') + (√a+b) T'/2.

Indeed in the maximizing trace direction the leading block has zero trace, so subtract its identity projection before tracing. The leading and complementary diagonal deviations have trace norm T' each. The cross projection block has squared Hilbert–Schmidt norm at most T' by idempotence. Apply Cauchy and divide the trace by two. Thus 3C²<γh for 0<T'≤.007 on equal flags and 0<T'≤.006 on mixed flags, as checked by rational substitution. FB's proof gives strict loss even for a putative tie in these ranges.

### Cover outside the equal-flag core
Use v,w,t,J,k,m and normalized C from FA, with anchor the leading singular plane. Its squared chordal distance from ET is below δ=.00032. Indeed the two squared sines sum to at most

    (2m−||Bg||²−||B*f||²)/(m−n)

by the singular gap, evaluated with ET error padding. Since chordal distance is the Hilbert–Schmidt projection distance divided by √2,

    max(0,√t−√δ)² ≤ T' ≤ (√t+√δ)².

Set r=1−v. FA leaves 0≤r≤.096, w≤(1−√v)², t=r+w. For r≤.004 the upper bound gives T'<.007. Throughout the remaining domain T'<1, so substituting the lower bound L into L−L²/2 gives a lower bound on h.

The cover starts with 92 closed r intervals of width .001 and the entire fractional w interval. On each rectangle it applies either of two strict exclusions.

1. FA's singular score at both d endpoints is below .685049, using the full tangent norm H in the projected lower endpoint and the principal-angle charge cap. This drops the family split and remains valid by FA's convexity argument.
2. Three times m times the squared FA charge cap is below .092 times the lower bound on h. The factor m converts squared charge into FB units.

If neither test passes, bisect both coordinates with shared endpoints. Every terminal rectangle passes one test, with 4423 and 1708 exclusions respectively. No sampled optimizer or unverified fallback is used. Thus any equal-flag competitor outside the core loses strictly. The conclusion concerns the selected plane, not uniqueness of a decoding basis or the off-center minimax policy.

## AP1827FD · PROVED · Full center optimum for Fourier A

### Record check
[Design](DESIGN.md), [screen](bibliography/), [EC](ALL-SEPARATIONS.md), [ET](PORT-DUAL.md), [EF](DISK-RISK.md), FA–FC above. Reopen FB for the mixed branch. Independent determinant and charge caps did not close the chart in exploration. The decisive change is to price the mean square of the two marginal responses with a common positive operator and to cap the charge premium conditional on matching ET. Grid and slack constants were chosen after exploration. [Anchor replay](checks/joint_charge.py), [anchor output](experiments/joint_charge.txt), [cover replay](checks/mixed_cover.py), [cover output](experiments/mixed_cover.txt). Priority OPEN.

At nominal transmission 4/5 the full EC optimum of physical Fisher trace for Fourier A satisfies

    .578815254761119689 < I < .578815254761119691.

It is exactly ET's value. Every maximizing site tree selects adjacent references with the ET plane on every branch. This includes arbitrary two-mode Fock POVMs and mixing between the two retained families before readout. DV ensures equality of optimal values for coherent and site flags. No characterization of all coherent realizations is claimed. The plane is fixed before partner readout. This does not optimize the network itself or quantum memory across blocks.

### Mixed branch normalization
By FC and EZ only adjacent unequal bits remain. Use FB's X in actual B units without the common physical factor. For each of the two orthonormal output columns take its vector of directional expectations of X. Let S be the mean of the two squared lengths and C half the length of their sum. By DY one can optimize with such columns. By EA's four outcome formula the score to maximize, in the mixed leaf units of EZ, is

    [S+P(d) C²]/(1+λd),     λ=2/3,
    P(d)=.48(1+λd)[1/(1−d)+1/(1−4d/9)]−.96.

In particular P is nonnegative, increasing and convex for 0≤d≤.448 by differentiation. Consider only contenders scoring at least M, ET's mixed optimum. Then d≤.448 by EZ. The anchor replay uses the same ET pads as FC. All terminating decimal bounds below are rational.

### Price of charge from the singular plane
Let u be the sum of squared sines to the singular plane. By FA, u≤.422+(1−√.578)²<.48. FA's principal angle estimates imply

    C ≤ .355 u,
    S ≤ .209536 [1−.453u+(.453u)²/2].

Indeed the first coefficient bounds (√m+√n)/2 and the second uses 1−k≥.453, dropping the product penalty. For each charge bin [i,i+1]/10000 use u≥i/3550 in the decreasing second bound, obtaining J. Write H for the squared upper charge endpoint. Necessarily

    J+P(d)H−.161171(1+λd) ≥ 0.

A strict negative upper bound at two endpoints excludes their whole interval by convexity. The replay starts with the right endpoint .448. If excluded it moves that endpoint left by bisection only on certified negativity, or drops the bin if both ends are excluded. Otherwise .448 remains valid. The resulting P(right)H values, maximized cumulatively over bins, give an upper price for any subsequent cap on C. The bins cover [0,.1705], including .355 times .48.

### A direction-independent operator bound at ET
Write A=√a in FB notation, now a scalar amplitude. In ET and complementary coordinates each directional X has blocks

    X = [ A J   L* ],     J²=I, J*=J,
        [ L     Q  ]

where J is the off-diagonal phase swap. Put K=LJ. This product is independent of direction because the off-diagonal families carry conjugate phases. The columns of L are orthogonal, landing in opposite families. The replay certifies

    .455≤A≤.456,  ||K||²_HS=R≤.00133,
    ||Q||+R/A ≤ √(T−a)+R/A < b=.258.

Here T is the squared Hilbert–Schmidt norm of B. The same operator

    Y = [ A I   K* ]
        [ K     bI ]

dominates both signs of every X. Indeed for Y±X the leading block is 2A times a rank-one projector Π=(I±J)/2. The off-diagonal block is 2KΠ. Completing the square costs 2KΠK*/A, of norm R/A because the projector is balanced and the columns orthogonal. This proves the domination including the singular leading block. Thus each marginal length is bounded by its expectation of Y. For the compression Y_P to the plane,

    S ≤ Tr(Y_P²)/2

by adding the nonnegative off-diagonal square.

### Cancel the first derivative before bounding the remainder
Use principal columns √(1−x_i)e_i+√x_i f_i with orthonormal leading e_i and complementary f_i. Write x=x₁≥y=x₂, t=x+y, w=xy, v=(1−x)(1−y), g=A−b and k_i=Re⟨f_i,K e_i⟩. The diagonal baseline of Y_P is A−g x_i. Its cross-block correction has diagonal 2√(x_i(1−x_i)) k_i and Hilbert–Schmidt norm at most 2√(Rx) by triangle. Hence the half trace square is at most

    a−Ag t+g²(x²+y²)/2
    +2 Σ_i (A−g x_i) √(x_i(1−x_i)) k_i + 2Rx.

The ET wedge has minor cost d₀. In M(1+λd) the leading constant and leading wedge square contribute M+(a−M)v. The leading-tangent cross term equals

    2A Σ_i (1−x_j) √(x_i(1−x_i)) k_i,    j≠i.

To see this, tilting e_i toward f_i differentiates the negative determinant at AJ by Tr(AJ times the compressed variation), giving 2A k_i. FB stationarity identifies this derivative with the minor derivative. In the principal wedge the product of leading and corresponding tangent coefficients is (1−x_j)√(x_i(1−x_i)). Drop the nonnegative remaining minor square and bound the leading-normal cross term below by −2Mλ·.225√(vw) by FC.

Consequently M(1+λd)−S is at least

    (M−Ab)t+(a−M)w − g²(x²+y²)/2 − .0483516√(vw)
    − 2√{R Σ_i (A x_j−g x_i)² x_i(1−x_i)} − 2Rx.

This uses Σ k_i²≤R and .161171<M<.161172. The remaining charge satisfies

    C ≤ √(Rt) + [A(x−y)+b t]/2.

Indeed the leading projection block against AJ gives at most A(x−y). The complementary projection has trace t and Q has norm ≤b. The cross contribution follows as in FC. An exploratory cover used bx instead of bt, ignoring a possible second positive eigenvalue. Its 8639 cells are superseded.

### Certified cover
The squared chordal distance between anchors is below .022 by FC's singular-gap test with mixed data. Hence t≤(√.48+√.022)²<.72. FC already excludes 0<t≤.006. Partition [.006,.72] into intervals of width .006 and take the entire interval [0,1] for f=(x−y)/t. The replay uses x=t(1+f)/2 and y=t(1−f)/2. It accepts a rectangle only if the lower bound on M(1+λd)−S strictly exceeds the cumulative charge price at its upper C bound, capped at the last bin by the singular estimate. Otherwise bisect both coordinates. All 11225 terminal rectangles pass. This leaves only t=0 and proves the theorem.

## AP1827FE · PROVED · Exact asymptotic full-disk risk
At known nominal efficiency let R_A(m) be EF's minimax squared Euclidean risk over the entire disk with m independent blocks and arbitrary classical feedback in EC. Then

    lim m R_A(m) = 4/I ≈ 6.910668,
    m R_A(m) ≤ 4/I for every m.

Indeed the history-uniform center bound in EF can now use FD's exact I. EF's shrinking prior proof gives the lower limit. ET's optimized separate arms, aligned on each flag branch with a fair random coordinate axis, give the matching upper bound by EF's unbiased estimator and ET's certified variance condition. This identifies the asymptotic constant without assuming that finite-sample optimal estimators are unbiased.

Also EX and EY now imply the pointwise mixing advantage lies between 10⁻⁷r² and 4r² for all sufficiently small positive radii even when optimizing over the entire EC class. Otherwise a sequence outside EY's neighborhood would have a center maximizing site-tree limit by compactness, contradicting FD and FC. The radius is not quantified. Neither conclusion solves the unknown-loss minimax problem at 5000 blocks.

## AP1827FF · PROVED · A global charge penalty
### Record check
[Design](DESIGN.md), [screen](bibliography/), [EZ](DIRECTIONAL.md), FD above. Reopen the below-optimum comparison by adding a premium to every leaf before optimization. Directly allowing d up to .625 in the FD price table failed in exploration. Repeating EZ for the modified objective restores localization. Constants chosen after testing. [Premium replay](checks/charge_premium.py), [output](experiments/charge_premium.txt), [anchor bounds](checks/near_curvature.py). Priority OPEN.

On adjacent sites, for both bit types and every two-mode plane and count basis in FD units,

    S + [P(d)+.01] C² ≤ M(1+λd).

Thus the physical center Fisher loss compared with the optimal leaf is at least .01 ||g||²/(2c), where g is the physical total marginal gradient and c=.24+.16d. Indeed ||g||²=4F C² and the physical score multiplier is 2F/c before dividing by 1+λd in normalized units (equivalently 2F/.24 after division). DY preserves the inequality under arbitrary POVMs since g depends only on the plane.

For a putative tie or improvement apply EZ with A−B replaced by A−B+.01B. This preserves monotonicity in the half-trace. The code bounds d by 275·5/3072<.46 and singular wedge overlap below by 299/400 or 196/400 respectively. Thus the singular squared chordal distance u≤2(1−√v) is below .272 or at most .6. The ET squared distance t is below .3 or .9 using FC and FD. For t≤.006 repeat FC with 3.1 replacing 3 since 1+2Ac+.01<3.1 on this d interval. Both inequalities remain strict for t positive by substitution. Else repeat FD using P+.01 and charge bins through .2201. For equal bits the anchor replay verifies A between .942 and .944, b=.508 admissible, R≤.00073, √m(1+k)/2<.725, m<.889311 and k<.537. Mixed bits use FD. The same determinant cancellation applies to both weights. Every terminal cell loses. The additional premium is a certified lower bound on the cost, not a sharp constant.

## AP1827FG · PROVED · Adaptive near-center curvature
### Record check
[EV, EX, EY and replay correction](DIRECTIONAL.md), [EL](SCORE-ENVELOPE.md), [EI](FINITE-FRONTIER.md). [Replay](checks/near_curvature.py), [output](experiments/near_curvature.txt). A first test reused the incorrectly weighted auxiliary variable from EY. It was discarded and the earlier checks corrected. Priority OPEN.

Let Uβ(r) be the full pointwise supremum of EV weighted physical trace with tangential multiplier 1+βr². Uniformly over policies conditional on each history, at nominal efficiency,

    limsup (Uβ(r)−I)/r² ≤ β I + Kβ,
    K₀=.353,   K_.28=.237.

These are upper bounds as r decreases to zero. They do not specify a valid nonzero radius.

By DV and DY take a maximizing site tree with a count basis. Compactness and FD force convergence along subsequences to adjacent ET planes and balanced count bases (the center contrast is maximized only on the equator). Work per leaf. Write t for squared ET distance, R for the squared residual bound, γ=.092 or .015 from FC. The center loss is at least

    (2F/c) [γ−3R−o(1)] t

by FB and FC since h≥t−t²/2 and C≤√(Rt)+O(t). Use limiting ET c throughout with o(1) changes. The linear radial coefficient has magnitude at most (α+o(1))||g||, where

    α=4L(p/T−q/Z)+.1(6s/c²−8L/c).

Here T,Z are the ET double and empty probabilities at zero, s is the squared physical contrast and L the ET quadratic coefficient of EV. Indeed EL's exact linear coefficient is linear in g up to cubic terms. At the limiting balanced basis its matrix on g is the EY radial/transverse expression, with eigenvalues −α and −α+.4s/c², both negative by replay. The weighting has zero first derivative. FC bounds ||g||≤2√F(√(Rt)+O(t)). Completing the square in √t therefore costs at most

    [α² c R/(2(γ−3R))+o(1)] r².

The remaining second coefficient converges to that of the limiting count basis since probabilities are uniformly positive near zero and smooth on compact controls. EV bounds this by the larger radial and transverse endpoint coefficients. In replay notation these are rad and tan+2βi, where i=2s/c. Direct expansion of EV gives

    rad = 4L²(1/T+1/Z) + 2[(2L−s/c)²−Ls/c]/c,
    tan = 4L²(1/T+1/Z) + (8L²−iL)/c.

Subtract βi before averaging with probabilities .16,.36,.48. The replay includes ET padding and verifies the bounds. Each subsequence has the same upper estimates, so maximizing settings need no continuity assumption.

### Conditional finite test and asymptotic consequence
If U_.28(r)≤I+(.28 I+.6)r² throughout r≤1/2, EV with squared support radius 1/4 and m=5000 would give scaled risk at least 910530625/142228539>6.387 for A. This would separate EI with its full unknown-loss interval. The finite-radius hypothesis is OPEN.

Unconditionally, for EF's nominal minimax risk,

    liminf √m [m R_A(m)−4/I] ≥ −16√.237 / I².

Take EV's disk prior proportional to (1−r²/D)^k for fixed integer k>1. Its mean squared radius is v=D/(k+2) and its prior contribution before division by m is 4k(k+1)/(D(k−1))+4β+β²v by integration. Choose v=√(c_k/(.237m)) with c_k=4k(k+1)/((k−1)(k+2)). The shrinking support justifies the limsup bound above with o(v) integrated error. Dividing the denominator by (1+βv/2)² cancels βI v to first order. The remainder is I+2√(.237 c_k/m)+o(1/√m). Expand its reciprocal and then let k increase to infinity. This is one-sided and applies also as a lower bound when the nuisance interval contains nominal loss.
