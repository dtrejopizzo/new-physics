# A price for using one decoder across the two noise branches

## Record check

13 December 2026. [Design and adaptive decisions](../03-research/phase-039-training-cost/DESIGN.md#linked-reply-prices), [screen](../03-research/phase-039-training-cost/bibliography/), [routes through 039-353](../05-meta-and-planning/ROUTES-INDEX.md). Reopen 039-352 with a coupled decoder constraint. Keep [GNG](DISTRIBUTED.md) including one shared blank, arbitrary passive contraction K from eight inputs to five slots, uniform partial dephasing and no branch flag. Use [GNE2](OFFSET-OPTIMUM.md) signed coordinates A,B with signs e,t and [GNH](VISIBILITY-CONVERSE.md) normalization. All bounds below are raw before independent extra survival q. Write $c=\sqrt{45}$, $U=25+c+4/(1+c)$ and $T=32/q$.

## GNI1 · PROVED · Reprice the classical five-slot bound

Let $b=6-2\sqrt5$, $C=27+16/(b+3)$. With t positive the classical branch costs at most C for positive e and 30.9 for negative e. The same bounds apply to commuting projective decoders in the ideal branch by changing the physical basis of K.

Indeed choose a price $D=Y+a I$ on the full input with $Y\ge0$ majorizing the excess of all four payoffs $0,A,B,A+B$ over $aI$. For the ith row ket $k_i=K^\dagger|i\rangle$ charge $a+\langle k_i,Yk_i\rangle$. Each row has norm at most one and the sum costs at most $5a+\operatorname{tr}Y$ by contractivity. For a zero payoff one can save at least a from this charge, even on an empty slot.

For positive e take a=b, and for negative e take a=2. Use the following D blocks. On path four take the sum axis so that the two matrices are $3Z\pm4X$.

| Path | Positive e | Negative e |
|---|---|---|
| 1 | $\mathrm{diag}(12-b,b)$ | $\begin{pmatrix}4.4&-.83\\-.83&2.3\end{pmatrix}$ |
| 2 | $\mathrm{diag}(4,a)$ | $\mathrm{diag}(10,a)$ |
| 3 | $\mathrm{diag}(8,a)$ | $\mathrm{diag}(8,a)$ |
| 4 | $\mathrm{diag}(3+16/(a+3),a)$ | same formula at a=2 |

Path one at positive e is GNH1's price with $b(12-b)=16$. For negative e subtract $2I$, A, B and A+B separately. All four leading minors and determinants are positive. The middle paths follow directly. The fourth price dominates each individual matrix by zero determinant of the difference and dominates their sum since its leading entry exceeds six. Subtracting three copies of a from the trace of D gives the asserted bounds. This step alone works even with a decoder branch flag.

## GNI2 · PROVED · Coupled deficit inequality

Consider positive e,t. Let H be the raw ideal score and L the completely dephased score of the **same** K and two physical projections P,Q. Such projections maximize the mixed score since each binary effect can be chosen as a positive spectral projection of the corresponding noisy contrast. We only need the case where the mixed score exceeds 32. Then $H>32$ by GNI1. A rank at most three for P gives at most 19 from A and 13 from B by the GNE spectra and contractivity. Rank five commutes with Q. Thus $P=I-|v\rangle\langle v|$ for a unit vector v.

Let $x=\|(I-Q)v\|^2$. Both endpoints imply commuting projections, so $0<x<1$. Then
$$
 C-L\ \ge\ b(1-\sqrt{1-x})\ \ge\ bx/2,\qquad
 \sqrt{U-C}\ \le\ \sqrt{U-H}+\sqrt{10x}.                 \tag{1}
$$

**Lost coherence.** On each slot the diagonal replies have yes probabilities $P_{ii},Q_{ii}$. Couple the two binary replies using the same uniform random number. This leaves each payoff unchanged and gives zero payoff with probability $\min(1-P_{ii},1-Q_{ii})$. It is only a decomposition of the diagonal score. Put $u=(I-Q)v/\sqrt{x}$. These two no probabilities dominate $|v_i|^2,|u_i|^2$ respectively. The sum of minima of the latter distributions is one minus their total variation. Their total variation is at most $\sqrt{1-x}$ since the difference of the two rank-one projections has nonzero eigenvalues $\pm\sqrt{1-x}$ (trace zero and squared trace norm in the Hilbert–Schmidt sense $2(1-x)$). The diagonal positive sum is bounded by the positive eigenvalue. Apply the zero-payoff saving of GNI1 and rationalize.

**Preserved coherence.** Put $w=Qv/\sqrt{1-x}$. Replace just w in the range of Q by v, keeping its orthogonal remainder F fixed. This gives a projection commuting with P, hence score at most C. In the plane spanned by w,u the score for any replacement unit ray y is $s+\langle y,Jy\rangle$, where s collects the fixed P and F contributions and J compresses $KBK^\dagger$. Its eigenvalues are in $[-5,5]$. Let m be the maximum score over this plane, so $H\le m\le U$ by GNE2. With $D'=\lambda_{\max}(J)I-J$ the deficit from m is $\|\sqrt{D'}y\|^2$ and $\|D'\|\le10$. Since $v=\sqrt{1-x}w+\sqrt{x}u$,
$$\sqrt{m-C}\le\sqrt{m-H}+\sqrt{10x}.$$
The difference $\sqrt{m-C}-\sqrt{m-H}$ decreases with m. Replacing m by U proves (1). The rotation uses the actual decoder, without assuming isometric capture or an optimal ideal basis.

