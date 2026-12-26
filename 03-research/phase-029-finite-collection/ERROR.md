# Propagation with a controlled error at the stop

## Record check

[Design](DESIGN.md), [finite experiment](CAPTURE.md), [uncontrolled short scattering estimate](../phase-028-orbital-readout/LENGTH.md), [brief](../../01-context/RESEARCH-BRIEF.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md) through 028-35 and [JP1–JP3](bibliography/PRIORITY.md) were checked. Prior art includes folded spectra, propagator approximations and polynomials on two intervals. The calculation uses a centered quadratic map and interpolation of **two** real scalar functions. All bounds used below are given directly. The [driver](checks/evolve.py), [stencil](checks/step.c) and [receipt](experiments/evolve.txt) refer to NC1. No fitted inputs. Decimal values quoted as ceilings are rounded outward.

## NE1 · PROVED · Removing the wide gap from the polynomial degree

Strip the same scalar 8 from both arms. Write $D=2P-I$, $H'=A+1000D$, so the active generator is $1000I+H'$. In one free factor remove 4 and use $A_1$ and $P=0$ in the same construction. All spectra of $H'$ lie within eight of the two levels $\pm1000$ by the norm bound on A. In exact arithmetic put
$$
 Z=\frac{A^2+1000(AD+DA)}{16064},\quad k(z)=\sqrt{10^6+16064z},
 \quad C(z)=\cos(112k(z)),\quad S(z)=1000\sin(112k(z))/k(z).
