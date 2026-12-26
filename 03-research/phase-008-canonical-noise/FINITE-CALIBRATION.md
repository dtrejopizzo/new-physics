# Equal calibration on any finite list, unequal optimal risks

## Record check

12 December 2026. Read the [design and addendum](DESIGN.md), [route register](../../05-meta-and-planning/ROUTES-INDEX.md), [canonical setting](CANONICAL.md) and [prior search](bibliography/). The negative statements 006-4 and 007-8 concern other receivers. The [Pauli and moment screen](bibliography/CALIBRATION-REVIEW.md) includes finite quadrature sets, explicit Hermite pairs, reflection ambiguities, Radon null spaces and Fisher expansions. Here the task is to split a scalar, optimized, rotation-invariant risk even when spectral data and entire one-dimensional laws are matched. A state ambiguity alone cannot do that.

## CN6 · NO-GO · Why a reflected pair alone fails

In the [canonical model](CANONICAL.md) changing the entire seed by parity reflects the outcome cloud. Complex conjugation in position representation reflects the momentum coordinate. The isotropic Gaussian prior and Euclidean loss are unchanged by both actions. Transport the estimator by the same reflection, or use the Fisher integral in [CN3](RISK.md). Hence even orthogonal indistinguishable partners of this type have identical risk. A perturbation odd under parity of a parity-invariant base, taken with either sign, has this defect. The next construction reverses just one of two coherences.

## CN7 · PROVED · No finite list suffices on the mean-energy class

**Theorem.** Fix any finite list of real quadrature directions, any finite nonnegative integer m, and any **positive** upper bound on mean oscillator excitation. Take any positive click efficiency. There exist two centred finite Hermite seeds below that bound with

1. identical **complete** quadrature laws on the list, including position and momentum if desired,
2. identical polynomial moments through degree m, identical isotropic covariance, identical full number law and identical spectrum,
3. strictly different **minimum** unconditional squared displacement risks for **every** isotropic Gaussian prior variance $s>0$.

The same pair works for all these priors. The loss, scale, resource class, gain, one copy, detection efficiency and absence of auxiliary labels are common. The theorem allows the maximum level to grow with the calibration list. It does not assert nonuniqueness at a cutoff independent of the number of directions. The complete one-dimensional noise laws match for the two parents and therefore so do the corresponding smeared marginal POVMs on arbitrary input states.

### Two invisible perturbations

Write $\chi_T(\xi)=\operatorname{tr}T\exp(i\xi^T R)$ with $R=(Q,P)^T$ in dimensionless units. Append the coordinate axes to the list, discarding duplicates and the zero vector. Take an odd integer k at least the number of lines and greater than $\max(m,2)$. Let P below denote a real nonzero homogeneous polynomial of degree k, a product of linear factors each vanishing on one of the lines, padded with arbitrary nonzero linear factors. Write $u=|\xi|^2/2$. Specify A and B by
$$
 \chi_A=iP(\xi)e^{-u/2},\qquad
 \chi_B=iP(\xi)L_N(u)e^{-u/2},\qquad N=2k+1,
$$
where $L_N(u)=e^u(d/du)^N(e^{-u}u^N)/N!$ and $L_N(0)=1$.

**Existence and support.** For $a=(Q+iP_{\rm op})/\sqrt2$ put $\beta=(i\xi_q-\xi_p)/\sqrt2$. For $j,l\ge0$,
$$
 \langle j+l|e^{i\xi^T R}|j\rangle
 =e^{-u/2}\sqrt{\frac{j!}{(j+l)!}}\,\beta^l L_j^{(l)}(u).
$$
Here $L_j^{(l)}(u)=\sum_{b=0}^j(-u)^b{j+l\choose j-b}/b!$. Expand $e^{-u/2}e^{\beta a^\dagger}e^{-\bar\beta a}$ on finite number vectors to get this identity. The trace pairs matrix entries of T with the transposed entries of the Weyl matrix. The lower matrix elements use $-\bar\beta$ in place of $\beta$. The normal ordering follows by the scalar commutator on analytic number vectors or by the explicit translation formula in CN1. For angular frequency $\pm l$ the radial polynomials $L_j^{(l)}$ have distinct degrees and nonzero leading coefficients. Thus every polynomial times this Gaussian has a unique finite matrix realization. The relation $\chi(-\xi)=\overline{\chi(\xi)}$ ensures self-adjointness by uniqueness. Both perturbations have trace zero and only odd angular frequencies, hence zero diagonal and sign reversal under oscillator parity.

