# A common prediction from four occupation words

## Record check

12 December 2026. The [design](DESIGN.md) changes the cost from 009-1 and the target from 011-15. See [JT1–JT5](JOINT-TARGET.md), [equivalence of experiments](../phase-009-information-disturbance/EQUIVALENCE.md), [the simulation review](bibliography/SIMULATION-REVIEW.md) and [device comparisons](bibliography/DEVICE-REVIEW.md). A generalized inverse on signed data is insufficient for this task. Each **row** of the decoder must be a probability measure. The qubit threshold below uses prior theory, including [Zhang, Zhang and Chitambar, preprint v4, Proposition 5 and Corollary 5](../../00-references/joint-simulation/2302.09060v4.pdf), and [D'Ariano, Perinotti and Sacchi, preprint v2, Theorem 2](../../00-references/joint-simulation/0708.3960v2.pdf). The physical application needs the full-support test of JT2.

## JR1 · PROVED · visibility for a prescribed joint law

Write $\rho(r)=(I+r\cdot\sigma)/2$, $|r|\le1$, with Pauli matrices in the two full-line orbital coordinates. Let the physical effects be $E_i=w_i I+d_i\cdot\sigma$ for $i=11,10,01,00$. Write D for the matrix with rows $d_i^t$ and w for the probability column at the centre. The raw law is $w+Dr$. Let the target be any normalized qubit POVM
$$
 M(dy)=(I+a(y)\cdot\sigma)\,\mu(dy),\quad |a|\le1,
 \qquad \mu=\operatorname{tr}(M)/2,\quad\int a\,d\mu=0.
$$
Coordinate Radon–Nikodym derivatives exist since positivity forces every entry to vanish on every trace-null set. In particular this covers a countable energy axis, continuous time, a continuous weight and isolated atoms. Define uniform visibility v by requiring a single state-independent channel from the raw word to reproduce
$$
 \Pr_v(dy\mid r)=(1+v\,a(y)\cdot r)\,\mu(dy)
$$
for every r, with $0\le v\le1$. The loss is $1-v$. Every signed difference between two preparations in the output is v times the ideal difference. Thus the contrast in any event and total variation scale by v, the Fisher matrix at the centre by $v^2$. There is no corresponding assertion for arbitrary risks away from the centre. This is input depolarization of the **reference statistics**, not energy blurring as in phase 011.

For a spanning target, positive visibility requires $\operatorname{rank}D=3$. Otherwise some antipodal pair has the same raw distribution and different target laws. If D has rank three, $[w,D]$ is invertible since its first column has sum one and the others sum zero. Define the four real inverse vectors by
$$
 w+Dr_i=e_i,\qquad R_*=\max_i |r_i|.
$$
These are affine coordinates and generally lie outside the state ball. Inverting on each measurable set gives the **only** decoder
$$
 K_i(dy)=(1+v\,r_i\cdot a(y))\mu(dy),\qquad
 v_{\max}=\frac1{\max(1,\max_i\,{\rm ess\,sup}_y[-r_i\cdot a(y)])}.
$$
In fact $\sum p_i r_i=r$ at every input by affinity and $\sum p_i=1$. Each measure has total mass one. Positivity gives the stated sharp condition. If the essential support contains the whole unit sphere the answer is exactly $1/R_*$. For a dependent parent and spanning target define this value to be zero. Pure replacement by the centre is always feasible.

**Corollary.** By [JT2](JOINT-TARGET.md), already the central adjacent block forces $1/R_*$ for the primary joint record. The same quantity suffices for **every** qubit POVM, including the conventional von Mises record. A specific target with smaller support can have a higher optimum. In particular [JT3](JOINT-TARGET.md) proves that von Mises completeness by itself cannot justify equality. No extra quantum probes or signal-dependent choice of physical settings enter the decoder. Conditional on word i, one may simply sample the ideal target on the legitimate qubit state $\rho(v r_i)$ using a classical random number generator. This is a mathematical sampling prescription, not a second physical electron. Exact real-valued labels are an idealization. The [finite control](ELECTRON-TEST.md) specifies a finite decision.

## JR2 · PROVED · geometry and calibration without a preferred axis

Take the convex hull of the four normalized effect vectors $d_i/w_i$ when $w_i>0$. A null word precludes full rank. The functions $w_i(1+r_i\cdot x)$ are barycentric coordinates of x by the inverse identities. Thus the centered inradius is $1/R_*$ for the full tetrahedron. The smallest w is at most $1/4$, and $d_i\cdot r_i=1-w_i$ with $|d_i|\le w_i$. Hence $R_*\ge3$. Equality requires equal weights, unit vertices and inverse vectors three times their vertices. The off-diagonal inverse identities require the regular tetrahedron. Conversely those four effects attain $1/3$. This recovers the known unrestricted four-outcome threshold, with outcome count fixed before reading the record. Conditioning a choice of spin measurement on additional randomness before the shot and recording that choice gives a different parent.

The inradius is predictable from a **separate** calibration. Set $H=DD^t$. When the rank is three,
$$
 R_*^2=\max_i (e_i-w)^t(H+\mathbf1\mathbf1^t/4)^{-1}(e_i-w).
$$
Indeed $e_i-w$ has zero sum and the inverse on that subspace is the inverse of $DD^t$ there. Acting on $Dr_i$ gives the displayed norm by singular value decomposition. At smaller rank use zero visibility. For two resolved passive counters the three input laws (vacant rails, mixed single and both rails filled) determine w and H by [ID14–ID15](../phase-009-information-disturbance/SECTORS.md). For example, the squared length of the gradient of the first marginal is its central probability squared minus the product of its vacant and double probabilities. Apply the same identity to both marginals and the four words, then polarize using the zero sum. Thus these three calibration settings predict the optimal full-support visibility before specifying any oriented labeling of the target. Programming the individual rows still requires oriented calibration. Relabelings and common orthogonal changes of qubit axes preserve the radius. In particular a common conjugate reflection is harmless for this number. A change of the physical readout basis need not be.

**Fisher sensitivity is a different statistic.** Consider the following four-effect family. Let w be any strictly positive four-word mass, let B have three orthonormal real columns spanning the orthogonal complement of $\sqrt w$, and set $D=s\operatorname{diag}(\sqrt w)B$. Then $\sum d_i=0$ and $|d_i|^2=s^2w_i(1-w_i)$. At $s=1/4$ both uniform w and $w=(1/10,3/10,3/10,3/10)$ give positive effects. Both have Fisher matrix $s^2 I$. But $|r_i|^2=(1/w_i-1)/s^2$, by multiplying $Dr_i=e_i-w$ by $\operatorname{diag}(1/\sqrt w)$. Their radii are $1/(4\sqrt3)$ and $1/12$ respectively. This counterexample concerns general qubit parents. A physical comparison on the same capture plane is in [basis optimization](BASIS.md).

## JR3 · NO-GO · raw null preservation and separated records

The simulated null is a statement about the target. If every raw 00 must imply a reported failure, then the nonfailure measure in row 00 must vanish. For the primary target this is impossible at any visibility with an independent parent. By JR1 the density $1+v r_{00}\cdot a(y)$ cannot be zero throughout a full sphere. A dependent parent already fails at every positive visibility. With the actual kernel an empty register can produce a reported pair, and a charged register can yield the reported null. A joint label here is a calibrated stochastic readout. It cannot be interpreted as a witnessed capture at that precise time with that energy. This distinction is testable by retaining the raw flags.

The separate angular or frequency marginals on the sign pair have identical laws even with the relative weight in the record, by [JT5](JOINT-TARGET.md). The same is true of the ungated line marginals. Thus even giving those rivals ideal resolution and free classical randomization cannot yield positive visibility. In the declared separated class the optimal value zero is attained by ignoring the measurement and sampling the target centre. This rules out an explanation based only on those separate densities. It does not exclude a coherent phase-sensitive analyzer programmed before a shot. With no filled input, two passive levels and one incident electron, word 11 vanishes. Combining the two single words or deleting the joint information down to a fixed three-outcome measurement also prevents any positive universal visibility. Keeping just two *means* from a large ensemble instead changes the task.

## JR4 · PROVED · perturbation and finite simulation

Let a calibrated four-word device differ from the theoretical law by at most $\epsilon$ in TV uniformly on the input ball. Let $V=1/R_*>0$. The hull of the raw signal vectors $w+Dr$ is an ellipsoid inside the word simplex. Let $p'(r)=w'+D'r$ denote the perturbed affine law and define $F(r)=\sum_i p'_i(r) r_i=r+b+Ar$. Its pointwise error is at most $2\epsilon/V$. Put $t=2\epsilon/V$. Taking the origin and opposite unit vectors gives $|b|\le t$, $\|A\|\le t$. For $t<1$ the perturbed map is still invertible and its inverse vectors are $(I+A)^{-1}(r_i-b)$. A recalibrated decoder thus achieves at least
$$
 V'\ge\frac{V-2\epsilon}{1+2\epsilon}.
$$
No recalibration is needed to guarantee output TV error at most $\epsilon$ with a fixed kernel. These are different claims. The inverse bound assumes a trusted linear two-rail model, and does not cover nonlinear source changes.

For any finite measurable partition compute the row probabilities by integrating JR1, including the null. Rounding to multiples of $2^{-b}$ by distributing the residual units to the largest fractional parts changes an N-bin row by TV at most $N/2^{b+1}$. Nonnegativity and the unit sum are exact. Use independent bits on each trial. Comparing coarse records to themselves avoids a false TV approximation of a continuous variable by point masses. Smoothed time and a truncated energy alphabet with an overflow can instead be specified explicitly. The two-bin [electronic control](ELECTRON-TEST.md) needs neither a real random variable nor a spectrometer covering all integers.
