# Exactly ten paths and the first gain from an eleventh

## Record check

13 December 2026. [Design and post-inspection test](../03-research/phase-039-training-cost/DESIGN.md#critical-rank-by-a-verified-root), [search](../03-research/phase-039-training-cost/bibliography/), [register through 039-468](../05-meta-and-planning/ROUTES-INDEX.md). Reopen 039-465 and 039-468 by solving primal and dual equations together in coordinates given by the eight physical signals. Use the [crossed GNZ displacements](SHIFT-GAMES.md) (.008,.065,2,.25), full temporal access after the pole, one classical blank, fair signs and axes and the [GOE storage rule](ONSET.md). The n paths are the entire coherent record before disclosure. No classical side information about the input survives outside this record except the blank flag. Each reader can postprocess its output when the axis becomes known. C is the unrestricted clean common probability, and $E_n(v)$ the optimal early probability after uniform path dephasing with amplitude visibility v. The question is strict excess over C, distinct from retaining half the clean gain.

## GOF1 · PROVED · A certificate for the minimum memory dimension

Let V contain the eight subnormalized transmitted columns and $H=V^\dagger V>0$. Use the bright span as the output space so V is square. A string s answers all four questions, with binary index in energy, momentum, delay and negative-position order and bit zero meaning plus. Let $D_s$ be diagonal with entry $1/8$ on the four selected signal indices and zero elsewhere. Write $F_s=V^\dagger M_s V$ for the common effects in signal coordinates. Up to the separately optimized blank, maximize
$$
 \sum_s\operatorname{tr}D_s F_s,\qquad F_s\succeq0,\quad \sum_s F_s=H .
$$
Congruence by the invertible V preserves ranks and is reversible.

**Criterion.** On a proposed active set S find a Hermitian Y and nonzero complex columns $x_s$ such that
$$
 \sum_{s\in S}x_s x_s^\dagger=H,\qquad (Y-D_s)x_s=0 .
$$
Require $Y-D_s$ strictly positive for inactive strings. For each active string fix one pivot component real positive and require the principal compression deleting that component strictly positive. This gives positivity with a one-dimensional kernel, since the kernel vector has nonzero pivot and every vector can be reduced by a multiple of it to the compressed space. The primal $F_s=x_sx_s^\dagger$ on S, zero elsewhere, attains the dual bound $\operatorname{tr}YH$ by the equations. For any optimal measurement each positive slack must have zero trace pairing with its effect. Thus every optimum vanishes off S and has $F_s=c_s x_s x_s^\dagger$ on S for $c_s\ge0$.

Fix phases as above. In the kernel equations drop only the imaginary part at the pivot on each column. It follows from the other equations because $x_s^\dagger(Y-D_s)x_s$ is real. If the resulting square real Jacobian is nonsingular, the matrices $x_s x_s^\dagger$ are real-linearly independent. Otherwise a real relation with coefficients $a_s$ would give a nonzero Jacobian null vector by perturbing $x_s$ by $a_s x_s/2$ and keeping Y fixed. Subtracting the two completeness equations therefore forces every $c_s=1$. This proves global uniqueness of the grouped optimal POVM from a local root certificate. It does not require that the polynomial system have no other roots outside the box.

## GOF2 · NUMERICAL · Verified root for the actual pulse

The [integer checker](critical.py) certifies this set in zero-based indexing:
$$
 S=\{0,1,2,3,4,7,12,13,14,15\}.
$$
All ten effects have rank one. Hence by [GOE1](ONSET.md) **the exact critical path count is ten**. Eight and nine paths have a strictly positive onset threshold. Ten or more allow strict excess for every $v>0$ by GOE4–5. This is a computer-assisted conclusion for the specified pulse with a proof of existence, without thresholding fitted eigenvalues. An explicit ideal encoder can be recovered by taking $X=[x_s]$ and $W=X^\dagger V^{-1}$, since $W^\dagger W=I$. For redundant paths split rows as below. The saved center must be refined to the root or physically calibrated to use this as an exact isometry.

### Integral enclosure

Use the [GNZ panel proof](SHIFT-GAMES.md#independent-integration) with the following strengthened numbers. The checker imports the squared normalization from [cross.py](cross.py), evaluates only the crossed case and uses fixed-point scale $10^{80}$, phase series through degree 90 and panels of width between .0001 and .001. Rounded support endpoints differ by at most $10^{-80}$. Real nodes lie strictly within .99 in standard coordinates. The positive weights and nodes reproduce each standard moment through degree 31 to less than $10^{-65}$ by rational checking. On the GNZ disks of radius .015 the unnormalized integrand has modulus below $10^6$. The geometric tail is at most $10^6(1/30)^{32}/(1-1/30)$ for each panel. Summing the integral and rule errors, including the moment residuals, costs below $10^{-34}$ per normalized entry since length is below 1.1 and squared normalization exceeds $10^{-6}$.

The GNZ fixed-point estimates scale down by thirty decimal places for elementary rounding. In particular the node and scaled width errors are below $10^{-78}$, the translated argument error below $10^{-71}$ and shape error below $10^{-66}$. The real phase Taylor error is at most $2^{91}/91!$ and recurrence rounding costs at most $180e^2\,10^{-80}$. Thus each complex amplitude error is below $10^{-62}$ and weight error below $10^{-72}$. Fewer than 18000 nodes, amplitudes bounded by 330 and the same normalization leave the total rounding cost below $10^{-46}$. Tiny rounded edge slivers have smaller cost. Allow $10^{-32}$ per real or imaginary coordinate including final flooring to $10^{-45}$. The positive Gram test on the computed center subtracts $10^{-8}I$, enough for this error and the perturbations below.

### Existence, uniqueness and stability

The [center](critical.json) contains 214 integers divided by $10^{45}$. Store upper triangular real then strictly upper imaginary parts of Y in row order. Next store all real parts of the ten columns in S order, followed by their imaginary parts omitting pivots 2,2,2,2,4,5,4,4,5,5 respectively. The 214 equations are the 64 independent Hermitian coordinates of completeness and 150 remaining real kernel equations. Use maximum vector norm and maximum absolute row sum for matrices.

Let F denote these equations, z the stored center and J the derivative at z. The checker obtains J exactly by quadratic centered differences, with simple forward differences on linear Y coordinates. A fixed-point elimination gives an approximate inverse B. Direct integer products verify
$$
 \|B\|_\infty<1.5\cdot10^9,\quad
 \|I-BJ\|_\infty<10^{-12},\qquad
 \|F_{\rm rounded}(z)\|_\infty<10^{-40}.
$$
A radius $r=10^{-12}$ changes the Jacobian by at most $40r$ in row norm. Each completeness entry has at most twenty real products, each kernel entry at most sixteen plus linear terms. Each product contributes at most twice the radius. Thus $u\mapsto u-BF(u)$ is Lipschitz below .061 on the closed box. Even with an additional $10^{-22}$ perturbation per real coordinate of H its displacement at the center is below $.16r$. It maps the box into itself and has a unique fixed point there. B and the derivative at every point of the box are invertible by the defect tests, so the fixed point solves the true equations. The contraction supplies a reproducible refinement procedure if more precision is required.

All pivots remain above .0002. Exact leading minors on realifications prove positive definiteness of six full inactive slacks and ten active compressions after subtracting $16r I$, covering every entry change by the row-sum bound. These tests certify the active set for the stated tiny Gram neighborhood. This radius is a sufficient mathematical stability certificate only. It is far below the experimental TV allowance.

## GOF3 · PROVED · The low-visibility coefficient for every fixed path count above onset

Here and below the numerical hypotheses for this application are GOF2 and the strict per-axis preferences in GOF4. The argument applies to any such unique rank-one optimum with fixed two requests. For $n\ge10$ fixed,
$$
 E_n(v)=C+K_n v^2+o(v^2)\qquad(v\downarrow0).
$$
To compute $K_n$, put $z_{si}=\overline{x_{s,i}}$. These are output amplitudes of the minimal encoder. For a request q (the first or second pair) let $R^q_a$ be the matrix in these ten paths obtained by summing $z_{\cdot i}z_{\cdot i}^\dagger/8$ over the two input indices selected by local answer a. Write $s_q$ for the two relevant bits of s. For each unordered pair s,t with $s_q\ne t_q$ form
$$
 D=R^q_{s_q}-R^q_{t_q},\qquad a=D_{ss}>0,\quad b=-D_{tt}>0,\quad h=D_{st}.
$$
Quantities a,b,h depend on q,s,t. With all multiplicities positive integers,
$$
 K_n=\max_{\sum_s m_s=n}
 \sum_{q,s<t:\ s_q\ne t_q}
 \frac{m_s m_t |h|^2}{m_t a+m_s b}.                                      \tag{1}
$$
In particular the gain from more paths can be calculated from the clean common optimum. The maximum is finite for each n.

### Proof for a fixed optimal population record

Each nonzero encoding row is a scaled copy of one of the ten optimal rows up to phase. This follows from GOF1 because every positive piece of a rank-one effect lies on its ray. Write the squared row factors for label s as positive weights summing to one. For two rows i,j of different local answers, define $a',b',h'$ as above on the split rows. Rotate these coordinates by a small unitary after the request, before reading the paths. More generally take $\exp(vG_q)$ with a fixed skew-Hermitian generator and zero diagonal. The coefficient from this pair in the average score is
$$
 2\Re(G_{ij}\overline{h'})-(a'+b')|G_{ij}|^2.
$$
Indeed on diagonal inputs the transition probability to a distinct row is $v^2|G_{ij}|^2+O(v^3)$ and the remaining probability stays on the original row. The off-diagonal inputs already carry v and the commutator contributes the displayed linear term at second order. The matrix exponential series bounds the remainder by a constant times $v^3$ for fixed generators and finite dimension. Choosing $G_{ij}=h'/(a'+b')$ and the conjugate negative in the reverse position attains $|h'|^2/(a'+b')$ for every pair simultaneously. Same-answer pairs need no rotation.

### Converse including encoders varying with v

Along any sequence approaching zero take optimal isometries and reader effects and pass to a converging subsequence by compactness. Write D for the fully dephased success of the current policy and $\delta=C-D$. The unrotated optimum is attainable, so $E_n(v)\ge C$. GOC1 implies $\delta=O(v^2)$: if $\delta>0$ then $A>D$ and $\delta\le v(A-D)$ with $(A-D)^2\le\delta[n(C-L)+(n-2)\delta]$. Consequently the limiting population record is optimal, and its nonzero rows split the ten rays. For any row with nonzero limit the preferred answer in each request is unique. A different optimal local answer would permit a different optimal grouping. The finite strictly positive row gaps persist along the subsequence.

For clarity, terms incident on rows tending to zero require a separate estimate. In input coordinates let $S_{ab}$ be the positive common dual slack for local answers a,b, namely $V(Y-D_{ab})V^\dagger$. Let $w_i$ be the adjoint of encoder row i, and $p_{ia},q_{ib}$ the two reader diagonals there. Then
$$
 \delta=\sum_{i,a,b}p_{ia}q_{ib}\langle w_i,S_{ab}w_i\rangle .
$$
For $i\ne j$ the first reader's off-diagonal term before multiplying by v is a sum of its entries $M^a_{ji}$ times the first-request reward matrix elements. Replace those elements by $-\sum_b q_{ib}\langle w_i,S_{ab}w_j\rangle$. The difference is independent of a and cancels by completeness. Since $|M^a_{ji}|\le\sqrt{p_{ia}p_{ja}}$, Cauchy–Schwarz on the positive forms bounds the sum by $\sqrt\delta\,\|w_j\|\max_{ab}\|S_{ab}\|^{1/2}$. The second request is identical with roles exchanged. By conjugation choose the vanishing row as j. These contributions are $o(v^2)$ after multiplication by v for fixed n.

On the remaining rows the total loss from wrong local decisions on diagonal inputs is at most $\delta$, since choosing the best answers on each path cannot beat C. Therefore wrong diagonal probabilities are $O(v^2)$. For any two remaining rows with the same preferred answer all wrong off-diagonals are $O(v^2)$ by positivity, as is the correct one by completeness. For distinct preferred answers only their two off-diagonals can contribute at order v, and they are negatives of each other up to $O(v^2)$. Write u for the entry of the first preferred effect between these rows. For every effect M the bound $M^2\preceq M$ implies that the sum of squared moduli from a wrong row to all rows preferring that effect is at most its wrong diagonal probability. Charge that diagonal loss across those pairs. Thus each pair costs at least $(a'+b')|u|^2+o(v^2)$ in the summed bound, with $a',b'$ the limiting gaps. Its off-diagonal contribution is at most $2v|h'||u|+o(v^2)$. Completing the square proves the same upper coefficient as the rotation construction. No uniform gap on vanishing rows was assumed.

For split weights l and r the contribution is $lr|h|^2/(la+rb)$. It is separately concave in each positive weight by differentiation. Averaging over the copies of each label can only increase the sum, so equal splitting is optimal at fixed counts. Any unused path can be filled by another split without decreasing the coefficient. This yields (1) for every subsequential upper limit and the matching construction gives the lower limit. No uniform remainder in growing n is claimed.

## GOF4 · NUMERICAL · The first extra path

The checker propagates the entire root box into the real and imaginary parts of each product. Each real product coordinate has error at most r times the sum of the four absolute center components plus $2r^2$. It verifies a strictly positive unconditional one-bit gap above $10^{-11}$ at every active row. Directed rational bounds in (1) give
$$
 .017590482<K_{10}<.017590483,\qquad
 .020945932<K_{11}<.020945933 .
$$
Only splitting string 12 or 15 can maximize the eleven-path coefficient. Complex conjugation of the dephased pulse amplitudes fixes the first four inputs and swaps both phase pairs. The common pole phase is removed by a fixed unitary. This symmetry toggles the last two answer bits and exchanges 12 and 15. Uniqueness therefore makes the two choices equal. The coefficient increases by about 19.08 percent. This is a relative increase of the leading excess over C as visibility tends to zero, not a nineteen-point change in detection probability. It has no established error bar at a specific nonzero visibility.

## Reproduction and limits

Run `python3 -I -S -B -W error 02-foundations/critical.py` from the root. See the [receipt](critical.txt). The verifier requires only Python integers, fractions and the registered [pulse definition](cross.py). The pilot used the GOE price and leading effect vectors transformed to the input Gram, NumPy 2.0.2 Newton steps, and residual refinement using fixed-point evaluations. The approximate inverse norm grew from around $3\cdot10^7$ to over $10^9$. Floating warnings and drifting last digits made a direct solver rank unreliable. Only the exact defect, contraction and slack tests enter the result. The ten paths are an information storage cost within an ideal model. They do not specify detector bandwidth or prove hardware feasibility. Priority and physical validation remain open.