The harmonic of order l in P has a radial factor $u^{(k-l)/2}$ after removing $\beta^l$ or its conjugate, with odd $1\le l\le k$. Thus A lives on levels 0 through k. For B the radial degree is $N+(k-l)/2$. Projection onto $L_j^{(l)}$ uses weight $u^le^{-u}$. Indeed Rodrigues' formula with $u^{j+l}$ and prefactor $e^u u^{-l}/j!$ gives the displayed associated polynomial. Integration by parts j times shows orthogonality against every lower degree, with the boundary terms zero. For $j\le k$ the coefficient in B therefore vanishes, since
$$
 \int_0^\infty e^{-u} L_N(u)\, u^{(k+l)/2} L_j^{(l)}(u)\,du=0,\qquad
 (k+l)/2+j\le2k<N .
$$
Thus B lives on levels k+1 through $D=N+k=3k+1$, disjoint from A. Both are nonzero. This deliberately loose cutoff has no optimality claim.

### Positive isospectral seeds

Let $U_D$ be uniform on levels 0 through D. Choose $b>0$ such that $b(\|A\|+\|B\|)\le1/[2(D+1)]$, using operator norms. Put
$$
 \tau_\pm=U_D+b(A\pm B),\qquad
 \sigma_\pm=(1-\epsilon)|0\rangle\langle0|+\epsilon\tau_\pm,\qquad 0<\epsilon\le1/2.
$$
These are positive and normalized. Parity on the second block alone conjugates one to the other and preserves each diagonal entry. The mean excitation is $\epsilon D/2$. Both perturbations vanish on all the lines and to order k at the origin, in the sense that derivatives of order less than k vanish. Fourier uniqueness gives equality of the entire quadrature laws. Differentiating gives equality with the diagonal base for all symmetrized moments through degree $k-1$. All products are defined on the finite number vectors. Commuting adjacent factors reduces any ordering to the symmetrized value plus lower-degree terms. In particular the common covariance is $(1/2+\epsilon D/2)I_2$.

### Why the optimized errors separate

Use $t=(1+s)^{-1}$ and rescale the click coordinate, averaged over shifts, to $Y/\sqrt{1+s}$. Denote the standard normal density on the plane by g. By [CN1](CANONICAL.md) the Fourier transform of this law for seed T equals
$$
 e^{-|\xi|^2/2}\,[e^{t|\xi|^2/4}\chi_T(-\sqrt{t}\xi)].
$$
The bracket is polynomial for every matrix used here. A monomial $(i\xi)^\alpha$ multiplying the Gaussian becomes $g\,{\rm He}_\alpha$ in the density, with $\mathrm{He}_\alpha=(-1)^{|\alpha|}g^{-1}\partial^\alpha g$. Integrating by parts gives orthogonality of distinct multi-indices with squared norms $\alpha!$ and $\partial_j{\rm He}_\alpha=\alpha_j{\rm He}_{\alpha-e_j}$. In particular unequal total degrees are orthogonal also for the Gaussian gradient inner product.

Write the two rescaled densities as $g h_\pm$ with $h_\pm=1+\epsilon F_\pm$ and
$$
 F_\pm=D_t+b\,t^{k/2}(a\pm b_t).
$$
Here $D_t$ is the density ratio for $U_D$ minus one, even. The real polynomial a corresponds to $-iP(\xi)$ of pure degree k in the Hermite expansion, and $b_t$ corresponds to $-iP(\xi)L_N(t|\xi|^2/2)$. In particular $b_t=a+$ terms of higher Hermite degrees and $a,b_t$ are odd. At t = 1 the law is the original Husimi density in real coordinates. At t = 0 the rescaled density is g by polynomial continuity. All coefficients are bounded on $0\le t\le1$. Both $h_\pm\ge1-\epsilon$ because $\tau_\pm$ are states.

