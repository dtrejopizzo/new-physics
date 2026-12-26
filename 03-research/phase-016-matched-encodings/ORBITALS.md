# Matched electron orbitals for a third angular harmonic

## Record check

12 December 2026. Read the [design](DESIGN.md), [rules](../../GUIDELINES.md), [status](../../05-meta-and-planning/02-STATUS.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [routes through 015-18](../../05-meta-and-planning/ROUTES-INDEX.md) and [D1–D2](../../01-context/RESEARCH-BRIEF.md). Searched the project and context for Zak, modular momentum, Pauli partners, finite kinetic energy and spectral factors. Use [Z1](../phase-006-modular-reconstruction/RECONSTRUCTION.md) for the modular spectral measure, the envelope of [JR17](../phase-012-joint-register/TRANSFER.md) and the centered reflected class of [SA1–SA4](../phase-015-spatial-scores/ALLOCATION.md). The two new encodings change the comparison class in 015-5. See [the phase bibliography](bibliography/) for the search scope. No priority claim.

**Choices after the design.** A pair of opposite perturbations in a single harmonic would differ by an azimuthal rotation by $\pi/3$. Use a uniform control and a nonuniform law instead. A positive square root of a directional weight generally spreads a state over infinitely many cells. A two-term Fourier factor gives the same weight with finite support. For the control, a common position-dependent phase makes the kinetic matrices agree. Set the relative phase of the two local envelopes to zero to make the marginal constraints elementary. This changes what can be learned from the separate histograms compared with JR17.

## MO1 · PROVED · Two isometries and their modular effects

Use $L^2(\mathbb R,dX)$, a fixed length $L>0$ and the cell coordinate $X=L(j+s)$ with integer $j$ and $0<s<1$. Write $\phi=LP/\hbar$ modulo $2\pi$. As in Z1, $e^{2\pi i X/L}$ and $e^{-iLP/\hbar}$ commute. The Zak transform in dimensionless coordinates is
$$
 (\mathcal Z\psi)(s,\phi)=\sqrt L\sum_j \psi(L(j+s))e^{-ij\phi}.
$$
It represents these two unitaries by multiplication by $e^{2\pi i s}$ and $e^{-i\phi}$. The reference measure is $ds\,d\phi/(2\pi)$. Parseval gives the norm identity. Changing the sign in the Fourier series reverses the readout angle, which must also be reversed when labeling physical momentum.

Define the real envelopes
$$
 l(s)=\frac{5\sin\pi s+\sin3\pi s}{\sqrt{13}},\quad
 u(s)=\int_0^s l(v)^2\,dv,\quad
 f=l\sqrt{2(1-u)},\qquad g=l\sqrt{2u}.
$$
The sine norms give $u(1)=1$. Since $l=(8\sin\pi s-4\sin^3\pi s)/\sqrt{13}$ is positive in the interior, $du=l^2ds$ gives a change of variable there. Reflection sends $u$ to $1-u$ and interchanges f and g. Both envelopes have unit norm on the cell.

Put $z=1-2u$, $R=\sqrt{1-z^2}$ and
$$
 n=(x,y,z)=(R\cos\phi,R\sin\phi,z).
$$
For any even real $b\in C^1[-1,1]$ with $\|b\|_\infty<1$, impose
$$
 \int_{-1}^1 b(z)\,dz=\int_{-1}^1 R\,b(z)\,dz=0.
 \tag{1}
$$
Set $\xi(s)=\tfrac12\arcsin b(z(s))$ on the principal branch. For each code the two entries of a row below are the values of the two orbitals in that cell, multiplied by $\sqrt L$. All other cells vanish.

| Cell j | Control | Perturbed |
|---|---|---|
| 0 | $(f e^{i\xi},0)$ | $(f\cos\xi,0)$ |
| 1 | $(0,g e^{i\xi})$ | $(0,g\cos\xi)$ |
| 3 | $(0,0)$ | $(f\sin\xi,0)$ |
| 4 | $(0,0)$ | $(0,g\sin\xi)$ |

Disjoint column supports and $\cos^2\xi+\sin^2\xi=1$ prove that both maps are isometries on the whole logical qubit. In Zak coordinates the row $(f,e^{-i\phi}g)$ has a common scalar multiplier $e^{i\xi}$ for the control and $\cos\xi+e^{-3i\phi}\sin\xi$ for the perturbed code. The squared modulus of the second multiplier gives $w=1+b(z)\cos3\phi$. Use $w=1$ for the control. The upper off-diagonal entry of the row outer product is $l^2 w R e^{-i\phi}$. Thus the joint operator measure is
$$
 w(I+x\sigma_x+y\sigma_y+z\sigma_z)\,du\,\frac{d\phi}{2\pi}.
 \tag{2}
$$
Here $du\,d\phi/(2\pi)$ pushes forward to uniform sphere probability. Both center laws are invariant under $y\mapsto-y$ and have zero first moment. The extra density is odd under $n\mapsto-n$, since the latter sends $(z,\phi)$ to $(-z,\phi+\pi)$.

The two **separate** operator measures are identical between the codes, before dilution or erasure. They are
$$
 (I+z\sigma_z)\,du,\qquad
 \left[I+\frac{\pi}{4}(\cos\phi\,\sigma_x+\sin\phi\,\sigma_y)\right]
 \frac{d\phi}{2\pi}.
 \tag{3}
$$
For position, integrate the third harmonic against frequencies zero and one. For momentum the perturbation contributes only integrals of $b,zb,Rb$, all zero by (1) and parity. The unperturbed coefficient is $\int_0^1 R\,du=\pi/4$. Integrating either marginal gives $I$. At common report mass t and visibility v, multiply each measure by t, scale its Pauli terms by v and include a separate $(1-t)I$ failure. In particular the marginal momentum histogram sees both transverse coordinates, at ideal contrast $\pi/4$. Together the two separate histograms can identify the logical state. Equality between encodings here does not rely on failure of marginal tomography.

**Explicit profile.** Choose
$$
 b(z)=\epsilon a(z),\quad \epsilon=4/5,\qquad
 a(z)=R^3(1-15z^2+24z^4).
 \tag{4}
$$
The factor $R^3$ makes $a\cos 3\phi=(x^3-3xy^2)(1-15z^2+24z^4)$ a polynomial on the sphere, including the poles. For the normalized weights $R^3$ and $R^4$ on $[-1,1]$ the second and fourth moments are $(1/6,1/16)$ and $(1/7,1/21)$. Indeed integration by parts gives the ratio of the $2j$-th integral to the preceding even one as $(2j-1)/(2j+p+1)$ for weight $R^p$. Both moment pairs annihilate $1-15z^2+24z^4$, proving (1).

To bound the amplitude, differentiate in z,
$$
 a'(z)=zR\,D(z^2),\qquad D(p)=-33+171p-168p^2.
$$
This derivative extends continuously to both endpoints. The roots of D are $(171\pm\sqrt{7065})/336$, in $(0.25,0.26)$ and $(0.75,0.77)$. On these intervals $|1-15p+24p^2|$ is below $4/3$ and 4 respectively, by monotonicity there. Multiplying by $(1-p)^{3/2}$ gives magnitudes below one at both stationary values. At zero $a=1$, and at the endpoints $a=0$. Thus $\|a\|_\infty=1$ and the density is between $1/5$ and $9/5$ everywhere.

## MO2 · PROVED · Equal kinetic forms below the common ceiling

Use the self-adjoint position operator on $X\psi\in L^2$ and momentum $P=-i\hbar\partial_X$ on $H^1(\mathbb R)$. Mean kinetic energy is the quadratic form $\|P\psi\|^2/(2m_e)$. The states are supported in $[0,5L]$ with the third cell empty, so all position second moments are finite. The control uses only the first two cells. This is a difference in spatial extent. No equality of the full canonical distributions or of preparation hardware is assumed.

All envelopes vanish at both endpoints. Near $s=0$, $l$ vanishes linearly and u to third order. The behavior at $s=1$ follows by reflection. The square-root envelopes have square-integrable derivatives, and $\xi$ has bounded derivative under the stated strict norm bound. Extension by zero therefore puts the orbitals in $H^1$, without a requirement of membership in the operator domain of $P^2$.

For either real envelope $d=f,g$ the dimensionless derivative contributions satisfy
$$
 |(d e^{i\xi})'|^2
 =|(d\cos\xi)'|^2+|(d\sin\xi)'|^2
 =(d')^2+d^2(\xi')^2
$$
with derivatives in s. The two columns have disjoint derivative supports almost everywhere. Reflection preserves $(\xi')^2$, so both diagonal entries agree. Consequently on either full qubit the kinetic form is $\hbar^2 K(b)I/(2m_e L^2)$, where
$$
 \begin{aligned}
 K(b)&=K_{\rm base}+\int_0^1 l(s(u))^4
      \frac{b'(1-2u)^2}{1-b(1-2u)^2}\,du,\\
 K_{\rm base}&=\frac{17\pi^2}{13}+\frac12\int_0^1 \frac{l(s(u))^4}{u}\,du .
 \end{aligned} \tag{5}
$$
In the first integral $b'$ means derivative in z. To see the factors, average the two diagonal entries. The cross terms in $(f')^2+(g')^2$ cancel. The sine derivative gives $\int_0^1(l')^2ds=17\pi^2/13$, the square-root contribution is $\tfrac14\int l^4(1/u+1/(1-u))\,du$ and $\partial_s\xi=-l^2 b'(z)/\sqrt{1-b^2}$. These identities prove (5) also for perturbations satisfying (1). The strict energy inequality below persists in a sufficiently small $C^1$ neighborhood by continuity of (5).

**A rational upper estimate for (4).** The maximum of $l^2$ is $512/351=:m^2$ by maximizing the cubic in $\sin\pi s$. Also $|l'|\le8\pi/\sqrt{13}<7$. On the interval of length $l(s)/7$ ending at s one has $l(v)\ge l(s)-7(s-v)$, so $u(s)\ge l(s)^3/21$. Splitting the integral at $u=1/12$ as in JR17 yields
$$
 K_{\rm base}-17\pi^2/13
 \le \frac38(7/4)^{4/3}+\frac{m^4}{2}\log 12<3.46.
$$
For the last inequality use $(7/4)^{4/3}<17/8$ and $\log 12<5/2$ by the degree-six exponential sum.

The estimate that simply replaces $1-b^2$ by $1-\epsilon^2$ in (5) is too large at $4/5$. Keep four terms of the geometric series before bounding the remainder. Write $E=\epsilon^2$ and
$$
 J_j=4\int_0^1 a'(z)^2a(z)^{2j}\,dz .
$$
The integration range uses evenness, with $du=|dz|/2$ on the full interval. A finite rational check gives
$$
 (J_0,J_1,J_2,J_3,J_4)<(58.35,9.69,3.84,2.05,1.29)
$$
componentwise. Specifically start with $Q_0(p)=4p(1-p)D(p)^2$ and multiply at each step by $(1-p)^3(1-15p+24p^2)^2$ to obtain $Q_{j+1}$. For $Q_j(p)=\sum_i c_i p^i$ sum $\sum_i c_i/(2i+1)$ to obtain $J_j$. The first two sums are $58400/1001$ and $1800019968/185910725$. Since $a^2\le1$,
$$
 K(b)-K_{\rm base}
 \le\frac{m^4E}{4}\left(J_0+EJ_1+E^2J_2+E^3J_3+
                     \frac{E^4J_4}{1-E}\right)<22.90.
$$
Using $3.14<\pi<22/7$ gives $K(b)<39.28<4\pi^2$. The selected $4/5$ is a sufficient modulation amplitude. The estimate makes no claim about its maximum under the ceiling.