## GNI3 · PROVED · Global necessary visibility

For $g=(1-V)b/20$ the unrestricted raw optimum satisfies
$$
 R_{\rm opt}(V)\le
 \max\left\{32,\ 30.9+1.222V,\ C+(U-C)\frac{V^2}{V+g}\right\}.
$$
Negative t and negative e with positive t use GNH2 and GNI1. For the remaining case put $d=\sqrt{U-H}$ and $a_0=\sqrt{U-C}$. By (1) the loss from $VU+(1-V)C$ is at least $Vd^2+g(a_0-d)^2\ge Vg a_0^2/(V+g)$ by completing the square. This proves the last term. It is increasing on the unit interval, with the correct ideal endpoint U.

For the two survival values below, both other branches are at most T at the indicated root of the last term equal to T. The critical visibility is at least this root. The strict upper endpoints follow from [GNG3](DISTRIBUTED.md).

| q | Necessary from GNI1 alone, approximately | Root enclosure with shared decoder | Sufficient V |
|---|---|---|---|
| 1 | .865877 | (.8753005,.8753006) | .9352 |
| .999 | .884792 | (.8928995,.8928996) | .9445 |

The improvement in the converse does not establish an achievable advantage for a receiver given the flag. The simultaneous tightness of both inequalities in (1) is unresolved. The common-decoder upper bound relaxes the plane spectrum and discards the orientation of the first three paths.

## GNI4 · CONDITIONAL · A shorter excluded hold

For the calibrated exponential hold of GNH4 at constant .999 additional survival, every hold at or beyond $.11329T_2$ fails to beat the early ceiling. The previous sufficient $.05709T_2$ remains valid. At hypothetical $T_2=1$ ns this excludes 113.29 ps and longer, versus the former 173.15 ps exclusion. For example at 120 ps the GNH4 test was inconclusive and this one forbids an advantage. Test with the GNF5 visibility, loss and bias controls, counting all blanks. The time is measured after capture. No experimental lifetime or input bandwidth is inferred.

[Verification](../05-meta-and-planning/verify.py) checks scalar prices, root enclosures and exponential bounds with rational intervals. The projection and coupling arguments are analytic. Priority and experimental checks remain open.
