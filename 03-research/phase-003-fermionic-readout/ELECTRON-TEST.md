# What phase information do two occupation counts recover?

2026-12-12 · Routes 003-3 and 003-4

## Record check

Reviewed [routes](../../05-meta-and-planning/ROUTES-INDEX.md), including the time-only rival in 002-2. Searched the record and context for covariance, phase retrieval, matched intensities, counts and reversal. [S13](../../00-references/observables/) covers Pauli pairs. [F19 and G11](../../00-references/electron-coherence/) give ensemble tomography and excess coherence comparators. See the [search](bibliography/) for spectral metrology, electronic chirp and the existing truncation method. The example, controls and tolerances are from the [design](DESIGN.md). Interpreting its label by a covariance and adding the independent-count rival are post-calculation decisions. Read [M1–M6](TWO-MODE-SUFFICIENCY.md) first.

## Proposition M7 — PROVED. Matched marginals, opposite covariance

Let $T>0$, $\tau=t/T$, $\gamma=1.05$, $q=\nu T-\gamma$, $E=h\nu$ with h Planck's constant. In unitary frequency coordinates use
$$
 \widehat f_\pm(\nu)=\sqrt{T/2}\,(A(q)\pm iB(q)),\qquad
 A(q)=\cos(\pi q/2),\qquad B(q)=\cos(3\pi q/2)
$$
on $[-1,1]$ in q and zero elsewhere. These are orthogonal unit vectors since A and B are real orthonormal by product-to-sum integration. All energy lies between $0.05h/T$ and $2.05h/T$. Their frequency intensities agree. With inverse transform $e^{-2\pi i\nu t}$ both envelopes are real and even after removing the same carrier, so time intensities also agree everywhere.

The signed quantity to infer is the symmetric covariance of propagation time and excess energy **of the added orbital**. Use $L^2(\mathbb R,dq)$, time $T(2\pi i)^{-1}\partial_q$ on $H^1(\mathbb R)$, energy $h(q+\gamma)/T$ on $\{u:qu\in L^2\}$. These self-adjoint line operators are unitarily equivalent to real maximal multipliers by Fourier transformation or directly. The form is the real inner product of the centered images. There is no differentiation operator asserted self-adjoint on a half-line. Both functions vanish at the endpoints and belong to the form domains above. The means are zero and $h\gamma/T$, respectively, by symmetry. Thus
$$
 \operatorname{Cov}_\pm(t,E)
 =\pm\frac h{4\pi}\int_{-1}^1 q(AB'-BA')\,dq
 =\mp\frac{3h}{8\pi}.
$$
Indeed the bracket is $-(\pi/2)\sin(2\pi q)-\pi\sin(\pi q)$ and its q-weighted integral is $1/2-2$. The units are action. The label + corresponds to **negative** covariance. Knowing the sign amounts to one binary inference under a promise of two known preparations. It gives neither a joint sample of t and E nor arbitrary state reconstruction.

With equal priors, even exact knowledge of both separate densities cannot raise success above $1/2$ since these data are identical. The same holds for samples of either marginal on independent fresh copies, even under adaptive selection by induction on the common history. A sequential instrument on the same copy, interference against a reference, a rotated quadrature or another correlated observation is a different experiment. The quantitative benchmark below is substantially stronger than this marginal control.

## Gate prescription

Work on $|\tau|<1/2$ with $d\tau$ normalization. Multiply modes by $T^{-1/2}$ in physical time. Put $p(\tau)=e^{-2\pi i\gamma\tau}$ and use $\operatorname{sinc}(x)=\sin(\pi x)/(\pi x)$ with value 1 at zero. The restrictions of the A and B envelopes including the carrier are
$$
 a_j=p\, [\operatorname{sinc}(2\tau-j/2)+\operatorname{sinc}(2\tau+j/2)],\qquad j=1,3.
