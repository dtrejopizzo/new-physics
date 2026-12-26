# Coherent bands at a Fermi edge

2026-12-12 · Route 001-1 · [Design](DESIGN.md)

## Record check

The empty register and [search](bibliography/SEARCH-2026-12-12.md) precede this attempt. E1 and E2 in the brief are questions. [F26](../../00-references/finite-aperture/) already treats continuous and discrete frequencies for a finite optical window. [C09 and R17](../../00-references/electron-coherence/) supply the restricted kernel comparison and the physical reference. This calculation concerns a specified error on mode functions.

## Definition and sign conventions

Use the inner product conjugate-linear in its first argument. Let $J_T:L^2(0,T)\to L^2(\mathbb R)$ be zero extension. Then $J_T^*$ restricts and $Q_T=J_TJ_T^*$ multiplies by the aperture indicator. In the [design](DESIGN.md) convention the unitary Fourier transform $\mathcal F$ has kernel $e^{+2\pi i\nu t}$. Set

$$
 P_F=\mathcal F^*1_{\nu<0}\mathcal F,\quad
 A_T=J_T^*P_FJ_T,\qquad \ell(g)=\langle g,A_Tg\rangle .
$$

The line multiplier $h\nu$ has domain $\{f\in L^2:\nu f\in L^2\}$ in the frequency representation. Equivalently its generator in time is $i\hbar\,d/dt$ on $H^1(\mathbb R)$, self-adjoint by unitary equivalence to the real maximal multiplication operator. This auxiliary two-sided spectrum is relative to the Fermi edge. Time here labels a tested temporal mode. No time operator for a semibounded electron Hamiltonian is asserted.

**CITED B01.** On the interval the choice of self-adjoint derivative requires a boundary phase, see [§5.3](../../00-references/finite-aperture/). In angular coordinates the periodic choice $L=-i\,d/d\phi$ has domain $H^1(0,2\pi)$ with matching traces. **PROVED R1.** Multiplication by $U=e^{-i\phi}$ preserves that domain. The weak product rule gives $L(Uf)=ULf-Uf$ there. The modes $e^{-in\phi}$ have $L$-eigenvalue $-n$, hence the energy **label** is $-(h/T)L$ in this convention. The negative-label projection on the interval annihilates all design gates. An unqualified identification of $+(h/T)L$ with their energy would reverse the Fermi sign.

## Lemma — the continuous effect

**PROVED R2.** $0\le A_T\le I$ and $0<\ell(g)<1$ for every unit interval mode. Indeed $\ell(g)=\|P_F J_Tg\|^2$. The extension is integrable by Cauchy–Schwarz. Its transform extends to an entire function by differentiation on compact subsets with the bounded time support. Zero mass on either open half-line would force vanishing there by continuity, everywhere by the identity theorem, and then $g=0$ by Plancherel. A projection would have an eigenvector at zero or one on this nonzero space, so $A_T$ is no projection.

For clarity the distribution kernel on the interval is
$$
 \tfrac12\delta(t-s)+\frac{i}{2\pi}\operatorname{pv}\frac1{t-s}.
$$
Indeed inserting $e^{2\pi\epsilon\nu}$ on $\nu<0$ gives $[2\pi(\epsilon-i(t-s))]^{-1}$. Its real part is half a unit-mass Poisson kernel and the imaginary part converges to the stated principal value by subtracting the test function at the origin on a symmetric neighborhood. The multipliers converge strongly by dominated convergence. This identifies the form first on smooth compactly supported tests, then by bounded extension. The opposite sign in [C09 (30)](../../00-references/electron-coherence/) corresponds to conjugation.

## Lemma — a common scalar integral

**PROVED R3.** Put $x=-T\nu$ on the filled half-line and $S_c(a)=\sum_{j=0}^{W-1}c_j/(a+j)$. Integration of each exponential gives
$$
 \widehat{J_Tg}(-x/T)=\sqrt T \frac{1-e^{-2\pi ix}}{2\pi i}S_c(N+x),
 \qquad
 \ell(g)=\int_0^\infty \frac{\sin^2(\pi x)}{\pi^2}|S_c(N+x)|^2\,dx. \tag{1}
