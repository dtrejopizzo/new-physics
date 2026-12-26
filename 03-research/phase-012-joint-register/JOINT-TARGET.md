# Two joint records for the same incident electron

12 December 2026. Each record reports a noisy energy and a circular time, or a failure. On the two promised preparations the separate marginals lose the covariance sign. Two central energy labels and a half-circle decision retain over 99.3 percent of the sign contrast of the primary ideal record.

## Record check

Read the [design](DESIGN.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [last decision](../phase-011-temporal-aperture/FINAL-MEMO.md), [rotor review](../phase-011-temporal-aperture/bibliography/ROTOR-REVIEW.md), [aperture domains](../phase-011-temporal-aperture/BOUNDARIES.md), [joint outcome calibration](../phase-009-information-disturbance/COINCIDENCES.md) and [Paper 02, (20)–(21)](../../04-papers/02-optimal-capture-modes/main.tex). Searched project text and the [brief](../../01-context/RESEARCH-BRIEF.md) for adjacent modes, angle and number, von Mises, marginal laws, sampling and phase sign. Routes 011-4 and 011-15 acquire a joint label and a new loss. The chosen seed and the postprocessing requirement are fixed in the design. The grouping of two central labels and the numerical controls below were selected after inspection. The exact calibrated target is an excess-electron POVM. The physical occupation register has its own filled-sea law. No identification of its empty word with the reported failure is assumed.

**CITED · KNOWN.** [Mišta et al., preprint v1, pp. 2–3, (2)–(8)](../../00-references/rotor-observables/2201.02231v1.pdf) treat twisted angle–momentum states and the von Mises identity resolution. [Folge et al., preprint v2, pp. 5–7, (16)–(25)](../../00-references/finite-aperture/2602.20962v2.pdf) give the optical joint measurement comparison. Use the negative temporal exponent of the electron convention. The [prior comparison](../phase-011-temporal-aperture/bibliography/ROTOR-REVIEW.md) separates state spread, measurement and implementation. No priority inference follows.

## JT1 · PROVED · Adjacent modes, scale and resolution

Take $s=t/T\in(-1/2,1/2)$, $T=100$ ps, $\gamma=21/20$, $\Delta=h/T$, $\eta=4/5$. Use $L^2(ds)$ with inner product linear on the right. The orthonormal basis $u_m(s)=e^{-2\pi i(m+\gamma)s}$ has energies $\Delta(m+\gamma)$ for $i\hbar\,\partial_s/T$ on $H^1$ with right trace equal to $e^{-2\pi i\gamma}$ times the left trace. This is [TA2](../phase-011-temporal-aperture/BOUNDARIES.md) with an integer reindexing. Energy zero is the fixed Fermi edge. Time is the crossing coordinate at one port, folded modulo T in the record.

Use the dimensionless frequency $q=\nu T-\gamma$. In the full-line code the two real spectral profiles are $A_j(q)={\bf1}_{[-1,1]}(q)\cos(\pi j q/2)$ for $j=1,3$, orthonormal in $dq$. They lie strictly above the edge. The restriction $J:\mathbb C^2\to L^2(ds)$ takes the standard basis to
$$
 b_j(s)=e^{-2\pi i\gamma s}\phi_j(2s),\qquad
 \phi_j(y)=\int_{-1}^1 A_j(q)\cos(\pi yq)\,dq .
$$
The physical time amplitude carries the further factor $T^{-1/2}$. The sign states are $c_\pm=(1,\pm i)^T/\sqrt2$, the two y poles. Their line time–energy covariances are $\mp 3h/(8\pi)$ by [M7](../phase-003-fermionic-readout/ELECTRON-TEST.md). In particular the positive label means negative covariance. Restriction makes $J^*J\le I$ and no renormalization is applied.

The primary effect density on the aperture is the outer product of
$$
 v_{m\lambda\theta}=\sqrt{1-\lambda}\,u_m+e^{i\theta}\sqrt{\lambda}\,u_{m+1}
$$
with respect to counting measure on $\mathbb Z$, $d\lambda$ on $[0,1]$ and $d\theta/(2\pi)$ on the circle. The labels are $\Delta(m+\gamma+1/2)$, $T\theta/(2\pi)$ modulo T and the relative weight $\lambda$. Integrating over angle removes the cross terms. Summing over m gives I at every fixed weight since the coefficients of each mode add to one. The sum converges weakly and strongly by the basis expansion. On the incident qubit use $\eta|J^*v\rangle\langle J^*v|$ and add the discrete failure
$$
 E_\varnothing=I-\eta J^*J\ \succeq\ (1-\eta)I .
$$
The effects sum to I. Every formula for an aperture density pulls back by applying it to $Jc$ and multiplying by $\eta$, then extending by affinity to mixtures. Failure is retained in every marginal. The weight is uniform conditional on a valid label.

For a unit aperture vector f, let $z_j=\langle u_j,f\rangle$. The angle-integrated law at fixed $\lambda$ is
$$
 (1-\lambda)|z_m|^2+\lambda |z_{m+1}|^2 .
$$
For mode j the two midpoint errors are $+\Delta/2$ and $-\Delta/2$ with weights $1-\lambda,\lambda$. Averaging over the reported weight gives zero bias and RMS $\Delta/2$ relative to the rotor energy grid. With weight retained the bias is $\Delta(1/2-\lambda)$. The optional calibrated label $\Delta(m+\gamma+\lambda)$ removes this conditional bias, giving conditional variance $\Delta^2\lambda(1-\lambda)$ and mean variance $\Delta^2/6$. This deterministic relabeling does not change the complete record. Neither error is a noise calibration against the ungated line spectrum.

At fixed weight the time density with respect to $d\theta/(2\pi)$ is
$$
 \int |f(s)|^2\left[1+2\sqrt{\lambda(1-\lambda)}\cos(2\pi s-\theta)\right]ds .
$$
Indeed the overlap is the mth basis coefficient of f times the multiplier $\sqrt{1-\lambda}+e^{i(2\pi s-\theta)}\sqrt\lambda$ applied before taking the coefficient. Parseval gives the displayed expression. Since $\int_0^1\sqrt{\lambda(1-\lambda)}\,d\lambda=\pi/8$, the averaged circular kernel is $1+(\pi/4)\cos(2\pi s-\theta)$. Its first harmonic is $\pi/8$. Its mean squared chordal error is $2-\pi/4$. It erases higher angular harmonics.

## JT2 · PROVED · The full sphere and a sign decoder

The vectors $r_m=J^*u_m$ are real and satisfy $r_{-m}=r_m$ since the demodulated profiles are real and even. Their entries are $\int_{-1}^1A_j(q)\operatorname{sinc}(m-q)dq$ with $\operatorname{sinc}(x)=\sin(\pi x)/(\pi x)$ and value one at zero. Write $D_m=\det[r_m,r_{m+1}]$ with the vectors as columns. In Bloch coordinates the y component of a Hermitian effect is minus the imaginary part of its upper off-diagonal entry. The primary density difference is therefore
$$
 p_+-p_-=2\eta\sqrt{\lambda(1-\lambda)}D_m\sin\theta .
$$
The failure difference is zero because the restriction Gram is real.

**Orientation for every block.** On $0<q<1$ put $W(q)=2A_1(q)\operatorname{sinc}(q)>0$ and $B(q)=A_3(q)/A_1(q)=2\cos(\pi q)-1$. The vector $r_0$ is the integral of $W(1,B)^T$. For $m\ge1$, pairing q and $-q$ gives
$$
 r_m=(-1)^{m+1}\int_0^1 W(q)\frac{q^2}{m^2-q^2}(1,B(q))^T\,dq .
$$
The integral for $m=1$ converges by the zeros of W. Call the positive first coordinates before the signs $a_m$ and the second-to-first ratios $b_m^{\rm rel}$. The ratios are weighted means of the strictly decreasing B. Relative to the zeroth weight the extra factor is strictly increasing, so $b_m^{\rm rel}<b_0^{\rm rel}$. From m to $m+1$ the new multiplier $(m^2-q^2)/((m+1)^2-q^2)$ is strictly decreasing, giving $b_{m+1}^{\rm rel}>b_m^{\rm rel}$ for $m\ge1$. These strict signs follow by integrating the product of the differences of the two functions over independent copies and dividing by twice the mean multiplier. Including the alternating signs yields $D_m<0$ for every $m\ge0$ and $D_{-m-1}=-D_m$.

**Support.** Already $[r_0,r_1]$ is invertible. The ray of $(\sqrt{1-\lambda},e^{i\theta}\sqrt\lambda)^T$ ranges over the whole complex projective line. Every open set of rays has positive parameter measure, including neighborhoods of the poles. The invertible matrix maps this space homeomorphically to itself and the centre density is $\eta\|J^*v\|^2/2>0$ on this block. Hence the normalized qubit effects have the entire unit Bloch sphere in their essential support. Their real span is all Hermitian matrices, so the full probability law determines the density matrix from repeated preparations. On the infinite aperture the adjacent-mode effects cannot detect arbitrary long-range coherences. The sphere statement uses the code.

**Equal-prior sign test.** The maximizing set for guessing the positive label consists of $m<0$ with $0<\theta<\pi$ and $m\ge0$ with $\pi<\theta<2\pi$. On ties including failure either decision gives the same average. Integration gives
$$
 {\rm TV}(p_+,p_-)=\frac{\eta}{2}\sum_{m\ge0}|D_m|,
 \qquad p_{\rm best}=\frac{1+{\rm TV}}{2}.
$$
For the finite grouped event A retain just $m=-1$ and $m=0$ in these two branches. Include every weight. Assign all other outcomes to the complementary event. The two labels in energy divided by h are 5.5 GHz and 15.5 GHz. Since the cosine integrates to zero on either semicircle, its centre and signed contrast are
$$
 w_A=\frac{\eta}{4}(\|r_0\|^2+\|r_1\|^2),\qquad
 d_A=p_+(A)-p_-(A)=-\eta D_0/2 .
$$
For the visibility law in the design the event probabilities become $w_A\pm v d_A/2$ by affinity, on **all** incident trials. The bit is a diagnostic for the complete target. A decoder for this bit alone need not produce any other feature of the joint law.

## JT3 · PROVED · Displaced von Mises comparison

Use concentration one for the **amplitude**. Define
$$
 I_k(a)=\sum_{\ell\ge0}\frac{(a/2)^{2\ell+|k|}}{\ell!(\ell+|k|)!},\qquad
 C_k=I_k(1),\qquad N=I_0(2).
$$
Expansion of the two exponentials in $e^{a\cos x}$ gives Fourier coefficients $I_k(a)$. Use the unit vector
$$
 v_{m\theta}(s)=u_m(s)e^{\cos(2\pi s-\theta)}/\sqrt N
     =\sum_{k\in\mathbb Z} C_k e^{ik\theta}u_{m+k}(s)/\sqrt N .
$$
Report energy $\Delta(m+\gamma)$ and the same circular time as before with measure counting times $d\theta/(2\pi)$. Parseval gives $\sum_k C_k^2=N$. Integration in angle produces the energy law $\sum_k C_k^2|z_{m+k}|^2/N$. Summing in m now proves normalization. The pullback therefore has the same failure effect as JT1. Relative to a rotor energy eigenstate the label error is $-k\Delta$ with probabilities $C_k^2/N$. The mean vanishes. Its variance is $\Delta^2 I_1(2)/(2N)$ by applying Parseval to the derivative of $e^{\cos x}$ and integrating the derivative of $\sin x\,e^{2\cos x}$ over a period. Summing in m at fixed angle gives time convolution with $e^{2\cos x}/N$, first harmonic $I_1(2)/N$ and mean squared chordal error $2(1-I_1(2)/N)$.

**Completeness.** Work in the basis with the common carrier removed. Let a trace-class operator with kernel K have zero density on these effects. Its kernel belongs to $L^2$ on the square. Fold the two coordinates onto the unit circle. For almost every angle, the zero densities for all m give all Fourier coefficients in u of
$$
 \int K(t+u,t)\exp[2\cos(\pi u)\cos(2\pi t+\pi u-\theta)]\,dt .
$$
Here addition in K is modulo one. The displayed function vanishes almost everywhere by Fourier uniqueness. Taking its angular Fourier coefficients at almost every u gives those of $K(t+u,t)$ in t multiplied by phases and by $I_k(2\cos(\pi u))$. This factor never vanishes away from the single half-period for $0\le u<1$, by the series. Fubini applies since the kernel is integrable and the weights bounded. The indices are countable. Thus $K=0$ almost everywhere. The measurement separates aperture states and also incident states, since $J$ is injective by JT2.

**Support on the code.** For each m the compressed vector is real analytic in angle by factorial decay and is nonzero as a function because its Fourier coefficient at $k=-m$ is proportional to $r_0$. At isolated zeros factor out the common finite order of vanishing. Its ray thus extends to an analytic curve on the sphere. The curves have just one limiting point as $|m|\to\infty$. Indeed JT2 gives
$$
 (-1)^{m+1}m^2 J^*v_{m\theta}
 \ \longrightarrow\ \frac{e^{-\cos\theta}}{\sqrt N}
 \int_0^1 W(q)q^2(1,B(q))^T\,dq
$$
uniformly in angle. For each fixed k take the limit in $m^2 r_{m+k}$ with the displayed sign, giving the same vector integral times $(-1)^k$. Interchanging limit and sum follows from $\|r_n\|\le C/(1+n^2)$ and $m^2\|r_{m+k}\|\le 2C(1+k^2)$. The limiting vector has a strictly positive first coordinate uniformly. Hence the closed support on the sphere lies in countably many curves and one point, a set of zero surface area. Failure has an interior Bloch vector. A full-sphere bound for the primary record cannot be transferred solely by completeness.

**Finite sign test.** Event B uses $m=-1$ on the upper semicircle and $m=1$ on the lower. The two compressed vectors at equal angle are conjugate by evenness. Integrate the centre density and the sine cross terms as in JT2. Since the integral of $\sin(l\theta)$ on the lower semicircle against $d\theta/(2\pi)$ equals $-1/(\pi l)$ for odd l and zero for even l, the result is
$$
 w_B=\frac{\eta}{2N}\sum_k C_k^2\|r_{1+k}\|^2,\qquad
 d_B=-\frac{4\eta}{\pi N}
 \sum_{\substack{j<k\\ k-j\ {\rm odd}}}
 \frac{C_j C_k}{k-j}\det[r_{1+j},r_{1+k}] .
$$
The sums converge absolutely. JT4 gives $d_B>0$. Again use $w_B\pm v d_B/2$ on all trials. No optimization of this test was assumed.

## JT4 · NUMERICAL · Two binary events

The [standalone check](checks/target.py) and [output](experiments/target.txt) enclose the following probabilities at unit visibility. The table rounds intervals outwards.

| Quantity | A, adjacent | B, von Mises |
|---|---|---|
| Centre | [0.20166442538, 0.20166442539] | [0.08076230676, 0.08076230677] |
| Positive label | [0.25452759197, 0.25452759198] | [0.11886203022, 0.11886203023] |
| Negative label | [0.14880125880, 0.14880125881] | [0.04266258330, 0.04266258331] |
| Difference | [0.10572633316, 0.10572633317] | [0.07619944692, 0.07619944693] |

The nonfailure probability for either sign and for the centre is in $[0.4478144847856633,0.4478144847856634]$. The primary full TV lies in $[0.1064525828232124,0.1064526712054905]$ and the best per-trial success in $[0.5532262914116062,0.5532263356027453]$. Thus $d_A/{\rm TV}>0.993$. For either binary event and visibility v the corresponding decision gives success $(1+vd)/2$. This is a score for the simulated record after processing.

**Enclosures.** Run from this directory with Python 3 in isolated mode using the command below.

    python3 -I -S -B -W error checks/target.py

The grid spacing is $10^{-120}$ with integer outward rounding. Machin's identity uses 100 terms and the next alternating term at each argument. Integrate the two cosines defining $\phi_j$ as Taylor polynomials through degree 62. Each error is at most $\epsilon=5^{64}/64!<10^{-44}$, including the zero coefficient of degree 63. The profile error is at most $2\epsilon(2+\epsilon)$. Compute
$$
 r_{m,j}=\int_{-1}^1\phi_j(y)\cos(\pi m y)\,dy/2,\qquad
 (J^*J)_{ij}=\int_{-1}^1\phi_i(y)\phi_j(y)\,dy/2 .
$$
For $0\le m\le18$ use degree 258 for the remaining cosine with error at most $57^{260}/260!<10^{-60}$. Exact monomial moments and $\|\phi_j\|_\infty\le2$ allow padding $10^{-41}$ per entry for all Taylor errors. In particular $D_0\in[-0.2643158329132341,-0.2643158329132340]$.

For the primary TV tail, JT2 gives $a_m\le1/(m^2-1)$ when $m\ge2$, since $a_0\le1$ by contraction. For the ratio R of successive weights in JT2,
$$
 \frac{\max R}{\min R}-1=\frac{2m+1}{(m^2-1)(m+1)^2}.
$$
Reweighting the mean of B changes it by at most four times this expression by subtracting the old mean and bounding the range of B. Multiplication by $a_ma_{m+1}$ gives $|D_m|\le32/m^7$ for $m\ge2$. The sum starting at 18 is bounded by $32/(6\cdot17^6)$.

For the second seed retain $|k|\le17$, using terms 0 to 39 of each Bessel series and twice the next term for its remainder by geometric comparison. Since $C_k\le 2\,2^{-|k|}/|k|!$ by the series, the omitted sum is below $\tau=8/(2^{18}18!)$. The exact compressed vector has norm at most one, and the discarded part has norm at most $\tau$ because $N\ge1$. Probability density errors are thus at most $\eta(2\tau+\tau^2)$ on unit inputs. The two semicircles together have measure one. Padding $8(2\tau+\tau^2)$ for each of the centre and difference suffices.

**Independent diagnostic.** An initial 4,000-point midpoint evaluation in frequency gave $D_0$ near $-0.26431588$, adequate for orientation only. Inspection of the von Mises density at $m=1,\theta=\pi/2$ suggested the opposite semicircle. The retained floating-point test uses $\phi_j(y)=\operatorname{sinc}(y-j/2)+\operatorname{sinc}(y+j/2)$ and directly integrates both complex overlaps, including the von Mises normalization. It uses Simpson panels in time, angle and, for A, $\lambda=\sin^2\alpha$ with the Jacobian. At 64, 128 and 256 panels per variable, the largest absolute discrepancies across the four centres and differences were about $9.81\,10^{-8},6.09\,10^{-9},3.8\,10^{-10}$. The $2/n^4$ diagnostic tolerance was set after inspection. These checks do not supply the interval proof.

### JT4 continued · Sea bound on the restricted signal space

Let $G=J^*J$ and identify the aperture with its zero extension on the line. Let $P_-$ project onto negative frequencies and $S=J^*P_-J$. The claim needed for the receiver relaxation is
$$
 \sup_{0\ne f\in{\rm ran}(J)}\frac{\|P_- f\|^2}{\|f\|^2}
 =\lambda_{\max}(G^{-1/2}SG^{-1/2})<0.36 .
$$
This uses the norm **after** restriction. For $f=Jc$ the quotient is $c^*Sc/(c^*Gc)$. No efficiency factor enters it.

Indeed put $F_j(q)=\int_{-1}^1\phi_j(y)\cos(\pi q y)\,dy/2$ and $K_{ij}=\int_0^\gamma F_i(q)F_j(q)\,dq$. The demodulated, zero-extended profiles are even, so their Fourier transforms are even too. Each complex superposition still has an even transform in q. The physical Fermi sea occupies $q<-\gamma$. Its mass is the positive tail above $\gamma$ by reflection, hence
$$
 S=G/2-K,\qquad 0.36G-S=K-0.14G .
$$
The negative sign in front of K reflects the positive carrier. Thus an upper bound on the largest generalized sea eigenvalue follows from a lower bound on the smallest generalized band eigenvalue.

For $q=\gamma u$, $0\le u\le1$, the coefficients of the polynomial for $F_j$ are those of $\cos(\pi\gamma u)$ multiplied by the corresponding even moments of the profile. Use degree 62 again, then integrate the polynomial products against $\gamma\,du$. The cosine error is at most $\epsilon$ above. The profile and cosine errors together are below $10^{-43}$ for each transform, using $|\phi_j|\le2$. Hence the same padding $10^{-41}$ suffices for each entry of K. The first diagonal and determinant of $K-0.14G$ lie in $[0.34017589,0.34017590]$ and $[0.00020637,0.00020638]$. Positivity proves the strict claim.

As a check on the direction of the inequality, the unnormalized coefficients $c=(3,40)^T$ give sea fraction $[0.3558914155064407,0.3558914155064408]$, a lower bound on the supremum via its left endpoint. A separate calculation for this real envelope uses $g(y)=3\phi_1(y)+40\phi_3(y)$. The time-domain kernel for $c^*Kc$ against $g(y)g(z)\,dy\,dz/4$ is $\gamma\operatorname{sinc}(\gamma(y-z))$, by integrating the symmetric band and halving. Double Simpson integration with 64, 128 and 256 panels per axis and direct time normalization give sea fractions within $1.20\,10^{-7},7.44\,10^{-9},4.7\,10^{-10}$ of the interval. The floating-point alarm threshold is $100/n^4$. The restriction estimate applies to the two-dimensional range alone. General capture frames can have additional components outside it.

## JT5 · NO-GO · Separate marginals

The sign states have identical frequency densities because both profiles are real. They have identical time densities because after the common carrier is removed the two transforms are real too. This remains true on restriction. Likewise $|z_m|^2=|r_{m,1}\pm i r_{m,3}|^2/2$ is sign blind. For both records the time and energy marginals and the failure probabilities are therefore identical on this pair. For JT1 the statements hold **even at fixed weight**. Conditioning on both energy and weight instead gives a sign-sensitive angle law for interior weights by JT2.

A setting sampled independently of the input, followed on each copy by just one of these marginal measurements with the setting recorded, has the same law on the two preparations. State-independent processing preserves equality. Even adaptive choices on fresh copies of the same sign preserve equality by induction on previous outcomes. An incoherent mixture deleting the intermode cross terms of either seed also loses the sign. Since either joint target has a positive event difference at every $v>0$, these separated experiments cannot realize it. This exclusion is specific to the stated rivals. A setting that mixes modes coherently before detection requires a separate comparison.
