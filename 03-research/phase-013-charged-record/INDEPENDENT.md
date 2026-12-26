# Direct time calculation for the mixed three-level register

## Record check

12 December 2026. Read [the design](DESIGN.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [brief](../../01-context/RESEARCH-BRIEF.md), [JD1](../phase-012-joint-register/INDEPENDENT.md), [the prior time routines](../phase-012-joint-register/checks/direct.py), [CD1](DRIVE.md), [JT1–JT4](../phase-012-joint-register/JOINT-TARGET.md), [the three-level inputs](checks/mixed.py) and [the charged flag control](INDEPENDENT-FLAG.md). Searched the project for time quadrature, principal values, mixed gates, orientation, charged effects and inverse columns. This check uses the existing statistical and drive models. No priority claim.

## Protocol before the run

Use binary64 Gauss–Legendre orders 192 and 288, the two recorded integer triples and transmissions, and the direct complex readout. Reconstruct all eight probabilities on the six Pauli poles and off source. Check an oblique pure state, positivity, normalization and the affine inverse. Group 110 and 111 into one record and take 100, 010 and 001 separately. Send all remaining words to failure. Compute the cone visibility, full-yield loads at $v=0.134$ and a separate numerical price from the causal matrix D. Use $10^{-11}$ absolute checks for normalization, Fourier sign, Gram matrices and pure-state identities, $10^{-10}$ for inverse residuals, and $10^{-8}$ for agreement of reported numbers between grids and on integrated coupling. The second order is a convergence test. No numerical optimization, fitted effective cost, adjustment of axes or normalization of the restricted rails.

## CI1 · NUMERICAL · Three pulse triples and the actual drive integral

The [standalone program](checks/temporal.py) uses Python 3.9.6, standard library only, with no random input, runtime file reads or imported optimization calculations. From this directory run

    python3 -I -S -B -W error checks/temporal.py

### Inputs and changes after inspection

Each triple comprises three ordered rows of 21 integers in millionths. For $s=t/T+1/2$ with $T=100$ ps, use $\sqrt2\sin(j\pi s)$, index j starting at one. Multiply even coefficients by $i$. Sample the waveforms and their derivatives on the quadrature grid. Apply Gram–Schmidt with the sampled complex inner product, conjugate-linear first, to produce $x,y,z$ in this order. Propagate the same linear combinations through all derivatives. Read the gates
$$
 g_1=(x+i y)/\sqrt2,\qquad g_2=(x-i y)/\sqrt2,\qquad g_3=z .
$$
All three use the direct orientation. REFLECTED is the name of a separate coefficient table. No additional conjugation of a recorded table is intended.

The first run confirmed the statistical test for PULSES at 0.134 but estimated its command RMS above two. It also applied 0.134 to REFLECTED and stopped on the full-yield check. The latter target exceeds the computed cone radius. The second run used the prescribed separate operating point 0.1328 for REFLECTED and retained the first pulse set for diagnosis. After this comparison the new MIXED table was added at 0.133. All three tables use the same tests. The endpoint load calculation was added on this last run. The pulses came from the [recorded mixed-register calculation](checks/mixed.py) without any refit in this control.

### Probabilities and group loads

The code uses the double time integral of [JD1](../phase-012-joint-register/INDEPENDENT.md), including its derivative diagonal and constant/linear Fourier sign test. It recomputes the restricted incident profiles $b_1,b_3$ from the carrier and sinc functions there. Let $\eta_1=\eta_2=4/5$ and let $\eta_3$ be the tabulated third transmission. On an incident spinor c compute
$$
 A_{jk}=\sqrt{\eta_j\eta_k}\langle g_j,P_-g_k\rangle,\qquad
 h_j=\sqrt{\eta_j}\langle g_j,c_1 b_1+c_2 b_3\rangle,\qquad
 M=A+hh^* .
$$
Set $h=0$ for the off-source test. Calculate the eight word probabilities by inclusion-exclusion on the occupied subsets, using each corresponding principal minor of M. In particular the raw triple probability includes the interference term $2\operatorname{Re}(M_{12}M_{23}\bar M_{13})$. Extract each Pauli row $(w,d_x,d_y,d_z)$ from half sums and differences on opposite pure poles and check it on $(2,1+2i)^t/3$. All mixed centres are averages of probabilities.

Use four rows $11*,100,010,001$ with the first equal to the sum of 110 and 111 and the other three unchanged. The receiver sends 000, 011 and 101 to failure. Let the matrix of the retained rows be B. Compute its inverse by Gauss–Jordan elimination with partial pivoting, checking both inverse identities. Denote the inverse columns by $(c_i,r_i^t)^t$. The scalar $c_i$ must be calculated since the retained effects sum to less than the identity in this example.

For the unscaled primary nonfailure law $\mu(dy)(I+a(y)\cdot\sigma)$, let $m_0=\int d\mu$ and $d=\int a\,d\mu$. The same quadrature gives $(m_0,d)$ as the Pauli row of $4/5$ times the Gram matrix of the restricted profiles. At $q=1$ the only decoder within this grouping has nonfailure row and total probability
$$
 K_i(dy)=(c_i+v r_i\cdot a(y))\mu(dy),\qquad
 k_i(v)=c_i m_0+v r_i\cdot d .
$$
Full support in [JT2](../phase-012-joint-register/JOINT-TARGET.md) requires $v\le V_*=\min_i c_i/\|r_i\|$ for these positive scalars and nonzero three-vectors. All $k_i\le1$ are additionally required. When they hold at the endpoint, $V_*$ is the maximum for this **grouping** at full yield. The two words in the first group use the same decoder. The off-source rate is the scalar product of the grouped off-source probabilities and the loads at the chosen v. This computation is independent of a symmetry reduction to three scalar columns.

### Time integration of the command price

Apply [CD1](DRIVE.md) with $R_j(s)=\sqrt{\eta_j}\,\bar g_j(s)$ and
$$
 D(s)=I-\operatorname{diag}(\eta_1,\eta_2,\eta_3)+\int_0^s RR^* .
$$
The time code constructs D on the same nodes using antiderivatives of the interpolating polynomials. Specifically, for Gauss nodes $s_j$, weights $w_j$ on $(0,1)$ and $z_j=2s_j-1$, the matrix taking n nodal values to integrated values at the nodes is
$$
 H_{ij}=w_j\left[s_i+\frac12\sum_{k=1}^{n-1}
 (P_{k+1}(z_i)-P_{k-1}(z_i))P_k(z_j)\right],
$$
with $P_k$ the ordinary Legendre polynomial normalized at one. The coefficients of the interpolant in this basis follow by Gauss exactness through degree $2n-2$ on all products with degrees through $n-1$. Integrating the basis gives H by the Legendre derivative identity. Check constant and linear samples directly. Apply H entrywise to the sampled products $R_j\bar R_k$.

At each node factor $D=LL^*$ by complex Cholesky. Put $w=\|L^{-1}R\|^2$ and integrate $m=\int w$ and $C=\int(\|L^{-1}R'\|^2-w^3/4)$. Check m against $-\sum_j\log(1-\eta_j)$. Finally $U=\sqrt{m+(5/(112\pi))^2 C}$ at 112 GHz, with the entire carrier paid. This estimates the actual command integral for zero internal Hamiltonian. Rigorous one-sided bounds use the separate price analysis.

### Results at both orders

The two grids agree to the displayed precision in these tables. The order of each load tuple is $11*,100,010,001$. All listed rates are unconditional.

| Input | Third transmission | v | $V_*$ | $U$ | Off-source report at v |
|---|---:|---:|---:|---:|---:|
| PULSES | 0.504819 | 0.134 | 0.1350043061 | 2.0016407666 | 0.3804675552 |
| REFLECTED | 0.491346 | 0.1328 | 0.1329447107 | 1.9942522803 | 0.3820126049 |
| MIXED | 0.497556 | 0.133 | 0.1339006249 | 1.9976301387 | 0.3813864200 |

| Input | $k(v)$ | $k(V_*)$ |
|---|---|---|
| PULSES | (0.82745540, 0.58942564, 0.58942564, 0.99490073) | (0.82984996, 0.58912927, 0.58912927, 0.99293993) |
| REFLECTED | (0.81637119, 0.59384276, 0.59384276, 0.99803658) | (0.81671124, 0.59380516, 0.59380516, 0.99773088) |
| MIXED | (0.82107479, 0.59161705, 0.59161705, 0.99779846) | (0.82320791, 0.59136747, 0.59136747, 0.99596401) |

For all three, the load test permits $q=1$ both at the selected operating point and at the cone endpoint in this calculation. PULSES is the failed **price** candidate at both orders. Its C estimate is 420.2315049976 with $m=3.9217077516$. Thus passing the statistical checks alone does not establish the required drive budget. REFLECTED and MIXED pass the numerical price comparison. The central nonfailure probability at unit yield factor is about 0.44781448 in every case.

The PASS line concerns the time and algebra checks, including full-yield capacities at the prescribed operating points. It is compatible with the failed price candidate. The two grids use the same discretization, inputs and physical equations. Agreement diagnoses large convention and inversion errors. It supplies neither a rigorous enclosure at a sharp boundary nor a global optimum over all charged words or all pulse triples. Source-off memory, equilibrium drift and other model discrepancies require physical validation.
