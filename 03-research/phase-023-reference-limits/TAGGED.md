# What a finite phase standard buys

## Record check

12 December 2026. Read [design](DESIGN.md), [route register](../../05-meta-and-planning/ROUTES-INDEX.md), [finite rail reference](../phase-007-finite-reference/FINAL-MEMO.md), [KT1–KT5](../phase-022-positive-kernels/TANGENT.md) and [priority record](bibliography/). The change from 007 is to put the reference at a physical displacement, and optimize over every number-conserving readout. The extension to arbitrary positive number n and the parity analysis were chosen after seeing the two unequal tangent weights. Compare [three labels](THREE.md) and [signal design](SIGNAL.md).

## Model and definition

Use the line domains and oscillator units of [KD1](../phase-022-positive-kernels/DISPLACEMENT.md). Write $Q=q/L$, $P=pL/\hbar$ for the unknown dimensionless translation and kick. The Weyl displacement is $W=\exp(z a^\dagger-\bar z a)$, $z=(Q+iP)/\sqrt2$. The self-adjoint quadrature in its exponent after multiplication by i is the rotation and rescaling of the position multiplication operator on the correspondingly rotated maximal domain. The oscillator is the Hermite spectral realization, and the total excitation has domain of square summability with weight $(1+n+j)^2$ on the two oscillator indices. Its spectral projectors are $\Pi_s$. Finite mean excitation puts the signal in the form domain, hence the domains of both first derivatives. Here $a,a^\dagger$ are closed weighted shifts on that form domain. Only first derivatives are taken unless additional moments are specified.

An independent phase standard is freshly prepared at the same frequency on levels zero through D. Cost is a hard ceiling $D\hbar\omega$ above vacuum and the actual mean $\hbar\omega\sum j p_j$, with $p_j$ the populations. The signal's phase relative to the drive can be engineered at preparation. The measurement commutes with total excitation in the spectral sense, equivalently the state is averaged over a common phase **after** W. The shift itself is driven. Arbitrary operators inside one degenerate sector and invariant classical memory are allowed. A sector POVM can be implemented abstractly by its square-root isometry into that sector times a charge-zero pointer, extended to a unitary sector by sector. No control Hamiltonian or cost for these unitaries is assumed. Randomizing the displacement axes independently and uniformly would make every statistic radial by a change of integration variable, giving zero derivative at the origin. That experiment is excluded.

Throughout, F denotes the ordinary classical Fisher matrix **before** independent erasure. A zero-mass cell has zero derivative by positivity and is omitted. A common erasure with recorded null gives incident information $\eta F$. The locally unbiased physical rms product is at least $\hbar/(\eta\sqrt{\det F})$, hence at least $2\hbar/(\eta\operatorname{tr}F)$, by KT3. Positive isotropic F and its inverse-information score estimator attain both bounds. Singular F cannot support the regular two-component estimate. All settings are fixed at the known origin. The record never conditions the input count on success.

## QT1 · PROVED · Sector converse

With a purified product probe $\Psi$ put
$$
 \xi_s=\Pi_s\Psi,\quad U_s=\Pi_s a^\dagger\Psi,\quad
 V_s=\Pi_s a\Psi,\quad B_s=\|U_s\|^2,\quad A_s=\|V_s\|^2 .
$$
Projectors act trivially on any purifying space. Sectors can be revealed before any invariant record. Erasing this tag replaces the complete score by its conditional expectation and subtracts the mean conditional covariance from F. This follows by summing the probability derivatives. In one sector and for a positive-mass effect E put $b=\sqrt E\,\xi_s/\|\sqrt E\,\xi_s\|$, $u=\langle b,\sqrt E U_s\rangle$, $v=\langle b,\sqrt E V_s\rangle$, linear in the second argument. For joint probability p including the sector the two derivatives satisfy
$$
 (\partial_Q p+i\partial_P p)/\sqrt p=\sqrt2(\bar u-v).
$$
Indeed the tangent vectors are $(U_s-V_s)/\sqrt2$ and $i(U_s+V_s)/\sqrt2$. Projection and the triangle inequality in the array of outcomes give
$$
 \operatorname{tr}F\ \le\sum_{s:\|\xi_s\|>0}2(\sqrt{B_s}+\sqrt{A_s})^2
 \ \le\ 2(\sqrt{N+1}+\sqrt N)^2,\qquad N=\langle a^\dagger a\rangle .
$$
The last step uses $\sum B_s=N+1$, $\sum A_s=N$ and Cauchy–Schwarz. These are form equalities. Finite partitions suffice for general outcomes by approximating the square-integrable scores by simple functions. The derivative measures are absolutely continuous by positivity and have square-integrable densities by the partition bound. Equivalently work with positive matrix densities on the finite span of the three vectors in each sector.

At positive N global equality requires lossless pooling, no missed nonzero tangents, $A_s=N B_s/(N+1)$ for every s, exhaustion of both projection bounds, and $v=-\sqrt{N/(N+1)}\,\bar u$ on the observed support. These conditions also suffice. Keeping raw tangents retains the information in parameter-dependent sector weights.

## QT2 · PROVED · Exact local region for a fixed number input

Take $|n\rangle$, $n\ge1$, $\alpha=\sqrt n$, $\beta=\sqrt{n+1}$. A reference density matrix R has diagonal $p_j$. Indices outside the ladder mean zero. The only populated sectors are $s=n+j$ for $p_j>0$ and their first probability derivatives vanish. In sector j define
$$
 b_j=\beta |R_{j-1,j}|/\sqrt{p_j},\qquad
 c_j=\alpha |R_{j+1,j}|/\sqrt{p_j},\qquad d_j=b_j+c_j .
