# Precision of a calibration from two directions

## Record check

Read [the question and extensions](DESIGN.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [OC1–OC4](PROBE-COUNT.md), [direct Fisher controls](../phase-009-information-disturbance/COINCIDENCES.md) and [polynomial review](bibliography/POLYNOMIAL-REVIEW.md). The present comparison prices inaccuracies in the laws supplied to the reconstruction. In contrast, 009-7 varied the measurement basis at known calibrated transfer. The target is an absolute error, with no promise that small probabilities are bounded below.

## OC7 · PROVED · Uniform modulus at fixed m

Compare any two admissible receivers on the same m outputs. For the base three preparations and two unit orthogonal probes assume each pair of laws differs by at most $\delta$ in 1-norm, twice total variation. Write $\|\cdot\|_p$ for coefficient norms. Identify the two probes with axes 1 and 2. Use $A,W,C,X,Y,H$ as in OC1–OC2, and primes for the second receiver. The three probability polynomials have 1-norm one. Each gradient component has 1-norm at most one. The differences of X and Y have 1-norm at most $2\delta$, by subtraction. Polynomial convolution is submultiplicative in the 1-norm. Hence
$$
 \|H^2-(H')^2\|_2\le\|H^2-(H')^2\|_1\le12\delta .
$$
The three contributions from $W^2$, AC and the two projected squares are at most $2\delta,2\delta,8\delta$.

**Lemma.** For real multiaffine polynomials U,V on m variables,
$$
 \|UV\|_2^2\ge 2^{-m}\big(\|U\|_2^2\|V\|_2^2+\langle U,V\rangle^2\big),\qquad m\ge1. \tag{3}
$$
View the coefficient arrays as vectors in $(\mathbb R^2)^{\otimes m}$. Project their tensor product at each site onto the symmetric subspace of the paired bits. In the basis $00,(01+10)/\sqrt2,11$ the resulting coefficient of exponent k is the product coefficient times $2^{-\#\{i:k_i=1\}/2}$. Its squared norm is at most $\|UV\|_2^2$. Expanding each projection as half the sum of identity and swap gives an average over all subsets S of swapped sites. Each expectation equals $\operatorname{tr}(\rho_{U,S}\rho_{V,S})\ge0$, where the two matrices are unnormalized partial traces of the outer products over the complementary bits. This follows by summing over the complementary indices first. The empty and full subsets alone give (3). **CITED OC7a.** The product projection identity is in [Harrow and Montanaro, preprint v6, Lemma 2](../../00-references/polynomial-retrieval/1001.0017v6.pdf).

Apply (3) to $U=H-H'$, $V=H+H'$. Write h for the vector of H coefficients. The Frobenius square of $hh^T-h'h'^T$ is $(\|U\|_2^2\|V\|_2^2+\langle U,V\rangle^2)/2$. Thus
$$
 \|hh^T-h'h'^T\|_F\le 2^{(m-1)/2}12\delta,\qquad
 \|\mathcal G-\mathcal G'\|_F\le (8+12\,2^{(m-1)/2})\delta. \tag{4}
$$
The other two outer products contribute at most $4\delta$ each by telescoping. The first inequality with the actual square discrepancy in place of $12\delta$ has sharp algebraic constant. Take $U=\prod_i(1+s_i z_i)$ and $V=\prod_i(1-s_i z_i)$ with $s_i=\pm1$. Their factors are locally orthogonal and the product contains no middle exponent. For $m\ge2$ both coefficient sums can be zero by mixing signs. This does not assert physical attainment of the combined constant.

Choose the sign of $H'$ so the inner product is nonnegative. Then $\|U\|_2\le\|V\|_2$, whence
$$
 \|h-h'\|_1\le 2^{3m/4}\sqrt{12\delta}.
$$
For a response row d of mass w, the matrix function $dd^T/w$ extends continuously by zero on the cone $\|d\|\le w$ at zero mass. Along a line segment in that cone the derivative in operator norm is bounded by $2\|\dot d\|+|\dot w|$ by the product rule. Integrate on the interior and use continuity at zero. Summing over words bounds the difference between the two Fisher matrices **after a possible reflection** by
$$
 B_m(\delta)=9\delta+2^{1+3m/4}\sqrt{12\delta}. \tag{5}
$$
The ordered eigenvalue errors are bounded by $\min(1,B_m(\delta))$ by the min–max principle and trace at most one. This is a uniform modulus for each finite m. The constants become conservative with many counters. At a fixed nonzero H replace the square-root bound on $\|h-h'\|_1$ by $2^m\,12\delta/\|H\|_2$ since $\|V\|_2\ge\|H\|_2$.

**When probabilities are bounded below.** On common support with both masses at least $w_*>0$ for each retained outcome, (4) gives a linear modulus for the spectrum even at $H=0$. Compare $W_d^{-1/2}\mathcal G W_d^{-1/2}$ with its prime, where $W_d$ is the diagonal matrix of central masses. Interpolate both Grams and both diagonals linearly with the same parameter. Each Gram is bounded by the corresponding diagonal in the positive order because the whitened positive matrix has trace at most one. This inequality survives interpolation. The derivative of the whitened matrix has norm at most $(\|\mathcal G'-\mathcal G\|_F+\delta)/w_*$, using the derivative of the diagonal inverse square root on each side. Integrate and use the same spectral comparison. No positive uniform $w_*$ is assumed in (5).

## OC8 · PROVED · The exponent cannot be improved in general

Take two counted outputs,
$$
 T=\begin{pmatrix}1/2&0\\1/2&1/2\end{pmatrix},\quad
 K_s=t\begin{pmatrix}1&-is\\is&1\end{pmatrix},\qquad s=0,1,\qquad 0<t\le1/8 .
$$
The background is positive and has norm at most $2t$. Also $TT^*$ has trace $3/4$ and norm strictly smaller. Hence $K_s+TT^*\le I$. The passive rows $[T,\sqrt{K_s},\sqrt{I-K_s-TT^*}]$ use identical two filled and two empty auxiliary port counts. Both completions exist by row orthogonality. The two calibrated directions are in the real x,z plane, leaving y hidden. The diagonal covariance entries agree between receivers and the off-diagonal imaginary part changes by t on empty, full and all real pure inputs. The two-count probability decreases by $t^2$, each single-only one increases by $t^2$ and neither-count decreases by $t^2$. The mixed law follows by affinity. Each supplied law therefore differs by exactly $4t^2$ in 1-norm.

The two marginal gradients are $(0,0,1/8)$ and $(1/4,0,0)$. The coincidence effect is given by [ID1](../phase-009-information-disturbance/COINCIDENCES.md) at unit transmission, whose algebra remains valid there. Its central mass is $(1-s^2)t^2+3t/8$, with gradient $(t/4,-st/4,t/8)$ since $T^T\sigma_yT=(\det T)\sigma_y$. All four weights are positive. At $s=0$ the least eigenvalue is zero. At $s=1$ the absolute determinant of the 11, 10, 01 gradient rows is $t/128$. With the fourth row the negative sum of those three, all four maximal minors have the same magnitude. The Cauchy–Binet identity therefore gives
$$
 \det F_1=(t/128)^2/\prod_j w_j\ \ge\ t/6144 .
$$
Here $\prod w_j\le w_{11}=3t/8$. The product of the largest two eigenvalues is at most $1/4$ since the trace is at most one. Thus $\lambda_{\min}(F_1)\ge t/1536$. All of these statements concern exact passive compressions. Extra independent unbiased bits extend the example to any $m\ge2$.

One can even allow two deterministic adaptive probes with bounded adversarial error. Return the midpoints of the two base laws for each preparation. For a first probe choose the common input rotation so it lies in the real plane. Return the midpoint of its two laws. Rotate both networks around that first probe to place the second direction in the same transported real plane. This preserves the earlier reports. A zero-length first choice imposes no condition. Return the second midpoint as well. Each report lies within $2t^2$ in 1-norm of either admissible experiment, and the target interval must cover a separation at least $t/1536$. Thus a uniform exponent greater than one half is impossible for deterministic two-direction calibration and absolute errors. Combined with (5) the worst-case order is sharp for fixed $m\ge2$. For $m=1$ the target is always zero.

The limiting background here vanishes as a rare word disappears. A fixed support floor removes the example. The same physical construction also shows why a test of *exact* rank cannot be uniformly robust close to a degenerate register. A separation in total variation alone is not a minimax sampling lower bound.

## OC9 · PROVED · Quantitative limits for the physical axis

A third independent known direction removes the orientation ambiguity. With three orthonormal unit inputs and the same central law, each projected response changes by at most $2\delta$ in 1-norm. The segment estimate gives $\|F-F'\|\le13\delta$ in the actual source frame, including disappearing words. For arbitrary independent rows use their inverse on each response. The sum of absolute entries of that inverse replaces three in the factor $1+4\cdot3$.

Suppose the weakest eigenvalue is simple with gap g to the next one and a real symmetric matrix estimate differs by norm $b<g/2$. Its smallest line is unique by min–max. Project the estimated unit eigenvector onto the orthogonal complement of the true line. There $F-\hat\lambda I$ is bounded below by $g-b$. Applying the eigenvector equation yields $\sin\angle\le b/(g-b)$. With two directions this bound holds only after the possible reflection. Gap assumptions are essential to a stable named line. For instance, let a single electron enter a passive four-output isometry measuring x or z with equal probabilities using the four rank-one effects $(I\pm\sigma_x)/4,(I\pm\sigma_z)/4$. Attenuate both signal rails before this measurement by probability of transmission $t>0$ into otherwise empty loss ports. The matrix is $t\,\operatorname{diag}(1,0,1)/2$. Rotate y to x at the input for the other receiver. The least axes are perpendicular while every probe law differs by at most $2t$ in 1-norm and the three base laws coincide. The effects have a passive isometry because their rank-one row factors satisfy the isometry condition by summation. This gives no uniform angular modulus as $t\downarrow0$.

## Error conventions

If two models both fit an observed law to radius $\epsilon$, use $\delta=2\epsilon$ above. For two orthogonal probes of known common length $v\in(0,1]$, divide the subtracted laws by v. Replace $8\delta$ from the two projected squares by $8\delta/v$, hence $12\delta$ by $(4+8/v)\delta$, and $9\delta$ in (5) by $(1+8/v)\delta$. The error in an assumed probe Bloch vector contributes at most its Euclidean length to the law 1-norm, by the trace norm or directly by $\sum\|d_j\|\le1$. For axes of different lengths use their minimum for an upper bound. A singular source transfer can destroy identifiability. The [test protocol](ELECTRON-TEST.md) treats an actual finite reference separately from ideal coordinates.
