# A ceiling for every encoding into eight bright messages

## Record check

13 December 2026. The [design](DESIGN.md) fixes the trigger of 034-25. Checked [routes through 034-26](../../05-meta-and-planning/ROUTES-INDEX.md), [brief](../../01-context/RESEARCH-BRIEF.md), plan, status, ledger, [QL1–4](../phase-032-three-packets/CONVERSE.md), [SD1–3](../phase-033-single-shot/DUAL.md), [RCH1](../phase-034-full-record/CHANNEL.md) and the [phase search](bibliography/PRIORITY.md). Project searches included compression, grouping, alphabet, cardinality, subset, pricing, dual, trace bounds and facility location. QL3 controls an inverse diameter by a second moment. Here the positivity constraints restrict each individual bright dual, and the compression restricts how often different duals may be used.

**CITED.** Additional web searches on this date used “linear programming relaxation k-median client dual alpha beta facility opening primal dual Jain Vazirani cardinality prices” and “double description method clipping simple polytope vertex enumeration hyperplane adjacency Fukuda Prodon”. See [Shmoys, Swamy and Levi, extended abstract, PDF p. 8, §5](https://people.orie.cornell.edu/shmoys/pdf/faclwsic.pdf) for a cardinality price in a facility problem and [Fukuda, 2013 lecture notes, chapter 9, PDF p. 31, Fig. 9.1 and adjacent pairs](https://people.inf.ethz.ch/fukudak/lect/pclect/notes2013/ch5-14.pdf#page=31) for incremental half-space intersection. Read these passages, with Jain–Vazirani and Fukuda–Prodon as further bibliographic leads only. The Irvine PDF link for the former was inaccessible through the search interface. The priced maximum and incremental method have antecedents. No metric approximation theorem is used. The [phase review](bibliography/PRIORITY.md) covers the operator, geometric and information comparisons. No new hardware is proposed. A dedicated novelty and forward-citation search for the particular combination is outstanding.

## PL1 · PROVED · Eliminate rejection before bounding the trace

Work on [QM1](../phase-032-three-packets/MARGINALS.md)'s entire mixed-state domain, single LF4 report, both requests, the same encoder for each. Take the nine coordinates
$$
 (d,b_T,r_T,t_T,b_X,r_X,t_X,r,t)
$$
of the Hermitian $d|f\rangle\langle f|+S D(v)S^\dagger$ in [QN1](../phase-032-three-packets/NINE.md), where d is its trace, v comprises the other eight entries and $S=(f,g_T,g_X)$. Use the right-linear inner product and the bounded compressed effects in those sources. Write $R_i$ for a row acting on these coordinates, $i=1,\ldots,8625$ for bright effects and Q for rejection. The sum of all rows is the trace functional.

With fewer than nine labels or dependent effects, positive visibility is impossible by QM2 and SD1. Otherwise, for **nine labels** let $D_j^\star$ denote the trace-one dual of each grouped bright effect, $j=1,\ldots,8$. Its rejection probability as a signed operator is zero. Eliminate $b_X$ using $Q_4\ne0$ (indices start at zero). This replaces any row R by
$$
 \bar R=(R_k-R_4Q_k/Q_4)_{k=0,1,2,3,5,6,7,8} .
$$
Write $\bar R_i=(p_i,x_i^t)$, $x_i\in\mathbb R^7$, and $(1,y_j)$ for the remaining coordinates of $D_j^\star$. The auxiliary $p_i$ need not be probabilities. If $s_{ij}$ is the stochastic assignment, the matrix with rows $\sum_i s_{ij}\bar R_i$ has inverse with columns $(1,y_j)$. Multiplication in the opposite order gives
$$
 \sum_{i,j}s_{ij}y_jx_i^t=I_7,\qquad
 \sum_{i,j}s_{ij}p_i y_j=0 .
$$

For a target row R normalized by its mixed-state density, SD1 bounds the cost by C only if
$$
 -\bar R_{1:7} y_j\le C-1+\bar R_0 .
$$
Use all three axes E, T and X, since positive momentum is an invertible relabeling of E. Any finite selection of these closed half-spaces gives an outer set P for every bright $y_j$. For any real $7\times7$ matrix L, seven-vector b and scalar prices $d_i$, define $a_i=Lx_i+b p_i$. Necessarily
$$
 \boxed{\quad \operatorname{tr}L
 \ \le\ \sum_i d_i + 8\sup_{y\in P}\sum_i [a_i^t y-d_i]_+ .\quad}
$$
Indeed the trace is exactly $\sum s_{ij} a_i^t y_j$. Subtract the prices using the row sums of s, then use $s_{ij}z\le[z]_+$ for $0\le s_{ij}\le1$. No deterministic reduction is assumed. The 8 counts available messages, independently of the number of bright cells contributing to each. The converse relaxes the requirement that every maximizing vector be part of a single inverse. In particular, passing the inequality need not be sufficient.

## PL2 · NUMERICAL · A uniform positive gap at cost 12.125

For the specified nominal physical measurement, **every** admissible nine-label compression has joint cost for the two requests above $97/8=12.125$. Its largest common visibility is below $8/97\approx0.08247423$. This still allows .08. The proof concerns the smaller of the two pairwise visibilities with the same encoder. It does not require the two output kernels to be identical.

### Reproduction

Run `python3 -I -S -B -W error checks/lower.py` from the phase directory. The [driver](checks/lower.py) includes the fixed prices, matrix and directions, regenerates the raw cells, checks the digest of the [integer verifier](checks/bound.c), compiles it privately with `/usr/bin/cc -O3 -std=c11` and passes only decimal integers. Python 3.9.6, system compiler with signed 128-bit integers, no external libraries or source packages. Both local programs were reviewed. Isolated replay took about ten seconds. The [receipt](experiments/lower.txt) gives
$$
 \sum d_i=.824087126553,\qquad
 \operatorname{tr}L=1.000000001,\qquad
 \text{right side including errors}<.9997358254.
$$

**Choice after inspection.** The following searches selected data only, without proving optima. An exploratory weighted trace test let each raw label choose its best feasible vector. Even a tuned matrix gave about 1.29 at cost 12.5 with trace normalized to one. A diagonal test on seven slopes with weights $.7,.3,.3,.3,.3,1,1$ and eight vectors gave a score about 1.16 times the required trace. Repeatedly assign cells to highest scores and update each vector by linear optimization on the restricted polytope. With a general matrix, subtract a multiple of the resulting centered moment residual, maintaining trace one. This reduced the observed ratio to about 1.01 on reduced direction sets. Neither these local maxima nor a failure to find a better encoder bound the true optimum.

For the priced inequality at 12.5, initialize prices proportional to the norm of $a_i$. Alternate active positive subsets with a linear support maximization for y. Update the matrix and prices by approximate subgradients from high-scoring vectors, averaging the last 300 iterates of 800 steps (exploratory C++ binary64, Mersenne Twister seed 101, direction subsampling). Checking the full sampled directions still found about 1.021. An additional scalar price enforcing the diagonal inverse equation on each candidate separately still gave values above 1.02. These tests failed to exclude .08. To retain a weaker converse, fix the displayed witness data, clip the worst current vertex by a maximally violated target inequality, and repeat. Early trials with 60 and 115 cuts gave about 1.114 and 1.048 at 12.5. Testing smaller costs 12, 12.1, 12.12, 12.125 and 12.13 led to the retained 205 cuts at 12.125 with a safe rounding margin. The exact test below starts afresh with those fixed data.

### Matrix and row errors

The stored matrix entries are in units of $10^{-12}$. The first seven rows are $L^t$, the last is $b^t$. The prices have the same scale. All these choices are exact integers in those units. The raw synthesis and order are those of [RU2](../phase-034-full-record/UPPER.md), including complementary rejection. By QN2 and flooring, the full one-norm error of each response column is below $2.1\cdot10^{-9}$. The computed $Q_4>.56$ and $\max|Q_j|<.62$, so each ratio $Q_k/Q_4$ errs by less than $10^{-8}$. The computed fourth column has absolute sum below two. Each reduced column therefore errs by less than $3\cdot10^{-8}$ in one-norm. The matrix entrywise absolute sum is below three. Rounding every score component to the nearest $10^{-12}$ gives a total error below
$$
 3(3\cdot10^{-8})+8625\cdot7\cdot5\cdot10^{-13}<2\cdot10^{-7}.
$$
On the box $|y_j|\le10$ in each scalar coordinate the change in one positive-part sum is below $4\cdot10^{-6}$ with slack, by the Lipschitz property.

### Directions and outward rounding

Rows use [SD3](../phase-033-single-shot/DUAL.md) with the Fourier signs and endpoint closure of [ST1–3](../phase-033-single-shot/TAILS.md). The zero-based indices in the driver select 107 spectral, 73 finite temporal, nine limiting temporal and 16 finite spatial rows. The grids are
- $u=.05+i/2048$ starting at index zero,
- $s=(i-4097-10240)/32$ for time and $(i-26830-10240)/32$ for position,
- $z=\exp(i\pi(i-24782)/1024)$ in ST3's temporal limit, using $p(l)+zp(h)$.

For finite Fourier points omit the common normalization and the phase of the left endpoint. Recompute the three native amplitudes on 400 panels of degree 20 by the equispaced rule in [SVC1](../phase-033-single-shot/CERTIFICATE.md). The largest absolute argument s is 320. On each radius .018 disk the extra exponential costs at most $\exp(320\cdot.018)<318$. Envelope and template phase bounds 4 and 6 there leave the common $10^7$ majorant valid. The integrated interpolation error is below $5\cdot10^{-14}$ per amplitude as in SVC1. At scale $10^{32}$, native node errors are below four units. The initial phase and the Fourier step errors including the degree 56 series and argument reduction are below $10^5$ units by the same bounds. Accumulating at most 8000 complex products with factor modulus at most $1+10^{-27}$ and floor errors below two units costs below $10^{-21}$ in each phasor. With absolute weight sum below 2000, prefactors below four and at most 8001 weight floors the total amplitude error is below $2\cdot10^{-13}$ per complex component. Spectral and limiting rows use only endpoint or point evaluations with smaller errors.

For a computed amplitude triple w the checked norm exceeds $10^{-5}$. Write $U=G_{02}$, $W=G_{12}$ in QN1 notation. The denominator before normalization is
$$
 wG^{-1}w^\dagger=|w_0|^2+|w_1|^2+
 \frac{|w_2-w_0U-w_1 W|^2}{1-|U|^2-|W|^2}.
$$
The mixed-state mass is one third of this expression. The relative amplitude error is below $3.5\cdot10^{-8}$. Each coordinate of R is three times a quotient of quadratic forms with numerator matrix norm below 1.01 by QN1. In units of the computed squared norm both quadratic forms move by less than $7.2\cdot10^{-8}$ by expanding the difference and allowing $10^{-10}$ matrix error from the overlaps and the inverse Gram. The denominator exceeds .99 in these units. Thus each normalized row coordinate moves by less than $6\cdot10^{-7}$ and each reduced one by less than $1.4\cdot10^{-6}$, including the Q ratios.

Scale each of the seven coefficients $-\bar R_k/(11.125+\bar R_0)$ by 30000. The computed denominator exceeds 11, and the reduced numerator magnitude is below seven by the matrix bounds. Hence each scaled coefficient errs by less than .01 before rounding to the nearest integer. Even increasing the true tested cost by $10^{-6}$ preserves this .01 allowance. Use right side 30040, since $7\cdot10\cdot(.5+.01)<40$. These inequalities therefore include the true feasible points **within** the initial box. To justify that box without assuming a bound on the inverse, note that the exact inequalities contain zero strictly. A feasible point outside the box would yield a feasible point on its boundary by scaling toward zero. The clipped polytope is strictly inside the box by the next test. Thus no such point exists. The slack in cost gives the strict ceiling also for the supremum over codes.

### Exact clipping and score evaluation

Begin with the 128 vertices of $[-10,10]^7$. The integer verifier intersects sequentially with the 205 enlarged half-spaces. Every new plane is checked to miss every old vertex. A simple polytope then stays simple. Retain the inside vertices and intersect each crossing edge with the plane. These are all new vertices since an interior point of an old face of dimension at least two cannot be isolated by a single section. Each new vertex inherits six old facets and acquires the cutting facet. It stays adjacent to the inside endpoint. The remaining edges in the new facet each fix five of the six old facets along with the new one. Pair the equal sorted five-element lists, checking exactly two incidences. This inductive construction maintains all adjacencies. The hash table uses the full keys for equality. Across all cuts 736523 vertices are formed including the initial ones, 259276 survive. Every surviving vertex is strictly inside the initial box.

Coordinates are homogeneous signed minors of the seven active rows with their negated intercepts appended. The determinant recurrence expands in the last row on increasing column subsets. The plane coefficient magnitudes are at most 12000 and intercept magnitudes at most 30100. Even the determinant sign test is bounded by $8!\,12000^7\,30100$, and a coordinate numerator times $10^5$ by $10^5\,7!\,12000^6\,30100$. Both are below $2^{127}-1$. The score test truncates coordinates toward zero at $10^{-5}$, using signed 64-bit products and sums. The checked joint absolute sum of all integer scores and prices is below $8\cdot10^{12}$, so multiplying by at most $10^6$ is safe. Array and hash bounds are checked before use.

A convex function on this bounded polytope is at most its largest vertex value by convex combination. The largest truncated positive-part sum is $.02194748739337396$. Add $10^{-5}\cdot .459995451156$ for coordinate truncation using the total absolute score sum, and $4\cdot10^{-6}$ for physical score errors, before multiplying by eight and adding the price sum. The resulting upper bound contradicts PL1.

## PL3 · PROVED · Two error conventions

Assume the full linear raw POVM may change by .0005 TV on every state, with no further microscopic restrictions on this perturbation. Both following perturbations are admissible as effective measurements, preserve all labels and involve no change to the intended target. Calibration can reveal the new map exactly.

- **Encoder chosen after calibration.** Replace the raw distribution by its distribution at $I/3$ with probability $\delta=.00075$. By contraction, the TV change is at most $\delta\sup_\rho\|\rho-I/3\|_1/2=2\delta/3$. Any successful code for this law at positive visibility gives its nominal version at visibility divided by $1-\delta$, by linearity and evaluation at the fixed point $I/3$. Thus the worst calibrated ceiling even after redesign is below $.99925\cdot8/97$.
- **Encoder fixed before drift.** Pick a worst nominal dual and a rank-one target projector P in the closure where the common cost C is attained. If the code fails informational completeness there is nothing to show. Otherwise mix the identity prechannel with probability $\delta=.0005$ of the measure-and-prepare channel
$$
 \mathcal R(X)=\operatorname{tr}((I-P)X)P+\operatorname{tr}(PX)\sigma ,
$$
where $\sigma$ is a state supported on the orthogonal complement. The raw law changes by at most $\delta$ by convex mixing. This prechannel is invertible as a linear map after mixing because $\delta<1/2$ and the channel contracts trace norm on Hermitian inputs. The perturbed dual maps to the nominal dual under the mixture. If t and $t'$ denote their nominal and perturbed expectations on P respectively, then $t=(1-2\delta)t'+\delta$ by unit trace. The new cost at the same projector is $1-3t'=(C+\delta)/(1-2\delta)$. Thus the guaranteed visibility with this order of choices is below $.999/12.1255$. The decoder may adapt to the drift.

These are distinct upper bounds. They do not prove distinct optima, and neither excludes the requested .08. A bound only on a previous grouping's calibration would change the perturbation class.
