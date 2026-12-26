# Spatial probes that constrain the information in a modular record

## Record check

12 December 2026. Read the [entry](../../README.md), [rules](../../GUIDELINES.md), [status](../../05-meta-and-planning/02-STATUS.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [routes through 020-16](../../05-meta-and-planning/ROUTES-INDEX.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [last decision](../phase-020-fixed-marginals/FINAL-MEMO.md) and [design](DESIGN.md). Searches of the record and [brief](../../01-context/RESEARCH-BRIEF.md) covered modular probes, finite calibration, sharp support, prescribed marginal laws, Zak sectors, moment bounds and discrimination cost. Reopen 020-15 by requiring one common measurement extension to additional orbitals. [MX1–MX6](../phase-020-fixed-marginals/SPATIAL.md) preserve the marginal effects on the promised code alone. The probes below use the same spatial form bounds. The reference angle, error budgets and protocols were chosen after inspection.

**CITED.** Supplementary arXiv, journal and web searches on the same date used certification of projective measurements, adaptive measurement discrimination, overlap bounds, doubly stochastic measures and extreme copulas. [Lewandowska et al., v3, pp. 17–20, Theorem 5](https://arxiv.org/pdf/2009.06776v3#page=17) consider joint strategies for certification of von Neumann measurements, also in [Scientific Reports](https://www.nature.com/articles/s41598-021-81325-1). FS5 restricts preparation to fresh incident inputs with classical adaptation. [Ghosh and Bhandari, v1, §5, Theorem 5.2](https://arxiv.org/pdf/1709.02472v1#page=10) treat singularity of extreme scalar copulas. FS6 uses a grid perturbation with finitely many matrix constraints. These are selected passages. See [phase comparisons](bibliography/) for wider searches. No claim of priority or new detector.

## FS1 · PROVED · A reference admitting an improvement on the code

Use the [AZ1 Zak convention](../phase-017-asymmetric-records/ZAK.md) in vacuum with fixed spin. Position X is multiplication on $x\psi\in L^2(\mathbb R)$ and momentum is $P=-i\hbar\partial_x$ on $H^1(\mathbb R)$. Jointly measure the phases of $\exp(2\pi iX/L)$ and $\exp(-iLP/\hbar)$ for fixed $L>0$, recording $s=X/L\bmod1$ and $\phi=LP/\hbar\bmod2\pi$. Let $\Pi$ be this spectral measure. Use two s slots, six angular bins and exactly the normalized first sines $g_i,\chi_j$ of MX1. The twelve normalized incident probe orbitals have Zak functions
$$
 \varphi_{ij}=g_i(s)\chi_j(\phi),\qquad
 \psi_{ij}(L(k+s))=\frac1{\sqrt L}\int_0^{2\pi}
       \varphi_{ij}(s,\phi)e^{ik\phi}\frac{d\phi}{2\pi}.
$$
Here $i=0,1$, $0\le j<6$ and $k\in\mathbb Z$. Let $R_{ij}$ be their disjoint support rectangles with half-open conventions partitioning the output. Their whole span has kinetic form $4\pi^2 I$ in units $\hbar^2/(2m_e L^2)$ and second position form at most $10L^2 I$. Indeed all traces at joins vanish, the weak derivatives have disjoint interiors and the angular derivative contributes 9 to the squared norm of $(s+i\partial_\phi)\varphi_{ij}$ with zero real cross term. Infinite cell tails are allowed. These spatial probes have no positive-band constraint. The temporal source cannot be inferred from them.

Write $e,d,y$ for the orthonormal frame of MX2 in x,z,y order, e along the planar h gradient. For $0<\theta\le\pi/4$ put
$$
 V_\pm(\theta)=\cos\theta\,d\pm\sin\theta\,y .
$$
In row 0 of the array take $n_{0j}$ in the order $e,-e,V_+,-V_+,V_-,-V_-$. Set $n_{1j}=-n_{0j}$. Use unit spinors $u_{ij}$ with $P_{ij}=u_{ij}u_{ij}^*=(I+n_{ij}\cdot\sigma)/2$. The encoding isometry is
$$
 W_\theta=\frac1{\sqrt6}\sum_{ij}|\varphi_{ij}\rangle\langle u_{ij}|.
$$
Use $\theta_0=\pi/6$ as the reference and keep $W=W_{\theta_0}$ throughout the calibration comparison. Suppress the argument for this reference. Orbital phases may be fixed arbitrarily at this angle. Both original continuous marginals are the scalar laws of MX1 since each row and each column is centered. Each compressed rectangle effect is $P_{ij}/6$ before dilution and loss.

**Experiment.** The common alternative is one normalized POVM M on the line with these output coordinates, tested undiluted on the probes. On the code use $W^* M W$ and scale its Pauli coefficients by $v=0.133$, leaving its scalar part unchanged. On both probes and code retain independently with probability $t\simeq0.447814485$ of MX1, including efficiency $\eta=4/5$ and thinning $t/\eta$. The rest gives one observed null. Keep exact marginal effects on the code unless explicitly relaxed. No independent setting or retained microscopic label reaches the estimator.

For the sharp reference at any angle the information at zero per incident trial is $tv^2 D_\theta$, with
$$
 D_\theta=\tfrac13\operatorname{diag}(1,2\cos^2\theta,2\sin^2\theta)
$$
in the frame $e,d,y$. Antipodal symmetry makes the inverse trace worst at zero by [RR2–RR3](../phase-019-optimal-reconstruction/RISK.md). The limiting minimax squared Bloch coefficient on the whole ball is
$$
 C_\theta=\frac{3+6/\sin^2(2\theta)}{tv^2},\qquad C_0^{\rm ref}=\frac{11}{tv^2}.
$$
At $\pi/4$ the value drops to $9/(tv^2)$. FS5 implements the changed angles by changing M at **fixed W**.

**Electronic comparison.** All these laws are reflected in y, and only the $+e$ direction contributes to the positive h mean. It has mass $1/6$. The projected rule T and reflected split of [RA1](../phase-019-optimal-reconstruction/ACTIVE.md) therefore give precisely the antipodal loads of MX3 and the price $0.415350868$ rounded, independent of angle. At this t feasibility follows directly from the [MX6 loads](../phase-020-fixed-marginals/experiments/spatial_control.txt) and pointwise positivity on the whole ball in [SA1](../phase-015-spatial-scores/ALLOCATION.md). This uses the common cap 0.42. The universal centered floor exceeds 0.370. BR2 simulates the diluted **logical** effects on temporal inputs. The probes require separate physical access to the undiluted spatial extension. Their acceptance probabilities cannot be assigned to that simulator by assumption.

## FS2 · PROVED · Six exact preparations suffice for precision

Test the six $\varphi_{0j}$. For each demand zero probability of a report in the other row and zero probability outside bin j. This uses only two marginal events. The retention is known and positive, so $M(R_{0j})$ has expectation one on $\varphi_{0j}$. A positive contraction attaining one dominates the projector onto that vector. Consequently
$$
 W^* M(R_{0j}) W\succeq P_{0j}/6 .
$$
The exact code row total is $I/2=\sum_j P_{0j}/6$. All six inequalities must be equalities. The column totals $I/6$ then give $W^*M(R_{1j})W=P_{1j}/6$. The same totals are available from the diluted marginals because $v>0$.

By positivity, every subevent of a rectangle has compressed effect on its one ray. Thus conditional sublabels are independent of the logical state given the rectangle, including after dilution. The whole experiment and its twelve-cell grouping are mutually obtainable by classical processing. This fixes all reconstruction risks for randomized procedures, even at finite sample size. Only the six pairs of row and column **bin tests on the probes** and the code totals used above are needed. The minimum number of probe preparations is open.

## FS3 · PROVED · A quantitative bound including all sublabels

Now use all twelve probes. Abbreviate a cell index by a and put
$$
 M_a=M(R_a),\qquad \epsilon_a=1-\langle\varphi_a,M_a\varphi_a\rangle,
 \qquad S=\sum_a\epsilon_a .
$$
An observed wrong row or wrong column has union probability $t\epsilon_a$ per incident probe a. The sum of the two marginal error probabilities is an upper bound on this union.

Write the undiluted code measure as $(I+p\cdot\sigma)d\mu$ using half its trace as the probability measure $\mu$. Then $|p|\le1$. On each cell put $n=n_a$. The integrated defect satisfies
$$
 B=E_\mu(1-n\cdot p)=\sum_a\operatorname{tr}[(I-P_a)W^*M_aW]\le S,
 \qquad E_\mu|p-n|^2\le2S . \tag{1}
$$
Indeed for a unit spinor orthogonal to $u_a$, the corresponding encoded unit vector is a superposition of the other eleven orbitals. The expectation of $M_a$ on that vector is at most the trace on their span. Summing these traces counts exactly S. The proof covers arbitrary singular output measures and any coherent errors on the remaining infinite-dimensional space.

Let $D=D_{\theta_0}$ and $A=D^{-2}=\operatorname{diag}(9,4,36)$. The alternative central information is $tv^2 E_\mu pp^\top$. For its worst coefficient C, the inverse trace tangent bound at D gives
$$
 tv^2 C\ \ge\ 11-\left(E_\mu p^\top A p-11\right).
$$
For a singular matrix use infinite coefficient. Set $a_n=n^\top A n$ and $b_n=(A-a_n I)n$. Since $|p|\le1$ and $a_n\ge9$,
$$
 p^\top A p-a_n\le 2(p-n)\cdot b_n+27|p-n|^2.
$$
On the e columns $(a_n,|b_n|^2)=(9,0)$, and on the other four columns the pair is $(12,192)$. With their prescribed total masses $1/3,2/3$ this gives $E_\mu a_n=11$ and $E_\mu |b_n|^2=128$. Apply Cauchy–Schwarz and (1) to obtain
$$
 \boxed{\displaystyle tv^2 C\ \ge\ 11-32\sqrt S-54 S .} \tag{2}
$$
Even incomplete knowledge of the code marginals can be handled. Under the same normalized M, visibility and independent retention, drop all marginal assumptions on the code. Then the total variation of the twelve center masses from the uniform masses is at most
$$
 \delta=\sqrt{S/2}+S/24.
$$
To see this, put $L_a=M_a^{1/2}W/\sqrt2$ and $K_a=M_a^{1/2}|\varphi_a\rangle\langle\varphi_a|W/\sqrt2$. Their squared Hilbert–Schmidt norms are $\mu(R_a)$ and $(1-\epsilon_a)/12$. Also $\sum_a\|L_a-K_a\|_{\rm HS}^2\le S/2$, by bounding the projection $WW^*$ by the projection onto the twelve-orbital span as in (1). Hence half the sum of the absolute differences of squared norms is at most $\sqrt{S/2}$ by Cauchy–Schwarz. Restoring the missing mass contributes $S/24$. This yields the weaker general bound
$$
 tv^2 C\ \ge\ 11-2\sqrt{2S(128+192\delta)}-54S-3\delta . \tag{3}
$$
At $S\le10^{-5}$ the relative gain is below 0.925 percent in (2) and below 0.988 percent even in (3). Both exclude one percent.

## FS4 · CONDITIONAL · A rejection test on incident preparations

Assume independent trials, a common stable POVM across all probes and logical inputs, known retention and the stated preparation control. Count the null in the denominator as a trial with no wrong label. Test the sharp reference against any alternative improving $C_0^{\rm ref}$ by at least one percent. No conclusion about smaller gains follows from a pass. Use one of the following protocols selected in advance.

* **Ideal.** Use 1,100,000 trials per orbital, 13,200,000 total. Accept only with zero wrong rows and zero wrong columns on every probe. The reference always passes. The false acceptance probability is at most $\prod_a(1-t\epsilon_a)^{1100000}\le\exp(-1100000tS)<0.00726$ for the specified alternatives.
* **With a systematic allowance.** Use 3,000,000 trials per orbital, 36,000,000 total. Count a wrong row or column once per trial. Require a separately validated absolute error bound $10^{-8}$ per incident probability of this union, including calibration drift, preparation, detection and binning. Accept for at most three errors in total. The mean under the reference is at most 0.36. With at least one percent gain it is at least 13.07442 in total.
* **Two marginal histograms only.** Use 6,000,000 trials per orbital, 72,000,000 total. Allow $5\cdot10^{-9}$ systematic error per incident marginal error probability. Score half the sum of the two error indicators. Its mean per trial is at least half the ideal union probability minus the allowance. The same two bounds on total mean apply. Accept if the score sum is at most three, equivalently at most six errors summed across the two histograms. No independence between coordinates is used.

For either positive tolerance, let H be the total mean. The generating function for a sum of independent $[0,1]$ variables is bounded by $\exp(H(e^a-1))$ at any real a by the exponential chord on that interval. For the binary protocol, rejection requires at least four. For the marginal protocol with half steps, rejection requires at least $7/2$. The upper-tail bound at $k>H$ and lower-tail bound at $k<H$ are both $\exp(k-H)(H/k)^k$, by optimizing a. With $H\le0.36$ this bounds false rejection in the binary protocol by 0.00250. At the half-step threshold the marginal protocol has false rejection probability below 0.00807. At $H\ge13.07442$ the false acceptance probability at three is below 0.00349 for both. No successful-shot sample size, measured drift value or validation of these small tolerances is assumed.

For a prescribed relative gain $0<g<1$ choose $S_g>0$ with $32\sqrt{S_g}+54S_g<11g$ under exact marginal assumptions, or use the corresponding loss in (3). One can take $S_g$ proportional to $g^2$ for small g. In the ideal protocol $\lceil\log(1/\alpha)/(t S_g)\rceil$ trials per probe suffice at false acceptance level $\alpha$. A fixed positive systematic allowance eventually dominates this approach.

## FS5 · PROVED · A nearby alternative and the order of the incident cost

For every small positive $\xi$, increase the angle to $\theta_0+\xi$ on the same physical code by rotating each affected pair of orbitals $\varphi_{0j},\varphi_{1j}$ in its two-dimensional span. In each column the two logical spinors are orthonormal, so the matrix of their two adjoint rows is unitary. Choose the new spinors by applying the same logical rotation to both spinors of that column, through Bloch angle $\xi$ about the appropriate signed e axis. The new row matrix times the old adjoint is a unitary block with eigenvalues $\exp(\pm i\xi/2)$ and maps the old rows into the new ones. Use these blocks on the four affected columns and identity everywhere else to obtain $U_\xi$. Then $U_\xi W=W_{\theta_0+\xi}$. Choose
$$
 M_\xi=U_\xi^*\Pi U_\xi .
$$
This single sharp joint law preserves both continuous marginal effects on the code. Its probe leakage is zero on the two e columns and $\sin^2(\xi/2)$ on each of the eight affected orbitals, since the rotation axis is perpendicular to the spinor directions there. Its relative gain is
$$
 G(\xi)=1-\frac{3+6/\sin^2(\pi/3+2\xi)}{11}
       =\frac{32}{11\sqrt3}\xi+O(\xi^2).
$$
Thus even within the same BR2 budget the square-root order of (2) cannot be improved for this leakage criterion. The endpoint $\xi=\pi/12$ attains isotropy. At $\xi=1/160$ the gain already exceeds 1.027 percent. For a check on the code, take the four transverse cells with positive y entry in the reference. The difference of their probabilities on opposite y inputs is $2tv\sin(\theta_0+\xi)/3$ in the rotated law. This event alone does not estimate the worst error.

**Necessity for independent inputs.** Even using arbitrary normalized spatial probes and the entire announced pair each time, discrimination has an incident cost. For one incident input $\psi$, the classical affinity $\int\sqrt{dP\,dQ}$ of the two undiluted measurement laws is at least $|\langle\psi,U_\xi\psi\rangle|\ge\cos(\xi/2)$. This follows by taking absolute values in the Zak overlap integral and using the real part of the unitary on its blocks. The bound extends to mixed inputs by concavity of the geometric mean. With common erasure the one-shot lower bound is $r=1-t+t\cos(\xi/2)$. For N trials with preparation adapted only to the classical history, successive integration over the last outcome gives affinity at least $r^N$. Each common history specifies the same next-input rule under either candidate. This covers classical randomization and deterministic upper limits on shot count. Joint quantum inputs across trials and quantum memory are outside the bound.

If both error probabilities are at most 0.01, the binary decision has affinity at most $2\sqrt{0.01\cdot0.99}<1/5$, while grouping cannot decrease affinity by Cauchy–Schwarz. At $\xi=1/160$, even 730,000 incident trials have affinity above $1/5$. If the extra thinning could be bypassed during the test while retaining efficiency $4/5$, even 400,000 would be insufficient. More generally $r\ge1-t\xi^2/8$ and the gain is linear to first order. Therefore the ideal independent-input calibration cost to exclude gain g at these fixed errors is of order $g^{-2}$ as $g\downarrow0$, combining FS4 with this particular rival. No optimal leading constant or minimum number of distinct probes follows.

**Numerical check.** The [reviewed calculation](checks/spatial_probe.py) and [receipt](experiments/spatial_probe.txt) use rational arithmetic with $0.447814<t<0.447815$ from MX6. Square roots use integer floors, the angle test uses alternating Taylor bounds, and positive exponentials use a degree-40 sum with a geometric tail. For the affinity use $(1-x)^N\ge\exp(-Nx/(1-x))$ at $x=t\xi^2/8$. From this phase directory the deterministic Python 3.9.6 command is `python3 -I -S -B -W error checks/spatial_probe.py`. Replaying it gave the same bytes. The numbers quantify predictions under FS4 assumptions.

## FS6 · PROVED · No finite probe span fixes the entire spatial law

Take **any** finite set of additional pure orbitals, including arbitrary coherent superpositions, and let the dimension of their span together with the code be D. Choose an orthonormal basis of that span. Let $f(s,\phi)$ be the row of its Zak functions and $F=f^*f$. The compressed spectral density is F relative to $ds\,d\phi/(2\pi)$. We can change the joint law on the code while preserving both marginal operator measures even on this enlarged span.

Inside one of the twelve rectangles subdivide each coordinate into n equal pieces with $n>2D^2$. Over the common local coordinates of one small tile let $F_{ij}$ be the translated values in all $n^2$ tiles. At each such pair of local coordinates solve for real $h_{ij}$ with
$$
 \sum_j h_{ij}F_{ij}=0\quad\text{for each i},\qquad
 \sum_i h_{ij}F_{ij}=0\quad\text{for each j}.
$$
There are at most $2nD^2$ real linear constraints. A measurable unit null vector exists. For example for the real constraint matrix L take the kernel projection as the limit of $(I+k L^\top L)^{-1}$ and normalize its first nonzero projected coordinate vector. Null exceptional sets of the basis representatives are immaterial. Assemble the entries on the translated tiles into a scalar h and set h to zero outside the chosen rectangle.

Replace F by $(1+h/2)F$. Positivity holds since $|h|\le1$. Integration in either coordinate alone leaves its opposite marginal unchanged, by translation and the corresponding zero sums. In particular the measure remains normalized on the finite span. Extend by direct sum with the original spectral measure compressed to the orthogonal complement. This is a single normalized full-space POVM. Its joint laws on the code differ because the code center density is positive almost everywhere inside the rectangle and h is nonzero on a set of positive measure. Each cell retains its mass and all its directions. The new conditional labels inside the cell can be generated independently of state and raw word. Therefore the BR2 loads, total price and full reconstruction risks may all be retained. This establishes an exact obstruction to complete law determination even where FS2 already fixes the information. It concerns finite pure probe spans and unrestricted POVMs on the spatial domain. Full-space sharp marginal calibration is a different hypothesis.
