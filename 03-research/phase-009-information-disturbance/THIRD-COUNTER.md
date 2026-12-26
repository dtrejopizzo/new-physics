# Three counters can hide the weakest direction

12 December 2026. This test extends the two-counter calibration after inspection of [ID14–ID16](SECTORS.md). Keep all three source preparations, retain every occupation pattern and add one counter. The question is whether the central Fisher spectrum still follows from those calibration laws. A difference in the least eigenvalue would distinguish worst-direction reconstruction even after free changes of signal basis.

## Record check

Read the [protocol](DESIGN.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [word gradients](COINCIDENCES.md), [fidelity bound](FRONTIER.md) and [sector proof](SECTORS.md). Checked the [brief](../../01-context/RESEARCH-BRIEF.md) and project record for occupation sectors, principal minors, passive dilation, three counters and response Gram matrices. The [counter review](bibliography/TOMOGRAPHY-REVIEW.md) covers changes of basis and auxiliary measurements. The [occupation review](bibliography/MOMENTS-REVIEW.md#occupation-sector-extension) and [preprint catalogue](../../00-references/occupation-calibration/) cover pattern determinants and geometry up to symmetry. ID14 derives the complex Hermitian pattern determinant. See [Launay et al., preprint v5, p. 6, Proposition 1](../../00-references/occupation-calibration/1802.08429v5.pdf) for the antecedent. [Chatterjee et al., preprint v1, p. 3, Theorem 1.1](../../00-references/occupation-calibration/2410.01961v1.pdf) address equality of principal minors for a pair of matrices. Here that equality holds pointwise along a scalar family. The unknown is the response to **polarized** inputs given three unpolarized laws. The earlier [mixed-input obstruction](../phase-007-finite-reference/INSTRUMENT.md) requires averaging single-particle laws. Priority for the example is open.

## ID21 · PROVED · Equal calibration laws with different reconstruction accuracy

For two signal modes and any finite number of counted modes at least three, the three complete distributions of ID15 need not determine the gradient Gram or the least central Fisher eigenvalue. The fixed-effect fidelity ceiling and central Fisher trace still agree by ID14.

**Receivers.** Use the following dimensionless transfer and background compressions for $s=\pm1$.
$$
 T=\frac14\begin{pmatrix}1&0\\0&1\\1&1\end{pmatrix},
 \qquad K_s=\frac1{16}\begin{pmatrix}
 4&si&i\\-si&8&i\\-i&-i&6
 \end{pmatrix},\qquad H=TT^*.
$$
Both $K_s$ and $R_s=I-K_s-H$ are positive definite. In units of $1/16$, the first has diagonal $(4,8,6)$ and off-diagonal absolute row sums $(2,2,2)$. The second has diagonal $(11,7,8)$ and sums $(1+\sqrt2,1+\sqrt2,2\sqrt2)$. Strict dominance suffices by bounding the off-diagonal quadratic terms with $2|u_i u_j|\le |u_i|^2+|u_j|^2$.

Use eight input modes ordered as two signal rails, three filled auxiliaries and three empty auxiliaries. Take the first three rows of the passive single-particle unitary to be
$$
 B_s=[\,T\ \ K_s^{1/2}\ \ R_s^{1/2}\,].
$$
Indeed $B_sB_s^*=I_3$. Project the eight coordinate vectors in order onto $\ker B_s$ with $I_8-B_s^*B_s$, orthonormalize while skipping dependent vectors, and take their adjoints as the last five rows. This gives a unitary for either sign. Counting the first three outputs on a signal occupied-subspace projector X gives covariance $K_s+TXT^*$. The background preparation is identical for the two networks.

The cost class allows any one fixed passive eight-mode unitary per receiver, a common phase reference, one fresh auxiliary Slater state per trial and three ideal occupation counters. All eight words are kept. There is no switching, heralding or access to the other five outputs. Each calibration uses a separate preparation, with the centre realized by a fair mixture of the two rail inputs. Both networks have the same T and auxiliary charge. The cost model places no further price on the individual unitary entries. It gives no matched drive or bandwidth claim for the aperture of phase 005.

**Calibration equality.** For word j let $L_j$ mark holes on the diagonal and put
$$
 f_{s,j}(t)=(-1)^{\operatorname{tr}L_j}\det(K_s+tH-L_j).
$$
The only sign-dependent entry above the diagonal in the scaled matrix $16(K_s+tH-L_j)$ is $si$ at position 12. Its modulus is fixed. The cyclic product of entries 12, 23 and 31 is $si(t+i)(t-i)$ and has zero real part for real t. The Hermitian determinant therefore agrees for both signs at every real t. In fact, with $z_t=(t+i)/(t-i)$ and $U_t=\operatorname{diag}(z_t,z_t,1)$ one has
$$
 K_-+tH=U_t\overline{(K_++tH)}U_t^* .
$$
This symmetry depends on t. It need not survive replacing $tI$ by a polarized input.

The empty and doubly occupied probabilities are $f_{s,j}(0)$ and $f_{s,j}(1)$. Each of the two single-rail updates has rank one, so its probability equals the baseline plus the directional derivative along that update. The derivatives sum to $f'_{s,j}(0)$ by linearity, including at a singular baseline. Thus the mixed-one probability is $w_j=f_{s,j}(0)+f'_{s,j}(0)/2$. This proves full calibration equality without assuming that the one-electron mixture is quasifree.

**Separation.** Write $p_j(r)=w_j+d_j\cdot r$ with the Pauli convention of [the direct check](INDEPENDENT.md). The following integers are all in units of $1/8192$.

| Word | Empty | Centre | Both | $d_j$ for $+$ | $d_j$ for $-$ |
|---|---:|---:|---:|---|---|
| 111 | 348 | 480 | 648 | (64,20,20) | (64,−4,28) |
| 110 | 644 | 704 | 760 | (−64,12,44) | (−64,−28,36) |
| 101 | 388 | 480 | 568 | (64,12,76) | (64,36,68) |
| 100 | 668 | 640 | 584 | (−64,−44,116) | (−64,−4,124) |
| 011 | 1156 | 1376 | 1592 | (192,−52,−116) | (192,−28,−124) |
| 010 | 1948 | 1792 | 1608 | (−192,20,−204) | (−192,60,−196) |
| 001 | 1180 | 1248 | 1288 | (192,20,20) | (192,−4,28) |
| 000 | 1860 | 1472 | 1144 | (−192,12,44) | (−192,−28,36) |

To obtain the entries, take each gradient component as half the probability difference on its two pure Pauli poles. For $2X$ with diagonal $(x,z)$ and upper entry $a+ib$, the scaled matrix $32(K_s+TXT^*-L_j)$ has diagonal $(8+x,16+z,12+x+z+2a)-32\operatorname{diag}(L_j)$ and cyclic entries
$$
 u=a+i(2s+b),\quad v=z+a+i(2-b),\quad q=x+a-i(2+b).
$$
For diagonal $(l,m,n)$ the determinant is $lmn-l|v|^2-m|q|^2-n|u|^2+2\Re(uvq)$. Multiply by the hole sign and divide by $32^3$. In particular the positive y pole uses $b=-1$.

The Gram entry $8192^2 d_{111}\cdot d_{100}$ is $-2656$ for the plus network and $-608$ for the minus network. No common orthogonal change of signal coordinates accounts for the difference. The inner products along edges of the word cube are fixed since summing two adjacent patterns ignores one counter. This entry links two words that differ in two positions.

From $F_s=\sum_j d_jd_j^T/w_j$, direct substitution gives
$$
 \operatorname{tr}F_s=\frac{8295242321}{324399595520},
 \qquad \det F_- - \det F_+=\frac{288389}{74741666807808000}>0 .
$$
In fact, at $h=42259/50000000$ the signs of the three leading minors of $F_s-hI$ from the table are $(+,+,-)$ for $s=+1$ and $(+,+,+)$ for $s=-1$. A negative determinant forces a negative eigenvalue and Sylvester's criterion gives strict positivity in the second case. Thus
$$
 \lambda_{\min}(F_+)<0.00084518<\lambda_{\min}(F_-).
$$
Both have full rank by positive determinants and the Gram representation. The strict separation changes the sharp central inverse norm per incident trial. Its small magnitude supplies no experimental resolution guarantee.

For each additional counter append an independent pair of one filled and one empty auxiliary mode, mix them equally and count one output. This multiplies each old law and gradient by $1/2$ for either new bit. Every word remains possible, each original Fisher contribution is recovered by summing its two copies, and the unequal Gram entries scale by the same positive factor. For one counter the two gradients are opposites and their length is known by ID14. Together with ID15 this shows that three counters are necessary and sufficient for this ambiguity.

## ID22 · NUMERICAL · Exact finite replay

Run the [program](checks/third.py) from the phase directory with Python 3.9.6 or later.

~~~sh
python3 -I -S -B -W error checks/third.py
~~~

The [saved output](experiments/third.txt) uses CPython 3.9.6. The program evaluates signed determinants with Gaussian integer components, using integer probabilities on a common scale and rational arithmetic for Fisher entries and minors. It checks positivity, normalization, agreement of the three antipodal averages, all three calibration laws, every sector identity, the Gram difference, equal traces, the determinant gap and both inertia tests. It has no external inputs, random samples, fits or rounding error. This replay checks a finite example using the same determinant law. It does not test physical implementation or priority.
