# Energy labels from a finite temporal aperture

## Record check

2026-12-12. [Design and extension](DESIGN.md), [B01 and F26](../../00-references/finite-aperture/), [boundary review](bibliography/BOUNDARY-REVIEW.md), [route 001-1](../phase-001-fermi-leakage/DESIGN.md) and [shared forms](../../02-foundations/FORMS-AND-MEASUREMENTS.md). The question is upstream of routes 003-1 and 005-1. Which energy analysis was installed? Self-adjoint extensions and averaging over their parameter have established precedents. The arguments below fix signs, domains and statistical meaning for this comparison.

## Definition · three levels of description

Use the complex inner product linear on the right. On the full temporal envelope line the unitary Fourier transform is
$$
 Ff(E)=h^{-1/2}\int e^{iEt/\hbar} f(t)\,dt,\qquad h=2\pi\hbar.
$$
The generator $A=i\hbar\partial_t$ on $H^1(\mathbb R)$ is multiplication by real energy on $\{u:Eu\in L^2(dE)\}$ in this representation. Time is multiplication by $t$ on $\{f:tf\in L^2\}$. Here both are self-adjoint by multiplication. On Schwartz vectors $[t,A]=-i\hbar I$. This sign encodes a positive energy carrier with a negative temporal exponent.

Take $I=(-T/2,T/2)$, $J:L^2(I)\to L^2(\mathbb R)$ zero extension and $\Delta=h/T$. The origin of the window is a clock choice. Let $P_+$ be the line projection on $E>0$, with energy zero the Fermi edge. Assume one free, right-moving excess channel of linear dispersion with group velocity absorbed into flux normalization. In the incoming one-electron sector $\mathcal H_+=P_+L^2$, free energy is the real multiplication above restricted to the positive half-line with its maximal domain. The crossing-time POVM of the ideal port in this model is the compression of time multiplication to $\mathcal H_+$. Its probability density for a unit envelope is the normalized flux $|f(t)|^2$. This specifies an ideal time measurement separately from any gated frequency analysis.

An envelope measurement $M$ on $L^2(I)$ pulls back by $K=aJ^*|_{\mathcal H_+}$, for a common amplitude profile $|a|\le1$. Its incident effects are $\eta K^* M(B)K$ together with $I-\eta K^*K$, $0\le\eta\le1$. These sum to identity. No conditioning on transmission is needed. This is an ideal excess-sector POVM. For total charge detection the actual occupied sea contributes even with the source off. See [single-cell test](ELECTRON-TEST.md) for that different implementation.

**TA1 · PROVED.** No nonzero compact temporal input belongs to $\mathcal H_+$, since a compactly supported transform extends to an entire function, and vanishing on the negative half-line forces zero. Yet $J^*\mathcal H_+$ is dense, by applying this argument to the zero extension of any vector orthogonal to the range. Thus for nonzero efficiency and a taper nonzero almost everywhere, different envelope effects remain different after pullback, by continuity and polarization. A quantitative incident gap needs more than density.

## TA2 · PROVED · sharp extensions and the line measurement

For $0\le\beta<1$, put
$$
 A_\beta=i\hbar\partial_t,\quad
 D_\beta=\{f\in H^1(I): f(T/2)=e^{-2\pi i\beta}f(-T/2)\},\quad
 u_{n\beta}(t)=T^{-1/2}e^{-2\pi i(n+\beta)t/T}.
$$
These are all self-adjoint extensions of the minimal derivative on $H^1_0(I)$. Its adjoint domain is $H^1$ by the distributional derivative criterion. The boundary form is $i\hbar[\bar f g]_{-T/2}^{T/2}$. Self-adjoint domains correspond to trace spaces equal to their orthogonal complements for the difference form on two complex coordinates. Exactly the lines of equal endpoint modulus qualify, since both traces are arbitrary for the adjoint. The $u_{n\beta}$ form a complete basis by ordinary Fourier series and a phase multiplier. The eigenvalues are $\Delta(n+\beta)$. This recovers [B01 §5.3](../../00-references/finite-aperture/) in the present convention.

Write $M_\beta$ for this spectral PVM. Define $p_f(E)=|FJf(E)|^2$. Then for any probability measure $\mu$ on the unit circle of twists,
$$
 M_\mu=\int M_\beta\,\mu(d\beta),\qquad
 p_f^\mu(B)=\int \sum_n {\bf1}_B(\Delta(n+\beta))\,\Delta p_f(\Delta(n+\beta))\,\mu(d\beta).
$$
Use $M_{\rm line}=J^*F^*{\bf1}_B FJ$ with the set argument implicit on the left. Substitution in the sum gives **exactly** $M_{\rm line}$ for Haar twists. This is the compressed full-line spectral measure, also obtained by resolving the line into Bloch fibers. It has continuous density $p_f$ and is not sharp. Indeed for a bounded interval B of positive length, projection of a nonzero zero extension onto the band is nonzero and analytic in time, hence leaks outside I. The compression has positive defect $M(B)-M(B)^2$ on such a vector. Energy after a gate can have negative labels relative to the edge. It is a different statistic from incident energy.

