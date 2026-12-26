# Two response rows at all angles

## Record check

13 December 2026. Read the [design](DESIGN.md#full-two-row-constraint-and-a-mixed-output-test), [route register](../../05-meta-and-planning/ROUTES-INDEX.md) through 039-257, [context](../../01-context/) and [search](bibliography/). Continue 039-242 with [FGU1–2](COLUMNS.md) and [FGU3–7](RADIAL.md). The change is to retain all 24 masks in the volume estimate and to test an obstruction respecting the **full** operator inequalities for a continuum of axes. The obstruction concerns the numerical guards on the first row, leaving the remaining rows unrestricted. Compatibility of different masks with one decoder and the existence of a physical decoder with particular responses are separate requirements.

## FHL1 · PROVED · Upper bound for arbitrary remaining rows

Keep $h=.00042$, $s=.000020$, $u=.421$ and $e=.00005$. Take half-differences of a feasible set for the 24 closed spectral tests in FGU2, writing them as $(x,Z)$ with $x$ real of length two and $Z$ complex two by two. By Brunn–Minkowski, volume cannot decrease. At each fixed x, again replace the Z section by its half-difference set. The first row constraints of FGU2 give simultaneously
$$
 (2\Re(w)x)^2+\|w Z\|^2\le [e(1+2s)u/h]^2 .
$$
Indeed the translations involving x cancel and each reduced ball is convex and symmetric. The closed tests on a bounded closed ball and both difference constructions are compact, the latter by taking pairs with the same x before projecting. Fubini and Brunn–Minkowski apply to the sections.

Let $T=(2x,\Re Z,\Im Z)$ be real two by five. For each axis,
$$
 \|(\Re w)T\|\le e(1+2s)u/h+.000002\|T\|_{\rm op}.
$$
Choose the mask nearest to a maximizing left singular direction up to sign. Its real response direction is within $\pi/48+.024$ of that direction by FGU2. Consequently
$$
 \|T\|_{\rm op}\le\frac{e(1+2s)u/h}{.04993\cos(\pi/48+.024)-.000002}.
$$
For a real two by k matrix of operator norm at most one, the first row v ranges over the unit ball. At fixed v the second row ranges over an ellipsoid of volume $V_k\sqrt{1-\|v\|^2}$ by the two-by-two Gram condition. Thus the volume is $V_k^2 k\int_0^1 r^{k-1}\sqrt{1-r^2}\,dr$. The multiplier of $V_k^2$ is $5\pi/32$ for $k=5$ and $8/15$ for $k=4$. Dividing the $k=5$ volume by four for the doubled first column gives $(4/3)V_{10}$ before scaling. Hence $V_{10}(1.04)^{10}$ bounds the success volume. This upper estimate uses just a consequence of the full constraints.

## FHL2 · NO-GO · Obstruction even with all operator rows

Consider the relaxation that allows separate centered offsets and matrices W satisfying the response guards of FGU2. Even imposing all unit real axes and the full Hermitian operator test on each leaves the following possibility. For each n take
$$
 W_n=.0511 f n^t,\qquad L=eu/(.0511h).
$$
This passes the longitudinal, transverse and imaginary guards and has a longitudinal coefficient above the improved one-axis .05080. Set the constant errors to zero. Write $X=L(x,Z)$ again and identify Z with its real two-by-four array U of real and imaginary columns. At $x=t d$ with d a unit real direction, the condition $\|W_n X+X^\dagger W_n^\dagger\|_{\rm op}\le eu/h$ is exactly
$$
 2t|n^t d|+\|n^t U\|^2\le1
$$
by diagonalizing as in FGU3. This uses a smaller allowance than $e(1+s\ell)u/h$. The constraints hold for every n whenever
$$
 .005\le t\le20/41,\qquad UU^t\preceq(1-.8t)I-1.25t dd^t
$$
by $2|y|\le.8+1.25 y^2$. This whole set has $\|X\|_F^2\le L^2(t^2+2-2.85t)<1.3828^2$, so the volume is present even after clipping at the FGU2 guaranteed Frobenius radius $(.0005-2s)/(.792h)$.

Transform the $k=4$ real operator ball by the positive square root of the displayed upper matrix acting on each of its four columns. Its volume is multiplied by $[(1-.8t)(1-2.05t)]^2$. Polar integration in x therefore gives, in units of $V_{10}$,
$$
 32L^{10}\int_{.005}^{20/41}t[(1-.8t)(1-2.05t)]^2\,dt
 >.9065^{10}.
$$
Allowing $R=1.383$ and $\rho=.9065$ favors the attempted contradiction in FGU7. With $M=8Nh^2$ and no curvature, cutoff or slack charges, the ideal gap
$$
 Q_{10}((b+M/10)\rho^2)-.05-.95Q_{10}(bR^2)
$$
is below $-.00875$ at 75 million and below $-.01738$ at 79 million, uniformly in $b\ge0$. The rational check uses intervals of length .05 up to 22, evaluating the two decreasing tails on opposite ends as in FGU7 and dropping the second above 22. The exponential at one sixteenth argument is bracketed by Taylor degrees 21 and 22 before raising back to the sixteenth power.

Thus a volume argument based just on these full operator cuts and numerical guards cannot improve FGU6 with this Frobenius radius and trace price. No physical decoder attaining the relaxed volume has been constructed. A bound exploiting correlations across mask responses, an improved trace price or a prior calculation retaining the larger operator-norm admissible domain could change this comparison.

## Reproduction and scope

Run `python3 -I -S -B -W error checks/capped.py` from phase 039. The [rational check](checks/capped.py) and [receipt](experiments/capped.txt) use the FGU2 constants. One-sided bounds on negative gaps are truncated toward zero in billionths. For the lower radius check the radius of the guaranteed ball is above 1.3828 since .792 times .00042 times 1.3828 plus .000040 is less than .0005. The comparison is deliberately favorable to the method. A larger N only decreases its gap. The guard family tested here consists solely of the three numerical first-row inequalities and the operator inequalities with free offsets. FGU2 also derives these guards from a physical decoder. Correlations enforced by that derivation are absent from the relaxation.

**After inspection.** The ellipsoid inside the complete continuum comparison was chosen after numerical exploration. The exact bound uses no sampled volume. A preliminary drift calculation resolving two real quadratures suggested a lower drift cost. It could change the admissible radius, but it does not certify a two-row improvement. See the [one-residual calculation](ELLIPSOID.md) for a different, certified change.