$$
Then $Z$ is a self-adjoint contraction by the triangle inequality. Spectral calculus gives the propagator
$$
 e^{-112000i}\,[C(Z)-i(H'/1000) S(Z)] .
$$
The bypass uses the tensor product of the two one-body propagators, including their scalar phases. Restoring the missing common phase has no effect on the measurement. Neither the high band nor its component on doubly occupied sites has been projected away.

Use N = 1152 and interpolate each scalar function at $\cos((j+1/2)\pi/N)$ for $0\le j<N$. Orthogonality of the cosine table follows from the geometric sum. Thus the coefficients are the cosine sums multiplied by $2/N$, halved at index zero. On the ellipse $z=(w+w^{-1})/2$, $|w|=1.5$, $|\Re z|\le13/12$, $|\Im z|\le5/12$. The square root has real part greater than 991 and imaginary part below 3.38 in modulus by squaring. Both functions are analytic inside with modulus below $2e^{380}$. Laurent coefficient bounds on the w circle give cosine coefficients of magnitude at most $4e^{380}1.5^{-j}$. Modes above degree $N-1$ interpolate to zero or to a signed lower mode by reflection of the sampled cosines. Consequently the uniform error for each function on the entire interval is at most $24 e^{380}(2/3)^N$, less than $10^{-33}$. In fact $e^{380}<10^{166}$ and $24\cdot10^{166}(2/3)^{1152}<10^{-33}$. There is no discretization of time.

## NE2 · PROVED · Launch rule and propagation of local arithmetic errors

**Quadrature.** Split the arc into 128 equal panels, half length below .0036. In a disk of radius .04 about any panel center the analytic flux root exists since $\sin p$ has no zero there. Use $\sqrt u=2\sqrt2\sin(p/2)$. Bounds are $|v|\le4.1$, $|\Im u|\le.164$, $|\theta'|\le46$. For a launch component the phase modulus costs at most $\exp(.04(384+32\cdot4.1+46))$. The remaining factors cost less than two. For the first two moments integrate $vf^2 e^{ij\theta}$ instead. Both integrands are bounded by $e^{26}$ on their disks. Integrate the degree 31 Taylor polynomials exactly with the 16-point Gauss–Legendre rule. To see exactness, divide by the Legendre polynomial of degree 16 and use orthogonality of its quotient term, then interpolate the remainder. Integrals of squared cardinal functions give positive weights, equivalently $2/((1-x^2)P'_{16}(x)^2)$ by Legendre orthogonality and the three-term recurrence. The weights sum to two. Summing the Taylor tails for the integral and the rule gives at most $2e^{26}(.09)^{32}/.91<10^{-21}$ per coordinate since the arc length is below one.

**Arithmetic assumptions.** Use round-to-nearest binary64, unit roundoff below $u_*=1.12\cdot10^{-16}$, no reassociation or contraction across operations, faithful decimal conversions and the 78-digit decimal context of the driver. Tiny subnormal terms may be charged $10^{-290}$ per stencil in vector norm. The program checks the C evaluation format and range exceptions. The estimates below give conditional bounds under this arithmetic model, without formal verification of interpreter, compiler or processor.

- Argument reduction uses the printed pi to within $10^{-76}$, checkable from $16\arctan(1/5)-4\arctan(1/239)$ with 60 alternating terms. The reduced sine and cosine series go through degrees 105 and 104. The series remainders are below $10^{-108}$ by the real Taylor bound. Fewer than 500 rounded operations, absolute series sums below 24 and arguments below 120000 before reduction give absolute error below $10^{-65}$ for exact inputs. Endpoint residuals below $10^{-60}$ and $v>.62$ near either root give endpoint errors below $10^{-58}$.
- The 16 root brackets have half-width $10^{-54}$ and disjoint, opposite signs checked in the driver. For $|x|\le1$ the Legendre recurrence magnifies absolute local errors by at most $3^{16}$ times their sum. The product check with magnitude above $10^{-110}$ is safe because the absolute slope is at most 256 there (expand the derivative in lower Legendre polynomials using $P'_{j+1}-P'_{j-1}=(2j+1)P_j$). At a root $1-x^2>.01$, $|P'_{16}|\ge1$ by the weight identity and total mass two. Differentiating that recurrence again bounds the second derivative by $256^2$. Even $10^{12}$ times the bracket radius suffices for the weight error. Decimal errors here are negligible at conversion. For the cosine coefficient table the argument error is below $10^{-58}$ after applying the root and the factor 112. The polynomial recurrence at the real nodes amplifies errors by less than $2N^2$ by the same estimate as below. Hence the summed decimal coefficient error is below $10^{-45}$ for either table.
- Binary launch phases are iterated at most 384 times by complex multiplication. Per factor and product charge $16u_*$ in absolute error for unit inputs, from the four products, two sums and rounded components. Bound the termwise error by $10^{-12}$ times the positive amplitude weight plus negligible decimal error. Accumulating 2048 terms adds less than $5\cdot10^{-13}$ times the sum of absolute weights, below five even for moments. Thus $10^{-11}$ per coordinate and $3\cdot10^{-10}$ in one-packet norm suffice. Forming a tensor costs below $10^{-9}$ in norm.

**Stencil.** Evaluate $T_j(Z)$ by $v_{j+1}=2Zv_j-v_{j-1}$ starting with $v_1=Zv_0$. For the open grid $A^2$ has coefficient 4 for each two-step path, including the actual degree for returns. The other term is 4000 per edge away from P and zero on edges incident to P. The latter are computed by subtracting the extra edge terms. No two P sites share an edge. Ghost values stay zero. On the line the same calculation drops vertical terms. This avoids cancellation of the scalar million.

For either dimension the matrix of **absolute** path weights through the implemented Z, counting also the corrections, has both row and column sums at most $(64+16000+16000)/16064<2$. Hence its Euclidean operator norm is below two by Cauchy–Schwarz. Each path has fewer than 40 dependent rounded operations including scaling and subtractions. Expanding the arithmetic tree, each coefficient changes relatively by at most $(1+u_*)^{40}-1<41u_*$. Thus the norm of an additive local residual is bounded by $100u_*(2\|v_j\|+\|v_{j-1}\|)$ plus negligible underflow, also covering the first step. A residual at step l contributes $U_{j-l}(Z)$ times itself at step j, where the second-kind polynomial has modulus at most $j-l+1$ by its geometric sum of phases. Induction using $\|T_j\|_\infty\le1$ on the interval bounds every iterate norm by 1.001 and every accumulated error relative to the exact polynomial on the stored input by
$$
                100u_* (3.01)N(N+1)/2 < 2.25\cdot10^{-8}.
$$

Each table has absolute sum below 50 by the driver (also by discrete Parseval and $|S|\le1000/991$). Conversion, coefficient products and the sequential sums cost below $3\cdot10^{-11}$ per table in vector norm by $(1+u_*)^{2N+4}-1$ times $50(1.001)$. Apply $H'/1000$ of norm at most 1.008 to the second sum. Including the two real runs, final phase, launch, interpolation and final stencil rounding, a conservative error is
$$
 2(1+1.008)(50\cdot2.25\cdot10^{-8}+3\cdot10^{-11})+5\cdot10^{-9}<6\cdot10^{-6}.
$$
This applies to the full active amplitude or **one** free factor. The product bypass therefore costs at most $.0000121$. Each projected half-sum or half-difference costs below $\gamma=.000010$. The combined rejection vector after launch, using the two uncollected components scaled by $1/\sqrt2$ and the parity half-sum, also costs below $\gamma$ by the orthogonal path transformation. Sums of fewer than 600000 two-component inner products cost below $10^{-8}$ by the sequential summation bound and Cauchy–Schwarz. This last allowance includes the input mass error, output printing and the rounded overlap. Thus $2\gamma+\gamma^2+10^{-8}<.000021$ bounds any q or complex acceptance cross term of the active model. On the dark target use the norm of the rejection components below .0065, giving the tighter bound in NE3. For the entirely free decision allow .000026.

## NE3 · NUMERICAL · Finite deadline certificate

| Incident | Launch failure | Uncollected after successful load, incident weighted | Collected parity rejection | Total q | Free q |
|---|---:|---:|---:|---:|---:|
| Target | .00001593 | .00001213 | .00001385 | .00004191 | .50001406 |
| Delay | .00001284 | .00001619 | .49998569 | .50001471 | .50001448 |
| Translation | .00767675 | .00030946 | .49599969 | .50398590 | .50398534 |

**CONDITIONAL NE4.** With NE2 arithmetic, $q_f<.000042+2(.0065)\gamma+\gamma^2+10^{-8}<.000043$. Both differences $q_g-q_f$ exceed .499. With $m=\langle f,g\rangle$, $h=\langle f,e^{2i\theta}f\rangle$, $z=\langle f,Qg\rangle$, use $|m|<.004$, $|h|<.0005$, $|z|<.00014$. The last follows from m minus the cross term of the two accepted amplitudes. The [full output](experiments/evolve.txt) includes the real and imaginary parts and two held-out inputs. Values rounded to zero for the contact occupancy do not prove zero occupation.

**Checks and failed attempts.** The first build failed because a bypass array name collided with the C library Bessel symbol y0. It was renamed. Review before the first successful run corrected the sign and port of the held-out expression. The input, Hamiltonian and decision were unchanged. Norm conservation, the sum of rejection and acceptance, and direct propagation by linear superposition versus the compressed matrix are independent internal residual checks, not truncation bounds. [NP5](PASSIVE.md) independently uses fixed-point quadrature in **energy** and the discrete sine transform for the bypass.
