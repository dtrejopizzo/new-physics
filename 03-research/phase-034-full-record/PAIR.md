# Improving every requested marginal by a pairwise adjustment

## Record check

13 December 2026. This is the [post-inspection extension](DESIGN.md) suggested by the [single-state ceiling](CHANNEL.md). Reviewed [033-26](../../05-meta-and-planning/ROUTES-INDEX.md), [SD1](../phase-033-single-shot/DUAL.md), [ROA1](ORDER.md), project and [context](../../01-context/). Queries included antisymmetric correction, martingale coupling, measurements simulated by one parent, incompatibility breaking, positive frames, tensor inequalities and measurement-dependent classical response. [QH34a–c](bibliography/CHANNEL.md) and [QA34a–c](bibliography/PRIORITY.md) give the relevant precedents. In particular [Heinosaari et al., preprint pp. 16–21](../../00-references/response-states/1504.05768v2.pdf) already separate such tasks with a continuous Haar parent. The derivation below tests a specified finite, anisotropic, lossy apparatus with fixed outcome probabilities. The searches do not settle priority for this method.

## RPA1 · PROVED · A normalized improvement criterion

Use the real orthonormal coordinates of RCH1. Suppose fixed response states $Y_i$ on the qutrit simulate depolarization at $\lambda_0$. For any requested POVM A on a standard Borel space take $\mu=\mathrm{tr}(A)/3$. Write $A(dy)=3P_y\,\mu(dy)$ with $P_y$ a density matrix, so $\int P_y\,d\mu=I/3$. Let $x_P$ denote its eight traceless coordinates. Define
$$
 k_i(P)=3\,\mathrm{tr}(Y_i P),\quad
 W(P,Q)=\sum_i w_i k_i(P)k_i(Q)s_i s_i^t,\quad
 d(P,Q)=(0,3(x_P-x_Q))^t.
$$
The scalar $k_i$ is nonnegative and integrates to one for every i. Suppose $W(P,Q)\succeq(\varepsilon/2)I_9$ for **all** density matrices P and Q. For any $0\le\delta\le\varepsilon/(6\sqrt{14})$ with $\lambda_0+\delta\le1$ use
$$
 \boxed{\displaystyle
 K_i^A(dy)=k_i(P_y)\left[1+\delta\int k_i(P_z)s_i^t
 W(P_y,P_z)^{-1}d(P_y,P_z)\,d\mu(z)\right]\,d\mu(y).
 }
$$

**Positivity.** The two density matrices differ by at most $\sqrt2$ in Hilbert–Schmidt norm. Since $\|s_i\|\le\sqrt7$ and $k_i(P_z)$ integrates to one, the size of the correction inside the brackets is at most $\delta\,6\sqrt{14}/\varepsilon$. This argument also handles a zero base density. The inverse is continuous on the domain of the bound. The finite matrix and integral operations are measurable and bounded.

**Normalization.** The added double integral is antisymmetric in y and z. The k factors are symmetric as a product, W is symmetric under interchange, and d changes sign. Thus each row integrates to exactly one by Fubini. In particular the rejection row has the same budget as all others.

**Gain.** The raw coefficient columns are $r_i=w_i s_i$. At fixed P and Q the sum of the unscaled correction times the columns is exactly $W W^{-1}d=d$. Integrating out Q gives $(0,3x_P)^t$. The response at the original visibility has coordinates $(1,3\lambda_0 x_P)^t$ for the density relative to $\mu$. Therefore the resulting visibility is exactly $\lambda_0+\delta$. For several coordinates apply the formula separately and draw from their product given i. The target law enters through the integral over its own directions. No dependence on the unknown incident state, additional copy or retained quantum subsystem occurs.

This distinction is operational. A prescription answering different measures separately need not assign the same probability to an effect that also appears in a different POVM. For a fixed finite list of measures the product construction gives a single joint record. This is not a test of ontological contextuality.

## RPA2 · PROVED · One matrix test for all direction pairs

Let $\Pi_+$ project onto the symmetric subspace of two copies of the **coordinate** qutrit. Form the $54\times54$ matrix
$$
 M=9\sum_i w_i s_i s_i^t\otimes
     (Y_i\otimes Y_i)|_{\mathrm{Sym}^2}.
$$
The second copy is an algebraic device in the inequality. There is only one incoming signal. For any Hermitian N let $N^\Gamma$ transpose the first, nine-dimensional block indices. If
$$
 M+N-N^\Gamma\succeq\varepsilon I,
$$
then the hypothesis of RPA1 holds.

