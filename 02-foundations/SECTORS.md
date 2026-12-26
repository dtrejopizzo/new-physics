# Independent conjugations change a fully optimized electron score

## Record check

13 December 2026. [Design and amendment](../03-research/phase-039-training-cost/DESIGN.md#independent-orientations-in-the-weak-coherence-limit), [literature screen](../03-research/phase-039-training-cost/bibliography/), [routes](../05-meta-and-planning/ROUTES-INDEX.md) through 039-493. [GOK4](THREE-REPORTS.md) left relative conjugation open. The input and timing are those of [GNZ](SHIFT-GAMES.md) and the ten-path certificate is [GOF](CRITICAL.md). All conclusions use that model. No priority or hardware claim.

## Experiment and answer

One incident electron has one of the eight equiprobable crossed shifts (.008,.065,2,.25) of GNZ. Keep the full aperture, common pole and classical loss flag. An arbitrary isometry of the eight-dimensional bright span into ten paths precedes storage. The reader then learns whether the request concerns energy and delay or momentum and position, makes an arbitrary POVM and finally learns the axis before guessing its sign. No bypass or separate path record. The same encoder serves both requests. It can be optimized anew for every noise level and device. There is no requirement to preserve a particular score upon total dephasing.

For $s=\pm1$ set
$$
 H_s=\begin{pmatrix}0&3&-si\\3&0&2\\si&2&0\end{pmatrix},
 \qquad M_{st}(v)=I_{10}+v(H_s\oplus H_t\oplus0_4).
$$
The storage map multiplies entries by M. Let $E_{st}(v)$ be the optimal unconditional early success. The parameter v scales amplitudes, so the largest off-diagonal modulus is $3v$.

**GOL1 · PROVED.** For $0<v<1/5$ strict diagonal dominance gives a positive definite unit-diagonal mask. Attaching pure path tags with Gram $\overline M$ and tracing them out implements it. All labelled tag experiments agree between ++ and +− for every number of classical reports. Compress the test to the orthogonal tag sectors, conjugate its effects in just the second sector and take their direct sum. This works in either direction. Each triangle has non-real loop product $6siv^3$ or $6tiv^3$. A single conjugation reverses both signs. Distinct edge moduli fix the vertex roles within a triangle.

**GOL2 · PROVED under the GOF certificate and the interval comparisons GOL3.** For sufficiently small positive v,
$$
 E_{+-}(v)-E_{++}(v)=2a v^3+O(v^4),\qquad
 0.0000408<2a<0.0000412 .
$$
Here a is the oriented cubic coefficient for the ordered answer strings (12,3,4) in one triangle. This disproves sufficiency of all classical path information for the free optimum on disconnected graphs. The common score is exactly the same C in both cases. Reading populations after the GOF encoder attains C, and pulling a common reader back through storage cannot improve on clean C. The theorem therefore also separates the gains from learning the pair early. The coefficient is an asymptotic slope after division by $v^3$, not a finite-v probability gap.

## Proof of the expansion

### 1. Every possible limiting encoder

At $v=0$ a reader observes only populations. On each path deterministic answers for the two requests together give one four-bit string. The optimum is C. By GOF1–2 the unique grouped optimum has ten nonzero rank-one effects with linearly independent matrices. Thus every optimal ten-path encoder is the GOF encoder up to path phases and permutation. Each axis has a strict preferred sign on every row by GOF4. Compactness of the isometry and finite answer POVM spaces forces all maximizing sequences as $v\to0$ into arbitrarily small neighborhoods of this finite list modulo phases. Path phases commute through entrywise storage and can be removed by the reader.

### 2. Why arbitrary POVMs reduce locally to analytic rotations

Fix one assignment and nearby encoder. For a request q write $R_b$ for the sum of bright column outer products selected by answer b on its two axes, each divided by eight. This already incorporates the request probability. The post-storage reward is $L_b=D_b+vW_b$, where $D_b$ is its diagonal part and $W_b=H\circ R_b$ with $H=H_s\oplus H_t\oplus0_4$. The optimized loss-flag contribution is constant. Let $b_i$ denote the strict local winner on path i and $P_b$ the diagonal projection onto its winning paths.

Use projectors $e^{-Z}P_b e^Z$ with Z skew-Hermitian and zero within each answer block. These are local coordinates on the flag of orthogonal decompositions with those ranks. Indeed the derivative of multiplication of an off-block exponential by a block-diagonal unitary at identity splits the full skew-Hermitian tangent space bijectively. At zero noise and Z zero the score has zero gradient and quadratic term
$$
 -\sum_{i<j:b_i\ne b_j} d_{ij}|Z_{ij}|^2,\qquad
 d_{ij}=(R_{b_i}-R_{b_j})_{ii}-(R_{b_i}-R_{b_j})_{jj}>0.
$$
This follows by expanding the transition probabilities to second order. The real analytic implicit function theorem applied to stationarity gives a local analytic solution in encoder and v. It solves the unrestricted POVM problem. For the rotated projections Q, stationarity under all unitary variations gives $\sum_b[Q_b,L_b]=0$. Thus $Y=\sum_b L_bQ_b$ is Hermitian and $(Y-L_b)Q_b=0$. On the orthogonal complement the slack is strictly positive at zero by strict preferences and stays positive by continuity, including for unused answers. Hence every POVM scores at most $\operatorname{tr}Y$ and the projections attain it. This argument applies separately to both requests.

### 3. Why optimizing the encoder does not change the cubic term

In a smooth local phase gauge write the encoder rows on the eight signals as $y_i^*$ with $\sum y_i y_i^*=H_{\rm in}$, the positive definite bright Gram. This is a smooth isometry manifold by whitening. Use a nonzero pivot on each row to remove its phase. At the GOF point $y_i=x_{s_i}$ the zero-noise loss from C equals
$$
 \sum_i y_i^*(Y_0-D^{\rm string}_{s_i})y_i
$$
by the GOF dual certificate, with $D^{\rm string}$ in input indices. Its quadratic term on a tangent is the same expression on the tangent vectors since each base vector is annihilated. A zero tangent cost requires $\dot y_i=c_i x_{s_i}$ by the simple kernels. The pivot gauges force real $c_i$. Differentiating completeness and using independence of the ten effects forces every $c_i=0$. The reduced Hessian is therefore strictly negative for the score.

For every nearby encoder the optimal reader value has zero first derivative in v at zero because the unperturbed projections are diagonal and W has zero diagonal. This holds identically in the encoder coordinates. Another analytic implicit function argument gives the unique local maximizing encoder displaced by $O(v^2)$, since the mixed derivative vanishes. Its improvement over the center is $O(v^4)$ by Taylor expansion. Together with step 1 this reduces the global envelope through cubic order to finitely many center evaluations. All remainders are bounded on a sufficiently small common neighborhood by the fourth derivatives of the finitely many analytic branches. No numerical radius for that neighborhood is inferred.

### 4. Coefficients at the centers

For different winners put
$$
 G_{ij}=\frac{(W_{b_i}-W_{b_j})_{ij}}{d_{ij}},
$$
and use zero otherwise. This is skew-Hermitian. The linear-in-Z noise term is $2v\operatorname{Re}\sum_{i<j}\overline{Z_{ij}}(W_{b_i}-W_{b_j})_{ij}$, obtained from the first commutator. Completing squares gives $Z=vG+O(v^2)$ and quadratic gain $\sum_{i<j}d_{ij}|G_{ij}|^2$ per request. Replacing Z by vG loses only $O(v^4)$ by stationarity and bounded Hessian. With $\operatorname{ad}_G B=GB-BG$, the cubic gain is therefore
$$
 \sum_i\left(\tfrac16\operatorname{ad}_G^3 D_{b_i}
                +\tfrac12\operatorname{ad}_G^2 W_{b_i}\right)_{ii}.
$$
Both coefficients add over triangles and requests. Each cubic diagonal term traverses three off-diagonal links in a closed walk. In a triangle each edge occurs once, so reversing the imaginary edge negates the cubic term. The quadratic term is orientation independent.

### 5. Select the branches

**GOL3 · NUMERICAL.** The two leading ordered placements are A=(12,3,4) and B=(15,0,7) in either block order. Strings use GNZ order, zero for plus, most significant bit first. The remaining four paths are isolated. Their permutations cannot affect the value. The leading quadratic coefficient lies in (.15063374165,.15063374170). Every other ordered six-tuple scores below .149813 at this order. The cubic terms for positive orientation lie in (.0000204,.0000206) for A and (−.0000206,−.0000204) for B.

They are exactly opposite. Remove the common pole phase and conjugate the inputs as in [GOJ2](PHASE-MASK.md). This exchanges the last two sign bits, mapping each string to its bitwise exclusive-or with 3, hence A to B. Uniqueness of the grouped GOF effects forces the conjugate rows up to phases, which do not affect optimized scores. This transformation also conjugates the mask. The odd orientation rule in step 4 gives the claimed opposite coefficients. Thus ++ has cubic gain zero in either placement, and +− selects $2a$ over $-2a$. The strict quadratic gap excludes the other placements for sufficiently small v. This proves GOL2. Simultaneous conjugation gives $E_{--}=E_{++}$ and $E_{-+}=E_{+-}$ at all admissible v.

## Reproduction and limitations

Run `python3 -I -S -B 02-foundations/sectors.py` at the root. The [checker](sectors.py) reruns [critical.py](critical.py) with the [GOF root center](critical.json) and its per-coordinate radius $10^{-12}$. It conjugates the certified row products to obtain the physical rewards. Real and imaginary interval endpoints are integers scaled by $10^{30}$ with outward division. Quadratic terms use squared edge weights 9,4,1. All $10!/4!=151200$ ordered placements are checked. Repeated commutators divide successively by 1,2,3 for the diagonal and 1,2 for the off-diagonal part. Subtracting the first local answer's reward from every answer leaves only a rotation-independent change in the summed score. [Receipt](sectors.txt) records the exact endpoint integers.

The exploratory NumPy search compared unequal triangles and equal triangles with edges (3,2,1) and (10,9,8). It selected the smaller equal integer weights after observing strong assignment separation. Only the recorded weights enter the certificate. No finite detector threshold, sampling feasibility or novelty follows from this selection. The same loss flag is kept in every game. This is not the Paper 02 covariance experiment. **OPEN.** Find a finite visibility with a certified free gap or a practical constrained test and compare that margin to gate and calibration costs.

## GOL4 · PROVED · A two-dimensional diagnostic restores the missing orientation

In a separate characterization experiment suppose the labelled pure tag $x_j$ can be supplied together with a chosen trusted qubit $r_j$, and that arbitrary joint binary measurements are available. Record two entire binary regions as defined in [GOK1](THREE-REPORTS.md), first on the bare tags and then on $x_j\otimes r_j$ for one fixed list of qubit rays. There exists a single list for each finite number of labels, independent of the tags, such that these two regions determine their Gram up to diagonal phases. They consequently determine every storage score whose final reader absorbs output phases. A one-dimensional auxiliary system cannot suffice in general by GOL1–3. This counts auxiliary Hilbert dimension under the specified product preparations. It does not count measurement settings.

To choose the list, require that the cyclic overlap product of the qubits along every simple cycle of length at least three in the complete label graph has nonzero imaginary part. Each requirement excludes the zero set of a nonzero real polynomial in unnormalized real and imaginary coordinates. Indeed on that particular cycle choose consecutive rays $|0\rangle$, $(|0\rangle+|1\rangle)/\sqrt2$, $(|0\rangle+i|1\rangle)/\sqrt2$ and repeat the last as needed. The product is $(1+i)/4$. A finite product of nonzero polynomials is nonzero, so generic lists work. Enumeration of rational coordinates avoiding the zeros terminates, and normalization preserves the condition.

The first region determines all moduli and the overlap graph. On a chordless cycle its principal determinant consists of fixed points and disjoint transpositions, known from the moduli and diagonal, plus twice the signed real part of the cyclic product z. The second determinant on the same labels gives the corresponding real part of zw where w is the known qubit product. These two real numbers determine z since $\operatorname{Im}w\ne0$. A chord splits any remaining cycle into shorter ones whose oriented products multiply to the original product times the squared chord modulus. Recursion gives all cycles. Matching along a spanning forest now fixes all phases up to diagonal gauge as in [GOI2](CYCLES.md). Conversely phases preserve both regions.

For the two triangles above the three displayed rays can be reused in each sector. On the tag Gram $\overline M$ the product is $-6siv^3$. After adjoining the qubits the orientation-dependent part of the three-by-three determinant is $3sv^3$. The two orientations therefore differ by $6v^3$. This is a determinant contrast, not a success probability. No tag or qubit access is granted to the electron reader in GOL2.
