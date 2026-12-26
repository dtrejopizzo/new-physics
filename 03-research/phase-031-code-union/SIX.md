# Six reports with the rejection unchanged

## Record check

13 December 2026. Read the [entry](../../README.md), [rules](../../GUIDELINES.md), [brief](../../01-context/RESEARCH-BRIEF.md), [status](../../05-meta-and-planning/02-STATUS.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [routes through 030-27](../../05-meta-and-planning/ROUTES-INDEX.md), [design](DESIGN.md), [030 decision](../phase-030-local-readout/FINAL-MEMO.md), [LF1–4](../phase-030-local-readout/FILTER.md), [LR1–5](../phase-030-local-readout/REPORTS.md) and [NP5](../phase-029-finite-collection/PASSIVE.md). Project and context searches included union of subspaces, prior information, pure-state tomography, informational completeness, coarse graining and restricted kernels. The extra bright bins reopen 030-27.

**CITED.** Searches on arXiv, APS and journal and institutional web indices included constrained tomography, stability, unions of subspaces, prior information, POVM outcome compression and perturbations. [Heinosaari, Mazzarella and Wolf, v3 p. 4 Proposition 2](../../00-references/local-readout/1109.5478v3.pdf) give the difference-kernel criterion. Compare the bi-Lipschitz condition in [Blumensath, v2 pp. 3–4](../../00-references/local-readout/0911.3514v2.pdf) for a union of **linear** spaces. The sign restrictions on populations matter here. [Coarse-grained tomography](https://doi.org/10.1103/PhysRevResearch.7.023224) surfaced at indexed abstract level for a different POVM design objective. See [prior comparisons](../phase-030-local-readout/bibliography/PRIORITY.md) and the [phase search](bibliography/) for related work. This construction changes the count assignment only. No new hardware, patent or priority claim. An exhaustive citing-paper search for this particular constrained partition problem remains open.

## UW1 · PROVED · Two inverses suffice on the union

Use the [LR2 coordinates](../phase-030-local-readout/REPORTS.md) for differences from $F=|f\rangle\langle f|$, linear on the right. Write a real six-vector in order
$$
 v=(b_T,\Re c_T,\Im c_T,b_X,\Re c_X,\Im c_X).
$$
The associated traceless operator H is the **sum** of the two changes. A cross-code subtraction has opposite population signs, and a same-code difference has at least one population zero. Conversely any vector with strictly opposite populations is proportional to a cross-code difference, up to reversing the order. Scale both changes by a common sufficiently small positive factor after orienting each population positively. The two coefficient matrices in LR2 then have positive determinants by their linear population terms. Hence the closed direction test includes the entire cone $b_T b_X\le0$ by continuity. Linear independence follows from LR5.

Let $c=(c_T,c_X)$ and $P=I-F$. The coherence part of H is the cross term between f and $P(c_Tg_T+c_Xg_X)$. Its half trace norm is the norm of that projected vector. The overlaps satisfy $m_T=0$, $|m_X|<.004$, $|\langle g_T,g_X\rangle|<.001$ by UW3. Thus
$$
 .99949\|c\|_2-|b_T|-|b_X|
 \le \tfrac12\|H(v)\|_1
 \le N(v)=\sqrt{1.001}\|c\|_2+|b_T|+|b_X|.
$$
Here each population direction is a difference of pure states, and the lower squared coherence factor is at least $1-.001-.004^2$.

Let B have six zero-sum response columns and six report rows. A finite inverse forces rank five and a kernel line with populations of the same strict sign. Indeed a nullspace of dimension at least two meets $b_T=0$ nontrivially. In the allowed rank-five case, invert B separately on the two hyperplanes $b_T=0$ and $b_X=0$. For a fixed output increment, every cone preimage lies between these two inverses on the affine line of solutions. By convexity it suffices to bound N at both ends. Each zero-sum output of unit total variation is a convex combination of report differences $e_i-e_j$ by matching positive and negative masses. Testing the 15 pairs up to sign on each hyperplane therefore suffices. The same argument with the true half trace norm gives an exact maximum.

## UW2 · Definition · Balancing the bright cells

Keep the entire [LF4](../phase-030-local-readout/FILTER.md) instrument and every failure rule. The internal signal record on acceptance is one of the 8625 setting and terminal block cells of LR1. Average over the independent reference conditional on successful collection. Denote the response with all these cells and one rejection by R. A six-report rule in this memo applies an arbitrary fixed stochastic map to the bright cells, leaving rejection alone. Dependence on the independent reference count is included by averaging. This excludes transferring any rejected event to the bright alphabet.

The [program](checks/six.py) defines a deterministic table. Each cell with target mass p and terminal template ratios $z_T,z_X$ has its two triples of computed responses
$$
 \frac{s\pi_n p}{2}
 \left(|z_i|^2-1,\ 2\Re(z_i-m_i),\ -2\Im(z_i-m_i)\right),
 \qquad i=T,X ,
$$
using the LR1 normalization, stored target squared norm s, length probability $\pi_n$ and fair starting matching. Take the floor of each component times $10^{16}$ to form the integer row r. Order by start, length and position, all increasing. Freeze two directions
$$
 h=(1,-.1468,.0149,-1.098,-.0621,-.0602),\qquad
 w=10^{-7}(1468,-1463696,587008,1613,707622,10^7).
$$
The first contrasts populations while suppressing the rejection difference. The second approximately cancels the aligned leakage response by using the tiny rejection coherences.

1. Start two groups according to $r h\ge0$ or its complement. Reduce the squared norm of the first group's summed vectors $(r_2,r_3,r_5,\lfloor r w\rfloor)$ in one-based indexing, greedily flipping cells in order of decreasing vector norm. Require $|rh|$ at most .09 times the maximum absolute component of that vector. Then reduce the absolute sum of $rw$ in that group in decreasing order of $|rw|$, allowing flips only for $|rh|<.2|rw|$.
2. Subdivide the first group by the largest of $(r_2,r_3,-r_2-r_3)$, the other by $r_5\ge0$ versus negative. Within each group reduce the sum of squares of the bin totals of $rw$ in one pass by decreasing $|rw|$. Try moving a positive entry to the smallest total, a negative entry to the largest. All reductions require strict improvement, with first-index ties and stable sorting.

The choice is **post-inspection**. A four-score split with greedy balancing of one near-kernel direction first gave a loose inverse around 43000. Reweighted least squares and coordinatewise absolute-deviation minimization on the raw population contrast suggested h. Using that contrast without balancing the aggregate coherence terms still gave about 30000. The two-stage balancing and a scan over the allowed flip threshold improved this. Choosing the hidden coherence parallel to the rejection coherence instead of using only the imaginary translation coordinate reduced the final estimate further. The exploratory figures are search diagnostics. No optimal partition is asserted.

Store 25875 bits at three bits per bright cell. No additional coin, coherent layer, interaction, code label or output port is needed for the table. As in LF4, the controller must supply the length and start, the counters the fired block. At $T=100$ ps the 26 layers take at most 13 ps. Routing, synchronization, storage and lookup with final reporting must fit the shared 300 ps allowance after flight. The exact setting weights and ideal controls are those of LF4. Only the lookup itself is an integer operation at deployment.

## UW3 · NUMERICAL · A narrow interval for the best six-report inverse

**Result.** Every six-report rule of UW2 with finite trace-distance to TV coefficient has $K>22200$. The deterministic table achieves $K<22330$, within .59 percent of the optimum in that class. The rejection effect on the whole incident space is unchanged, including its ideal quarter guarantee and aligned rejection below .000029. The result excludes both 7 and 14 as inverse coefficients for these six reports.

**Upper bound.** Run the reviewed standalone program from this directory.

    python3 -I -S -B -W error checks/six.py

The [receipt](experiments/six.txt) gives bin sizes 1306, 982, 2004, 2384 and 1949. Normalize the computed kernel by its last entry. It is approximately
$$
 (.00014684739,-.14636959451,.05870079809,.00016126595,.07076220632,1).
$$
All calculations use exact fractions after the fixed-point templates. Complement the five rows to obtain the rejection response. Deleting the last column, the computed inverse on zero-sum reports has TV to coordinate $\ell^1$ norm below 24 by the same pair test as UW1. The continuum column errors are at most $E=10^{-9}$ in TV, as justified below. Since $24E<1$ the perturbed five-column map is invertible. Holding the last coordinate at one, the kernel changes in $\ell^1$ by at most $24E\cdot1.3/(1-24E)<4\cdot10^{-8}$ using its computed norm. Thus both populations remain strictly positive. The two population-deleted inverses give computed $N(v)\le22325\,\mathrm{TV}$ on the cone by UW1. Since $\|v\|_1\le2N(v)$, the continuum inverse costs at most $(1/22325-2E)^{-1}<22330$.

**Lower bound.** Use any finite-inverse rule, with kernel u oriented so its populations $\alpha,\beta$ are positive and its coherence pair has Euclidean norm one. Such a normalization exists because the population increments in the rejection row q are both positive. The program checks
$$
 \min(q_1,q_4)>.56359,\quad q_1+1.098q_4>1.23758,\quad
 \|(q_2,q_3,q_5,q_6)\|_2<.00017911,\quad
 \mathrm{TV}(R h)<.3107 .
$$
Here TV of a signed vector is half its $\ell^1$ norm. The last check includes all bright cells before grouping, with the rejection by complement. Any stochastic processing contracts this norm. From $qu=0$,
$$
 \alpha+\beta< b=.00017911/.56359,\qquad
 \min(\alpha,\beta/1.098)<a=.00017911/1.23758 .
$$
If the first term in the minimum wins use $v=u-\alpha h$, otherwise use $v=u+(\beta/1.098)h$. It lies on a population face, so is an admissible limiting direction. Since $N(h)<2.31$, the input half trace norm exceeds $.99949-b-2.31a$ while the output TV is below $.3107a$. The ratio exceeds 22200. This argument uses the small coherence of the specific flag and the weak raw population contrast together. It need not hold for another incident measurement with the same aligned rejection.

**Continuum check.** Use the identical NP5 nodes, weights, 56-term exponential recurrence and open-chain propagation as LF1. The synthesis vector is the original fixed numerical vector t. All rotations, $p_i$ and lookup entries use t, including when estimating errors for the exact aligned vector $Cf$. No layer is retuned to the latter.

For a sharper integration estimate use disks of radius .018 about each real u in the band. By concavity the product $(u-.018)(8-u-.018)$ is at least $.032\cdot7.932$. Thus the analytic velocity modulus exceeds .503. The square root of energy has modulus above .178. As in NP5 the launch integrand has flux and cosine prefactor of modulus below one and phase imaginary part bounded by
$$
 .018(32+384/.503+16/.178)<16 .
$$
The two overlap integrals, including the extra phase $-32\sqrt u-2\pi u$ for the alternative pair, also have integrand modulus below $10^7$. NP5's nodal product and Cauchy estimate therefore give $2\cdot10^7(20!/20^{21})(5/18)^{21}<5\cdot10^{-14}$ per integral. The NP5 arithmetic error below $10^{-14}$ and contraction of the sine propagation leave vector errors below $2\cdot10^{-12}$, including the transform arithmetic (769 times the $10^9\cdot10^{-32}$ entry bound per matrix, plus final integer floors). The exact delay overlap vanishes by the cosine square integral. The other two calculated moduli are below .003999 and .00099, respectively, so UW1's true bounds follow.

For each fixed setting, sums over cells of absolute changes in bilinear matrix elements are bounded by Cauchy–Schwarz on the two projected vectors after telescoping, below $5\cdot10^{-12}$ before the reference and $1.1\cdot10^{-11}$ including it. The LR4 weighted ratio error is below $10^{-37}$. Taking LR2 triples, including overlap errors, costs below $10^{-10}$ in each column's bright $\ell^1$ norm. The 8625 integer floors add less than $10^{-12}$. Complementation then costs below E in TV including rejection. This estimate works before any grouping, even for nearly tied template rows.

## UW4 · PROVED · An error of less than .000300 in classical assignment can destroy identification

Assume the calibrated nominal LF4 raw record and arbitrary fixed stochastic processing of its accepted cells. The [seven-report check](experiments/seven.txt) in [US3](SEVEN.md) implies
$$
 \mathrm{TV}(Rv)\ge .1506\,\|H(v)\|_1/2
$$
by data processing, since those reports are also formed from this record. The following adversary preserves Q **exactly**. Suppose first that the six-report inverse is finite, with u as in UW3. In h change the fourth entry to $-\lambda$ so $qh'=0$ exactly. The printed q with UW3 errors gives $|qh|<.000052$, hence $|\lambda-1.098|<.0001$. We have
$$
 \mathrm{TV}(Rh')<.3108,\quad N(h')<2.31,\quad
 \min(\alpha,\beta/\lambda)<.000145 .
$$
The last inequality follows by replacing $1.23758$ by $1.23748$ in UW3. Choose $v=u-.000145 h'$ or $u+.000145 h'$ according to the smaller ratio. Now the two populations have **strictly opposite** signs. The input half trace norm exceeds $.99949-b-.000145\cdot2.31>.9988$. Both Rv and the six-report difference Bv vanish on the rejection coordinate, with
$$
 D=\mathrm{TV}(Rv)>.1506\cdot .9988,\qquad
 d=\mathrm{TV}(Bv)<.000145\cdot .3108 .
$$
For $d>0$ define a replacement rule on the raw bright cells. Send cells with positive Rv to the distribution $(Bv)_-/d$ and those with negative Rv to $(Bv)_+/d$, using the nonnegative negative and positive parts. Zero cells may go to any bright report. The replacement maps Rv to $-D Bv/d$. Mix it into the original processor with probability $d/(D+d)<.000300$. This produces zero increment on v. Two distinct physical states now have the same law by UW1. The change on **every** incident input is at most this mixing probability in TV, regardless of losses or internal state. The case $d=0$ already gives nonidentification.

If the original kernel already intersects the cone but only on its boundary, choose a unit-coherence null direction there. Indeed a direction with just one population zero and no coherence cannot be null by the q row. A null direction with both populations zero also suffices. Orient any nonzero population positively. The same proof uses the smaller ratio zero, with the same bound on their sum. If a strict opposite-sign null direction exists there is already a collision. This covers all six-report processors in the specified class.

The adversary needs access to the **unmerged** bright label, independent randomness and a fixed table designed from the nominal calibration. It uses no change of the orbital circuit or foreknowledge of the input. A channel acting only on the final six labels with per-label substitution probability at most $p<1/2$ preserves at least a fraction $1-2p$ of every TV difference by the triangle inequality. The aggregate neighborhood permits the ideal real stochastic weights used here. Finite dyadic approximations with increasing precision give arbitrarily poor conditioning even if exact cancellation is unavailable on a particular grid. A fixed independently verified lookup may exclude this calibration counterexample. No particular physical drift mechanism is assumed.

**Checks and scale.** For the deterministic table the first bright probability on $f+(1-i)g/2$ after normalization is about .189049 for delay and .115058 for translation, before optional erasure, accurate within .00001. The full laws are in the receipt. Randomize the preparation, keep the same clock and lookup, and repeat with exchanged spectator labels. Even .0005 per mean leaves a difference above .072. This tests the assignment and does not validate its smallest gain. A known common replacement with independent $4/5$ retention multiplies inverse coefficients by $5/4$, giving $27750<K<27913$ for this table. The monitoring requirements refer to the earlier record.

With exact calibration a closest-law fit on the union has trace error at most twice K times empirical TV error by the triangle inequality. For instance TV error $10^{-6}$ costs below .045 before retention. The [bounded-trial bound](../phase-027-memory-witness/TEST.md) over 62 nontrivial report subsets gives failure at most $62e^{-2n\,10^{-12}}<.003$ at $n=5\cdot10^{12}$ independent incidents. This is a sufficient sample budget only. An unknown systematic TV offset contributes inside that same error term. At .0005 the ideal bound is vacuous, and the preceding recoding shows why recalibration alone need not restore identification.