$$
The Jacobian cancels T. This is the occupied part of a sinc expansion as in [F26 (6)–(11)](../../00-references/finite-aperture/). The integer frequencies give orthonormal modes by direct integration. The derivative conditions are exactly
$\sum_j c_j j^r=0$ for $0\le r<p$, since both endpoints have the same phase and powers of $N+j$ span the same polynomials. The Vandermonde rows have rank p. The class is the unit sphere in a complex subspace of dimension $W-p$. It is compact, so the supremum is attained.

**PROVED R4.** Cauchy–Schwarz and (1) yield
$$
 D(N,W,p)\le\frac{1}{\pi^2}\int_0^\infty\sum_{j=0}^{W-1}(N+x+j)^{-2}\,dx
 \le\frac{W}{\pi^2 N}. \tag{2}
$$
In particular an isolated mode's leakage tends to zero. Replacing amplitudes by an incoherent mixture would discard cross terms.

## Proposition — failure of H0 with finite energy spread

**NO-GO H0.** Take even $N=W$, let $M=N/2$, and set $c_j=1/\sqrt N$ on the first half and $-1/\sqrt N$ on the second. The sum is zero, so $p=1$ is allowed. For $0\le x\le N$,
$$
 S_c(N+x)=\frac1{\sqrt N}\sum_{j=0}^{M-1}
 \frac{M}{(N+x+j)(N+x+j+M)}
 \ \ge\ \frac{1}{36\sqrt N}.
$$
Each denominator factor is at most $3N$. Integrating just this strip gives
$$
 D(N,N,1)\ \ge\ \ell(g)\ \ge\ \frac1{2592\pi^2}
$$
since the sine square integrates to $N/2$. This bound holds along the whole even subsequence.

**PROVED R5.** For the same populations put $c_j=(-1)^j/\sqrt N$. This gate also has zero endpoint values. Pairing neighbors gives $|S_c(N+x)|\le\sqrt N/[2(N+x)^2]$. Equation (1) gives $\ell\le 1/(12\pi^2N^2)$. The two bounds separate for even $N\ge16$. A measurement of rotor populations alone cannot distinguish the pair. The filled-sea expectation can.

**PROVED R6.** For either sign pattern, continuity to zero removes the boundary delta from the weak derivative of the extension. For any such gate, Plancherel and modal orthogonality give
$$
 \int_{\mathbb R}(h\nu)^2|\widehat{J_Tg}(\nu)|^2\,d\nu
 =\sum_j |c_j|^2 [h(N+j)/T]^2.
$$
Thus at $T=N/\nu_*$ with fixed $\nu_*>0$ both second moments are bounded by $(2h\nu_*)^2$ and the first moments also agree by the same diagonal derivative calculation. Their time profiles need not agree. The hard single mode in (2) has jumps and fails this second-moment check. Neither finite trace order nor finite second moment means compact spectral support.

## Operational boundary

**CONDITIONAL R7** under a stationary zero-temperature quasifree channel with one-body covariance $P_F$ and ideal normalized mode counting. The canonical anticommutation relations give $n_g=a^\dagger(J_Tg)a(J_Tg)$ with $n_g^2=n_g$ because $a^2=0$ and $aa^\dagger=1-a^\dagger a$ for this mode. Its mean is $\ell(g)$ by the covariance definition. It is a Bernoulli probability relative to the full sea. With sources off, switching the signs above changes that baseline while discrete populations stay fixed. Subtracting the equilibrium contribution would remove this diagnostic. A device needs independent calibration of the mode and background. The calculation does not derive an instrument, a joint POVM for time and energy, or a violation of a preparation bound.

The two-pattern comparison was added after the amplitude calculation to rule out a population-only explanation. It leaves the prespecified hypotheses unchanged. H0 fails. Arbitrary endpoint order requires a separate uniform argument.
