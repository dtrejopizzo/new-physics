# A limit for every storage basis and a coherent eight-mode construction

## Record check

13 December 2026. [Design](../03-research/phase-039-training-cost/DESIGN.md#optimizing-all-eight-path-coordinates), [search](../03-research/phase-039-training-cost/bibliography/), [register through 039-454](../05-meta-and-planning/ROUTES-INDEX.md). Reopen 039-450 and 039-451 with a uniform converse that simulates two answers from one common measurement and a search over the whole unitary group. Keep the [GOA storage channel](PATH-NOISE.md), [GNZ crossed pulse](SHIFT-GAMES.md), no noise flag, one copy, independent uniform signs and axes, all blanks and disclosure only after storage. This does not alter either paper's apparatus.

## GOB1 · PROVED · A common reader with a weak path record

Consider two possible early requests with any fixed probabilities. Each leads to a finite classical decision, possibly conditioned on further information disclosed after reading. Fix an encoding into n paths, $n\ge2$, and two readers, one per request. Let A be their average clean score and D their average score after full path dephasing. The same fixed triple earns $vA+(1-v)D$ under uniform partial dephasing. Write E and C for optimal clean early and common scores, with arbitrary final POVMs. The blank can be handled optimally in all cases since it contains only a classical flag. Let L be a lower bound on the score when the readers receive a uniformly sampled path independent of the bright state, with the same blanks. In this fair binary game $L=1/2$ works. Any bright guess independent of the input given the axis, repeated also on blanks, would score one half. Replacing the blank guess by the best one cannot lower that score.

For any $x\ge0$ put
$$
 t=\frac{2x+(n-2)x^2}{1+(n-1)x^2},\qquad
 \alpha=\frac{nx^2}{1+(n-1)x^2}.
$$
Then
$$
 2C\ \ge\ t A+(2-t-\alpha)D+\alpha L.                       \tag{1}
$$
To prove this, a clean common receiver can simulate the fixed encoder and append a path tag by the isometry
$$
 |i\rangle\longmapsto |i\rangle\otimes
 \frac{|i\rangle+x\sum_{j\ne i}|j\rangle}{\sqrt{1+(n-1)x^2}}.
$$
All distinct tag overlaps equal t. Choose one of the two readers by a fair coin before disclosure. Run it on the first output. Measure the tag in its path basis and simulate the other reader on the estimated path. Record both strings. If the requested reader was the first, its marginal sees precisely visibility t. Otherwise the tag conditional distribution on path i has entries $(1-\alpha)\delta_{ij}+\alpha/n$. This gives the second marginal's score by linearity, even if $\alpha>1$ since the actual distribution remains positive. The fair choice averages the two roles for each request. No independence between the records is required. Both are classical before disclosure, so their total performance cannot exceed C. This simulator is a proof device within the unrestricted common POVM, with no extra quantum path around the noisy memory.

In particular, equality $D=C$ forces $A\le C$ by taking $x\downarrow0$ since $t=2x+O(x^2)$ and $\alpha=O(x^2)$ from the exact rational expressions. A quantitative form follows by clearing denominators. For $A>D$,
$$
 (A-D)^2\le 2(C-D)[n(C-L)-(n-2)(A-C)].                  \tag{2}
$$
Indeed the constant term of the nonnegative quadratic in x is $2(C-D)$, its linear coefficient is $-2(A-D)$ and the bracket is its quadratic coefficient. The minimum on the nonnegative axis requires positive leading coefficient and nonpositive discriminant. This constrains a clean decoding gain by the deficit of its classical path readout. It is stronger than just bounding the endpoints separately.

## GOB2 · PROVED · A strict half-gain obstruction and convergence

Let $g=E-C>0$. For $0<x<1$ with $2-t-\alpha>0$ put
$$
 z=\frac{t-\alpha(C-L)/g}{2-t-\alpha}.
$$
If z is positive, any encoding attaining $C+g/2$ needs
$$
 v\ge\frac{1/2+z}{1+z}
$$
provided $t/(2-\alpha)\le1/2$. Indeed $D\le C$ and $A\le E$ already require $v\ge1/2$. Substitute (1) for D in the noisy score. The coefficient of A is nonnegative exactly for $v\ge t/(2-\alpha)$, so A can be replaced by E. The resulting score is at most $C+g[v-(1-v)z]$. The same proof holds for a smaller positive certified z. For sufficiently small positive x the required conditions always hold. For every finite n and fixed positive clean gap the half-gain threshold is therefore strictly above one half uniformly over encodings. This conclusion depends on the two-request structure and the absence of a noise flag.

For the specified eight modes maximize over an eight-dimensional unitary and two four-answer POVMs. Each POVM is implementable with a $32\times8$ isometry by stacking its four square roots. The optimal curve is continuous by compactness, convex by affine maximization and nondecreasing by simulation of extra damping. It has a unique crossing by the positive secant from zero. A convergent characterization uses rational grids on the real and imaginary entries of the three isometries followed by polar completion of full-rank grids. If each entry component is within h, operator error before completion is at most $\sqrt{2mn}\,h$ for an $m\times n$ matrix by Frobenius norm. Below one the correction costs at most the same by singular values. For a fixed decoder the encoding error changes a bounded correct probability by at most twice the unitary error by pulling effects back through the channel and telescoping. The same argument applies to the selected decoder. Thus a grid maximum is a lower bound and adding $4(\sqrt{128}+\sqrt{512})h$ gives an upper bound. For arbitrarily fine enclosures use the exact GNZ integrals with increasing accuracy, for example convergent interval Riemann sums on each support piece and positive square roots by continuous functional calculus. On either side of the unique crossing strict margins certify eventual exclusion or attainment. This establishes convergence in principle. The finite certificate below does not enumerate those grids.

## GOB3 · NUMERICAL · Minimum visibility in the crossed game

The full-access threshold satisfies
$$
 .50461 < v_* \le .643.
$$
For the necessity statement use $n=8$, $x=.0185$, the upper endpoint for C and the lower endpoint for g in GNZ. The resulting conservative lower certificate exceeds .5046125. The sufficient endpoint is from **one fixed triple**, not a certified global maximizer.

| v | Lower probability | Upper probability for this triple |
|---|---:|---:|
| 0 | .618655020 | .618663023 |
| .643 | .631628710 | .631636713 |
| .75 | .633787629 | .633795632 |
| 1 | .638831832 | .638839835 |

The clean half-gain target is below .631622282. At .643 the certified margin is only about six parts per million before gate and calibration costs. The same early triple at .75 has a usable predicted margin. In GOA even the better of the two original bases needed more than .8887 to retain half. Here the new encoding gives up some clean score to make the path populations useful without destroying the coherent contribution.

### Reproducible construction

Run `python3 -I -S -B -W error 02-foundations/eight-paths.py` at the root. The [checker](eight-paths.py) replays the [GNZ calculation](shift-games.py). The [witness](eight-paths.json) contains 72 rows of eight complex pairs scaled by $10^{12}$. Split into 8, 32 and 32 rows. Polar-complete each matrix Z as $Z(Z^\dagger Z)^{-1/2}$. Apply the first to the GOA aligned coordinates. Store its eight outputs under the uniform path channel. After disclosure apply the second for energy–delay or third for momentum–position. Group output rows into consecutive blocks of eight in sign order ++, +−, −+, −−. Guess the corresponding sign when the axis is given. Use the optimal GNZ blank guess throughout.

For each rounded input column f let $y=Z_0 f$. For each correct output row b the clean term is $|\sum_i b_i y_i|^2$ and the fully dephased term is $\sum_i |b_i y_i|^2$. Sum over correct rows and average the eight incident columns, including the separate blank contribution. The verifier uses integer squared moduli and fractions. Each rounded isometry Gram differs from identity by less than $10^{-10}$ in maximum absolute row sum. Polar completion changes operator norm by less than $10^{-10}$ by the singular values. Telescoping each of the two active factors costs at most $2(1+10^{-10})^3\,10^{-10}$ each, also after dephasing by averaging over independent random diagonal signs. Allow $10^{-9}$ in addition to the GNZ $4\cdot10^{-6}$ input allowance. The [receipt](eight-paths.txt) uses endpoints scaled by $10^9$.

The pilot used NumPy 2.0.2, complex Gaussian initial matrices with default generator seed 110, polar retraction, tangent projection by removing the Hermitian normal component, limited-memory quasi-Newton updates with 15 corrections and step halving. Searches at .70, .64 and .65 used up to 800 iterations per start. The retained trial continued the fourth .64 start at .643 for up to 2400 more iterations. Matrix products emitted floating warnings. No optimality, feasibility or convergence claim relies on that pilot. Only the stored rounded data and the independent verifier enter the bounds.

## GOB4 · CONDITIONAL · A robust comparison at .75

Use the GNZ3 collection gate, additional .0001 TV per incident law including encoder and visibility errors, a calibrated common pulse and independent launches. Freeze the isometries before trials. Reveal the pair only after storage and the axis only after reading. Count every blank. At .75 the predicted lower mean after subtracting .000512 for collection and .0001 for implementation exceeds .633175. Against the full-access half-gain benchmark, .6324 separates this prediction from any mean at or below the target by more than .00077 on either side. Six million independent launches give each wrong crossing probability below $\exp(-2\cdot6000000\cdot.00077^2)<.001$. This is a one-arm test against a specified benchmark, excluding independent calibration. It assumes coherent eight-path encoding, four-answer isometric readout and no information bypass. Neither the pulse shaper nor the mode sorter has been experimentally validated here.
