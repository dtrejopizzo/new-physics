# Three stored modes suffice for a strict delayed advantage

## Record check

13 December 2026. [Decision](../03-research/phase-039-training-cost/DESIGN.md#passive-memory-between-one-and-four-modes), [screen](../03-research/phase-039-training-cost/bibliography/), [context](../01-context/), [routes through 039-310](../05-meta-and-planning/ROUTES-INDEX.md). Reopen 039-309 with limited passive storage. Keep [GMW5–7](MIXED-SIGNS.md) at switch probability 1/8, independent transmission $\eta=4/5$, visible vacuum, fair intended axes and signs. One contraction into initially empty modes precedes the request. Retain no earlier label, entangled resource, switch record or bypass. Only the intended axis is disclosed. The comparator is any early four-answer POVM with full input access. This is a spatial displacement task.

## GMY1 · PROVED · Both ends of the resource curve

Use GMW5's basis and constants $s,t,d$ with switch contrast $k=3/4$. Write $A=D_X/d$, $B=D_Y/d=RAR$, $R=\operatorname{diag}(1,-1,1,-1)$ and
$$
 A=\begin{pmatrix}0&F\\F^t&0\end{pmatrix},\qquad
 F=\tfrac12\begin{pmatrix}s&ks\\kt&t\end{pmatrix}.
$$
Each has eigenvalues $L,m,-m,-L$ where $L>m>0$ are the singular values of F. Let $b=\det F$, $N=L+m=\sqrt{(1+k^2)/2+2b}$ and $L-m=\sqrt{(1+k^2)/2-2b}$.

With j modes choose signed matrices $H=\pm A,J=\pm B$ independently, and projections P,Q for the two non-vacuum decisions. By [GMS1](SIGN-STORAGE.md) maximize
$$
 S=\operatorname{tr}(HP+JQ),\qquad
 \dim(\operatorname{ran}P+\operatorname{ran}Q)\le j,\qquad
 P_{\rm succ}=\tfrac12+\tfrac d5 S .
$$
Indeed on the stored subspace take the strictly positive spectral projectors of the two compressions. Their ranks are at most two by inertia. Conversely storing the span suffices for these projectors. Restricting to four dimensions loses nothing even for ambient complex functions since restricting the original contraction to the signal span preserves all input laws. The vacuum replies are opposite to the two selected signs.

* One mode gives $S=s$ by the largest eigenvalue of $A+B$ versus $A-B$ (s versus ks), or L for one active decision.
* For two modes and both ranks two the projections coincide, giving $s+t$ from the top two eigenvectors of $A+B$. The opposite-sign analogue gives $k(s+t)$. Any smaller rank for either projector, even with more memory, yields at most $2L+m<s+t$ by maximizing each trace separately. Thus two modes attain exactly the unrestricted early optimum of GMW6, since $k^2<t/s$. Both use the summed sign.
* Four modes give $2N$ by separate optimal readouts. GMW5 proves necessity for exact recovery.

The inequality on the ranks uses the declared switch probability. It need not hold after changing the mixture.

## GMY2 · PROVED · A strict intermediate regime

With three modes, two planes must share a unit vector z. Given z, optimize their remaining rays independently in its orthogonal complement. Their joint span costs at most three modes, regardless of the angle between rays. Thus, apart from the lower-rank alternative, the exact optimum is the maximum over signs and complex unit z of
$$
 z^\dagger(H+J)z+\lambda_1(H|_{z^\perp})+\lambda_1(J|_{z^\perp}),
$$
where the vertical bars denote compression and $\lambda_1$ the largest eigenvalue.

**Attainable lower bound.** Normalize $z_0=(681,0,733,0)^t$ to z. Project $x_0=(-87,-660,81,-742)^t$ onto $z^\perp$ and normalize to x. Use $H=A,J=B$ and store an orthonormal basis of the span of $z,x,Rx$. These are independent since the R-even component of x is nonzero and perpendicular to z and its R-odd component is nonzero. Choose planes $(z,x)$ and $(z,Rx)$ on request. The score $2(z^\dagger Az+x^\dagger Ax)$ gives success in $(.89358225,.89358227)$. Exchange symmetry is a witness choice only.

**Global ceiling.** For a rank-two P containing z, subtracting the common spectral shift m gives
$$
 N-\operatorname{tr}(HP)
 =\operatorname{tr}[(H-mI)_+(I-P)]+\operatorname{tr}[(mI-H)_+P]
 \ge z^\dagger(mI-H)_+z .
$$
Apply this twice. The sum of the two penalty operators exceeds $.004442 I$ as follows. Simultaneous sign reversal is conjugation by parity $\operatorname{diag}(1,1,-1,-1)$. For equal signs use
$$
 (mI-A)_+=\tfrac12(|A|-A+mI-m\,\operatorname{sign} A).
$$
Here $|A|$ has diagonal blocks $(FF^t+bI)/N,(F^t F+bI)/N$ by squaring via the two eigenvalues. The sign has polar rotation as its upper block with diagonal entries $(s+t)/(2N)$. Adding the R conjugate leaves just the two blocks on indices (1,3) and (2,4). The [checker](../05-meta-and-planning/verify.py) verifies positive first minor and determinant after subtracting .004442 from both diagonals in each block.

For opposite signs bound each penalty below by $2m$ times its negative spectral projector. The negative spaces are graphs of two signed rotations with opposite sign choices by GMW5. Their cross norm is $|\sin\theta|=k(s-t)/(2N)$ since the graph isometries stack a signed rotation over identity and divide by $\sqrt2$. Their projector sum has least eigenvalue $1-|\sin\theta|$ by the Gram matrix of the two stacked frames. Thus $2m(1-|\sin\theta|)>.004442$. This covers both vacuum assignments and all complex z. Lower-rank cases obey GMY1. Consequently
$$
 \boxed{.89358225<P_3^{\rm succ}<.894373}.
$$
The interval width is below .080 percentage points. Three is the minimum number of passive modes for a strict advantage over all early reports in this example. Four are needed to match the unrestricted late optimum.

## GMY3 · PROVED · A converging two-scalar computation

The remaining interval can be reduced without assuming real modes or exchange symmetry. For either signed matrix H and $m<q<L$,
$$
 \lambda_1(H|_{z^\perp})\ge q
 \quad\Longleftrightarrow\quad
 z^\dagger(H-qI)^{-1}z\le0 .
$$
To see this, diagonalize $H-qI$ as $\operatorname{diag}(a,-D)$ with $a>0,D>0$. For $z=(c,w)$, if $c=0$ the positive axis survives. Otherwise eliminate the first coordinate in the orthogonality constraint. A nonnegative direction exists exactly when $a w^\dagger D^{-1}w\ge|c|^2$ by weighted Cauchy–Schwarz. At $q=m$ the constraint is automatic since a two-dimensional top space intersects every hyperplane.

For each sign pair take thresholds q and r on a grid starting at m with spacing $(L-m)/n$, omitting L. Maximize
$$
 q+r+\operatorname{tr}((H+J)Z)
$$
over positive trace-one Z subject to the two corresponding inverse trace inequalities, omitting automatic ones. Ignore infeasible pairs. Every feasible optimum is attained at rank one. At an extreme point of rank h the Hermitian perturbations on its support have real dimension $h^2$. For $h\ge2$ a nonzero perturbation preserves the trace and up to two active inequalities. Both small signs preserve positivity and inactive slack, contradicting extremality. This is the familiar complex semidefinite rank argument. Compactness ensures an extreme optimum. The rank-one vector gives an actual storage line and residual eigenvectors. Conversely round both true compressed eigenvalues down, with L using the last grid point. The maximum of these programs underestimates the rank-two-pair optimum by at most $2(L-m)/n$ in S. Include the independent lower-rank value $2L+m$ attainable with one full positive plane and one best ray. This algorithm is exact in the limit. GMY2 uses direct certificates, without relying on solver tolerances or claiming an executed grid.

## GMY4 · CONDITIONAL · Survival and an electronic test

An extra uniform independent probability $1-q$ of losing the stored particle to vacuum scales every excess over chance by q. This follows by replacing the contraction by $\sqrt q K$ in GMS1. Apply this only to the late arm. The early benchmark still has transmission .8. GMY2 implies that survival at most .9878 rules out a strict three-mode advantage. Survival at least .9899 suffices with the displayed witness in the absence of other errors. No conversion to time is possible without a loss law.

For an independent test use the [GMW7 controls](MIXED-SIGNS.md) at length 100 nm and step $\sqrt\pi$, with the stated three-mode planes versus the summed-sign early comparator. For this version charge **all** deviations including storage loss to .0005 absolute success bias per arm. Do not combine this allowance with the previous zero-margin survival threshold. With a predeclared cut .89155 and 3,000,000 independent launches per arm plus calibration, both margins exceed .00145 after bias. Each specified one-sided error is below $\exp(-6000000\cdot .00145^2)<.000004$. Count every blank. Verify calibrated mode overlaps, phase reference, random switching, lack of auxiliary records and isolation before disclosing the question. An early excess challenges the model or isolation. A late shortfall challenges implementation within tolerance. No experimental validation.

## Reproduction

The GMY block in [verify.py](../05-meta-and-planning/verify.py) uses the GMW rational intervals and integer roots, exact integer orthogonalization, both spectral penalty tests and a positive exponential partial sum. A floating search suggested the common line. An attempted SciPy import was unavailable. A NumPy alternating update was exploratory and supplies no bound. Only the explicit integers above enter the lower certificate. Priority remains open.
