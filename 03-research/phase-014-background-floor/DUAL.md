# The complete-law cost with unrestricted controls

## Record check

12 December 2026. Read [design](DESIGN.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [original brief](../../01-context/RESEARCH-BRIEF.md), [CO1–CO3](../phase-013-charged-record/ORDER.md), [physical compactness](../phase-013-charged-record/DRIVE.md), [fixed calibration](FIXED.md) and [literature review](bibliography/). Searched for simultaneous transport, finite decision problems, barycentric order, costs, loading constraints and support functions. This treats the fixed endpoint left by CO3 without reducing visibility or yield. **CITED.** See [Wang and Zhang, Theorem 2](../../00-references/charged-order/wang-zhang-2024.pdf) on simultaneous transport and [Forcier, Gaubert and Leclère, preprint v1, Theorems 9 and 11](../../00-references/background-testing/2107.09566v1.pdf) on exact quantization in linear recourse. The proofs below specialize classical optimization to the detector including veto, off rates, variable transmissions and infinite input waveforms. No priority claim.

## BG1 · PROVED · A finite number of scores suffices per test

At a physical parent P let $e_i=(w_i,d_i)\in\mathbb R^4$ be its seven charged effects in Pauli coordinates, $s_i$ its source-off probabilities and $A=[e_1,\dots,e_7]$. Use $x(y)=(1,v a(y))$ and the unnormalized centre measure $\mu$ of [JT1–JT2](../phase-012-joint-register/JOINT-TARGET.md), at $v=0.133$. All coordinate orders are common to effects and scores. For a nonempty list L of at most 35 arbitrary real four-vectors set
$$
 H_L(u)=\max_{\ell\in L}\ell\cdot u,\qquad
 D_L(P)=\int H_L(x(y))\,d\mu(y)-\sum_i [H_L(e_i)-s_i]_+ .
$$
The zero list consisting of one zero vector is allowed. The least source-off probability of simulating the *complete* target at unit yield is
$$
 \boxed{B(P)=\sup_L D_L(P).} \tag{1}
$$
The right side is infinite precisely for infeasible receivers. There is a maximizing finite list for each feasible P. The number 35 suffices, with no minimality claim. There is no bound of 35 on the number of different lists needed to test unknown receivers.

The left term scores the ideal record after choosing a decision separately at each reported label. The right sum scores the best use of each charged word, paying its source-off cost only on a report and allowing abstention. The formula is invariant under simultaneous invertible changes of effect coordinates and dual changes of scores. For a fixed target the raw word names can be permuted, keeping their costs and permissions attached. Arbitrary classical merging need not preserve the score.

**Necessity.** A physical decoder uses nonnegative densities $k_i(y)$ such that $Ak=x$ almost everywhere, with $\int k_i\,d\mu\le1$. This follows by the centre identity as in CO1. Delete any zero-effect columns, which can be set to failure without increasing cost. Subadditivity and positive homogeneity give $H_L(x)\le\sum_i H_L(e_i)k_i$. Integrate and apply the load constraints after subtracting $\sum_i s_i\int k_i$. This proves the lower bound, also for negative scores.

**Fibres and recovery.** If a target direction is outside the closed charged cone, a separating linear form nonpositive on the cone scores strictly positively on a neighborhood of positive measure by full support. Include zero and scale this form to obtain an unbounded right side in (1). Otherwise A has rank four and $K(x)=\{k\ge0:Ak=x\}$ is a nonempty compact polytope, since $0\le k_i\le1/w_i$ for the retained columns. Let Z denote the set of attainable load vectors $\int k\,d\mu$ before imposing the unit capacities.

For each independent four-column basis I the candidate supported on I is $A_I^{-1}x$ there and zero elsewhere. For cost vector c, I is dual feasible precisely when
$$
 A^T A_I^{-T} c_I\le c.
$$
The finite homogeneous inequalities of all bases partition cost space by sign, including zero signs. In each nonempty sign cell the same bases are dual feasible. At every x there is a basis both primal and dual feasible. For detail, the dual $\max\{z\cdot x:A^Tz\le c\}$ has a vertex optimum by ordinary finite linear programming, as it contains no lines and the primal optimum is finite. Complementarity writes x in the cone of the tight columns. Eliminate dependencies with nonnegative coefficients and extend the remaining independent set to a basis among the tight columns. The basis so obtained is feasible on both sides, including a degenerate x.

In each cell take the first dual feasible basis in fixed order that is also primal feasible at x. This gives a Borel rule, linear on its finitely many pieces and optimal throughout that cost cell. Consequently Z is exactly the convex hull of the finitely many integrated rules, one per cell. Indeed the hull is attainable by constant randomization of those rules, and minimizes every linear functional as well as Z does. Strict separation excludes any missing point. This is an exact finite reduction with real integral entries. It does not require a strictly feasible decoder. A feasible optimum is recovered by a linear program on this hull with capacities $z_i\le1$ and objective $s^Tz$. Since $Az=\int x\,d\mu$, the hull lies in an affine space of dimension at most three. Elimination of affine dependencies gives a mixture of at most **four** rules. The randomization is in classical processing at a single fixed hardware setting.

**Sufficiency.** On feasibility, finite linear programming on the hull gives an attained dual
$$
 B(P)=\max_{\lambda\ge0}
 \left\{\min_{z\in Z}(s+\lambda)^Tz-\mathbf1^T\lambda\right\}.
$$
If the capacities are infeasible, separation of compact Z from $\{z:z\le\mathbf1\}$ gives $\lambda\ge0$ with $\min_Z\lambda^Tz>\mathbf1^T\lambda$. Scaling gives infinite supremum. For any such multiplier take L to consist of the dual vertices for $c=s+\lambda$. There are at most $\binom74=35$ by the basis description. Their maximum at x gives the pointwise minimum cost, whose integral equals the minimum over Z by the Borel rule. Since $H_L(e_i)\le s_i+\lambda_i$, the subtracted positive parts sum to at most $\mathbf1^T\lambda$. Zero columns contribute zero. This proves (1), with attainment when finite. Normalizing all scores in (1) to a unit ball while keeping the costs fixed would invalidate the scaling argument.

## BG2 · PROVED · Global value and recovery at exactly the specified point

Use the complete physical class $\mathcal P$ of [CD4](../phase-013-charged-record/DRIVE.md). Its parameters are the weighted column R with three complex entries and the third transmission, with the two fixed transmissions, endpoint, pole and RMS constraints of the design. There is no reflection constraint. Enumerate all nonempty rational lists of at most 35 vectors, starting with the zero vector alone. Then
$$
 \boxed{p_*=\min_{P\in\mathcal P}B(P)
   =\lim_{n\to\infty}\min_{P\in\mathcal P}\max_{j\le n}D_{L_j}(P).} \tag{2}
$$
In particular the receiver is common to all tests at a stage. Exchanging the outer minimum with the supremum could relax the hardware restriction.

Each fixed score is continuous in the uniform topology by CD4 and finite determinants, including at a disappearing third transmission. For fixed P, density of rational lists suffices by continuity in the score entries. The right side is increasing and bounded above by the [explicit feasible receiver](RECEIVER.md). Select minimizing parents and pass to a convergent subsequence by CD4. Every fixed test holds at its limiting value or better there. Equation (1) now proves equality in (2), attainment, and feasibility of **every** cluster point of such minimizers. In particular a zero third transmission cannot be a limiting minimizer, since three charged words alone have rank at most three. BG1 recovers the full decoder on the limiting parent. CD1 recovers the actual causal coupling from the column. The argument makes no strict feasibility assumption on a global optimizer.

### A sequence involving only finite calculations

For clarity, even the inner minima on the right of (2) can be replaced by finite lower estimates. At step n set $M_n=\max(1,\max_{j\le n}\max_{\ell\in L_j}\|\ell\|_1)$. Use the [CO3 outer grids](../phase-013-charged-record/ORDER.md) on the six real components of R and the transmission, without either q or v as a grid variable. Choose $K_0=91$ by CB7, $K=K_0+6$, $e=2K_0\sqrt h+3h^2$, $\delta=(2K_0+e)e+h$. Use the derivative bound $K_0+6h$, exact zero endpoints and the Gram and one-sided price tolerances of CO3, allowing a further h of interval slack. Use rational decision thresholds enlarged outwards. In particular for fine h the near interpolant of each true parent has $D\ge I/5-\delta I$ throughout and survives the $I/10$ cutoff. Here D is the survival matrix, distinct from the score $D_L$.

Allow $a_h=24Ke$ on each raw effect coordinate and each off probability by the pure-state column telescoping estimate of CO3. The charge term then changes by at most $7(M_n+1)a_h$. A rounded interpolant need not itself be a physical parent. Evaluate its word numbers by the same polynomial formulas on the specified calibration states. For each n take h at most $1/n$, sufficiently small that $\delta<1/20$, the determinant estimate applies ($2Ke<1$), and $7(M_n+1)a_h<1/n$. Take total arithmetic error per assembled test below $1/n$. The finite minimum of the maximum of the first n tests on this outer grid, less $2/n$, is a lower bound. Take running maxima, including zero and the separate [projection floor](PROJECTION.md).

All required integrals admit enclosures. For piecewise linear gates use the full-line Fourier projection for the sea, cutting at dimensionless frequency R0 with each neglected squared transform mass at most $\|u'\|^2/(2\pi R0)^2$ by the zero traces and Plancherel. Bound mixed tails by Cauchy–Schwarz. On a finite band one can integrate exponentials against each gate with Taylor bounds and subdivide. The pole price on a cell uses polynomial primitives, positive inverses bounded by ten, and one-sided quadrature enclosures. For the target term use the adjacent spinors of [JT1](../phase-012-joint-register/JOINT-TARGET.md). Multiply each score by the centre density before taking the maximum to remove the apparent pole at a zero of the spinor image. Truncate the block sum with error bounded by $M_n$ times the omitted centre mass, available by subtracting partial sums from the Gram trace. On retained blocks the substitution $\lambda=\sin^2 t$ gives bounded smooth score pieces whose finite maximum is Lipschitz. These estimates suffice even if the maximizing index changes on a set with positive measure.

Subsequences of grid minimizers converge uniformly along further subsequences by the common derivative bound. The vanishing Gram and price tolerances and weak lower semicontinuity in CD4 give physical limits. Every fixed rational test passes to such a limit by continuity, so its value of B is at most the limit inferior along a minimizing subsequence. Thus the running lower bounds converge to $p_*$. A realization in the limit can be selected by successive finite covers of the compact closure of the retained columns, keeping nested closed pieces of vanishing diameter that contain infinitely many minimizing terms. Apply BG1 to that limit. This is an existence and convergence result. The infinite-subsequence selection supplies no effective stopping tolerance for the recovered waveforms. The mesh has not been exhaustively evaluated. The gap between the two explicit certificates remains open.

## BG3 · NO-GO · Merely adding directional trace-distance tests

Try every pure input and every subset of labels against the **same** off distribution using only the CB1 collection bound $p(c)\le m+d\cdot r$ for Bloch vector r. Even this family cannot improve the unpriced floor. Write $\delta=\|d\|$, $f=(1-v)\delta$ and give the abstract off law the label density $f/m$ relative to $\mu$ and the remaining mass at failure. Every source-on density is at least $1-v\ge f/m$. Thus the total variation distance for any r is
$$
 m+v d\cdot r-f\ \le\ m+d\cdot r
$$
with equality at the weak direction. This tests every event simultaneously, including labels in arbitrary caps. This witness for the relaxation specifies no physical gate or joint output states. Demanding a common *quantum* effect and a physically admissible capture map is stronger. The next section isolates that distinction.

## BG4 · PROVED · A common-effect bound at any specified parent

For a finite memory let $\rho_0$ denote the off density and $\Delta_j$ the on density minus $\rho_0$ for any incident spinors $c_j$. Write $r_j$ for the prescribed probability of reporting on each. An arbitrary common report effect E on that memory satisfies for every real vector t
$$
 p_{\rm off}\ge \sum_j t_j r_j -
 \operatorname{tr}\left[\sum_j t_j\Delta_j+(\sum_j t_j-1)\rho_0\right]_+ .
$$
Indeed the difference before subtracting the trace equals the expectation of the displayed Hermitian matrix in E. Diagonalize and use $0\le E\le I$. For diagonal number readout with veto the trace term can instead be the sum of the positive diagonal entries on charged words only. Taking the two orthogonal singular directions together checks coherence of the report decision that the abstract BG3 witness lacks. Four independent probes span the affine task for the integrated effect. Taking the supremum for that diagonal version then gives the integrated linear program by finite duality. Equivalently use one score in BG1. [BF2](FIXED.md) and [BR2](RECEIVER.md) both exhibit a strictly positive cost beyond this integrated test. No numerical improvement of the uniform BP3 floor from the unrestricted quantum test is asserted.