$$
Write $a_1=r\alpha$, $a_3=t_1\alpha+u\beta$ by Gram–Schmidt with $r,u>0$. The overlap $t_1$ is real. Define
$$
 e=(\alpha+i\beta)/\sqrt2,\quad v=(\alpha-i\beta)/\sqrt2,\quad
 w_0=i\sqrt{12}\,\tau p.
$$
**PROVED M8.** These are orthonormal by parity and normalization. Expanding the two outer products gives $\Delta=iru(|\beta\rangle\langle\alpha|-|\alpha\rangle\langle\beta|)$, hence $d=ru$. The sea compression $A_0$ and the midpoint signal both have real matrices on $\alpha,\beta$ since the Fourier transforms of the zero-extended carrier times real even profiles are real, and the two signal phases cancel at the midpoint. Thus $a=b_0$ in M1 and $V_S=\eta d$.

Set $z=\langle w_0,A_0 v\rangle$, $\rho=|z|$, $w=(z/\rho)w_0$ for $\rho>0$ and $c=\langle w,A_0 w\rangle$. Keep e. Use $g=v\cos\theta-w\sin\theta$ with
$$
 \tan\theta=\frac{2\rho}{c+\sqrt{c^2+4\rho^2}}, \quad 0<\theta<\pi/2.
$$
**PROVED M9.** For $\rho>0$ this choice maximizes the positive coincidence reduction in this plane, by the top eigenvector calculation in M1. It gives
$$
 V(e,g)-V_S=\eta^2 d(2\rho\sin\theta\cos\theta-c\sin^2\theta)>0.
$$
The right side equals $p_-(11)-p_+(11)$ since the individual e difference stays fixed. Guess + on 10 only, and − otherwise, also using this tie choice on S. If $\rho=0$ this particular construction gives no positive reduction and the residual direction in M1 remains available. This plane need not achieve M3.

## Numerical evidence M10 — NUMERICAL

See the [source](checks/readout.py), [replay method](checks/) and [all words](experiments/readout.txt). The prescribed odd direction gives $d\simeq0.37799549$, $\rho\simeq0.04168126$, $c\simeq0.13622348$, $z/\rho\simeq0.30398524+0.95267674i$. Use $\cos\theta\simeq0.96253877$, $\sin\theta\simeq0.27114409$. The table reports success with optimum word decisions for each setting, including the reverse control.

| Efficiency | Best in S | Tilted | Reverse rotation | Tilted in vacuum |
|---|---:|---:|---:|---:|
| 0.80 | 0.65119819 | 0.65261843 | 0.65119819 | 0.65119819 |
| 0.40 | 0.57559910 | 0.57595416 | 0.57559910 | 0.57559910 |

At 0.80 the tilted coincidence rates are 0.09870134 and 0.10154181. The gain in success is about 0.00142023. On reversal, the optimum can ignore the second counter. In vacuum a single electron cannot make two counts. See the retained signed zeros in the output. The rational six-orbital Slater check gives distances $2/5$ and $58/125$ directly from occupation amplitudes. These finite checks support the signs and conventions. M4 is independent of their precision. See the [rational enclosure](ENCLOSURE.md).

## Countermodel M11 — NO-GO

The success gain alone cannot certify fermionic exchange. Replace the two counts under each hypothesis by independent Bernoulli draws with their correct individual probabilities. This adds $|M_{12}|^2$ to both coincidences because the compressed off-diagonal element in M2 is identical for both hypotheses. Every word **difference** is unchanged. A fit to differences alone would miss the failure of this model.

Measure also the connected count $p(11)-p(1*)p(*1)$ separately for each input. The product model gives zero. **NUMERICAL M12.** M2 predicts about $-0.00149310$ for each tilted input at efficiency 0.80, by substituting the archived word probabilities. Common technical anticorrelations could also yield a deficit. Check charge readout cross-talk with independently loaded dots and verify the source-off covariance. This test rejects that particular product model, without excluding every classical account of the words. See the [experimental protocol](CAPTURE.md).