$$
At zero the sector base is $|n,j\rangle$. Differentiating the product density matrix, the upper and lower signal neighbors $|n+1,j-1\rangle, |n-1,j+1\rangle$ couple to the base with precisely the indicated reference coherences. Rephase the two orthogonal neighbors independently. The normalized sector has the same first jet as a pure model with orthogonal arms of lengths $b_j/\sqrt{p_j},c_j/\sqrt{p_j}$. Thus in KT1 use
$$
 H_j=\frac{(b_j^2+c_j^2)I+i(b_j^2-c_j^2)J}{2p_j},\quad J_{12}=-J_{21}=1,\quad J_{11}=J_{22}=0 .
$$
For the tagged record take all sums $\sum p_j F_j$ with the KT1 matrix test (2) for each block. Three outputs per sector exhaust this region since rank is at most two. For a hidden sector and k labels take every choice of conditional masses and scores allowed by KT1 (1), use zero rows for unused labels, sum probabilities and derivatives first, then form F. This is an exact finite feasibility test at fixed D. Arbitrary completions on dark sectors are allowed. Local equality of jets makes the test necessary and sufficient even for mixed R.

In particular $\operatorname{tr}F\le 2\sum d_j^2$. The three rows of KD1 on lower, base and upper signal indices, compressed to arms present in the sector, give central probabilities $p_j/3$ and scores $\sqrt2 d_j e_i/\sqrt{p_j}$ with $e_i=(\cos(2\pi i/3),\sin(2\pi i/3))$. Distribute the orthogonal complement equally. This gives $F=(\sum d_j^2)I$ with tags and attains the product optimum. A diagonal reference gives zero. For optimization over R it suffices to consider real amplitudes $r_j=\sqrt{p_j}$. Indeed any R follows from this pure state by entrywise multiplication by its positive normalized correlation matrix, filled with identity on zero rows. A Gram factor gives a diagonal Kraus representation, so pulling any measurement back preserves the symmetry and labels. This dominance holds at finite displacement too.

## QT3 · PROVED · The optimum and the missing endpoints

Let M have subdiagonal $\beta$, superdiagonal $\alpha$, and all other entries zero, of size $D+1$. For a pure reference the tagged precision $\sqrt{\det F}$ optimized over the readout is
$$
 L(r)=\sum_{j:r_j>0}(Mr)_j^2,\qquad \sup_r L(r)=\lambda_D=\|M\|^2 .
$$
Use nonnegative amplitudes of norm one. Taking absolute values cannot reduce the full quadratic form. Full-support vectors are dense, which gives the supremum despite the omitted rows. Any missing index next to a positive entry loses a strictly positive term. On this connected path equality at positive $\lambda_D$ therefore requires full support. For mixed R equality then requires saturation of every adjacent coherence, making the Gram vectors parallel along the path and R pure.

For $D=0$ all signed information vanishes. For $D=2m\ge2$,
$$
 \lambda_D=\alpha^2+\beta^2+2\alpha\beta\cos(\pi/(m+1)).
$$
Indeed $M^\top M$ preserves parity. Its odd block has constant diagonal $\alpha^2+\beta^2$ and off-diagonal $\alpha\beta$, with positive unit top vector $v_k=\sqrt{2/(m+1)}\sin(k\pi/(m+1))$, $1\le k\le m$. Substitution gives the eigenvalue. Positivity identifies the unique top direction since an absolute-value maximizer has no zero by the row equations, and each eigenvector is fixed by its first entry. The even block has the same positive eigenvalues since the two rectangular maps of M between parities are transposes up to row and column reversal. In particular $M^\top v/\sqrt{\lambda_D}$ on even indices is a unit maximizer since the odd block of $MM^\top$ is the same constant matrix. Combine these disjoint unit vectors with coefficients $\sqrt t,\sqrt{1-t}$, $0<t<1$. This describes all optimal amplitudes and their mean cost by the formula above.

For $D=2m+1$ the supremum is
$$
 \lambda_D=\alpha^2+\beta^2+2\alpha\beta\cos\theta,\qquad
 \sin((m+2)\theta)+(\alpha/\beta)\sin((m+1)\theta)=0,
 \quad \frac{\pi}{m+2}<\theta<\frac{\pi}{m+1}.
$$
The even block starts with diagonal $\beta^2$, all other diagonals full. Reverse the odd block and only the first entry changes, to $\alpha^2$. Thus the even block wins strictly by positivity at the first site. In the even block the trial vector $v_k=\sin((m+1-k)\theta)$, $0\le k\le m$, satisfies every row except the first by the sine recurrence. The first gives the displayed equation. For $m\ge1$ the endpoints bracket a root by opposite signs, and positivity of the vector throughout the open interval forces uniqueness by simplicity and monotonicity of cosine. At $m=0$ divide by $\sin\theta$ in the open interval to obtain $\cos\theta=-\alpha/(2\beta)$, giving $\lambda_1=n+1$. Only one parity is present at the spectral optimum, making the actual readout blind. With odd mass t distributed over all odd levels and the remaining mass in the normalized even vector, the precision loss is at most $t\lambda_D$. No maximum exists.

In both parities $\lambda_D<(\alpha+\beta)^2$ and $D^2[(\alpha+\beta)^2-\lambda_D]\to4\pi^2\alpha\beta$ by the angle bounds and $2(1-\cos\theta)/\theta^2\to1$. These claims keep n fixed. At $\eta=4/5$ the product infimum is $\hbar/(\eta\lambda_D)$ when positive. This is a readout restriction in a known local displacement experiment. The intrinsic spread of the incoming oscillator is unchanged.
