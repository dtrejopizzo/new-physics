# One arbitrary two-slot mixer still fails at 94 percent

## Record check

13 December 2026. [Decision and revisions](../03-research/phase-039-training-cost/DESIGN.md#unequal-splitting-with-complete-fourth-path), [screen](../03-research/phase-039-training-cost/bibliography/), [routes through 039-381](../05-meta-and-planning/ROUTES-INDEX.md). Reopen 039-379 for a full complex two-slot unitary. Keep [GNO](BALANCED-BOUND.md) resources, uniform phase damping V=.94, additional survival q=.999 and the early target $T=32/q$. The triple is any contraction of the first six inputs. The intact fourth path has an arbitrary basis. Mix one triple slot with one fourth-path slot in any proportions. All late effects and blank decisions remain allowed.

## GNP1 · PROVED · The interior coherence term

For a Hermitian matrix D write $s(D)=\operatorname{tr}D_+$. In one logical contrast let X be the triple, B the intact qubit, and h,u their respective diagonals at the two mixed slots. If the intensity fraction is r put $t=4r(1-r)$. Then $0\le t\le1$ and $t=1$ is balanced. Undo the mixer after storage. For $d=(1-V)/2=.03$ the two selected diagonals become
$$
 h-dt(h-u),\qquad u+dt(h-u).
$$
The two diagonal blocks otherwise have their original diagonals and their original internal coherences multiplied by V. The only cross term is between the two selected slots, with magnitude
$$
 |e|=d\sqrt{t(1-t)}\,|h-u|.
$$
Indeed in the fully dephased branch the two physical populations are $rh+(1-r)u$ and $(1-r)h+ru$. Rotating back gives their difference times $\sqrt{r(1-r)}$ off the diagonal. Phases do not change the modulus. The coherent branch is unchanged.

For diagonal blocks D,J with qubit eigenvalues of opposite sign and magnitude at least g, and rank-one cross term E of norm $|e|$,
$$
 s\begin{pmatrix}D&E\\E^\dagger&J\end{pmatrix}
 \le s(D)+s(J)+|e|^2/g .
$$
For any effect with qubit block F and cross block Y, $Y^\dagger Y\le F-F^2$. In the eigenbasis of J its qubit loss is at least $g(1-F_{++}+F_{--})\ge g\operatorname{tr}(F-F^2)$. The cross gain is at most $2|e|\|Y\|_{\rm HS}$. Complete the square and maximize over effects.

## GNP2 · PROVED · A smaller price when the first diagonal is nonnegative

We need only scores above 32. Negative product signs are excluded as in GNO. The same physical decisions must score above 32 in the ideal branch because complete dephasing permits only classical reports. Consequently the first ideal triple contrast is positive definite. Otherwise its positive trace is at most 14 by the two largest positive eigenvalues of the first six inputs for either convention. The second triple contributes at most eight, and the qubit at most ten.

For either question the qubit gap is at least $5V-d|h-u|$ by comparison with V times the ideal matrix plus the remaining same-axis diagonal, whose eigenvalue magnitudes are at least $5V$. For the second question $|h-u|\le9$. For the first, if $u<0$, use $|h-u|\le15$. In this case GNP1 costs at most $d^2(306/4.25)t(1-t)$ in total.

If the first $u\ge0$, then $0\le h\le10$, $|h-u|\le10$ and the first gap is at least $g=4.4$. Its noisy triple D is positive semidefinite because both branches have nonnegative triple populations and the ideal triple is positive. The qubit J has nonnegative axial component $(1-dt/2)u+(dt/2)h$, so its negative eigenray has squared overlap at most one half with the selected qubit slot.

In this case the first price improves to $.51|e|^2/g$. For nonzero e shift the matrix by $-\lambda_{\min}(J)+\epsilon$, with $\epsilon=.51|e|^2/g$. The shifted triple is at least g times identity. The Schur complement therefore suffices if
$$
 \frac{|e|^2}{g}\left(\frac{1}{2\epsilon}+\frac{1}{2g}\right)\le1 ,
$$
which holds since $|e|^2\le .09/4$. This follows by testing the rank-one subtraction against the inverse shifted qubit. There is at most one negative eigenvalue before shifting, since the restriction to the triple plus the positive qubit ray is positive semidefinite by the same gap and $|e|<g$. The bound on the negative eigenvalue controls the positive trace because the total trace is unchanged. Zero coupling is immediate. The combined price is at most $d^2(51/4.4+81/4.43)t(1-t)$.

## GNP3 · PROVED · Endpoint margins

After deleting the cross term the score is convex in t, since each diagonal block is affine and positive trace is the maximum over effects. At zero the [dedicated upper bound](DISTRIBUTED.md) is $A=U-10+2\sqrt{16+9V^2}$ with $U=25+\sqrt{45}+4/(1+\sqrt{45})$.

At one the following refinements of [GNO3](BALANCED-BOUND.md) hold. If the endpoint score is at most 32 nothing is required. Otherwise use its rank reduction. The negative-first-sign endpoint remains below 32. For positive signs retain separate bounds on the two diagonal entries inclusive of B in GNO notation:
$$
 G=32.0252(1-z)+31.917z-.06z(1-z),\quad
 H=32.0248(1-z)+31.998z-.12z(1-z).
$$
The GNP verifier checks the refined endpoint values by the GNO gradient test and the second curvature by $16(1-\nu/\delta)/k>.12$. With $j_0=(.045+.034z)\sqrt{z(1-z)}$, both diagonals are below 32.0284 and $(32.0284-G)(32.0284-H)>j_0^2$ by quartic subdivision. This proves an endpoint bound of **32.0284**. Using a single common envelope and adding the off-diagonal modulus had failed even the 32.030 test.

For first $u<0$, the optimal balanced qubit yes probability on the mixed ray is at most $.53$. Indeed the axial component is at most $.15$ and the Bloch length is at least $5V-.225$. Use the GNO endpoint tests on this smaller domain with first coordinate .53 and positive first derivatives at the listed centers. Both diagonal bounds become $31.988-.06z(1-z)$. Adding $j_0$ yields a bound **32.008**, checked by squaring the positive gap. Both conditional comparisons use the same qubit basis at the endpoints.

## GNP4 · PROVED · Exclusion for every splitting ratio

In either case take B equal to the corresponding balanced ceiling and L the combined price coefficient in GNP2. Then the raw score satisfies
$$ R\le (1-t)A+tB+Lt(1-t)\le A+\frac{(L+B-A)^2}{4L}<32.03019<T .$$
The block-deleted endpoint optimizations give upper bounds even when their optimal effects differ. The [verifier](../05-meta-and-planning/verify.py) checks the two scalar margins and all endpoint quartics using rational enclosures.

For fixed capture and effects the score is affine in V. At unit visibility the global GNE ceiling is U. Interpolating from .94 to one with weight $.00056/.06$ still gives less than T. Monotonicity by further phase damping covers every lower visibility. Thus the critical visibility for the entire one-mixer class lies in **[.94056,.944115)** by [GNN4](ASYMMETRIC-CAPTURE.md). The unrestricted bracket remains **[.9303,.944115)**. In particular a successful device at .94 would have to leave this class. Neither a second mixer nor filtering the fourth path is known to suffice. No hardware or priority claim.
