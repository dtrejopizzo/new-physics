# Does internal structure move the uncertainty away from the whole object?

## Record check

12 December 2026. Read the [brief](../01-context/RESEARCH-BRIEF.md), [rules](../GUIDELINES.md), [forms](FORMS-AND-MEASUREMENTS.md), [route history](../05-meta-and-planning/ROUTES-INDEX.md), [canonical calculation](../03-research/phase-022-positive-kernels/CANONICAL.md), [reference test](../03-research/phase-023-reference-limits/FINAL-MEMO.md) and [delayed decision](../03-research/phase-024-delayed-axis/DESIGN.md). Project and context searches included center of mass, relative motion, constituents, compositeness, quarks, translation generators, hidden records and external displacement. Literature screening covered the Standard Model, compositeness searches, matter-wave interference, two-body kinematics, displacement sensors and quantum side information. See [source register](../00-references/composite-motion/). This reconstruction is reusable for programs A, C, D and F. Neither classical center-of-mass separation nor canonical commutation is proposed as original.

## DC0 · CITED · What is composite?

The [CERN Standard Model summary](https://home.cern/science/physics/standard-model/) groups the electron among leptons. The [DOE account of quarks and gluons](https://www.energy.gov/science/doe-explainsquarks-and-gluons) identifies them as constituents of protons and neutrons. A neutron inside a nucleus is distinct from an electron. The electron has no established constituents. [PDG, 2024 review, §91.1](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-searches-quark-lep-compositeness.pdf#page=1) treats lepton substructure as a hypothesis tested through effective interactions. A limit on a particular interaction is not proof of absence of structure at all scales.

[Fein et al., Nature Physics 15, 1242–1245 (2019), abstract](https://www.nature.com/articles/s41567-019-0663-9) report interference for molecules containing up to about 2,000 atoms. This is a check against the idea that composite motion must be classical. The experiment is not a direct measurement of the product below.

## DC1 · PROVED · The canonical pair survives composition

**CITED.** The two-body commutator appears in [Zwiebach, MIT 8.04, pp. 1–2, (1.5)–(1.7)](../00-references/composite-motion/MIT8_04S16_LecNotes22.pdf). The following includes internal multiplicity, mixed states and equality.

Consider one spatial component of a nonrelativistic system of finitely many positive masses $m_i$ on $L^2(\mathbb R^n)$, with optional spectator degrees of freedom. Put $M=\sum m_i$. Positions act by multiplication on their maximal domains and momenta by $-i\hbar\partial_i$ on their partial Sobolev domains. Define
$$
 R=\sum_i(m_i/M)X_i,\qquad P=\sum_i P_i,\qquad
 r_i=X_i-X_n\quad(i<n).
$$
Use the self-adjoint realization of R as multiplication on $R\psi\in L^2$, and of P as the generator of common translations on the domain where the distributional derivative $\sum_i\partial_i\psi$ is square integrable. The linear change to $(R,r_1,\ldots,r_{n-1})$ is invertible since $X_n=R-\sum_{i<n} m_i r_i/M$. With the constant Jacobian factor this is unitary. Common translation moves R by its full amount and leaves each relative coordinate fixed. Hence $P=-i\hbar\partial_R$ in these coordinates, with arbitrary internal multiplicity. Equivalently on the Schwartz core
$$
 [R,P]=\sum_{i,j}(m_i/M)[X_i,P_j]
       =i\hbar\sum_i m_i/M=i\hbar I,\qquad [r_i,P]=0 .
$$
The commutation of relative position with total momentum also holds for their spectral measures since translation fixes each relative coordinate. For two bodies the independent internal conjugate is $p_r=(m_2P_1-m_1P_2)/M$, the self-adjoint partial derivative in r with its maximal domain, with $[r,p_r]=i\hbar I$ on the core. There are two canonical pairs.

For any joint state, even entangled, with finite second moments of R and P, the reduced state in R has the same moments. By the [KC1 form proof](../03-research/phase-022-positive-kernels/CANONICAL.md) or integration by parts on the core followed by cutoff and smoothing on the common form domain, the imaginary part of the centered Gram entry is $\hbar/2$. Purify a mixed state or sum the form identity on its square-root weighted eigenvectors. With C the real centered Gram entry, positivity gives
$$
 (\Delta R)^2(\Delta P)^2-C^2\ge\hbar^2/4 .
$$
At equality the two centered vectors are linearly dependent by Gram equality. In a purification this means
$$
 -i\hbar\partial_R\Psi=\left(\bar P+\frac{C+i\hbar/2}{(\Delta R)^2}(R-\bar R)\right)\Psi .
$$
The position variance is positive because there is no position eigenvector in this space. The distributional equation has only a scalar Gaussian in R times a fixed vector in all spectator coordinates. Integrating gives the exponent $i\bar P R/\hbar+(i C-\hbar/2)(R-\bar R)^2/[2\hbar(\Delta R)^2]$, up to a constant. Substitution proves sufficiency. Product equality also requires $C=0$. Independent Gaussian localization of the internal variables can be changed without changing the center packet at all.

For equal masses the position of the whole is an average, its momentum a sum. For n independent equally spread constituents the first standard deviation decreases as $1/\sqrt n$ and the second increases as $\sqrt n$ by addition of variances. The product stays fixed. For an isolated free center, $V=P/M$ instead gives $\Delta R\Delta V\ge\hbar/(2M)$. This explains how the velocity cost can be small in a massive system. No independence is needed for the canonical bound.

## DC2 · PROVED · What an internal report can remove

An internal measurement before the external test leaves a valid conditional motional state $\rho_j$ at each occupied outcome. For example an internal POVM element $E_j$ defines the unnormalized motional state by partial trace after multiplying the joint state on both sides by $I\otimes\sqrt{E_j}$. The states with weights $p_j$ average to the old motional state. For $A=R,P$ the law of total variance gives
$$
 \operatorname{Var}(A)=\sum_j p_j\operatorname{Var}_{\rho_j}(A)
    +\operatorname{Var}_{p}(\operatorname{tr}(\rho_j A)).
$$
The second term can be removed by predicting each conditional mean. For a **single common record** the residual variances obey
$$
 \sqrt{\sum_j p_j(\Delta R_j)^2\sum_j p_j(\Delta P_j)^2}
 \ \ge\ \sum_j p_j\Delta R_j\Delta P_j\ \ge\ \hbar/2 .
$$
The first equality requires proportional vectors of weighted standard deviations, the second requires minimum-product conditional packets almost surely. Identical widths and translated minimum packets with arbitrary correlated means attain both. Integration replaces summation for a conditional state ensemble. Choosing a different measurement of a quantum memory for each requested observable invalidates the common-ensemble premise. A position click or a retrodictive estimate for one event is likewise a different task from two variances of a prepared state.

## DC3 · NO-GO · Scope of the constituent hypothesis

Within this translation model, adding constituents or reading a common internal record cannot transfer the entire preparation bound into the internal variables. This result uses how the position of the whole transforms under translation. It does not require a point particle or absence of internal forces. It does require the stated external canonical representation. A mass-weighted sum of fixed quark coordinates is not a derivation of a relativistic hadron position in quantum chromodynamics. Neither a microscopic mechanism for the electron nor an assertion about all quantum field theories follows. For an electron one can use a separate spin or environment record without assuming any unknown constituents. See the [finite sign control](../03-research/phase-024-delayed-axis/INTERNAL.md) for what such access can change.

## DC4 · PROVED · A dimensionless way to see the difference

The [interactive example](../05-meta-and-planning/10-COMPOSITE.html) uses n distinguishable equal masses m. Conditional on two independent fair signs, take the product of n minimum Gaussian packets of width $\sigma$ with common means $\pm a\sigma$ and $\pm a\hbar/(2\sigma)$. Normalize the standard deviations of R, P and V by $\sigma,\hbar/(2\sigma),\hbar/(2m\sigma)$ respectively. Reading the common label gives $(1/\sqrt n,\sqrt n,1/\sqrt n)$. With the label hidden, DC2 adds the variance of the mean, giving $(w,nw,w)$ with $w=\sqrt{1/n+a^2}$. The preparation product in units of $\hbar/2$ changes from $1+na^2$ to one after conditioning. The curves display the equal mixture of the two position Gaussians and the centered residual after using the known translation. This is a fixed-time model of a preparation with classical correlations. It neither models binding nor simulates the detector in DI2.
