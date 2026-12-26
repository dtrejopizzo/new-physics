# When do the changing fermion modes retain all binary information?

2026-12-12 · [Design](DESIGN.md) · Routes 003-1 and 003-2

## Record check

The [register](../../05-meta-and-planning/ROUTES-INDEX.md) covers one-mode overlaps in 002. The [opening search](bibliography/) and project and context searches for truncation, fermionic covariance, mode discrimination, spectators, Wick and Pauli pairs found no earlier two-counter decision law here. Zhang and Rajabpour's maximal-difference truncation is an important prior method. The issue is exact retention of one-copy distinguishability at fixed mode count. Extending the calculation to arbitrary gauge-invariant quasifree covariances with a traceless rank-two difference is a post-design generalization. Priority requires a separate comparison.

## Definitions

Use a separable complex one-particle Hilbert space H with inner product linear on the right. For each hypothesis take a gauge-invariant quasifree state on the canonical anticommutation relation (CAR) algebra, specified by a bounded covariance $0\le K_\pm\le I$. In a finite orthonormal list its matrix entries are $K_{ij}=\langle a_j^\dagger a_i\rangle$. Normally ordered correlations are determinants of the corresponding pairings, with annihilators in reverse order. Anomalous pairings vanish. The one-particle matrices are not many-body density matrices. No global trace-class hypothesis on the sea is used.

Write $C=(K_++K_-)/2$ and assume
$$
 K_+-K_-=\Delta=d(P_e-P_v),\qquad d>0,\quad e\perp v,\quad
 \|e\|=\|v\|=1,\quad P_z=|z\rangle\langle z|.
$$
This is exactly a nonzero self-adjoint rank-two difference of trace zero. Put $S=\operatorname{ran}\Delta$, $P=P_e+P_v$. Write $a=\langle e,Ce\rangle$, $b_0=\langle v,Cv\rangle$. Reverse the hypotheses and exchange e and v if necessary to have $a\ge b_0$. Each lies in $[d/2,1-d/2]$ by positivity of both states and their complements.

The hypotheses are equiprobable. Each captured mode experiences the same vacuum attenuation with transmissivity $0<\eta\le1$, realized by mixing its annihilator with an independent initially empty mode with amplitudes $\sqrt\eta,\sqrt{1-\eta}$. This scales K to $\eta K$ and preserves the determinant rule by multilinearity. Equivalently apply this channel to every mode before selecting the readout. No access to the loss ports. Use total variation $V=\tfrac12\sum_y|p_+(y)-p_-(y)|$. The best decision guesses the larger probability at each word, giving success $(1+V)/2$ since $\max(p,q)=(p+q+|p-q|)/2$.

## Theorem M1 — PROVED

The best score $V_S$ over all measurements on the two lossy modes in S is
$$
 V_S=\eta d[1+\eta(a-b_0)].
$$
The following three conditions are equivalent for each fixed positive efficiency.

1. $[P,C]=0$.
2. No measurement on the entire attenuated system improves on $V_S$.
3. Every pair of orthogonal occupation counters with at least one individually optimal counter scores at most $V_S$.

When the commutator is nonzero, retaining one of e or v and rotating the other toward a mode with zero one-body difference strictly improves on the best measurement within S. The improvement can be arbitrarily small. The theorem concerns binary distinguishability and gives no general sufficiency claim for other statistical tasks.

### Lemma M2 — PROVED. The four probabilities

A normalized gate h alone gives distance $|\eta\langle h,\Delta h\rangle|\le\eta d$, with equality only for e or v up to phase by the spectral decomposition. Its one-mode states are diagonal by gauge invariance. Fix e and choose a unit $h\perp e$. Set
$$
 k=|\langle v,h\rangle|^2,\quad b=\langle h,Ch\rangle,\quad
 L=\eta(b-ak).
$$
In this two-mode basis the difference of one-body matrices is $\eta d\,\operatorname{diag}(1,-k)$. If the compressed attenuated covariance is M, the probabilities of words 11, 10, 01, 00 are respectively
$$
 \det M,\quad M_{11}-\det M,\quad M_{22}-\det M,\quad 1-\operatorname{tr}M+\det M.
$$
Indeed $n_e,n_h$ are commuting projections by the CAR and Wick's rule gives $\langle n_e n_h\rangle=\det M$. Positivity also follows by diagonalizing M, whose eigenvalues lie in $[0,1]$. The density matrix is block diagonal in particle number. Its one-particle block is $M-(\det M)I_2$ in the ordered basis $|10\rangle,|01\rangle$, since off-diagonal pairings act only in that block. The off-diagonal entries are identical for the two hypotheses. The difference of the two density matrices is therefore diagonal in the count basis. Dividing its four entries by $\eta d$ gives

