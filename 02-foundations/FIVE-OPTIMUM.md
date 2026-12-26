# Exact five-mode optimum for the original source

Later result on 13 December 2026. [GNE1–4](OFFSET-OPTIMUM.md) settle the five-mode receiver optimum for the fixed GNC3 source and give a conditional waiting bound.

## Record check

13 December 2026. [Design and extension](../03-research/phase-039-training-cost/DESIGN.md#joint-matrix-upper-bound-for-the-original-register), [search](../03-research/phase-039-training-cost/bibliography/), [routes through 039-332](../05-meta-and-planning/ROUTES-INDEX.md), [context](../01-context/), [GNB](PATH-MIXING.md), [GNC1](MARGIN.md) and [GMZ1](MODE-LAW.md). Reopen 039-329 by separating common decision lines from the last plane. The source is GNB3, **without** GNC's sign-dependent path offsets. The result prices the entire joint span and a single vacuum convention. No independent priority or experimental claim.

## GND1 · PROVED · A certificate for a single remaining plane

For signed Hermitian contrasts H and K maximize $\operatorname{tr}(HP+KQ)$ with particle decision projections P and Q on a common input. Suppose their ranks are four and three and their joint span has dimension five. They share exactly two lines. Outside the intersection Q has one ray. Inside P's remaining two dimensions one can choose a line orthogonal to that ray. This leaves one H-only line and a plane V with one rank-one decision each. This decomposition is valid over the complex numbers, including orthogonal decision rays.

Let $Y\ge0$ be an input operator. Suppose
$$
 Y+bI\ge H,\qquad Y+bI\ge H+K,\qquad
 Y+dI\ge (H-aI)_+ + (K-aI)_+ .
 \tag{1}
$$
Then the score is at most
$$
 \operatorname{tr}Y+3b+2d+2a .
 \tag{2}
$$
Indeed the first two bounds charge each of the three lines by b plus its Y expectation. Each plane ray earns at most a plus the trace of its shifted positive part on V, since that ray lies in V. The last inequality bounds the sum of those traces by $\operatorname{tr}(\Pi_VY)+2d$. The five occupied dimensions use at most the total trace of Y. This argument avoids optimizing the angle between the two rays. It leaves a nonnegative slack equal to at least the trace on V of the last matrix difference.

## GND2 · PROVED · The two signs give two exact branches

Use GNB's $b=.56,c=.96,s=.28$, $v=\sqrt{1+2b^2}$, $W=78/25$ and vary the fourth-path difference length $C\in[1.6,1.8]$. Its sum length is $U=\sqrt{4-C^2}$. Put
$$
 E(C)=v+3b+C,\quad R_0=3+3b=4.68,\quad R_*=R_0+11/950.
$$
Here $R_*$ denotes the four-path witness, including two units from the fourth path. Raw reward R gives success $1/2+.2R/W$ at transmission .8. The exact five-mode optimum is
$$
 \boxed{R_5(C)=\max\{R_*,E(C)\}.}
$$
The GNB2 mixed rays with the fourth path stored in full reach $R_*$. A separate reader using opposite signs and allocations (1,1,2,1) reaches $E(C)$, the optimal unrestricted early score.

**Rank reduction.** By [GMS1](SIGN-STORAGE.md), after restricting any contraction to the eight input modes, one may isometrically retain its initial support and take the strictly positive spectral projections of the signed compressions. Thus the ranks are at most four for H and three for J by inertia. Simultaneous sign reversal is unitary conjugation by Pauli Y on every path, so take $K=\pm J$. Ranks at most three each give at most $(2+b)+(1+2b)=R_0$. If Q has rank at most two the bound is $(2+2b)+(1+b)=R_0$. A joint span of dimension at most four with rank-four P makes the decisions commute and permits early readout. Only GND1 remains.

**Equal signs.** Use $a=.4,d=.24$, $p=(I+Z)/2$ and $z=c-b+s^2/(c+b)$. Take the four blocks of Y to be
$$
 zp,\quad 0,\quad bp,\quad .36 I+.30(H_4+J_4).
$$
Its trace in (2) gives $R_*$. On path one the first two inequalities in (1) have lower diagonal $b+c$ and off-diagonal magnitude s with zero determinant. The last residual is
$$
 \begin{pmatrix}z+.24-.3(1+c)-.08&-.3s+.08\\
 -.3s+.08&.24-.3(1-c)-.08\end{pmatrix}
 > .02 I .
$$
On paths two and three all matrices are diagonal. The last residuals are $.24 I-.16p$ and $.24I+(b-.32)p$. On path four Y is positive since $.30U\le.36$. The H-only inequality follows from
$\|H_4-.30(H_4+J_4)\|^2=1-.21U^2\le .92^2$.
The common-line condition is $.70U\le.92$. The last inequality is equality because both fourth-path matrices have eigenvalues ±1. This proves the bound without assuming the stored subspace respects paths.

**Opposite signs.** Use $a=.4,d=.16$. Set $Y_2=Y_3=0$ and for $i=1,4$ use
$$
 G_i=H_i-J_i,\quad l_i=\|G_i\|,\quad
 Y_i=(l_i-b)(I+G_i/l_i)/2,\qquad (l_1,l_4)=(v,C).
$$
Now (2) gives $E(C)$. The common-line condition follows by construction. The second and third paths satisfy (1) directly by diagonalization. On path one write $G_1=cZ+3sX$ and $J_1=-bX$. The H-only residual is $Y_1+bI-H_1$ and the plane residual is
$Y_1+.16I-.30(I+H_1)-.08(I+X)$.
Their positive first minors and determinants are enclosed in the [rational checks](../05-meta-and-planning/verify.py). On path four the H-only condition reduces to $Cb+C(C-b)/2\ge1$ by squaring the Pauli length. The last residual has least eigenvalue $C/2-.72-|.2C-.28|>0$. The two sign choices exhaust all vacuum assignments.

## GND3 · PROVED · Where a mode is saved

At five modes the best **separate** reward is $\max(R_0,E(C))$ by the GNB1 increment table. With zero fourth-path modes the score is at most $1+4b$. With one it is at most $\max(U+1+4b,E(C))$ since $U>1$. With two it is at most $R_0$. Both branches are attained. Thus the premium over both comparators is constant at $11/950$ in raw units up to $C=3-v$, then decreases linearly to zero at
$$
 C_*=3-v+11/950 .
$$
There is no strict five-mode advantage at that endpoint or above. Six separate modes reach the unrestricted late score $3+4b=5.24$ throughout.

**Four or fewer cannot beat early anywhere on this interval.** Commuting cases are immediate. Otherwise both ranks are at most three. Shift each signed contrast by $.2I$ before taking positive parts. The score is at most 1.2 plus the sum of the four largest eigenvalues of the two positive parts added together, by projecting onto the common span. For relative sign $\epsilon=\pm1$ the path eigenvalue pairs are
$$
 \frac{1.16\pm\sqrt{.8^2+.36^2-2\epsilon(.8)(.36)s}}{2},
 \quad (.36,0),\quad
 \begin{cases}(.72,0)&\epsilon=+1\\(.36,.36)&\epsilon=-1,\end{cases}
 \quad .8(1\pm L/2)
$$
where $L=U$ or C respectively. These follow by adding the two scaled positive projectors on each path. The top-four sum is nondecreasing in L since selecting neither or both last eigenvalues costs a constant and selecting one favors the larger. At $U=1.2$ or $C=1.8$ the bounds including 1.2 are below 4.531, less than the minimum early score. Hence below $C_*$ general storage needs five modes for a strict early advantage. Separate storage needs five for $C<3-v$ and six for $C\ge3-v$. The **one-mode saving** is precisely on $[3-v,C_*)$.

At the original $C=3-v$ the maximum success is exactly
$$
 \boxed{4/5+11/14820=0.8007422402\ldots}.
$$
The gain is about 0.07422 percentage points. This fixes the previously unknown optimum. The required survival probability under an additional independent loss on the mixed arm alone is strictly above $R_0/R_*$ because its best excess above chance scales linearly. This is an extra retention condition, independent of the initial .8 transmission.

## GND4 · PROVED · What an optimal register must retain

For $C<C_*$ an optimum needs the noncommuting rank branch and equal relative signs. In that branch GND2 gives
$$
 R_*-R\ge .02\,\operatorname{tr}[\Pi_V(I-F_4)],
$$
where $F_4$ projects onto the fourth path. Therefore the remaining plane is exactly path four at equality. More generally the bound applies to the projective realization from GMS1 whenever R exceeds both $R_0$ and $E(C)$. The result identifies a necessary subspace in the reduced problem. It does not infer the wiring of a physical implementation from a score alone. Equality also requires the full Y support in the retained span. On the first three paths that includes $|1,0\rangle$ and $|3,0\rangle$. This rules out an optimal register occupying only the first three paths.

**Equality geometry.** In the positive H convention, the H-only line must lie in the kernel of $Y+bI-H$, and both common lines in the kernel of $Y+bI-H-J$. On paths one to three the former is spanned by $u+r e$ and w, and the latter by $u-r e$, w and z, where $u=|1,0\rangle$, $e=|1,1\rangle$, $w=|2,0\rangle$, $z=|3,0\rangle$ and $r=s/(c+b)$. These follow from the two rank-one first-path residuals. The third path z must belong to the common space because it is orthogonal to the H-only kernel. The other two lines have nonzero u components, since otherwise orthogonality forces their span to miss u. Scaling their u coefficients to one gives $u+r e+\alpha w$ and $u-r e+\beta w$. Containing u forces $\beta=-\alpha$, and orthogonality then forces $|\alpha|^2=1-r^2$. Thus the GNB2 ray geometry is forced up to a path phase, basis choices and simultaneous sign reversal. The fourth path must saturate each individual rank-one optimum, so its two decisions are exactly the corresponding positive projectors. These statements concern the optimal projected realization, allowing the GMS1 reduction.

## Reproduction and limitations

The GND section in [verify.py](../05-meta-and-planning/verify.py) checks positive minors, interval endpoints, the shifted rank test and the exact gain using rational arithmetic and outward integer square roots. The constants were selected after floating plane searches. Only the analytic inequalities and certified enclosures enter the proof. A direct transplant of the shifted certificate to the optimized [GNC source](MARGIN.md) failed the first-path plane inequality at the trial shifts. That distinct source and any noisy finite-aperture implementation require their own bounds. No experimental or priority claim.
