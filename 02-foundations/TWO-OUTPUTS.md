# A quadratic limit on delayed information at low visibility

## Record check

13 December 2026. [Design](../03-research/phase-039-training-cost/DESIGN.md#symmetric-simulation-before-the-question), [sources and limits](../03-research/phase-039-training-cost/bibliography/), [register through 039-458](../05-meta-and-planning/ROUTES-INDEX.md). Reopen 039-455 and 039-457. Replace the asymmetric random assignment of the [weak tag](EIGHT-PATHS.md) by a coherent two-output simulator. The transformation has a [phase-covariant cloning precedent](https://arxiv.org/pdf/quant-ph/0205126#page=4). No novelty is asserted for the transformation or inferred from its use here.

## GOC1 · PROVED · Joint simulation of two readers

Keep GOB notation. There are two possible requests. An early receiver learns the request after storage but before reading. A common receiver learns it after reporting. Further information may be revealed after either read. E and C are the respective optimal clean successes. A fixed encoding and two fixed readers score A cleanly and D with complete path dephasing. The channel before the request is $v\,\mathrm{id}+(1-v)P$ with P the projection onto n path populations, $n\ge2$. Every blank is classical and retained. Let B be the same policy's success with a maximally mixed bright state replacing the transmitted state at unchanged transmission. Take a known $L\le B$ for every policy with optimal blank decisions. In the fair sign experiment $L=1/2$ by GOB1. Use $b=C-L$ and $g=E-C>0$.

For $x\ge0$ set $r=1+2(n-1)x^2$. On the bright path register use the isometry
$$
 |i\rangle\longmapsto
 \frac{|ii\rangle|i\rangle+x\sum_{j\ne i}(|ij\rangle+|ji\rangle)|j\rangle}{\sqrt r}.
$$
Its columns have disjoint basis supports and squared norm one. Discard the third register. Both marginals equal
$$
 T=t\,\mathrm{id}+(1-t-\alpha)P+\alpha\,\mathcal D,\qquad
 t=\frac{2x+(n-2)x^2}{r},\quad \alpha=\frac{nx^2}{r},
 \qquad \mathcal D(X)=\operatorname{tr}(X)I/n .
$$
Indeed each wrong path gets mass $x^2/r$ on a basis input. For an off-diagonal matrix unit two cross terms carry factor x and the other $n-2$ common tag indices each supply $x^2$. This is an approximate channel, never a perfect duplication of unknown states.

A clean common receiver can run one reader on each output and record both strings. Pulling back the product POVM gives a single POVM on the original system, so no second electron or bypass is assumed. Accounting for the blank in each term yields
$$
 C\ \ge\ t A+(1-t-\alpha)D+\alpha B .
$$
Equivalently, for all $x\ge0$,
$$
 (C-D)-2x(A-D)+x^2[n(C-B)-(n-2)(A-C)]\ge0 .
$$
If $A>D$, minimizing the quadratic forces
$$
 (A-D)^2\le (C-D)[n(C-B)-(n-2)(A-C)] .                 \tag{1}
$$
Equality in the minimization requires zero discriminant and saturation by the common simulation at the positive minimizing x. Replacing B by L weakens this inequality only. Compared with GOB1 at the same L the right hand side is halved.

## GOC2 · PROVED · Exact tradeoff for this simulation class

Consider channels from one n-level input to two n-level outputs. For each marginal take the mean real coefficient taking $|i\rangle\langle j|$ to the same matrix unit over ordered $i\ne j$, then average over the outputs to define t. Let $\alpha$ be $n/(n-1)$ times the average probability of reporting the wrong path on uniform basis inputs. For every $h\ge0$,
$$
 \max(t-h\alpha)=\frac{\lambda}{2(n-1)},\qquad
 \lambda=\frac{n-2-nh+\sqrt{(n-2-nh)^2+8(n-1)}}{2}.
$$
In particular no channel with identical marginals of the displayed T form can raise t at the same $\alpha$ on this exposed part of the boundary. This does not optimize arbitrary joint measurements designed for a specific pair of readers.

**Proof.** Use the positive Choi matrix J in input, output one, output two order with input marginal I. Its trace is n. Then $2n(n-1)(t-h\alpha)=\operatorname{tr}(JH)$ with the following real symmetric H. Its diagonal on $|i,a,b\rangle$ is $-nh(1_{i\ne a}+1_{i\ne b})$. Off diagonal it connects every distinct pair of vectors $|i,i,k\rangle$ at fixed k by unit entries, and likewise every pair $|i,k,i\rangle$. These two families implement the two partial traces. For each k they form two cliques sharing the center $|k,k,k\rangle$. All other vectors have nonpositive diagonal and no edges. The top eigenvector on each connected block has central entry one and identical positive satellite entries $x=\lambda/[2(n-1)]$. Indeed $\lambda=2(n-1)x$ and $\lambda x=1+(n-2-nh)x$. Positivity and irreducibility after a scalar diagonal shift certify the largest eigenvalue. The trace bound follows, with equality precisely when the Choi support is in the top eigenspace. The isometry of GOC1 has exactly those Choi vectors on resolving its last register, and is trace preserving. For any $0<x\le1/2$, $h=(1/x-2(n-1)x+n-2)/n$ is nonnegative. At $h=0$ the uniform-amplitude pure-state fidelity is $[1+(n-1)t]/n$, reproducing [Fan et al., Eq. (19)](https://arxiv.org/pdf/quant-ph/0205126#page=4).

## GOC3 · PROVED · Quadratic onset and a sharp two-mode control

Let $E_v$ be optimal early success under the specified uniform damping, including optimization of the fixed pre-request unitary. For $0\le v\le1$ choose the unique $0\le x\le1/2$ solving
$$
 2x+(n-2)(1-v)x^2=v .
$$
This ensures $t=(1-\alpha)v$. The common simulation now gives the orientation-independent bound
$$
 E_v-C \le b\,\frac{nx^2}{1+(n-2)x^2}\le \frac{nb}{4}v^2.       \tag{2}
$$
In particular only the **excess over the best clean common measurement** is bounded quadratically. This is not a statement about total information, the gap to a noisy common reader, or the probability of an individual detection. The excess can be negative. The bound is uniform for fixed n, even when the encoding changes with v.

For an exact control choose two equiprobable orthogonal Bloch axes on a qubit, each with two fair antipodal states. Guess the sign. A common report assigns two signs and its corresponding payoff matrix is $I/4+(s_1\sigma_1+s_2\sigma_2)/8$. Its largest eigenvalue times two bounds success, attained by measuring a bisector with its antipode. Hence $C=1/2+1/(2\sqrt2)$. If the dephasing axis has components $u_j$ along the task axes, after storage the two Bloch lengths are $\sqrt{v^2+(1-v^2)u_j^2}$. Each optimal binary measurement projects onto the positive and negative eigenspaces of the state difference, giving success one half plus half its Bloch length. Concavity and $u_1^2+u_2^2\le1$ optimize the average at equal squared components of one half for $v<1$, with any orientation optimal at one. Therefore
$$
 E_v-C=b(\sqrt{1+v^2}-1),\qquad b=1/(2\sqrt2).
$$
The deficit from $bv^2/2$ is exactly $bv^4/[2(1+\sqrt{1+v^2})^2]\le bv^4/8$. This attains the leading coefficient of (2) for n equal to two. It disproves any uniformly smaller power-law upper envelope of order $o(v^2)$ even for two fixed questions. Sharpness for the eight electron modes is open.

## GOC4 · PROVED · A bound for retaining half the clean advantage

Take $K=nb/g-(n-2)>4$ and $x_*=(1-\sqrt{1-4/K})/2$. For $0<x<1/2$ and $v\ge t/(1-\alpha)$, substitute the bound on D from GOC1 into $vA+(1-v)D$. The coefficient of A is nonnegative. Using $A\le E$ then gives
$$
 E_v-C\le g[v-(1-v)z],\qquad z=\frac{2x-Kx^2}{1-2x}.
$$
The derivative has the sign of $1-Kx(1-x)$, so the best x without the visibility constraint is $x_*$ and $z=x_* /(1-x_*)$. When $t(x_*)/(1-\alpha(x_*))\le1/2$, the necessary visibility for $E_v\ge C+g/2$ is at least $(1+x_*)/2$, since the GOA1 chord already excludes $v<1/2$. Any smaller rational x satisfying the same sign condition also gives a valid bound $(1/2+z)/(1+z)$. This last form avoids rounding a radical in the favorable direction.

## GOC5 · NUMERICAL · Electron envelope

Using the [crossed-pulse enclosures](SHIFT-GAMES.md), $C\le.623481582$, $g\ge.016273366$ and $L=.5$. The [checker](two-outputs.py) uses the less favorable ratio and a rational point below the smaller root. Together with the [fixed eight-mode construction](EIGHT-PATHS.md) it gives
$$
 .50931364 < v_{\min}\le .643 .
$$
At .02 visibility the excess over C is less than .00009332 in probability, or .009332 percentage points, for every orientation. This is an upper bound only. The actual sign of the excess is unknown for this electron example. No advantage is inferred from it.

Run `python3 -I -S -B -W error 02-foundations/two-outputs.py` from the root. The [receipt](two-outputs.txt) includes the GNZ integral and price checks followed by two 80-step rational bisections. Final intervals are scaled by $10^9$. The calculation also checks the support eigenvector identities at the chosen rational parameter. The scope is full temporal access to the stored bright modes and ideal decision resources. The finite-gate test remains GOB4. Priority for the decision bound and its precise relationship to earlier channel compatibility results remains unresolved.