For a density $gh$ define $J(gh)=\int|\nabla\log(gh)|^2 gh$. Integration by parts yields
$$
 J(gh)=4-\mathbb E_{gh}|x|^2+\int g\,\frac{|\nabla h|^2}{h}.
$$
The first two terms cancel in the difference. For either sign average the integrand at x and $-x$. Put $H=1+\epsilon D_t$, $U=\nabla D_t$, $v=a\pm b_t$, $W=\nabla v$ and $z=b t^{k/2}$. A direct common denominator gives
$$
 \frac12\sum_{\delta=\pm1}
 \frac{|U+\delta zW|^2}{H+\delta\epsilon z v}
 =\frac{|U|^2}{H}
 +z^2\frac{|H W-\epsilon v U|^2}{H(H^2-\epsilon^2 z^2v^2)}.
$$
The factor $\epsilon^2$ from the original gradient is outside this identity. The first term is common. Denote the second fraction after $z^2$ by $G_\pm(\epsilon,t,x)$. Every denominator factor $H,H+\epsilon z v,H-\epsilon z v$ is at least $1/2$. All numerators and their first $\epsilon$ derivatives are bounded by polynomials in $|x|$ uniformly in t. Thus
$$
 C=\sum_\pm\int g(x)\max_{0\le\epsilon\le1/2,\ 0\le t\le1}
 |\partial_\epsilon G_\pm(\epsilon,t,x)|\,dx<\infty.
$$
An effective upper bound is obtained by expanding the differentiated rational expressions, replacing each inverse factor by 2, all powers of t and $\epsilon$ by 1 and polynomial coefficients by their absolute values, then taking Gaussian absolute moments. At zero the integrated difference of fractions is exactly
$$
 4\int g\,\nabla a\cdot\nabla b_t=4\int g|\nabla a|^2=:4M>0 .
$$
The uniform remainder in this difference is at most $C\epsilon$. Rescaling Fisher information back and using [the exact risk identity](RISK.md) gives
$$
 R_-(s)-R_+(s)=
 \eta\,s^2 \epsilon^2 b^2(1+s)^{-(k+1)}(4M+\delta_s),
 \qquad |\delta_s|\le C\epsilon . \tag{4}
$$
Choose $\epsilon>0$ with $C\epsilon<2M$, $\epsilon\le1/2$ and $\epsilon D/2$ below the specified ceiling. This proves the strict inequality **uniformly in sign** for every $s>0$. There is no uniform positive gap as $s\downarrow0$, $s\to\infty$ or the energy ceiling tends to zero. A continuity argument at a fixed prior would not prove (4).

## CN8 · PROVED · The effect of a hard cutoff

If the seed is known to have levels 0 through D, then D+1 distinct quadrature directions modulo $\pi$ determine the entire seed. A finite matrix characteristic times $e^{u/2}$ is a polynomial in $\beta,\bar\beta$ with each exponent at most D, since the terms in the matrix identity are proportional to $\beta^{l+b}\bar\beta^b$ or their conjugates. For each homogeneous degree h the possible exponents of $\beta$ run from $\max(0,h-D)$ to $\min(h,D)$. After evaluation at angle $\phi$ and removal of known nonzero constants and a phase this gives a polynomial in $e^{2i\phi}$ of degree at most D. The radial coefficients on D+1 lines determine it by interpolation. Injectivity of the number-matrix expansion finishes the proof.

Conversely for any list of at most D lines with $D\ge1$, take a real product of D vanishing linear factors and phase $i^D$ in the construction of A. This gives a nonzero traceless self-adjoint perturbation supported at most on D, and small opposite perturbations of $U_D$ give indistinguishable states. This converse concerns full tomography only. It does not prove that D+1 calibrations are necessary for a scalar risk with extra side data. The [known finite-dimensional tomography literature](bibliography/CALIBRATION-REVIEW.md) bears on this result. CN7 is the stronger conclusion on risk when there is no common hard cutoff and the mean cost is still bounded.

For S distinct listed directions, k may be the least odd integer at least $\max(S,m+1,3)$ if the axes are already included. Thus the construction supplies a risk obstruction even with the explicitly known cutoff $3k+1$. For a fixed positive mean budget, a large enough list restores identifiability under a known hard cutoff. Exact calibration and stable inversion with noisy data are separate questions.
