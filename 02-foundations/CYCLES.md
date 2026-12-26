# What environment path tests miss

## Record check

13 December 2026. [Design](../03-research/phase-039-training-cost/DESIGN.md#fixed-probes-and-environment-phases), [precedents](../03-research/phase-039-training-cost/bibliography/), [register](../05-meta-and-planning/ROUTES-INDEX.md). Follow [GOH1](SPATIAL-NOISE.md) with fixed path preparations. This is an identifiability test, independent of the training count. Projective frame invariants have prior art. No priority claim.

## GOI1 · PROVED · Equal path information can hide different optimal scores

Take three orthogonal paths of one particle and storage $T_G(X)=G\circ X$ (entrywise). Let $s=\pm1$ and set
$$
G_s=\begin{pmatrix}1&1/2&-si/2\\1/2&1&1/2\\si/2&1/2&1\end{pmatrix},
\quad K=\begin{pmatrix}1&2&-2i\\2&1&2\\2i&2&-2\end{pmatrix},
\quad \rho_\pm=I/3\pm K/18.
$$
The leading minors of either G are 1, 3/4 and 1/4. These are realizable channels by attaching path tags as in GOH1. The tags for opposite s can be chosen as complex conjugates. Conjugating every POVM effect then preserves every conditional probability on labelled tags in either direction. This matches the attainable sets for all classical path decisions, including minimax error. The two matrices also have identical entry moduli and spectra.

K is traceless with absolute row sums at most six, so both inputs are density matrices. Fix them with equal priors and allow only the final reader to change. For Hermitian weighted difference D of two outputs the optimal success is $(1+\|D\|_1)/2$ since the positive spectral projection maximizes $\mathrm{tr}(ED)$ over effects by diagonalizing D. Here $D=T_{G_s}(K)/18$. The unscaled output has trace zero, squared trace moment 12 and determinant $-2-2s$ by expansion. Its characteristic polynomial is $x^3-6x+2+2s$. The spectra are respectively
$$
\{2,-1+\sqrt3,-1-\sqrt3\},\qquad \{0,\sqrt6,-\sqrt6\}.
$$
The optimal scores are therefore $1/2+(1+\sqrt3)/18$ and $1/2+\sqrt6/18$. The difference comes from the product around the triangle, $G_{12}G_{23}G_{31}=si/8$, relative to the coherent probe. All path populations agree between hypotheses only if their diagonals coincide, which is not required here. Each input is held identical across channels.

## GOI2 · PROVED · Complete test for labelled finite paths

Two such channels agree on optimal success for every fixed binary ensemble (arbitrary priors and mixed inputs) iff their moduli and oriented products along a fundamental cycle basis of the common nonzero graph agree.

Necessity. For every Hermitian H and real t, split $H-tI$ into its positive and negative parts. Divide their traces by the sum to obtain priors and normalize the parts to obtain states. One-sign cases have known norm by trace preservation. Agreement thus implies equal $\|T_G(H)-tI\|_1$ for every t, using unitality. Its slope jumps by twice the multiplicity at each eigenvalue. Consequently output spectra coincide. Testing a single Hermitian unit edge recovers its modulus. For each fundamental simple cycle of length at least three take H supported only on that cycle with zero diagonal, forward weights one except for one weight z of modulus one and conjugate reverse weights. Restrict to its vertices by dropping the known extra zeros. In the determinant, disjoint transpositions contribute only known moduli. The only other permutations with nonzero contribution are the two full orientations, giving twice the real part of z times the forward product inside the real part, with sign $(-1)^{m-1}$ for length m. Taking z equal to 1 and i recovers both components.

Sufficiency. On each spanning tree choose vertex phases recursively from a root so diagonal unitary conjugation matches every tree edge. Each remaining chord is fixed by its cycle product since the tree factors are nonzero. This also proves sufficiency of moduli alone on forests. Diagonal conjugation can be absorbed into the final reader.

**Scope.** With conjugation-closed free preparations and readers, conjugating both transfers a strategy between the two channels at equal success. GOI1 needs a calibrated fixed input and does not change the optimized Paper 02 bound. Neither result implies internal constituents. **OPEN.** Does a fixed encoder for the [crossed pulse](SHIFT-GAMES.md) exhibit a gap exceeding calibration uncertainty?
