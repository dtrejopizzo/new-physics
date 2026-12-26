# How much of the cost belongs to the input pulses?

## Record check

13 December 2026. [Design and pilot](../03-research/phase-039-training-cost/DESIGN.md#cost-of-the-four-original-signed-probes), [screen](../03-research/phase-039-training-cost/bibliography/), [routes through 039-423](../05-meta-and-planning/ROUTES-INDEX.md). Reopen 039-423 with a channel pair that is hard even before choosing an analyzer, a redesigned port orientation and a full-table comparison. Use [GDT4](CROSS-TANGENTS.md), [GNS7–9](WEAK-DIRECTION.md), [GNU6–8](LATE-SIGN.md) and [FCB1](../03-research/phase-039-training-cost/LOWER.md).

**Decision.** Distinguish a common five-mode channel with optimal corrected entanglement fidelity at most .95 from scalar capture $q=.998$ followed on failure by reset to the base. Require both wrong-side probabilities below $\epsilon=.0022$. Use only the eight original signed states $(\psi\pm e_i)/\sqrt2$ after the pole, with the known inverse-pole incident preparation. No probe superpositions across launches, hidden extension of the code, environment readout or retained quantum memory between trials. Count all independent incidents. Baseline rejection has the same law in both models. Allow a stationary per-action incident-law total variation (TV) error at most .0001 in each hypothesis. The noiseless comparison is also reported. TV here permits errors in the reported words even for a perfectly specified channel. A smaller physical uncertainty family may lower the robust converse.

## GNV1 · PROVED · An optimal weak direction for the four probes

Let E have the four unit tangents as columns and remove the two phase factors i to form a real matrix V. The columns are linearly independent. Write $C=V^* V$. The smallest maximum exposure of a unit complex tangent w is
$$
 \min_{\|w\|=1}\max_i |\langle e_i,w\rangle|^2
 =\left(\max_{|u_i|\le1}u^* C^{-1}u\right)^{-1}.
$$
Indeed $u=V^*w$ gives the squared norm $u^*C^{-1}u$ before rescaling. The maximum is bounded by the entrywise absolute sum of the inverse. For this pulse the signs of $C^{-1}_{ij}$ alternate as $(-1)^{i+j}$ by GNV3, so the alternating real vector attains the bound. Normalize its inverse image to obtain w. This depends on cross terms between the two physical pairs. Each signed input has the same squared overlap x with w, below $1/9288$ because the base is orthogonal to w. This optimizes one exposure functional. It does not assert that a rank-one attenuation is the closest possible low-fidelity channel.

## GNV2 · PROVED · A hard channel pair for any single-launch readout

Put $r=.878$, $D=I-(1-r)|w\rangle\langle w|$. The alternative is scalar reset. For the null first use D and reset the defect to the base, then apply the same scalar reset. On a unit transmitted input z the two outputs are
$$
 \rho_1=q|z\rangle\langle z|+(1-q)|\psi\rangle\langle\psi|,\qquad
 \rho_0=q|Dz\rangle\langle Dz|+[1-q+q(1-r^2)x]|\psi\rangle\langle\psi|.
$$
This is one stationary pair across all inputs. The null has optimal corrected fidelity at most $[q(4+r)^2+1-q]/25$. To see this, let b denote the probability a recovery sends the pure base off the base. The coherent Kraus map contributes at most $q(3+r+\sqrt{1-b})^2$ to 25 times fidelity by triangle inequality on the vectors of corrected diagonal entries. The unconditional reset contributes $1-q$ by trace preservation and the additional reset from w contributes at most $q(1-r^2)b$. The sum is maximized at zero by differentiating. Identity recovery attains that value. It is below .95.

For every single-launch POVM the word affinity $\sum_l\sqrt{P_l Q_l}$ is at least
$$
 a=q[1-(1-r)x]+\sqrt{(1-q)[1-q+q(1-r^2)x]} .
$$
Use separate common labels for coherent and reset terms in purifications, insert the effects in their overlap and apply Cauchy–Schwarz. The lower bound decreases with x by differentiation. The pole has success probability $p_z$ and identical failure outputs, so the incident affinity is at least $1-p_z(1-a)$. This also holds when the pole flag is retained. Observing the later channel's internal reset flag is outside the model.

**Robust pair.** The word TV distance before perturbation is at most $(1-r)(\sqrt x+x)$. Expand the coherent outer-product difference in two rank-one terms using $\|Dz\|\le1$, then add half the reset mass difference. Symmetrically mix each incident word law toward the other with fraction $f=.077$. Each movement is below .0001 by GNV3. This can even be implemented by mixing the two output state laws before the POVM, as an observational perturbation relative to the prescribed hypotheses. It does not redefine the fidelity of the channel being certified. For each word the mean of its two probabilities is unchanged while the half-difference is scaled by $1-2f$. Rationalizing the difference between their mean and geometric mean shows that the affinity deficit contracts by at least the factor $(1-2f)^2$ in the sense $1-a'\le(1-2f)^2(1-a)$ for the actual input and output affinities.

## GNV3 · NUMERICAL · Millions of launches cannot be avoided

[Exact arithmetic](probe-cost.py) uses the raw Gram A to check the sign pattern and the absolute sum exceeding 4644 by downward square-root rounding. It bounds $1-a<.000000838$ and $p_z<.98$. For any adaptive classical design with a hard cap N the transcript affinity is at least $(1-b)^N$, where b may be taken as .000000838 in the clean experiment and $.98(.846)^2(.000000838)$ with the two allowed perturbations. This follows by conditioning on each shared history and padding stopped trees as in FCB1. A final binary test with both errors below $\epsilon$ requires affinity at most $2\sqrt{\epsilon(1-\epsilon)}$. The check uses $(1-b)^N\ge\exp[-Nb/(1-b)]$ with a rational exponential tail.

| Allowed incident error | Excluded caps, including endpoint |
|---|---:|
| Zero | 2,800,000 |
| .0001 TV per action | 4,000,000 |

The lower bounds apply even with arbitrary per-launch measurements on the channel output and all recorded probabilities retained. They do not apply to the ten additional basis rays of GNS6 or the shaped pairs of GNU4. In particular at the same .998 benchmark and .95 fidelity null, the **400,000** signal procedure of GNU4 with exact undisclosed bit and ideal phase has both errors below .0022 under the corresponding TV budget. Thus the restriction to these eight preparations alone imposes more than a tenfold count penalty relative to that sufficient auxiliary design. This comparison excludes calibration overhead and prices distinct state preparation capabilities. The memory, ideal scalar response and target can be held fixed. A universal cost deduced from the response alone is ruled out.

## GNV4 · NUMERICAL · A better physical trace price

Keep the weighted trace and hidden late parity of GNU6. Change the positive weight to $Z=BA$ in the nonorthogonal raw coordinates, where B is the fixed symmetric decimal matrix in the [program](probe-cost.py). It was selected after a floating search. The following direct inequalities are the certificate. Put $T=\mathrm{tr}Z$, $J=WZ$, with W the physical conjugation involution of GNU5. The Gram adjoint is $M^*=A^{-1}M^t A$ for real matrices. Strict leading minors after multiplying by A give
$$
 Z>0,\quad JJ^*<(T-2.60)Z,\quad
 JJ^*<(T-1)(.95Z-I),\qquad 12.9030<T<12.9032 .
$$
For the base amplitude norm at most .95, GNU6 now gives deficit at least $(1-.95^2)2.60/2>.1265$. Above .95 use GNU6 with $c=1$ and $5-5\sqrt{.95}>.1265$. Therefore the null mean is at most $T-.1265$ and the scalar alternative gives $.998T$. Neither inference assumes pure base preservation.

## GNV5 · NUMERICAL · Orient the two analyzers before acquiring data

The two optimal GMR4 real frames remain the same. Choose new orthonormal analyzer bases inside them, with the same uniform base column. This preserves the displacement optima. The GNS4 overlap certificate for its different orientation is not imported. Use the GNS8 dual projection in each setting, replacing $d_i$ by $Zd_i$. Within a setting the two projected amplitude vectors and the two projected phase vectors occupy orthogonal real planes. In either plane choose the first axis along the difference of its two projected vectors. The second axis carries their common perpendicular component. The following are upper bounds on the absolute first coordinates and on the common second coordinate.

| Setting and pair | First vector | Second vector | Perpendicular |
|---|---:|---:|---:|
| 1 amplitude | 2.92 | .52 | .56 |
| 2 amplitude | 12.27 | 12.49 | 1.76 |
| 1 phase | 17.71 | 18.93 | 1.67 |
| 2 phase | 17.71 | 17.89 | 1.44 |

Use the following columns in the five ports, in order of amplitude axes then phase axes,
$$
 (1,-1,1,-1,0)/2,\quad(1,-1,-1,1,0)/2,\quad
 (3,3,-2,-2,-2)/\sqrt{30},\quad (0,0,1,1,-2)/\sqrt6.
$$
They are orthonormal and centered. For first and second coordinate bounds a,h the amplitude range is at most $a+h$. In the phase plane comparisons within the last three ports cost at most $3h/\sqrt6$, and across the two groups at most $5a/\sqrt{30}+2h/\sqrt6$. The latter bound dominates the former at the listed caps, so $.913a+.817h$ suffices.

**Error check.** As in GNS8 the error on each projected vector is below .001 including downward rounding of the normalization. For approximate difference length L above three the unit difference changes by at most $.004/L$ by the normalization inequality. Its ray projection changes by at most $.002/(L-.002)$ by the sine bound. Applying these to the first coordinate and residual respectively, with outward guards, gives the displayed caps. This only encloses the design coordinates. Experimental synthesis error must enter the incident-law allowance.

For each signed group the range after midpoint centering and random parity is bounded by $\sqrt5/(2p_z)$ times its projected range. To check the two signs together let $b_i$ be the raw polynomial for the centered tangent in GDT4, $G_{00}$ its uncentered base normalization, and $D_0=1+\kappa^4/4$. Then
$$
 \frac{p_{i+}^{-1}+p_{i-}^{-1}}2=
 \frac12\left(p^{-1}+\frac{\langle D_0 b_i,D_0 b_i\rangle}{G_{00}A_{ii}}\right).
$$
This expands the incident inverse-pole norms. The signed correction has magnitude $|\langle D_0 b_i,D_0 b_0\rangle|/(G_{00}\sqrt{A_{ii}})$ for amplitudes and zero for phases, with $b_0$ the base polynomial. The mean is below 1.09 for amplitude and 1.072 for phase. This gives a total range charge below **252** versus 375 in GNU8.

## GNV6 · CONDITIONAL · Revised sufficient count

With independent launches, both settings trusted, exact late parity before the allowed incident errors, no hidden labels, known $p_z$ and uniform blank convention, allocate 320 million attempts proportionally to the sixteen range bounds and round up separately. Keep all incidents. The .0001 TV error contributes below .0252 bias. At the **12.827** cut both margins exceed .025. Hoeffding bounds either error by $\exp[-2(320000000)(.025)^2/252^2]<.0022$. Thus **320,000,016** attempts suffice for this design, improving the earlier sufficient budget by about 37.5 times. This change uses a new trace price, port orientations and pole accounting. It does not establish a laboratory speed or a minimum.

## GNV7 · PROVED · The full-table comparison for any fixed finite experiment

For a fixed calibrated menu let a denote an allowed action (probe and reader choice) and y the complete output including the late bit, whose distribution is fixed. Let $\mathcal P,\mathcal Q$ be the two compact convex sets of stationary tables $p_a(y),q_a(y)$ under the null and alternative. For this experiment impose a single common Choi matrix for all settings, the GNT2 dual upper bound on recovery for the null, the specified pole and linear probability map, and the conditional TV constraints with the bit marginal fixed. These give convex sets by linearity, compact channel sets and the trace-bounded positive dual. The scalar hypothesis is a fixed channel before observational errors. Define
$$
 \rho=\max_{p\in\mathcal P,q\in\mathcal Q}\min_a \sum_y\sqrt{p_a(y)q_a(y)}.
$$
A common table pair is essential. Optimizing an unrelated null channel for each action changes the question. The number is invariant under matched conjugation of states, channels and effects and under output permutations, and increases weakly under stochastic merging of words. It is computable by maximizing a common lower bound on the affinity sums, with nonnegative variables $h_{ay}$ satisfying $h_{ay}^2\le p_a(y)q_a(y)$, linear constraints and the Choi cones.

For $0<\rho<1$ the fixed-cap count for errors at most $\epsilon$ satisfies
$$
 \frac{\log(2\sqrt{\epsilon(1-\epsilon)})}{\log\rho}
 \ \le N_*\le\
 \left\lceil\frac{\log\epsilon}{\log\rho}\right\rceil .
$$
The left side follows by the same adaptive argument as GNV3 at a maximizing pair. For the right side apply finite-dimensional convex minimax to the affinity averaged over an action distribution. It is linear in that distribution and jointly concave in the table pair, so some fixed randomization has maximum affinity $\rho$. Include the sampled action in the observed word. For positive probabilities take a maximizing pair P,Q of the induced laws. Differentiating affinity toward any other allowed law gives $\mathbb E_{P'}\sqrt{Q/P}\le\rho$ and $\mathbb E_{Q'}\sqrt{P/Q}\le\rho$. Multiplying on independent draws and thresholding the likelihood ratio at one bounds each error by $\rho^N$. To cover zeros first mix both tables with arbitrarily little common full-support noise on the observable alphabet, retaining only positive-weight actions. The optima converge by uniform continuity. For each fixed N compactness of randomized decisions on finite transcripts gives a limiting test with the same bound. This specializes the convex testing argument in the [screen](../03-research/phase-039-training-cost/bibliography/). At $\rho=1$ a shared table defeats every test. At zero a separating one-shot design follows by the same limit.

At .0022 the continuous upper and lower counts differ by a factor below **2.59**, prior to ceiling. This is the factor for an evaluated full-table optimum. It is not the ratio of the two explicit counts above, which are separate feasible certificates. The full-table optimum has not been numerically enclosed to that precision.

**Reproduce.** Run `python3 -I -S -B 02-foundations/probe-cost.py` and compare the [receipt](probe-cost.txt). The deterministic rational calculation checks the chosen bounds and uses no optimizer. The proof for the adaptive tree, physical channels and full-table comparison requires separate mathematical review.

**OPEN.** Can primal and dual witnesses for the same fixed port table bring the physical count interval close to the full-table factor? No device observation or priority claim.