Indeed contraction on the first factor with any **real** vector z annihilates the correction, block by block. The remaining contraction is the restriction of $9\sum_i w_i(z^t s_i)^2 Y_i\otimes Y_i$. On the full tensor square this is positive and commutes with swap, so its restriction to the antisymmetric subspace is also positive. Pair with $P\otimes Q$. The mass on the symmetric subspace is $(1+\mathrm{tr}(PQ))/2\ge1/2$ by the swap identity. The result is $z^t W z\ge\varepsilon\|z\|^2/2$. A lower bound on the entire complex matrix without a correction is only a sufficient test and can waste the restriction to real z.

## RPA3 · NUMERICAL · A strict separation on LF4

Use the corrected RCH3 states at $\lambda_0=.08741578$. The certified $\varepsilon=.0047$ allows $\delta=.0002$ since the worst relative correction is below .956. Thus a decoder that can depend on the requested measurement attains
$$
 \boxed{\lambda=.08761578>.08741630>\lambda_{\rm state}.}
$$
This holds on both QM1 pairs and for each finite list of target POVMs on the same qutrit. The strict margin is in the nominal model. It is a lower bound on the more general optimum, not an assertion that the particular integral rule is itself optimal.

### Certificate for the computed array

The [driver](checks/channel.py) uses the integer output of RCH3 **before** exact repair. For the tensor use six symmetric basis vectors, indexed $a\ge b$ in lexicographic order from zero. A matrix element of the second factor is
$$
 \frac{Y_{ac}Y_{bd}+Y_{ad}Y_{bc}}
 {\sqrt{(1+\mathbf1_{a=b})(1+\mathbf1_{c=d})}} .
$$
The entries of the resulting matrix $\widehat M$ have integer scale $L=10^{24}$. Build the 45 lower real blocks and 21 lower complex entries per block. In the first trial the unmodified test of $\widehat M-10^{-6}I$ passed 51 pivots before failing. This does not disprove positivity on the required product vectors.

After inspection, approximate $B=(\widehat M+10^{-5}I)^{-1}$ by fixed-point elimination. Let $N=(B+B^\dagger)/20000000$. A scan in binary64 suggested the scale .01 on a regularized estimate of the low spectral projection. This is a means of selecting a multiplier. No inverse accuracy is assumed. The [receipt](experiments/channel.txt) checks **54 positive leading minors** after adding $N-N^\Gamma$ and subtracting $.005I$. Multiplication by $20000000 L$ clears denominators. At each step the integer Hermitian elimination replaces a trailing entry by the pivot times that entry minus the column product, divided by the preceding pivot (initially one). The determinant identity for a bordered principal block gives the next minors. The code checks exact divisibility, Hermiticity and strictly positive real pivots.

### Transfer to the physical measurement

1. RCH3 gives $\|\hat s_i\|<3$ by integer comparison and $\sum\hat w_i<1.001$. At the same hats the deviation of the fixed-point tensor from exact arithmetic in those data is below $10^{-12}$ in operator norm. Indeed the entries of the uncorrected trace-one matrices are below two in modulus and the generator representation errs by less than $100/L$. The normalized symmetric entries err by less than $10^4/L$ including square-root and division floors. Each coefficient $9\hat r_{ia}\hat r_{ib}/\hat w_i$ is truncated within $1/L$ after forming the quotient and has modulus at most $81\hat w_i$. The remaining sums are integer with one final floor. Multiplying the resulting entry bound by 54 suffices.
2. Denote the exact reference coordinates of the preliminary responses by $\hat y_i$. Change the **raw columns** while keeping these response matrices fixed. By RCH3,
$$
 \sum_i w_i\|s_i-\hat s_i\|\le
 \sum_i\|r_i-\hat r_i\|+3\sum_i|w_i-\hat w_i|\le6\cdot10^{-8}.
$$
Consequently $\sum_i\|w_i s_i s_i^t-\hat w_i\hat s_i\hat s_i^t\|\le 6(6\cdot10^{-8})+9(5\cdot10^{-9})$. After the factor nine and the tensor norm of the preliminary states (below 1.001), the cost is less than .000004. This does not divide by the true weight of a rare outcome.
3. Now change the responses to the positive, exactly corrected $Y_i$. By RCH3 the operator changes are below $1.7\cdot10^{-6}$. The difference of tensor squares is bounded by $2.001$ times that number. The additional cost is at most $9\cdot 7\cdot 2.001\cdot1.7\cdot10^{-6}<.000215$. The original multiplier still cancels on real first vectors. The residual lower bound exceeds .0047.

**Limits.** The inequality gives a mathematical sampler. For example one may sample the base row then use rejection sampling with the bracket as weight and envelope two, on private randomness after detection. This internal algorithm changes no electron counts. It presumes evaluation of the target integral and draws from the base measure to the required precision. [The finite electronic comparison](TRIAL.md) uses the simpler response-state construction. It tests the gain over phase 033, and is insufficient to resolve the much smaller RPA3 separation.
