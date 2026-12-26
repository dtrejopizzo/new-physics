# Two unequal priors determine the charged cost

## Record check

12 December 2026. Read the [design](DESIGN.md), [brief D2](../../01-context/RESEARCH-BRIEF.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [routes through 015-18](../../05-meta-and-planning/ROUTES-INDEX.md), [ID6–ID8](../phase-009-information-disturbance/EQUIVALENCE.md), [SA1–SA4](../phase-015-spatial-scores/ALLOCATION.md), [SS1–SS5](../phase-015-spatial-scores/SCORES.md), [SE1](../phase-015-spatial-scores/ELECTRON.md), [compact orbitals](ORBITALS.md) and the [literature comparison](bibliography/). Project and context searches included binary scores, all priors, marginal effects, Fisher derivatives, moment agreement and decision counts. The full set of prior-weighted binary comparisons is already known to determine a fixed experiment in this setting. Here we seek the smallest continuous data for one physical price, subject to fixed symmetries and costs. The change of code and the stronger matching constraints reopen 015-5 and 015-14. The number of tests here counts optimal success probabilities on the target law. In SS1 the count instead refers to score vectors in a simulation dual.

## MT1 · PROVED · The common summaries

Let $\nu$ be a probability law of directions $n$ on the unit sphere, with $E n=0$ and $E nn^\top=I_3/3$. Use the full reported law on a logical input with Bloch vector $r$, $|r|\le1$,
$$
 dP_r=t(1+v n\cdot r)d\nu,\qquad P_r(\varnothing)=1-t,\qquad
 v=0.133,\quad t=0.8q.
$$
One can implement this dilution on the ideal modular law by independent erasure, followed on a report by a replacement with a sample from the known centre law with probability $1-v$. All labels, including repeats of the same direction, can be restored by their conditional distribution at the centre since the likelihood depends only on n. This also applies to the [sector codes](SECTORS.md). Only the reported experiment is scored. The simulator does not reveal its internal word or random seed.

For $t>0$ the classical Fisher matrix at the centre is $t v^2 I_3/3$. The one-incident-copy minimax risk for squared Euclidean Bloch loss over the ball is
$$
 R_1=1-tv^2/9 .
$$
Indeed differentiation gives the first identity. The uniform pure-state prior has conditional mean $vn/3$ on a reported label and zero on failure. This estimator has risk $(1-2tv^2/9)|r|^2+tv^2/9$ by the two moments. Its maximum occurs on the unit sphere and equals the Bayes risk there, proving both optimality and the formula. This specializes the [known two-design argument](../phase-012-joint-register/bibliography/TRANSFER-REVIEW.md). At zero t all reports fail and risk is one.

For equal prior discrimination of **any two** states $r,s$,
$$
 B_{1/2}(r,s)=\tfrac12+\tfrac{tv}{4}\int|n\cdot(r-s)|\,d\nu.
$$
Integrate the larger weighted likelihood including failure. This score depends only on the even part of $\nu$ under $n\mapsto-n$. Hence every pair of [MO1](ORBITALS.md) experiments at a common t agrees on all these scores, since the perturbation is odd and has zero first moment. Their value is $1/2+tv|r-s|/8$. Isotropy of their second moments follows by the same parity. All even expectations agree within each matched family, including the sector example with its own even measure. The even measures of different families need not agree.

## MT2 · PROVED · Two target tests suffice on the reflected class

Use [BR2](../phase-014-background-floor/RECEIVER.md), with its fixed orientation, charged words, off probabilities and mandatory veto of 000. For this assertion require $E n=0$ and y reflection symmetry. Isotropy is unnecessary. Write the two linear forms from SA1 as $L(X)=L_0+v\,d_L\cdot n$ for $L=h,\zeta$, with $\zeta$ denoting the **form** called z there. Insert a zero y component in the x,z coefficients. Both $L_0<0$ and $-L_0<v\|d_L\|$ by [the enclosures](experiments/matched.txt). Put
$$
 e_L=d_L/\|d_L\|,\qquad \pi_L=(1+L_0/\|d_L\|)/2.
$$
For a fixed known positive common report mass $\tau$, prepare $+e_L$ with probability $\pi_L$ and $-e_L$ otherwise. Optimize the single decision using the delivered law. The signed difference of weighted report densities relative to $\nu$ is $\tau L(X)/\|d_L\|$. The null outcome favors the minus preparation. The likelihood rule therefore chooses plus exactly on $L>0$, with arbitrary ties, and gives
$$
 B_L=1-\pi_L+\tau \frac{E_\nu[L(X)]_+}{\|d_L\|}. \tag{1}
$$
Here and below $E[L]_+$ means expectation **after** taking the positive part. The calibration fixes the axes and priors independently of the unknown target law. Thus these two success probabilities at one common mass recover $H=E[h]_+$ and $Z=E[\zeta]_+$. The tests could be computed from a known ideal target, or estimated on a delivered one. Estimating on the simulator presumes that this mass and the target law have been achieved. Maximizing over hardware during these tests would change the question.

For clarity the [allocation theorem](../phase-015-spatial-scores/ALLOCATION.md) then gives the entire cost for arbitrary requested t. Use its calibration constants, with $u_c$ its positive ratio u, independent of the orbital coordinate. Set
$$
 W=M_0-r_cH,\quad S=W-u_c(H-Z),\quad
 \Phi=g_0-a_g Z,\quad\Gamma=\Phi-b_g S,\qquad r_c=a_f/b_f .
$$
The feasible endpoint and minimum source-off report probability are
$$
 t_*=\min(0.8,1/\Gamma,(1+b_g)/\Phi),\quad
 B_*=\min(tW,1),\quad A_*=tZ+[B_*-tS]_+/u_c,
$$
$$
 C_\nu(t)=t\ell_0+\delta_A A_*+\delta_B B_*,\qquad 0\le t\le t_*. \tag{2}
$$
The charges are conditional loads. For example, $B_*=1$ means each of 101 and 011 must report every time it occurs. The matching decoder uses T, a mixture of S and T, or a mixture of R and S according to SA2, with the notation S for the rule distinct from the scalar S above. It restores the y component and all physical labels. The inequalities on the 111 and 001 densities, together with $\delta_A>0$ and $\delta_B+\delta_A/u_c<0$, give the matching converse for every stochastic decoder. Failure remains an outcome. The pairings in (1) are invariant if inputs, axes, raw effects and requested law are transformed together. No invariance under rotating the apparatus alone is assumed.

## MT3 · PROVED · Two independent numbers are necessary locally

Fix any integer $m\ge2$. Even after specifying both separate modular POVMs, **all** equal-prior two-state successes, all direction moments through order m, the kinetic form and the one-shot minimax risk, there is a two-dimensional open set of different price curves realized by finite-cell electron codes. Consequently a single fixed binary success, or any one real summary continuous in the experiment, cannot predict all those curves. Two tests in (1) are minimal in this sense. This concerns the whole curve. One branch at one t need not require two values.

**Proof of independent variations.** Use MO1 with b in the real vector space of even smooth functions compactly supported in $-1<z<1$. The two marginal conditions and the vanishing variations of all monomial moments through degree m are finitely many homogeneous linear constraints on b. Their kernels against $dz$ are real analytic on the interior. Indeed they consist of 1, $R=\sqrt{1-z^2}$ and even parts of constant multiples of $R^{i+j}z^k$, by integrating $x^iy^jz^k\cos3\phi$ in azimuth. The even part means the average of values at opposite latitudes. All equal-prior tests already match by MT1.

For either form put $A=v d_{L,x}R>0$, $D=L_0+v d_{L,z}z$, $d=-D/A$. Before taking the even part the kernel for the change in $E[L]_+$ against $dz/2$ is
$$
 K_L(z)=\int_0^{2\pi}[D+A\cos\phi]_+\cos3\phi\,\frac{d\phi}{2\pi}
 =\begin{cases}
 A d (1-d^2)^{3/2}/(3\pi),& |d|<1,\\
 0,& |d|\ge1.
 \end{cases} \tag{3}
$$
For a partial cut integrate $A(\cos\phi-d)\cos3\phi$ from zero to $\arccos d$ and divide by $\pi$. For an empty or full cut the integral vanishes by orthogonality. The sign of d matters.

The even kernels for both forms vanish on an open interval near $z=0.99$. At $z=0.86$, h has a partial cut with $d\ne0$ only on the positive latitude, while $\zeta$ has none at either sign. At zero both are nonzero. These strict checks follow already from the first three digits of the coefficients in [SC1](../phase-015-spatial-scores/experiments/spatial.txt) and are repeated in [the certificate](experiments/matched.txt). A linear combination in the span of the analytic constraints would vanish on an open interval, hence everywhere. The last two probes then force both coefficients to vanish. Equality as functionals on even test functions implies equality of the continuous even kernels, since one may localize a smooth bump and its reflection. Thus H and Z are independent modulo the constraints. Equivalently, on the common nullspace they have rank two. Otherwise a nonzero combination vanishing there would factor through the finite constraint map and belong to its span.

Choose two solutions whose output variations are the two unit vectors. On a sufficiently small open disk of their linear combinations we have $\|b\|_\infty<1/2$ and $\|b'\|_\infty<1/4$. The extra kinetic term $J(b)$ in MO2 is below $(512/351)^2/12<1$. Multiply both perturbed orbitals by the common local phase $\exp(i s\sqrt{1-J(b)})$ in each cell. End traces remain zero. The orbitals were real in physical cells, so the cross term in their kinetic energy vanishes, and disjoint support keeps the matrix diagonal. This gives the common dimensionless kinetic form $(K_{\rm base}+1)I$ strictly below $4\pi^2$. It changes no Zak effect. Every code uses the same allowed cells and has finite position second moment.

**Reading the two variations back.** Near the uniform law all inequalities $0<1/W<1/S<t_*<0.8$ and $t_*<1/\Gamma$ are strict by the [baseline computation](experiments/matched.txt) and continuity. The initial slope of (2) is
$$
 \ell_0+\delta_B M_0+(\delta_A-r_c\delta_B)H.
$$
Its coefficient of H is positive. The endpoint $(1+b_g)/(g_0-a_g Z)$ is strictly decreasing in Z since $a_g<0$. Thus distinct points of the disk give distinct optimal curves. Moreover a single continuous scalar on a small circle in the disk takes equal values at some opposite points. Subtract its value at the opposite point and apply the intermediate value theorem over a semicircle. Here continuity can be taken in total variation uniformly over logical inputs, since the laws depend affinely on b. For a single fixed binary decision the success is itself affine in b because the optimal sign is independent of the common nonnegative density. This proves necessity without placing restrictions on the algorithm that uses the scalar. It excludes neither discontinuous encodings of several real values into one nor predictions for a narrower family.

**Corollary MT4 · NO-GO.** No fixed finite number of derivatives of the classical Fisher matrix at the centre restores the missing cost information on this class. At $v|r|<1$,
$$
 J_{ij}(r)=tv^2\int\frac{n_i n_j}{1+v n\cdot r}\,d\nu .
$$
Expanding through degree k leaves an entrywise remainder at most $tv^2(v|r|)^{k+1}/(1-v|r|)$. Choose $m\ge k+2$ in MT3. This matches the whole jet through k. The pair can change with k. Matching all orders for one pair is a different condition, consistent with [ID6–ID7](../phase-009-information-disturbance/EQUIVALENCE.md). Neither a uniform gap as k grows nor a failure of the full information field follows.

## Limits

The result compares the complete reported experiments from one physical receiver with fixed charged and off costs. It also identifies a restricted economy of tests. The two values need not determine arbitrary losses or the full target experiment. The likelihood thresholds depend on calibration. The [finite comparison](CROSSING.md) and [electronic control](DIGITAL.md) quantify consequences of the exact theorem.
