# What full aperture calibration fixes

## Record check

12 December 2026. Reviewed the [entry](../../README.md), [rules](../../GUIDELINES.md), [status](../../05-meta-and-planning/02-STATUS.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [routes through 019-13](../../05-meta-and-planning/ROUTES-INDEX.md), [brief](../../01-context/RESEARCH-BRIEF.md), [design](DESIGN.md), [JT1–JT2](../phase-012-joint-register/JOINT-TARGET.md), [AT1–AT3](../phase-017-asymmetric-records/TEMPORAL.md), [RR1–RR3](../phase-019-optimal-reconstruction/RISK.md), [RC1–RC5](../phase-019-optimal-reconstruction/ROTOR.md), [RD5](../phase-019-optimal-reconstruction/TRADEOFF.md) and [spatial comparison](SPATIAL.md). Project and context searches included number and phase, marginal uniqueness, positive spectral bands, restriction, weak convergence and modular spectral measures. This stronger variant of 019-12 was selected after inspection. It enlarges the calibration space while keeping the state estimation problem on the original code.

**CITED.** [MF0](bibliography/PRIORITY.md) covers phase, compatibility and restriction. [Kiukas, McNulty and Pellonpää, v3, p. 2, Proposition 1](../../00-references/fixed-marginals/2011.07239v3.pdf) use the coherence and probability overlap inequality for discrete measurements. [Calder and Kempf, v1, pp. 6–7, Proposition 1](../../00-references/fixed-marginals/quant-ph-0405065v1.pdf) give the density assertion used below. A supplemental arXiv and journal search for weak convergence of POVMs, tightness, strict convexity and Reshetnyak continuity located a related lift and disintegration argument in [Dekeyser and Van Schaftingen, v1, pp. 17–19, proof of Theorem 3.3](https://arxiv.org/pdf/1904.05684v1#page=17). These are passage comparisons. The proofs below use only the stated model and standard measure theory. No priority claim.

## MA1 · PROVED · Uniqueness before restriction

On $\mathcal H=L^2((-1/2,1/2),ds)$ use the JT1 basis $u_k(s)=e^{-2\pi i(k+21/20)s}$, $k\in\mathbb Z$. Let $X=\mathbb Z\times[0,1]\times\mathbb T$ with coordinates $(k,\lambda,\theta)$ and $d\omega=d\lambda\,d\theta/(2\pi)$. The ideal normalized aperture POVM R has row density
$$
 R_k=|w_k\rangle\langle w_k|,\qquad
 w_k=\sqrt{1-\lambda}\,u_k+e^{i\theta}\sqrt\lambda\,u_{k+1}.
$$
Fix the two operator marginals on $(k,\lambda)$ and $(\theta,\lambda)$ on **all** of $\mathcal H$. Then R is the only joint POVM on X, with no covariance assumption. A common constant efficiency and corresponding erasure can be removed first by dividing the successful measure by the positive efficiency. This statement precedes logical visibility dilution.

Indeed let M be any competitor. Its kth row has total operator $(|u_k\rangle\langle u_k|+|u_{k+1}\rangle\langle u_{k+1}|)/2$. Every subevent is dominated by this operator, hence is supported on those two modes. Its matrix measure is absolutely continuous with respect to $\omega$ since the entire angular and weight marginal vanishes on $\omega$-null sets. In the ordered pair of modes write the positive density as
$$
 \begin{pmatrix} a_k&z_k\\ \overline z_k&b_k\end{pmatrix}.
$$
The energy and weight marginal fixes the angular averages of $a_k,b_k$ at $1-\lambda,\lambda$. Only row k contributes the matrix element between $u_k$ and $u_{k+1}$ of the angular and weight marginal. Thus $z_k=\sqrt{\lambda(1-\lambda)}e^{-i\theta}$ almost everywhere. Writing angular average as brackets, for almost every $0<\lambda<1$,
$$
 \sqrt{\lambda(1-\lambda)}
 =\langle |z_k|\rangle\le\langle\sqrt{a_k b_k}\rangle
 \le\sqrt{\langle a_k\rangle\langle b_k\rangle}
 =\sqrt{\lambda(1-\lambda)} .
$$
Equality gives $a_k/(1-\lambda)=b_k/\lambda$ almost everywhere and $a_k b_k=|z_k|^2$. The common nonnegative ratio is one. This determines every row, since their number is countable and the endpoints carry zero weight. The argument uses the calibration at each reported weight. Compression to two rails loses the separate matrix element that isolated each row.

## MA2 · PROVED · A finite open band suffices

Fix any nonempty bounded open frequency interval $I\subset(0,\infty)$. In units of cycles per aperture, restriction of the time amplitudes from this band is
$$
 (Ka)(s)=\int_I a(q)e^{-2\pi iqs}\,dq,\qquad a\in L^2(I).
$$
The carrier convention amounts to a translation in frequency. The range is dense in $\mathcal H$. Indeed, if f is orthogonal to it, $\int_{-1/2}^{1/2}\overline{f(s)}e^{-2\pi izs}\,ds$ vanishes almost everywhere on I. This function is entire by bounded support and integrability, so it vanishes identically. Fourier uniqueness gives $f=0$.

Consequently, for aperture POVMs with the same known efficiency $\eta>0$, matching the **incident** probabilities of both marginals on every normalized coherent band input forces the marginal operator equalities of MA1. For each marginal event, remove $\eta$ and use homogeneity and polarization of the quadratic form on the range of K. Boundedness extends equality to the closure. A countable family of band amplitudes with dense linear span in $L^2(I)$ suffices if all finite coherent superpositions are calibrated. Individual frequencies or an incoherent mixture need not test the cross terms. The success probability includes the aperture loss. This density proof supplies no uniform efficiency for preparing a prescribed aperture shape. In fact K is Hilbert–Schmidt and has no bounded inverse on its infinite-dimensional range.

## MA3 · PROVED · Increasing calibration spaces force convergence

Let $\mathcal H_n$ be increasing closed subspaces with dense union in $\mathcal H$. Write $\mathcal A_n$ for all normalized aperture POVMs whose two marginals agree with those of R after compression to $\mathcal H_n$. A measurement defined only on $\mathcal H_n$ can be extended by the compression of R on its orthogonal complement, with zero cross terms. For every bounded continuous $\varphi$ on X and fixed $f,g\in\mathcal H$,
$$
 \sup_{M\in\mathcal A_n}
 \left|\left\langle f,\left(\int_X\varphi\,d(M-R)\right)g\right\rangle\right|
 \longrightarrow 0 . \tag{1}
$$

Choose any sequence $M_n\in\mathcal A_n$, or a subsequence with indices tending to infinity. Take a countable dense vector space D over the complex rationals in the union. For each $f\in D$ the positive scalar measures $\langle f,M_n(\cdot)f\rangle$ have mass $\|f\|^2$ and are tight. Eventually their k marginal is fixed. A finite set of integers carries all but arbitrarily small mass and both remaining coordinates are compact. Finitely many early terms preserve tightness.

By Prokhorov's theorem on the Polish space X and diagonal extraction, these scalar measures converge weakly along one subsequence for every $f\in D$. Polarization gives limiting complex measures for all pairs in D. The sesquilinear identities pass through bounded continuous tests, which determine finite measures. For every Borel event the limiting form is positive and bounded above by the identity on D, hence extends uniquely to a bounded effect on $\mathcal H$. These effects form a normalized POVM. Indeed for every vector the diagonal evaluations are uniform limits over all events of the corresponding measures on D, by the common operator norm bound. Such limits are countably additive by continuity at the empty set, and polarization gives weak countable additivity. Total mass is preserved by the constant test.

The projections defining both marginals are continuous. Their tests on D agree eventually with R, so the limiting POVM has both full marginals by density. MA1 identifies it with R. The common bound on the integrals of a bounded test extends convergence from D to arbitrary fixed vectors by approximation. Every subsequence admits this extraction, yielding (1) by contradiction. This is weak convergence for each fixed test and pair of vectors. There is no assertion of convergence in total variation or operator norm.

## MA4 · PROVED · The reconstruction gain vanishes in the dense limit

Use the **fixed** JT1 code map $J:\mathbb C^2\to\mathcal H$, $G=J^*J$, $\eta=4/5$ and a fixed logical visibility $0<v<1$. If calibration has to include the original rails at every stage, include their aperture span in every $\mathcal H_n$. For any M first form the undiluted successful logical measure
$$
 E_M(dx)=\eta J^*M(dx)J=(I+b_M(x)\cdot\sigma)\,\mu_M(dx),\qquad
 \mu_M=\tfrac12\operatorname{tr}E_M,\quad |b_M|\le1.
$$
Its mass at the center is $t=\eta\operatorname{tr}G/2$. Apply the logical input map $\rho\mapsto v\rho+(1-v)I/2$ **before** aperture measurement. Equivalently in this effect formula multiply $b_M$ by v and apply the same dual map to $I-\eta G$ for the single null. Write $p_0$ for the resulting null vector normalized by $1-t$. It is independent of M and has norm at most v.

For any $M_n\in\mathcal A_n$, lift $\mu_{M_n}$ to a measure on $X\times\overline B_3$ by adjoining its vector $b_{M_n}(x)$, where $\overline B_3$ is the closed unit ball. By (1) the first marginals converge weakly to $\mu_R$. They are tight, and the added coordinate is compact. Every subsequential weak limit has the form $\mu_R(dx)K_x(db)$ by disintegration. Testing with $\varphi(x)b_i$ and applying (1) to the code matrix entries shows that $\int b\,K_x(db)=b_R(x)$ almost everywhere. The target density has rank one wherever it contributes mass, since it comes from $J^*w_k$. Hence $|b_R(x)|=1$ there. Strict convexity forces $K_x=\delta_{b_R(x)}$, as is also seen from
$$
 \int |b-b_R(x)|^2K_x(db)=\int |b|^2K_x(db)-1\le0 .
$$
This proves weak convergence of the lifted measures and in particular of the vector laws. The lift is a proof device. The estimator receives the triple or the null. Weak convergence of arbitrary mixed effect measures alone would not prove convergence of the vector laws.

The center distribution $\xi_M$ of the complete normalized vector consists of the pushforward of $\mu_M$ by $vb_M$ and mass $1-t$ at $p_0$. Write
$$
 \mathcal I_M(r)=\int\frac{pp^\top}{1+p\cdot r}\,d\xi_M(p),
 \qquad C(M)=\max_{|r|\le1}\operatorname{tr}\mathcal I_M(r)^{-1},
$$
with infinite cost for singular information. The integrand is jointly continuous on the compact product $|p|\le v$, $|r|\le1$, with denominator at least $1-v$. A finite net in r gives uniform convergence of $\mathcal I_{M_n}$ on the closed ball. The central pair of JT2 has full directional support and $v>0$, so $\mathcal I_R(0)$ is positive definite. Throughout the ball $\mathcal I_R(r)\succeq\mathcal I_R(0)/(1+v)$. Inversion is therefore uniformly continuous on the eventual information range. By the same arbitrary-sequence argument,
$$
 \sup_{M\in\mathcal A_n}|C(M)-C(R)|\longrightarrow 0 .
$$

By RR3 this is convergence of the worst squared Bloch risk **coefficients** per incident copy. At $v=0.133$ the [RC3 interval](../phase-019-optimal-reconstruction/ROTOR.md) encloses $C(R)$ near 2133.29743. Imposing the BR2 requirements on the resulting logical records preserves the conclusion for any nonempty subclasses. At the stated visibility the rotor itself qualifies at both 0.370 and 0.42 by [AT3](../phase-017-asymmetric-records/TEMPORAL.md). Thus the infimum with the additional aperture calibration tends to the rotor coefficient as well. This is a qualitative limit with no rate in the calibration dimension. The electronic simulator needs to realize the compressed law only. The theorem does not claim that seven charged words reproduce the whole aperture measurement.

**Sharp spatial comparison.** In the [full Zak representation](../phase-006-modular-reconstruction/RECONSTRUCTION.md) the ideal position and momentum modulo their periods have commuting spectral measures P and Q. For any joint measurement H with these marginals, $H(A\times B)\le P(A)$ and $H(A^c\times B)\le I-P(A)$. Multiplying their sum $Q(B)$ on the left by $P(A)$ gives $H(A\times B)=P(A)Q(B)$. Rectangles determine the measure. This is the sharp marginal case in [Haapasalo, Heinosaari and Pellonpää, v1, p. 2(b) and pp. 10–11](../../00-references/matched-encodings/1209.5933v1.pdf). Compression or stochastic reporting can destroy sharpness. The [spatial control](SPATIAL.md) prescribes scalar marginals on the code, where this projection argument does not apply.