| Word | 11 | 10 | 01 | 00 |
|---|---|---|---|---|
| Difference divided by $\eta d$ | $L$ | $1-L$ | $-k-L$ | $L-1+k$ |

This follows by expanding the two determinants about their midpoint. Every POVM on the same two modes produces probability differences obtained from these four numbers by a stochastic map of diagonal effect entries. The triangle inequality bounds its distance by the occupation result. Equality requires no cancellation of opposite signs within any output. The occupation measurement reaches it.

Since $-k\le L\le1$, word 10 has nonnegative difference and 01 nonpositive. Adding the positive parts gives
$$
 \frac{V(e,h)}{\eta d}=1+\max\{0,\ \eta(ak-b),\
                    (1-\eta a)k-(1-\eta b)\}. \tag{1}
$$
The last two alternatives cannot both be positive since their sum is $k-1$. For $h=v$ equation (1) gives $V_S$. The benchmark already allows arbitrary processing and ancillas independent of the input after capture.

### Proof of the equivalence

If $[P,C]=0$ both full covariances are block diagonal on $S\oplus S^\perp$ and identical on the second block. Attenuation preserves this. On any finite list in the complement the restricted density matrices are the product of the two-mode states and the same spectator state. To see this, order the S modes first in the occupation basis. A determinant of pairings factors across the two blocks after permutation. Odd factors in either block vanish, and the fermionic reordering signs cancel for products of even operators. These monomials span the finite algebra, giving the stated product under the ordered Fock identification. Tracing an effect against the fixed spectator state gives an effect on S. For infinite H the finite CAR algebras along a basis containing e and v are norm dense in the CAR algebra. Every effect is approximable by finite effects by approximating its square root and normalizing the resulting positive approximants to norm at most one. Binary testing needs only one effect after grouping decisions. This proves 1 implies 2. Condition 2 immediately implies 3.

For the converse let $r_v=\|(I-P)Cv\|$ and $r_e=\|(I-P)Ce\|$. If $r_v>0$ take $w=(I-P)Cv/r_v$ and
$h=v\cos\theta-w\sin\theta$. With $c=\langle w,Cw\rangle$ and $\beta=a-b_0$,
$$
 ak-b=\beta\cos^2\theta+2r_v\sin\theta\cos\theta-c\sin^2\theta .
$$
The right derivative at zero is $2r_v>0$. Thus (1) strictly exceeds the benchmark for small positive angles. Explicitly the maximum of this expression in the indicated plane is
$$
 \beta+\frac{\sqrt{(\beta+c)^2+4r_v^2}-(\beta+c)}{2}.
$$
This follows by diagonalizing the real symmetric two-by-two form with diagonal $\beta,-c$ and off-diagonal $r_v$. The maximizing direction is its top eigenvector.

If $r_e>0$ retain v, exchange hypothesis names so v has positive sign, and use $h=e\cos\theta+w\sin\theta$ with $w=(I-P)Ce/r_e$. The *last* alternative in (1) becomes
$$
 \eta\beta\cos^2\theta+2\eta r_e\sin\theta\cos\theta
 -(1-\eta c)\sin^2\theta .
$$
This too has strictly positive derivative. A nonzero commutator forces at least one nonzero residual since C is self-adjoint. This proves 3 implies 1. The gain is first order in the rotation, whereas the change in the individual second-counter contrast is second order. No third counter is measured.

## Corollary M3 — PROVED. Exact optimum with one individually optimal readout

For each ordering $(x,y)=(e,v),(v,e)$ let $Q=I-P_x$, $B=QCQ|_{x^\perp}$ and $\alpha=\langle x,Cx\rangle$. On $x^\perp$ form
$$
 R=\eta(\alpha P_y-B),\qquad
 U=(1-\eta\alpha)P_y-(I-\eta B).
$$
The optimum is
$$
 V_{\rm keep}=\eta d\left[1+
 \max_{(x,y)}\max\{0,\sup\sigma(R),\sup\sigma(U)\}\right]. \tag{2}
$$
Indeed (1) optimizes the maximum of finitely many quadratic forms on the unit sphere, and the only allowed first modes were identified in M2. This is a sharp value for the constrained problem. M1 compares even with all measurements in S. No optimality over arbitrary pairs outside S is needed or asserted.

For either operator write $qP_y-D$ with $D\ge0$, $q>0$. For $s>0$,
$$
 qP_y-D\le s I\ \Longleftrightarrow\
 q\langle y,(D+sI)^{-1}y\rangle\le1.
$$
Conjugate by $(D+sI)^{-1/2}$ and take the single nonzero eigenvalue of the resulting rank-one comparison. The left side of the scalar inequality is continuous and strictly decreasing in s by the resolvent identity, with limit zero at infinity. If its limit at zero exceeds one there is exactly one positive root of the equality. That root is the top spectral value and its normalized resolvent vector $(D+sI)^{-1}y$ realizes it. All maximizing directions for a positive winning branch are multiples of that vector, by equality in Cauchy–Schwarz. If no branch has a positive root, the baseline is attained by the signal counters. This handles ties and continuous spectrum at zero without inverting D at zero.

