# CLOSED · A continuum of delayed-response exponents

## Record check

[Design](DESIGN.md), [screen](bibliography/), [finite classification](../phase-047-sector-transition/FINAL-MEMO.md). The local calculation uses the same positive-effect disk as SG2. No priority claim for qubit optimization or the asymptotic transform.

## TL1 — PROVED · One sector

Use advantages as in ST1. Fix $0<m<H$, $m+H<1$, $D=H^2-m^2$ and $T=D/m$. For differences Z and $mI+HX$ on a two-dimensional block, write the secondary gain over its primary-optimal value minus t times primary regret, with $t\ge0$. Its maximum is
$$
 f(t)=\begin{cases}
 H\sqrt{1+t^2/D}-m-t,&0\le t<T,\\
 0,&t\ge T.
 \end{cases}
$$
These matrices are sector contributions, not separately normalized state differences. In the Bloch representation of effects, maximize $E[t|z|+|m+Hx|]$ with zero vector mean. Subtracting $\lambda x$ inside the expectation bounds this by
$$
 \max_{u=\pm1}\{um+\sqrt{t^2+(uH-\lambda)^2}\}.
$$
For $t\ge T$ choose $\lambda=H$. The plus branch dominates since $\sqrt{t^2+4H^2}\le t+2m$. The Z basis attains $t+m$. For $t<T$ choose $\lambda=m\sqrt{1+t^2/D}<H$. Squaring shows the two branches coincide at $H\sqrt{1+t^2/D}$. Each has a maximizing vector with x proportional to $uH-\lambda$ and z proportional to t, normalized together. Mix the opposite x signs to zero mean, splitting each z equally between both signs. This attains the bound since the chosen linear branches already attain the common upper bound. Four effects suffice. Subtract $t+m$. Replacing m by its negative gives the same optimum by flipping the second label and reflecting x. The left derivative of f at T is zero and f is strictly positive below T. Thus each block separately has finite marginal price T for unit primary scale.

## TL2 — PROVED · Common finite-energy state and sharp asymptotic

Let $n\ge1$ and $\tau=\pm1$ label orthogonal two-level sectors in a countable direct sum. Fix $p>3$, $w_n=n^{-p}/\zeta(p)$ and $q>0$. Give each sector mass $a_n=w_n/2$. Define a common density M and two differences A,B by their blocks
$$
 M_{n\tau}=a_n I/2,\quad A_{n\tau}=a_n n^{-q} Z,\quad
 B_{n\tau}=a_n(\tau mI+HX).
$$
Use the states $M\pm A/2$ or $M\pm B/2$ for the respective binary task. Each is positive by the block norm bounds. Each has trace one since the scalar changes cancel across flags. The task averages coincide. A has no kernel but has eigenvalues approaching zero. For the Hamiltonian with energy $E_0n$ in each block, $E_0>0$, the domain consists of vectors with finite sum of squared norms weighted by $n^2$. This real diagonal multiplication operator is self-adjoint on that maximal domain. Every input has the same second energy moment $E_0^2\zeta(p-2)/\zeta(p)$, independent of q. Energy moments here mean integrals of the spectral law. No infinite-energy eigenvector is used.

Use any one-copy POVM with two sign decisions made from the classical record after the requested task is known. Compressing its effects separately to each block changes neither score since all inputs are block diagonal. Conversely the direct sum of four effects per block is a bounded four-effect POVM. Hence the primary maximum is $\sum_n w_n n^{-q}$ and the best secondary score there is m, since zero total loss forces every positive-weight block to retain the Z decision. Let R and W be primary regret and secondary gain from this endpoint. The support excess at price k is exactly
$$
 F(k)=\sup(W-kR)=\sum_n w_n f(kn^{-q}).
$$
The optimum is attained blockwise. A price-dependent detector is chosen before the trial, independent of either label. Although the flags influence the detector response, no flag need be sent to the decoder.

Set $s=(p-1)/q$ and
$$
 C=\frac1{q\zeta(p)}\int_0^T t^{s-1} f(t)\,dt>0.
$$
Then $F(k)\sim Ck^{-s}$. Indeed $k^s F(k)$ is the Riemann sum of $x^{-p}f(x^{-q})/\zeta(p)$ on mesh $k^{-1/q}$. The integrand vanishes near zero, is continuous and has tails bounded by a constant times $x^{-p}$, whose sum beyond any large cutoff is uniformly controlled by integral comparison for mesh at most one. Substitute $t=x^{-q}$.

For $V(r)=\max_{R\le r}W$, one has
$$
 V(r)\sim (1+s)C^{1/(1+s)}s^{-s/(1+s)}r^{s/(1+s)}
 \qquad (r\downarrow0).
$$
To check the transform, the four positive effects summing to identity form an ultraweakly compact set, with continuous scores from trace-class inputs. The frontier is concave and nondecreasing by mixing. At interior r a supporting slope $k\ge0$ exists, giving $V(r)=\inf_{k\ge0}(kr+F(k))$ by the supporting line and an optimizing measurement. Since F is strictly positive at every finite k and tends to zero, minimizing prices escape every bounded interval as r decreases. For any $0<\epsilon<C$, bound F between $(C\pm\epsilon)k^{-s}$ there. The elementary minima occur at $[s(C\pm\epsilon)/r]^{1/(1+s)}$. Sending epsilon to zero gives the result.

Thus every exponent $\alpha\in(0,1)$ is realized with the same M, B and Hamiltonian by $q=(p-1)(1-\alpha)/\alpha$. For example p=4 and q=1,3,6 give exponents 3/4, 1/2 and 1/3. Even a square-root law does not diagnose a secondary tie without further spectral assumptions. Neither secondary compression has a zero eigenvalue within any block.

## TL3 — PROVED · Cutoffs and interpretation

Truncate to the first N flag pairs and divide all densities by $\sum_{n\le N}w_n$. The finite price is exactly $TN^q$, since the support excess first vanishes there. Thus taking the small-loss limit at fixed cutoff misses the divergent slope. A finite detector can instead use optimal sector actions through N and the primary basis in the tail. Its absolute support excess shortfall is at most $(H-m)N^{1-p}/[(p-1)\zeta(p)]$ by integral comparison and $f\le H-m$. This also gives relative convergence in the large-price regime if $N/k^{1/q}\to\infty$. It does not supply a hardware resource bound independent of resolution.

The mechanism is an allocation of regret over weakly encoded sectors. It uses both Pauli positivity and a classical distribution of orthogonal flags. It cannot establish a distinctly quantum universal exponent. [ST2](../phase-047-sector-transition/FINAL-MEMO.md) remains valid at finite dimension. Requiring bounded energy moments alone cannot extend its dichotomy to this setting.

## Decision

Route 048-1 meets the positive criterion. This is a counterexample to a universal linear versus square-root classification at finite mean and variance of energy. It says nothing about a fixed waveguide unless its preparation and access implement these sectors. Independent adversarial and priority review remain open.
