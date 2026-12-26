# A finite electronic test of two local displacements

## Record check

12 December 2026. Read the [brief](../../01-context/RESEARCH-BRIEF.md), [design](DESIGN.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [canonical calibration](CANONICAL.md), [tangent derivation](TANGENT.md), [phase 008 prediction](../phase-008-canonical-noise/ELECTRONIC-TEST.md) and [priority comparison](bibliography/PRIORITY.md). Further arXiv, journal and Nature searches included simultaneous displacement of Fock states, optimal joint estimation in phase space, mean photon constraint, GKP displacement, Gaussian probes and Holevo bound. [Duivenvoorden, Terhal and Weigand, preprint v4, p. 4, (2)–(3)](../../00-references/positive-kernels/1603.02242v4.pdf) and [Bradshaw, Assad and Lam, preprint v3, pp. 3, 7, 14](../../00-references/positive-kernels/1702.02271v3.pdf) give close comparisons. For the latter, divide the two quadrature variances by two in our units. With $N=\sinh^2r$ the squeezed two-mode value $e^{-2r}$ per quadrature is exactly the dimensionless KT4 optimum. The energy counted in KT4 is that of the displaced mode. The scalar benchmark has close and equivalent precedents. No priority is claimed. The three-row analyzer and numerical test were chosen after deriving KT3.

## KD1 · PROVED · Three output labels without a correlated ancillary probe

Use the line operators of KC1, writing $X=Q_{\rm KC1}$ here, with P unchanged. Interpret the coordinate as the transverse position of one fixed-spin electron in an isolated harmonic channel, oscillator length $L=\sqrt{\hbar/(m_{\rm eff}\omega)}$. The Hamiltonian is the oscillator spectral realization with domain $\sum_n (n+1/2)^2|c_n|^2<\infty$ in the normalized Hermite basis, with energies $\hbar\omega(n+1/2)$. Assume a coherent spatial translation q and a momentum impulse p at a known phase, with the known free evolution undone. Use $Q=q/L,\ D=pL/\hbar$ for the signal. A phase from the order of the two translations drops out. This is a transverse one-particle model in vacuum. Neither filled-channel propagation nor the BR2 word receiver is assumed.

Prepare $|1\rangle$ and analyze the span of $|0\rangle,|1\rangle,|2\rangle$ with rows
$$
 \langle b_j|=\tfrac1{\sqrt3}(-e^{i\phi_j},1,e^{-i\phi_j}),
 \qquad \phi_j=2\pi j/3,\quad j=0,1,2.
$$
These are orthonormal since the nonconstant harmonics sum to zero. Add one third of the complementary projector to each of their projectors. This routes all higher modes uniformly and retains them. A physical model is a coherent mode sorter with these three ports followed by this unitary and number readout, and a complementary port sent through a uniform randomizer. No realization of the sorter is assumed. Independent reporting efficiency is $\eta=4/5$, with a single observed miss.

The tangent vectors for Q and D have columns $(-1/\sqrt2,0,1)$ and $(i/\sqrt2,0,i)$ in this span. Twice the real part of the derivative amplitude divided by the central amplitude gives scores $2g u_j$, with $g=1+1/\sqrt2$ and $u_j=(\cos\phi_j,\sin\phi_j)$. Each central mass is $\eta/3$. Thus $F=2\eta g^2 I$ and the locally unbiased estimate is $u_j/(\eta g)$, with zero on a miss. The rms product is $(3-2\sqrt2)\hbar/\eta$. At zero the input preparation product itself is $3\hbar/2$. KT4 supplies a converse at the same mean energy for every regular one-use scheme with this independent erasure. It is essential that the displacement is estimated relative to a known preparation.

## KD2 · PROVED · A finite contrast that separates the fixed Gaussian rival

For each incident electron record $u_j$ or the zero vector on failure. Let B be the derivative at zero of the mean vector per incident. In the proposed model $B=\eta g I$. For **any single fixed Gaussian signal on this mode** with no accessible correlated reference, arbitrary fixed analyzer and the same bounded output vectors and independent loss,
$$
 \sigma_{\min}(B)\le\eta/\sqrt2 .
$$
Indeed before independent erasure let C be output covariance. Then $\operatorname{tr} C\le1$ and the score covariance block with cross term $B/\eta$ and Fisher matrix F is positive. With nonsingular F take its Schur complement to obtain $|\det(B/\eta)|^2\le\det C\det F\le1/4$ by KT5. If F is singular B is singular. The inequality follows by taking the smaller singular value. This tests arbitrary processing of one fixed signal. A different Gaussian squeeze chosen and tagged each trial need not obey it.

Measure the four preparations $(Q,D)=\pm h e_i$, $h=0.1$, $i=1,2$. For $L=100$ nm these are position shifts of $\pm10$ nm or impulses of $\pm\hbar/(1000\ {\rm nm})$. Form the two columns of $B_h$ by differencing the true incident means and dividing by $2h$. The following finite-step bounds include the unmeasured high oscillator levels.

For each real unit vector u the scalar projection of the report before independent loss is represented by a contraction. Along a single axis the third derivative of its expectation on a pure probe has absolute value at most
$$
 2\|H^3\psi\|+6\|H^2\psi\|\|H\psi\|
$$
for the centered dimensionless generator H. Differentiate both sides of the quadratic form, using unitarity along that axis. The same argument on a purification covers a mixed Gaussian. Global phase removes the mean. At $|1\rangle$ the second, fourth and sixth moments are $3/2,15/4,105/8$ from the density $2x^2 e^{-x^2}/\sqrt\pi$ in either quadrature. For the Gaussian rival impose the same mean excitation ceiling one before displacement. The centered variance is at most three, with moments $s^2,3s^4,15s^6$ for standard deviation s. Taylor's theorem bounds each column error in Euclidean norm by the corresponding derivative bound times $\eta h^2/6$, since the scalar projection bound is uniform. The spectral norm is bounded by $\sqrt2$ times the maximum column error. Singular values change by no more than this by the triangle inequality and unit-vector minimization.

**NUMERICAL KD3.** The [rational calculation](checks/displacement.py) gives $\sigma_{\min}(B_h)>1.32519$ for the first excited state and below $0.74341$ for the fixed Gaussian rival. The predicted local rms product at 80 percent is about $0.2144661\hbar$, compared with the Gaussian lower bound $1.25\hbar$. [Receipt](experiments/displacement.txt).

## KD4 · CONDITIONAL · Decision at finite count

Use 240,000 independent incidents per preparation, 960,000 total, randomized in balanced blocks with one fixed analyzer blind to the applied displacement. Assume a separately validated absolute bias at most 0.003 per coordinate of each incident mean. Include source errors, residual evolution, sorter errors, finite efficiencies and drift in this budget. Unit-range **absolute values** are required. Apply the following test to the empirical matrix. Choose the first-excited prediction over the specified Gaussian family when the smaller singular value exceeds 1.03. Record failures in the denominators.

For each of eight scalar means in $[-1,1]$, a random error exceeding 0.008 in absolute value has probability at most $2\exp[-240000(0.008)^2/2]$. This follows by bounding the centered log moment generating function by $x^2/2$, since its second derivative is the variance under exponential tilting and at most one, and optimizing the exponential Markov bound. Summing over eight means gives less than 0.0074. This calculation assumes independent trials within each assigned group. On the good event the two-by-two matrix error is at most $2(0.008+0.003)/h=0.22$ by its Frobenius norm. The Gaussian upper and excited-state lower thresholds then lie on opposite sides of 1.03. The bound applies separately under either hypothesis. A third model can pass. Rejection of the Gaussian family would not by itself certify the limiting optimum, the state or an uncertainty principle.

A check with zero displacement, the vacuum and known mixtures of the three transverse modes should precede the blind test. Check the full erasure rate as a function of mode, independently calibrate the axis scale and coordinate cross-coupling, and bound sensitivity to higher modes. Preparation of non-Gaussian states, phase stability and coherent mode selectivity remain open hardware assumptions. This is a prediction and a possible falsifier, without experimental counts.
