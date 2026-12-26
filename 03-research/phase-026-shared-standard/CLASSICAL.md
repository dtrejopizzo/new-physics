# A charged remnant with arbitrary classical preparation information

## Record check

12 December 2026. Read the [brief](../../01-context/RESEARCH-BRIEF.md), [entry](../../README.md), [rules](../../GUIDELINES.md), [goal](../../05-meta-and-planning/05-GOAL.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [status](../../05-meta-and-planning/02-STATUS.md), [routes through 025-21](../../05-meta-and-planning/ROUTES-INDEX.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [025 decision](../phase-025-coherent-record/FINAL-MEMO.md), [sector convention](../phase-023-reference-limits/TAGGED.md), [DF4](../phase-024-delayed-axis/FOCK.md), [WA1](../phase-025-coherent-record/MEMORY.md) and [WC1–WC6](../phase-025-coherent-record/CHARGED.md). Project and context searches covered joint preparation and readout cost, retained references, remnants, catalysts, asymmetry, covariant preparation and conservation. Entries 025-8 and 025-15 invite an explicit source cost. The additional fixed input and charge-preserving preparation impose that cost.

Read [the source constraints](PREPARATION.md), [design](DESIGN.md) and [priority comparison](bibliography/PRIORITY.md). The following phase-sensitive proof was selected after exploring equal-modulus probes. In particular, the classical competitor may use signal–standard entanglement.

## ZC1 · PROVED · Exact optimization over all preparation instruments

For the uniform input of [ZS1](PREPARATION.md), refine every private classical flag down to pure conditional signal–standard amplitudes. This is allowed because a discarded neutral environment can be measured in an orthogonal basis and its outcome kept classically. Conversely the block isometry of ZS1 realizes any such collection consistent with the four charge totals. Use an unnormalized amplitude array $(A,B,C,D)/2$ in the order $(0,0),(2,0),(0,1),(2,1)$ of signal and remnant. Each column, e.g. $(A_f)_f$ across flags f, has unit squared norm. Omit f when unambiguous. The marginal coherence constraint can be imposed at no cost by pairing every flag with its quarter-rotated version, flipping B and D together, with amplitudes divided by $\sqrt2$ and retaining which version. This permutes sign answers within the same four-answer menu. The flag law is independent of the unknown drive.

In final sector $s=t+1\ge1$ let
$$
 L=a_s a_t,\qquad M=b_s b_t,\qquad J=b_s a_t,\qquad H=a_s b_t,\qquad
 R_{s,\sigma}=\begin{pmatrix}L&-\sigma H\\ \sigma J&M\end{pmatrix},\qquad \sigma=\pm1 .
$$
Here $a_n,b_n$ are the real displaced vacuum and second columns of WC1. The letters L and H in this matrix denote scalar coefficients only. Set $u^\dagger=(A,-iB)$ and $w=(\bar C,i\bar D)^T$. For each flag the optimal gain in this sector, including its probability but before erasure, is
$$
 \frac1{4\sqrt2}\max_{\sigma=\pm1}|u^\dagger R_{s,\sigma}w| . \tag{1}
$$
Indeed the two half-differences of opposite signs are off-diagonal. Their upper entries are $(Z+Y)/4$ and $i(Z-Y)/4$ with $Z=L A\bar C+M B\bar D$ and $Y=J B\bar C+H A\bar D$. The upper entry for the weighted action $(+,\sigma)$ is $(1+i\sigma)(Z-i\sigma Y)/8$. Its modulus is (1) before maximization. A scalar dual dominating both opposite pairs gives the largest modulus. The two spectral projections for that pair attain it. Only the decoded corner is forwarded. Sector zero never contributes. These formulas permit a coherent measurement on the entire remaining oscillator and signal.

**Exact prescription.** Maximize the sum of (1) over flags and sectors subject only to four unit column norms. For gain sum V, success is $1/2+\eta V$. Equivalently use a pure ray with squared amplitudes summing to one as a normalized preparation and take the upper concave envelope of its optimized gain at populations $(1/4,1/4,1/4,1/4)$. The operations are homogeneous in each subnormalized flag's *probability*. At most four rays before the phase pairing are necessary. The graph of populations and gain is compact by the uniform tail bound of ZS2, using $(3+v)/(2(N+1))$ on individual rays and $(1.5+v)/(2(N+1))$ only after averaging, so its convex hull is compact. In any finite maximizing combination with more than four rays the population columns in $\mathbb R^4$ have a real dependence. Vary weights in both directions, preserving normalization and averages. The objective must have zero slope, so a ray can be eliminated at an endpoint. This argument also gives equality of the optimization and its supremum over arbitrary flag spaces.

## ZC2 · PROVED · Absolute ceiling and its equality requirements

Write $x=b_s/a_s,\ y=b_t/a_t$ and $A_*=1+x^2$. For a given sector choose an optimizing $\sigma_f$ separately for each flag. By the triangle inequality followed by Cauchy–Schwarz, the sum of moduli in (1), divided by $L>0$, is at most
$$
 \|u_1+\sigma x u_2\|+\left|y\right|\|x u_2-\sigma u_1\|
 =\sqrt{A_*+2xr}+|y|\sqrt{A_*-2xr},\quad
 r=\Re\sum_f \overline{u_{1f}}\sigma_f u_{2f}. \tag{2}
$$
Here the two columns of u have norm one and $|r|\le1$. Maximizing the last expression over r gives the quantum score of ZS2 in these units. In detail, for nonzero x the maximizing r is
$$
 r_*=\operatorname{clip}_{[-1,1]}
 \frac{(1+x^2)(1-y^2)}{2x(1+y^2)} .
$$
This follows by equating the derivative to zero and checking the endpoints, also for $y=0$. For $x=0$ use the constant expression. In the interior the maximum squared is $2(1+x^2)(1+y^2)$. At a boundary it is the square of $|1+\sigma x|+|y|\,|x-\sigma|$ at $\sigma=r_*$. These give [WC1](../phase-025-coherent-record/CHARGED.md) by expansion, with $q_{s,4}$ equal to $L/(4\sqrt2)$ times this maximum of (2). For one block in isolation equality is possible with all four moduli one. Take $u_1=1$, choose the phase of $u_2$ for the required real part and choose the two phases of w to align the terms, then perform the phase pairing of ZC1. Common phase choices across blocks are the issue.

**Rigidity.** For any finite nonzero displacement, sufficiently large s have $x>y>1$ and $r_*=-1$ by the quadratic growth of both ratios. Suppose a common ensemble attained the quantum sum. In any such block equality in (2) forces $u_{2f}=-\sigma_f u_{1f}$ on all flags by the norm of $u_1+\sigma u_2$. Cauchy–Schwarz forces $|w_{1f}|=|w_{2f}|=|u_{1f}|$, because the two column magnitudes being compared are $(x-1)|u_{1f}|$ and $(x+1)|u_{1f}|$. Alignment then forces $w_{2f}=\sigma_f w_{1f}$, since the two row coefficients are $1-x$ and $-\sigma_f y(x+1)$. Thus in *every* block the common law would give exactly
$$
 G(x,y)=|1-xy|+|x+y| \tag{3}
$$
in the same units. These signs are physically obtainable, for instance $u=(1,1)^T$, $w=(1,-1)^T$ before pairing. Equal moduli and the opposite phase pattern are forced by saturation, not imposed on the classical optimization.

## ZC3 · PROVED · Strict advantage for every nonzero finite step

For $xy\ne0$, (3) requires that (2) attain its maximum at an endpoint and that the two real terms there align. When neither magnitude is one, the maximizing endpoint, if any, is $\sigma=\operatorname{sign}(x(1-y^2))$. Alignment of $1+\sigma x$ and $y(\sigma-x)$ requires $\sigma y(1-x^2)\ge0$. Hence opposite signs of $x(1-x^2)$ and $y(1-y^2)$ imply strict loss. If one magnitude is one and both entries nonzero, the optimum is strictly interior. Another sufficient condition for an interior optimum is $0<|x|,|y|<1$ and
$$
 |x|+|y|>1-|xy| .
$$
Indeed this says $\arctan|x|+\arctan|y|>\pi/4$, giving the strict interior inequality in (2). All these tests follow directly from the two entries in (3), which are maximized by choosing one of the two real signs.

Here is a complete choice of a conflicting block. Put $u_n=((n-v)^2-n)/(\sqrt2\,v)$, $v=h^2/2>0$, so $(x,y)=(u_s,u_{s-1})$.

- If $0<v<2-\sqrt2$, then $u_1<-1$, $u_2>0$, $u_3>1$. The last two inequalities follow from $K_2=2/v-4+v$ and $K_3=6/v-6+v$ decreasing on this range. Use $s=2$ if $u_2\ge1$ and $s=3$ otherwise.
- If $2-\sqrt2\le v<1$, use $s=1$. Here $0<u_0<1$ and $-1\le u_1<0$.
- If $1\le v\le1.7$, use $s=2$. Then $1/5<|u_1|<1$ and $1/\sqrt2\le|u_2|<1$, since $K_2=-1-(v-1)(2-v)/v$. These two lower bounds already give the strict angle test.
- If $1.7\le v\le2$, use $s=3$. The same bounds for $u_2$ hold, and $6/v-6+v$ decreases from below $-0.7$ to $-1$, giving $1/5<|u_3|<1$.
- If $v\ge2$, put $t=\lfloor v\rfloor$, $\delta=v-t$ and $s=t+1$. Then $\sqrt2 u_t=-1+\delta(1+\delta)/v$ lies in $[-1,-1/3)$ because $\delta(1+\delta)/(2+\delta)<2/3$. Also $\sqrt2 u_s=-1-\delta(1-\delta)/v$ lies in $[-9/8,-1]$. Apply the same angle test.

Thus no optimizing ensemble can saturate every block. Compact attainment from ZC1 makes the inequality strict even against a supremum of filtered strategies. At zero step, complete erasure or complete loss of even–odd source coherence both sides give chance. At any positive common visibility of the type in ZS3 and positive retention the strict ordering persists. The large-s argument is qualitative. [The finite-sector certificate](CERTIFICATE.md) prices the gap without relying on a remote tail.

## ZC4 · PROVED · Converging optimization, including changes of source

For any fixed pure ladder and prescribed populations w of ZS2, apply the same phase pairing to an arbitrary scalar array of pure preparation coefficients on the allowed pairs $(i,j)$. Keep only the mean squared moduli constraint. For each normalized ray, the sector readout is the finite four-action variational problem [DA1](../phase-024-delayed-axis/DECISION.md), using amplitudes $\sum_i c_{ij} f_{s-j,i}$ for Q and phases $i_{\rm c}^{s-j-i}$ inside this sum for P. Take the concave envelope as in ZC1. This gives the exact classical optimum at w, even when a surviving standard contains levels beyond 1. Maximizing over arrays w with the given row and antidiagonal sums gives the optimum for a fixed source. Allowing the antidiagonal sums to vary over the specified budget gives the optimum when the source can be redesigned. ZS2 gives the coherent counterpart. In particular one must not upper bound the freely redesigned classical class by the uniform-source result.

**Constructive convergence.** Let m be the number of allowed pairs. Grid the squared moduli on the simplex in multiples of $1/N$ and grid the phases by N equally spaced angles. For the classical side maximize the average truncated pure-ray score by linear programming in the weights, keeping the exact mean constraints, including any variable w. Every point can be randomized to vertices of its grid cell preserving mean squared moduli exactly. Intersect the simplex with the componentwise floor and ceiling box. At most one coordinate at a vertex can be away from a bound and the normalization forces that last coordinate onto the grid. Rounding each phase adds at most $\pi/N$ to the Euclidean vector error and rounding squared moduli adds at most $\sqrt{m/N}$ by the square-root inequality. Pure-state trace distance is at most that combined error, so the optimized success changes by at most that amount. Conversely every feasible grid mixture, paired as in ZC1, is attainable. Guess on overflow and add the ZS2 tail bound times retention for a valid upper endpoint. Finite block scores can be enclosed to arbitrarily small error, e.g. by finite-dimensional semidefinite feasibility with strict primal and dual approximants. The same convergence argument for the coherent value uses a mesh in the population polytope with feasible points and the norm bound on (2) of ZS2. For example use barycentric grids on its finitely many vertices. This distinguishes the exact optimization prescription from the two certified numerical comparisons. No global numerical ranking over all redesigned ladders is inferred from two sources.
