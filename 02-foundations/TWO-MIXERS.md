# Filtering and two disjoint mixers

## Record check

13 December 2026. [Design](../03-research/phase-039-training-cost/DESIGN.md), [screen](../03-research/phase-039-training-cost/bibliography/), [routes through 039-385](../05-meta-and-planning/ROUTES-INDEX.md). Extend [one mixer](UNEQUAL-SPLITTER.md) to independent filtering and two rotations. Use [GNE2](OFFSET-OPTIMUM.md) signed inputs and [GNG1](DISTRIBUTED.md) channel, including all blanks. For two fair requests H,J, initial transmission .8 and extra survival q=.999, success is $1/2+qR/115$. A win over early readout requires $R>32/q$. Write $c=\sqrt{45}, U=25+c+4/(1+c)$ for the ideal raw ceiling.

## GNQ1 · PROVED · Removing a filter

Map paths one through three by any contraction into three logical slots and path four separately into two. Allow any subsequent common unitary, storage and decoding as above. In any winning strategy replacing the fourth contraction by its polar isometry (unitarily extended on the kernel) preserves a win.

Fix the signs and pull both decisions back to the logical slots. The first group contributes at most $U-10$ since appending a perfect fourth path with independent optimal decisions earns ten in the ideal five-slot problem. There are no cross terms in the source. The fourth contribution thus exceeds $10-\epsilon$ for $\epsilon=U-32<.228$. Divide its contraction by its largest singular value, strictly improving a positive score if this value was below one. Absorb basis changes and write $D=\mathrm{diag}(1,t)$ for the normalized filter. Its score is $S=\sum_i S_i$, $S_i=\mathrm{tr}(F_i D A_i D)$ for pulled-back effects and the two signed fourth contrasts $A_i$ of eigenvalues ±5. Put $a_i=(A_i)_{11}$. Their positive parts as scalars sum to at most eight by the norm of the signed sum when both are positive.

Each filtered contrast has scalar part $(1-t^2)a_i/2$ and Bloch length at most $5(1+t^2)/2$ by its determinant $-25t^2$. Its positive trace is the sum of these terms using the actual length. Thus $S\le10-(1-t^2)$ and $t>.87$. In the eigenbasis of each contrast the effect $DF_iD$ has diagonal difference $S_i/5$, hence trace at most $1+e_i/5$ with $e_i=5-S_i\ge0$. Expand
$$
 S=t S_{\rm iso}+(1-t)\sum_i a_i((F_i)_{11}+t(F_i)_{22}).
$$
The parentheses are at most $1+e_i/5+t(1-t)\le1.13+e_i/5$. The sum is at most $8(1.13)+\epsilon<10-\epsilon$ since $\sum e_i<\epsilon$. Therefore $S_{\rm iso}\ge S$ with strict improvement for $t<1$. This argument requires separate images before placement and makes no dominance claim for low scores.

## GNQ2 · PROVED · Four corner bounds at V=.94

Mix each fourth-path slot with a different triple slot by a two-dimensional unitary. Undo the rotations after storage. For intensity fractions $r_i$ put $t_i=4r_i(1-r_i)$, $d=.03,\delta=.97$. By GNP1 each selected pair of populations h,u becomes $h-dt_i(h-u),u+dt_i(h-u)$ with cross magnitude $d\sqrt{t_i(1-t_i)}|h-u|$. Internal coherences scale by V. Dropping the cross block gives a convex optimal score in the two parameters, bounded by bilinear interpolation of corner scores.

Order the two qubit slots so the first H diagonal is nonnegative. GNG1 and GNP3 give bounds 32.01537, 32.0284, 32.008 at 00,10,01 respectively. The negative-ray bound includes zero by the same axial estimate. Negative sign product cannot win by [GNH2](VISIBILITY-CONVERSE.md). For positive product the 11 corner has bound 31.934 as follows.

The balanced output is block diagonal. Each qubit remains indefinite since its dephased diagonal correction to V times the ideal has norm at most .6. Choose rank-one qubit decisions. If this decoder earns at most 32 ideally, the fixed-sign classical bound 30.9 (GNI1) gives $.94(32)+.06(30.9)=31.934$. Otherwise [GNO1](BALANCED-BOUND.md) requires triple decisions I and a rank-two projection F. Let a,b be the qubit yes probabilities on slot one and $z_i=F_{ii}$. The pulled-back triple coefficients are
$$
 D=\mathrm{diag}(1-d(1-a),1-da,1),\quad
 N=VF+(1-V)\mathrm{diag}((z_1+b)/2,(z_2+1-b)/2,z_3).