For every unit input the residue $E/\Delta\bmod 1$ is exactly $\mu$, by completeness in each fiber. It exposes the calibration of the analyzer independently of the state. Multiplication by $e^{-idt/\hbar}$ raises energy labels by $d$ and shifts a sampling grid. All mixtures are covariant under $d\in\Delta\mathbb Z$. Covariance for every real boost requires that $\mu$ be invariant under every translation, hence Haar by its Fourier coefficients. Conversely the continuous density has this covariance. Boosts of both the grid and the signal together are coordinate changes. Boosting only a signal against a common calibrated grid is an experimental intervention. Boost symmetry here acts on analysis envelopes. It is not a symmetry of the filled sea at fixed edge.

## TA3 · NO-GO · two moments do not select the record

By the spectral theorem the second moment is finite for the line observable exactly on $H^1_0(I)$, since a jump of the zero extension produces a delta in its weak derivative. For the sharp analyzer it is finite on $D_\beta$. For any non-point twist mixture it must be finite on almost every sampled domain and hence on two distinct domains. Their intersection is $H^1_0$. Throughout that common domain the first moment is $\langle f,i\hbar f'\rangle$ and the second is $\hbar^2\|f'\|^2$ for every analyzer. All sharp grids nevertheless differ from the continuous record by total variation one. On smooth interior inputs even all polynomial moments coincide, since every derivative stays in the common test space. Fourier series completeness does not impose an endpoint physics.

## TA4 · PROVED · what the two moment calibrations do imply

Consider **all** normalized real-outcome POVMs M agreeing with these two moments on $C_c^\infty(I)$ for all vectors there. Extend the equations by homogeneity. A dilation consists of an isometry V and a self-adjoint multiplication operator H with spectral projections P, so $M(B)=V^*P(B)V$. For completeness take simple vector-valued functions with inner products on indicator tensors $\langle{\bf1}_B f,{\bf1}_C g\rangle=\langle f,M(B\cap C)g\rangle$. Quotient out null vectors and complete. Disjoint refinement gives positivity, constants give V, indicator multiplication gives P and countable additivity follows first on simple vectors. H integrates the real coordinate on the domain of finite second spectral moment. The dilation and measure representation below specialize established generalized spectral theory. See Drago–Moretti and Martin in the [boundary review](bibliography/BOUNDARY-REVIEW.md).

Polarization gives $V^*HVf=i\hbar f'$ for each test f. The norms of $HVf$ and its orthogonal projection onto the range of V coincide by the second calibration. Hence
$$
 HVf=V i\hbar f'.
$$
Closedness extends this identity by graph closure to $H^1_0(I)$. In particular $e^{-iaH/\hbar}Vf=V[f(\cdot+a)]$ whenever the whole translated support stays in the interior along the path, first by differentiating for smooth inputs and then by density on a smaller interval. No assertion of invariance after crossing an endpoint is used.

A useful classification follows. Every such M is a sampling measure
$$
 \langle f,M(dE)g\rangle=\overline{FJf(E)}\,FJg(E)\,\nu(dE)
$$
for a positive locally finite $\nu$ making $FJ$ an isometry into $L^2(\nu)$. To see this, restrict H to a bounded energy set B, write $W=P(B)V$ and use the bounded part $H_B$. On test vectors form
$$
 W_0 f=\sum_{j\ge0}\frac{(-iH_B/\hbar)^j}{j!}\,W(t^j f).
$$
The series converges in operator norm because both t and the restricted H are bounded. The derivative identity and product rule give $W_0 f'=0$ by cancellation. Every compact test of integral zero is a derivative of a compactly supported smooth function (its primitive need not have zero integral). Hence $W_0 f=v_B\int f$ for some vector $v_B$. Invert the norm-convergent exponential series with opposite sign. This gives $Wf=\sqrt h\,FJf(H_B)v_B$, meaning functional calculus of the continuous function $FJf$. Nested sets give compatible vectors by projecting the defining series. Thus on B take $\nu(C)=h\|P(C)v_B\|^2$ for $C\subset B$ and exhaust the line. The representation extends to all inputs since Fourier evaluation on the bounded interval is continuous. Conversely any such isometry gives a normalized compression and the moment equations by integration by parts. The measure is unique, since around any E some Fourier test is nonzero and its squared modulus can be divided out locally.

Consequently covariance under the one-step boost is equivalent to $\Delta$-periodicity of $\nu$ by uniqueness. Its mass on one cell must be $\Delta$ by the orthonormal expansion in TA2. These are precisely the twist mixtures. All real boosts select Lebesgue measure. More generally, for any $\ell\ge T$ and $0<\epsilon\le1$,
$$
 \nu_\ell(dE)=(1+\epsilon\cos(\ell E/\hbar))\,dE
$$
works by the disjoint supports of a window and its translate by $\ell$. For nonintegral $\ell/T$ it violates even the one-step covariance. This is an abstract measurement allowed by the calibrations. It is not a claim about implementing every isometry with a passive electronic register.