## Aperture theorem M4 — PROVED

For the [design](DESIGN.md) and every bounded open interval of positive length, $V_{\rm keep}>V_S$ for every $0<\eta\le1$.

Indeed the two restricted signals are linearly independent. Their global frequency amplitudes have compact support and are integrable by Cauchy–Schwarz, hence their inverse transforms extend to entire functions by differentiation under the integral on compact subsets. Dependence on an interval would give global dependence by continuity and the identity theorem. The two restricted norms coincide by equality of temporal densities. Therefore $\Delta$ has rank two, trace zero, and $d^2=\|u_+\|^2\|u_-\|^2-|\langle u_+,u_-\rangle|^2>0$ from $\operatorname{tr}\Delta^2=2d^2$. The midpoint C equals the compressed sea A plus a term supported on S. A nonzero signal vector z on $I=(l,r)$ has an entire representative. The [phase 001 kernel](../phase-001-fermi-leakage/COHERENT-BANDS.md) gives on the interior
$$
 (Az)(t)=\tfrac12 z(t)+\frac{i}{2\pi}
 \left[z(t)\log\frac{t-l}{r-t}
 +\int_l^r \frac{z(s)-z(t)}{t-s}\,ds\right].
$$
The integral is entire in t by the removed divided difference, equivalently the integral of $-z'$ along the segment from t to s. At l the nonzero analytic z has some finite vanishing order m. The m-th derivative of $z(t)\log(t-l)$ diverges as $t\downarrow l$, while all other terms have bounded m-th derivatives there. Agreement almost everywhere with any member of S would imply agreement everywhere inside by continuity and hence agreement of derivatives. This is impossible. Thus both residuals are nonzero. Apply M1.

**PROVED M5, finite occupied band.** The same strict conclusion holds replacing the occupied half-line by any bounded disjoint occupied frequency interval of positive width in the same line field. If $Az\in S$, the band-limited projection of the zero extension and a member of the signal band agree on I. By analyticity they agree on the line and are zero by disjoint spectra. The transform of the zero extension would vanish on the occupied interval and hence everywhere. This contradicts $z\ne0$. This changes the filling, without imposing a hard cutoff on the underlying CAR field or changing its time anticommutators.

## Checks on interpretation

- **PROVED M6.** A vacuum or a background proportional to the identity on H, when admissible, has zero residuals and no gain. Taking $\eta=0$ gives identical outputs. With the entire time line and a sea orthogonal to the signals there is also no improvement. These cases lie outside the strict aperture assertion.
- The quantities in (1)–(2) are invariant under common unitary transport of the covariance, signal subspace and admissible modes. The commutator test depends on the alignment of the background with the signal space. The spectrum of $\Delta$ alone loses that information.
- No universal advantage bounded away from zero is implied. For example all scores tend to zero as efficiency tends to zero since (1) is bounded by $2\eta d$. The equal-energy-density assumption is needed for the marginal-only control, not for the operator criterion. The count law does not identify a sharp time and energy on one electron.

## Proposition M19 — PROVED. A distinction from mutual commutation

Post-search comparison on 2026-12-12. See [Z23 (40) and Appendix B](../../00-references/fermionic-readout/) and the [priority audit](bibliography/PRIORITY.md). In the convention of this memo,
$$
 [K_+,K_-]=[\Delta,C],\qquad P=\Delta^2/d^2 .
$$
Mutual commutation implies the M1 criterion, while off-diagonal couplings within S can violate mutual commutation without affecting that criterion. Even the norm of the first commutator does not decide sufficiency.

For a concrete check take orthonormal $e,v,w$, $d=1/4$, $\Delta=d(P_e-P_v)$ and $X_{ij}=|i\rangle\langle j|+|j\rangle\langle i|$. Compare
$$
 C_1=I/2+X_{ev}/8,\qquad C_2=I/2+X_{vw}/4 .
$$
In either case $K_\pm=C_j\pm\Delta/2$ lie between $I/8$ and $7I/8$ by the triangle inequality. The nonzero singular values of $[\Delta,C_j]$ are $1/16,1/16$ in both cases. Indeed a matrix unit is multiplied by the corresponding eigenvalue difference of $\Delta$, of magnitude $2d$ on ev and d on vw. Both have $a=b_0=1/2$. Yet $[P,C_1]=0$ and $[P,C_2]\ne0$. In the second case $r_v=1/4$ and $c=1/2$, so M1 already gives a strict gain in the vw plane. This rules out the mutual commutator norm alone as an exact criterion at fixed rank, d and efficiency. The comparison concerns a potential strengthening of a diagnostic. It attributes no such universal claim to Z23.