$$
For each first qubit diagonal u and corresponding probability f the qubit term is at most
$\delta(2f-1)u+2V\sqrt{25-u^2}\sqrt{f(1-f)}$
plus $d(z_1-z_2)u_J$ for J alone. Maximize by Cauchy–Schwarz, then use $u_H^2+u_J^2\le32$ from the two Bloch axes and concavity. The total is at most $2\sqrt{25V^2+16(\delta^2-V^2)}+5d<9.744$.

For positive first sign charge $4D$ on the output and four on the positive third-path ray as in GNO2. Path two needs zero. On path one charge $\lambda p_0$ with $\lambda=c-1+(4/\delta-2)^2/(c+1)$. The Schur test holds since
$$
 (c-1)D+(2D-4N)D^{-1}(2D-4N)/(c+1)\le\lambda I
$$
by $0\le D^{-1/2}ND^{-1/2}\le I/\delta$. Triple cost is $12-4d+4+\lambda$. For negative first sign charge $4I$ on the output, six and four on the positive rays of paths two and three and $.026p_0$ on path one. The latter residual has diagonal blocks $4.026I-(c-3)D,4I+(3+c)D$ and off-diagonal norm at most $2+2d$ since $0\le N\le I$. The product of diagonal lower bounds exceeds $(2+2d)^2$. Both totals including the qubit are below 31.934.

## GNQ3 · PROVED · Cost of restoring the cross block

For a Hermitian block matrix with diagonals D,J and cross E, assume $|J|\ge gI$, $g>0$. Write s for positive trace. For any effect with blocks L,F,Y in the same order, squaring gives $YY^\dagger\le L-L^2$, $Y^\dagger Y\le F-F^2$. In each eigenbasis the loss on an eigenray with yes probability p costs at least its absolute eigenvalue times $p(1-p)$. Thus the diagonal loss relative to $s(D)+s(J)$ is at least $\mathrm{tr}\,Y^\dagger(|D|+gI)Y$. Completing the square against $2\Re\mathrm{tr}\,Y^\dagger E$ bounds the gain by
$$ \mathrm{tr}\, E^\dagger(|D|+gI)^{-1}E .$$

Here $EE^\dagger$ is diagonal. Qubit gaps are at least $g_H=5V-15d=4.25,g_J=5V-9d=4.43$ by GNP2. A potential win requires positive definite ideal H triple by that same rank test. Its noisy triple D has norm at most ten. The chord bound on the inverse gives $(g+|D|)^{-1}\le I/g-|D|/[g(10+g)]$. On slot one $|D|_{11}\ge D_{11}\ge\delta h$ and $|h-u|\le\max(h,5)$. Thus the first H coefficient is at most
$$
 \frac{d^2}{g_H}\max\{25,\max_{0\le h\le10}h^2(1-\delta h/(10+g_H))\}.
$$
The interior maximum occurs at $2(10+g_H)/(3\delta)$. Use $225d^2/g_H$ on slot two and $81d^2/g_J$ for each J term. Total correction is bounded by $.024t_1(1-t_1)+.065t_2(1-t_2)$.

## GNQ4 · PROVED · Decision

Add that correction to the bilinear corner interpolant. Its Hessian has negative determinant since the squared mixed coefficient exceeds $4(.024)(.065)$. On each edge with endpoints l,r and correction coefficient w evaluate at $(r-l+w)/(2w)$ clipped to the unit interval. The [rational checks](../05-meta-and-planning/verify.py) give a maximum below 32.02966. Affine interpolation for fixed decisions towards U at V=1 still falls below $32/q$ at .94072. Further dephasing covers lower visibilities. With [GNN4](ASYMMETRIC-CAPTURE.md) the two-mixer critical visibility lies in [.94072,.944115). The unrestricted bracket remains [.9303,.944115).

**OPEN.** A general five-slot unitary may have overlapping mixing supports. GNQ1 still applies for separately captured groups. Shared capture images require a separate argument. No experimental or priority claim.
