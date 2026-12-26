# A converse for every six-input contraction with one balanced splitter

## Record check

13 December 2026. [Design and revisions](../03-research/phase-039-training-cost/DESIGN.md#asymmetric-balanced-capture-at-94), [screen](../03-research/phase-039-training-cost/bibliography/), [routes through 039-378](../05-meta-and-planning/ROUTES-INDEX.md). Reopen 039-375 and 039-377 by removing the aligned frame and allowing an arbitrary complex contraction on the first three paths. Use [GNE2](OFFSET-OPTIMUM.md) signed inputs and [GNN](ASYMMETRIC-CAPTURE.md) resources, V=.94, q=.999. Write $T=32/q$, $c=\sqrt{45}$ and $k=1+c$.

**Claim GNO1 · PROVED.** No receiver in the following class beats early readout. Map the first six inputs by any contraction into three slots x,y,w. Keep the fourth path isometrically in two slots a and its orthogonal partner, in any complex basis. Store the balanced sum and difference of x and a, plus the other three slots, under uniform partial dephasing. Allow arbitrary effects after the request, one shared blank and no earlier record. This includes the asymmetric witness of GNN4. It does not require the three rows to be normalized, mutually orthogonal or supported on separate paths. The fourth-path placement remains a constraint.

### Reduction to three scalar decoder probabilities

Negative sign product is excluded by [GNH2](VISIBILITY-CONVERSE.md) and data processing. For positive product, use GNE2's real coordinates with first sign either positive or negative. In the fourth block choose $A_4=4Z+3X,B_4=-4Z+3X$. The logical contrasts have no cross terms between the triple and the qubit. After undoing the balanced mixer, the fully dephased branch averages the two diagonals x,a and deletes all coherences. Thus the noisy contrasts are still block diagonal. Optimal binary decisions can be taken as separate projections on the two blocks.

The qubit contrasts have one positive and one negative eigenvalue. Their ideal eigenvalues are ±5. The diagonal branch has norm at most 10 by contractivity, so the perturbation from the ideal has norm at most .9. A win needs ideal score above 32 for the same decoder. The GNE2 eigenvalue sums then require the first projection on the triple to be identity and the second F to have rank at least two. If F is identity the triple earns at most the three largest positive eigenvalues of A+B, summing to 22 for either sign. The qubit earns at most ten. Consequently F has rank two.

Let $a,b$ now denote the two qubit yes probabilities on the mixed qubit ray, and $z=F_{xx}$, all in $[0,1]$. Put $d=(1-V)/2=.03$, $\delta=1-d$, $D=1-d(1-a)$. Pulling the noisy decisions back gives triple coefficients
$$
 D_3=\operatorname{diag}(D,1,1),\qquad
 N_3=VF+(1-V)\operatorname{diag}((z+b)/2,F_{yy},F_{ww}).
$$
The qubit contribution includes the remaining half of the mixed diagonal. Put $p=(2-d)a-1+d$ and $r=(2-d)b-1+dz$. If the mixed qubit ray has Bloch coordinates C,S on the Z,X axes, write $u_\pm=\pm4C+3S$. The qubit contribution is bounded by the sum, over $(u,l,f)=(u_+,p,a),(u_-,r,b)$, of
$$ ul+2V\sqrt{25-u^2}\sqrt{f(1-f)} .$$
This follows by expanding the diagonal and bounding the off-diagonal of the rank-one effect by its magnitude. With $\tau=.09,\ \mu=.39$, use the upper bound $\tau(25-u^2)+V^2 f(1-f)/\tau$ on the second term. Add $\mu(1-C^2-S^2)\ge0$ and maximize the resulting concave quadratic over the plane. This gives
$$ Q=50\tau+\frac{V^2}{\tau}[a(1-a)+b(1-b)]+\mu+
 \frac{4(p-r)^2}{32\tau+\mu}+\frac{2.25(p+r)^2}{18\tau+\mu}. $$

### GNO2 · PROVED · Reduce the three-slot price to a two-slot test

**Negative first sign.** At $D_3=I$, diagonalize $N_3$ and use that each eigenvalue lies between zero and one. On path one both A and A+B have maximum four, on path two the excess over four is bounded by six on its positive ray and on path three by four on its positive ray. Three output charges of four and the two input excesses cost 22 by contractivity. Restoring $D_3$ costs at most $10d(1-a)$ since $\|A\|\le10$. Thus $22+10d(1-a)+Q$ suffices.

**Positive first sign.** Write the unit no ray of F as $(\sqrt{1-z},\sqrt z\,u)$ with u a complex unit two-vector after a common rephasing. For $w=\operatorname{diag}(1,-1)u$ define $u_\pm'=\sqrt{\delta}\,u\pm i\sqrt d\,w$. Both are unit since the inner product of u and w is real. Their mean is $\sqrt\delta\,u$ and the mean of their projectors is $Vuu^\dagger+(1-V)\operatorname{diag}(|u_i|^2)$. The decomposition also covers endpoints by arbitrary choices on unused rays.

It follows that $N_3$ is the equal average of two matrices, each equal to one on the direction perpendicular to its respective $u_\pm'$ in the last two slots, and on x and that ray equal to
$$
 N=\begin{pmatrix} z+d(b-z)&-\sqrt{\nu z(1-z)}\\
 -\sqrt{\nu z(1-z)}&1-z\end{pmatrix},\qquad \nu=V^2/\delta .
$$
Both are effects since $\nu\le\delta$, by the two determinant tests. The basis change preserves $D_3$. It suffices to bound each summand even if the contraction is optimized separately.

Charge $4D_3$ on the output. Path two needs no input excess. Path three needs four on its positive ray. On path one take input price
$$ Y=\begin{pmatrix}\lambda&l\\l&l^2/5\end{pmatrix},\qquad l=-.017 .$$
Using the tensor inequality as in [GNE1](OFFSET-OPTIMUM.md), the lower diagonal block of the residual is at least $kD_3$. By Schur complementation it suffices that $\lambda I$ dominate
$$
 (c-1)D_3+\frac1k(2D_3-4N_3'-lI)D_3^{-1}(2D_3-4N_3'-lI)
$$
for either summand $N_3'$. Its maximum eigenvalue exceeds five, so Y is positive. The singleton eigenvalue is $c-1+(2+l)^2/k$. On the pair put $X=2D-4(z+d(b-z))-l$, $Y_0=4z-2-l$, $W=16\nu z(1-z)$. The diagonal entries and absolute off-diagonal are
$$
 g=(c-1)D+(X^2/D+W)/k,\quad h=c-1+(Y_0^2+W/D)/k,\quad
 j=\sqrt W\,|X/D+Y_0|/k .
$$
Add $B=4(D+2)+4+l^2/5+Q$ to the largest eigenvalue. This charge covers complex contractions by positivity of both input and output prices. The singleton is covered by the larger of the endpoint bounds on $B+h$ since Q is convex in z and h at zero equals the singleton.

### GNO3 · PROVED · Continuous certificate

The GNO block of [verify.py](../05-meta-and-planning/verify.py) checks the following rational enclosures. At z zero and one both $B+g,B+h$ are bounded respectively by 32.0252 and 31.998. For g expand $X=2(1-2z)D+u$ at the endpoints with $u=4d(za-b)-l$. Bound $u^2/D$ above by $.103^2/\delta$ at zero and $.137^2/\delta$ at one. All endpoint expressions are now quadratic in a,b with quadratic part bounded above by $-.3I$ by the sum and difference axes. At the recorded rational centers the value plus squared gradient divided by 1.2 suffices by completing the square. At a=1 a positive first derivative can be dropped. The same test gives less than 32 at both endpoints for the negative first sign and convexity covers intermediate z there.

The z-squared coefficients of $B+g,B+h$ are at least .06 by the respective lower bounds $16(\delta^2-\nu)/k$ and $16(1-\nu/\delta)/k$. Hence subtract $.06z(1-z)$ from the linear endpoint interpolation. The affine function $X/D+Y_0$ gives $j\le(.045+.034z)\sqrt{z(1-z)}$ by endpoint absolute values. Adding j bounds the largest eigenvalue. The resulting upper bound is strictly below T by squaring the positive gap before adding j and verifying the resulting quartic by Bernstein subdivision. No grid assumption enters this proof.

Consequently the balanced class has critical visibility in **[.94,.944115)** by GNN4 and monotonicity. The unrestricted interval remains **[.9303,.944115)**. At .94 a winning receiver would have to change the placement, for example by an unequal split, distributing the fourth path over more slots or filtering it. None is claimed sufficient. No priority or hardware validation follows.
