# CLOSED · Exact marginal value of a fourth measurement effect

## Record check

[249-1](../phase-249-joint-price/FINAL-MEMO.md) reopens by retaining the channel at equality in the diagonal problem. Use [TSO1](../phase-243-three-symbol-optimum/FINAL-MEMO.md), [DPH1](../phase-245-dephasing-price/FINAL-MEMO.md) and [FRO1](../phase-247-fourier-readout/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN.

## REF1 · PROVED · Equality at three active labels

Use DPH1's ideal b=1/2 qutrit cut with arbitrary encoding channel, storage dephasing D_v, and four measurement effects assigned two antipodal pairs. Scores are conditional pre-pilot cosines. With one effect zero and v<1, achieving C=3√3/8 forces, up to coordinate permutation and orientation of the phase plane:

1. The three active labels are −e,w,−w with e,w orthogonal.
2. The measurement is the coordinate measurement.
3. The encoding channel is the FRO1 basis change followed by entrywise multiplication by a positive semidefinite matrix with diagonal one.

Indeed at most three labels give at most C at both endpoints. Equality requires equality at complete dephasing. The diagonal measurement is a mixture of deterministic coordinate assignments. Every assignment with positive weight must be injective since two labels give at most 1/2. Hence no row can have two choices: fixing the other two leaves only one label. Positivity forces all off-diagonal entries of each effect to vanish by the two by two minors. TSO1 equality forces the right angle, with the singleton having central probability 1/4.

The pulled-back three effects are uniquely determined. In FRO1 at zero visibility the three active dual slacks have one-dimensional kernels on their assigned coordinates and are strictly positive on the complements. Conjugate these slacks back through the FRO1 unitary. At equality each pulled-back effect must be supported in its respective kernel since the nonnegative slack traces sum to zero. Completeness fixes the coefficients. Thus the channel takes each corresponding input basis state to the assigned pure coordinate state. Each Kraus matrix in these bases must be diagonal since its column contributes a positive summand to a pure output. The Gram matrix of diagonal entries gives the claimed correlation matrix. Conversely all these encoders achieve C with the coordinate measurement.

## REF2 · PROVED · Uniform right derivative in minimum effect trace

Let f(v,z) be the maximum score when the smallest measurement effect trace is exactly z. Write r=√3. Uniformly for 0≤v≤1 as z decreases to zero,

    f(v,z) = C + z g(v) + o(z),
    g(v) = [√(3(3+v)²+64v²) − r(5−v)]/32.

To prove this relabel a minimum effect as the missing positive e direction (before imposing any angle condition). Write it zH with H positive of trace one. The other effects are R G_i R where R=√(I−zH) and G is a three-outcome POVM, by invertibility for z<1. Use A_i for the payoff matrices after channel and noise as in DPH1, and A₄ for the fourth. The score expands as

    Σ tr(G_i A_i) + z tr H [A₄ − Σ (G_i A_i+A_i G_i)/2] + O(z²).

The remainder is uniform by scalar Taylor on [0,1/2] applied spectrally and bounded payoff norms. The constant term is at most C. At equality for v<1, REF1 shows the bracket is the negative unused FRO1 slack divided by 16, multiplied entrywise by a correlation matrix: coordinate projections commute with this entrywise operation in left and right multiplication. Such a map preserves positivity by the diagonal Kraus representation and fixes identity. Thus it cannot increase the largest eigenvalue. The smallest scaled slack eigenvalue comes from the symmetric two by two block in FRO1, since its lower diagonal r(1−v) is no greater than the antisymmetric eigenvalue. Its negative divided by 16 is g(v).

For a lower bound take the FRO1 encoder, G the coordinate measurement and H a projector on a minimum slack eigenvector. The other traces are at least 1−z so this attains the claimed linear term uniformly. For the upper bound, along any sequence z→0 take a converging subsequence of maximizing channels, normalized POVMs, labels, H and visibilities. The constant term must approach C by the lower bound. If the limiting visibility is below one, the preceding equality calculation bounds the limiting linear coefficient by g at that limit. At visibility tending to one instead use JEP1 with β=1/2 for the intact score and the dephased ceiling C. Its coefficient λ equals g(1): in units r/16 the two characteristic polynomials are (3−x)(1−x)−25/3 and (4−x)(−x)−16/3, identical. This proves uniformity by contradiction. See the [polynomial checks](checks/rare.py).

## REF3 · PROVED · An earlier transition would require finite probability and a kink

Let v₀=(√57−3)/8. The sign of g is negative below v₀ and positive above by the FRO1 determinant. Thus on every closed interval [0,V] with V<v₀ all strict gains require z bounded away from zero, uniformly over encoders and angles. The zero slope at v₀ does not determine the second-order term.

Trace is not a probability. To translate this condition, let S be the sum of the three best diagonal row payoffs as in PDI1. For any winning strategy S>(C−vQ)/(1−v), Q=1/√2, by interpolation. Each row contributes at most 1/4 by the positive trace of an input quadrature. Hence each contributes at least S−1/2, and its mean population is at least this amount since the first harmonic modulus is bounded by the phase average of a nonnegative probability. After D_v the average state dominates (1−v)(S−1/2) times identity. Every conditional measurement outcome therefore has average probability at least

    z [C−1/2−v(Q−1/2)],

with positive bracket through v₀. This concerns the four phase labels on the pass branch before the pilot correction.

If the true onset v_c is strictly earlier than v₀, take improving strategies at visibilities decreasing to v_c. A compact limit attains C there with positive minimum trace. Its diagonal score is strictly below C by JEP2 (or the binary bound). Its affine score therefore has strictly positive slope. The optimized curve has positive right derivative at v_c and zero left derivative by the plateau. Thus differentiability at onset would force v_c=v₀. This implication does not establish differentiability.

## OPEN

Decide whether a finite fourth probability can preempt the local onset. Seek a joint bound valid away from the coordinate measurement or a certified competing strategy. Priority remains open.
