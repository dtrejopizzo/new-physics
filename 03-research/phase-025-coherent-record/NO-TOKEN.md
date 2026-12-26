# A coherent record at zero reference charge

## Record check

12 December 2026. Read the [entry](../../README.md), [rules](../../GUIDELINES.md), [brief](../../01-context/RESEARCH-BRIEF.md), [status](../../05-meta-and-planning/02-STATUS.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [goal](../../05-meta-and-planning/05-GOAL.md), [claims](../../05-meta-and-planning/CLAIMS.md), [routes through 024-18](../../05-meta-and-planning/ROUTES-INDEX.md), [design](DESIGN.md), [QT1](../phase-023-reference-limits/TAGGED.md), [DA1](../phase-024-delayed-axis/DECISION.md), [DB1–DB2](../phase-024-delayed-axis/PARITY.md), [DF1](../phase-024-delayed-axis/FOCK.md) and [DI2](../phase-024-delayed-axis/INTERNAL.md). Record and context terms included classical flag, purification, steering, sectors, memory and postmeasurement information. Route 024-17 admits a matched preparation test. The three-level family, parity restriction, real rank-two witness, small admixture and two-sector comparison are additional choices after inspecting the design. They change its motional marginal. The original even-only marginal is blind at zero reference charge.

**CITED.** Supplementary arXiv and journal searches covered measurement discrimination with an ancilla, fixed-marginal ensembles, displaced number counting, one-way steering and discrimination with post-measurement information. [Hughston, Jozsa and Wootters, 1993](https://doi.org/10.1016/0375-9601(93)90880-9) is the ensemble classification reference (bibliographic check). [Schumacher and Westmoreland, v1, p. 5, Fact 2](https://arxiv.org/pdf/quant-ph/0201061v1#page=5) give the ensemble and ancilla measurement correspondence. [Sedlák and Ziman, v1, pp. 1–2 and 4](https://arxiv.org/pdf/1408.0934v1), [journal](https://doi.org/10.1103/PhysRevA.90.052312), treat test strategies with a conditional ancilla measurement and examples of perfect discrimination. [Piani and Watrous, v1, pp. 3–4, Theorem 1](https://arxiv.org/pdf/1406.0530v1#page=3) connect steering to one-way subchannel discrimination. [Carmeli, Heinosaari and Toigo, v1, p. 5, Theorem 1](https://arxiv.org/pdf/1804.09693v1#page=5) give a compatibility criterion for discrimination with a delayed question. Here the number outcome controls the ancilla analyzer before a second question, the displacement axis, reaches the decoder. These selective checks do not establish priority. See the [phase bibliography](bibliography/) for wider comparisons. There is no proposed hardware design here.

## WN1 · PROVED · Classical flags require one common measurement

Keep the [design](DESIGN.md) with no oscillator token ($D=0$), independent erasure $1-\eta$, $\eta>0$, fair axes and signs, and the [QT1](../phase-023-reference-limits/TAGGED.md) units, domains and drive. The register transforms trivially under the readout rotation. The signal has a fixed marginal $\rho$ supported on $0,1,2$, of rank $r$. For the comparison below choose parity symmetry $\rho_{01}=\rho_{12}=0$. Put $p_j=\rho_{jj}$. Mean excitation one is equivalent to $p_0=p_2$. The reduction in this section works without parity.

Purify as $\sum_j |j\rangle v_j$ on a register of dimension $r$, so $\rho_{jk}=\langle v_k,v_j\rangle$ with the second argument linear. Every extension is obtained by a channel on that register. Indeed, purify the extension and use the isometry between purifying Schmidt vectors, then trace out the unused part. Pulling the analyzer back through the channel preserves the number restriction and label count. A neutral register of dimension $r$ therefore suffices for the best quantum value. Number conservation permits exactly a register POVM for each output number $m$, merged into a common menu of sign pairs. Only the pair is forwarded. Use the gain convention $P_{\rm succ}=1/2+\eta K$ of [DA1](../phase-024-delayed-axis/DECISION.md).

For a classical flag, refine the preparation into pure rays $\psi$ of the support of $\rho$ and reveal the refinement perfectly. Given the flag and $m$, any decision is a classical assignment to the menu. Thus every separable extension is dominated too, by revealing its product-state index and simulating the register statistics. For any fixed menu the classical maximum is attained by at most $r^2+1$ pure flags. In fact, the optimized pure score is continuous in the ray since each strategy has success given by a bounded effect on the input, uniformly Lipschitz in trace distance. The convex hull of the graph in the trace-one Hermitian matrices times the score is compact and has dimension at most $r^2$. Carathéodory's theorem applies also to the barycenter of an arbitrary flag distribution.

Each such ensemble with weights $w_l$ is a single register measurement before the number is used. In a Schmidt basis with eigenvalues $\nu_j>0$, use effects $|u_l\rangle\langle u_l|$ with components $(u_l)_j=\sqrt{w_l}\,\overline{(\psi_l)_j}/\sqrt{\nu_j}$. Their sum is identity by the barycenter equation. Conversely every common parent POVM for the sector decisions gives a classical ensemble by the conditional signal states. The order is interchangeable because the parent and the displaced number act on separate factors. Thus classical equality for a fixed menu requires that one such finite ensemble attain each quantum sector optimum, and this suffices. Sector deficits cannot cancel. This criterion counts every incident trial and grants no sector or preparation tag to the decoder.

## WN2 · PROVED · Four reports separate every populated parity triplet

For $h>0$ write $t=h^2/2$. At a given output number $m$ the three real positive-Q shift amplitudes from levels $0,1,2$, respectively, are by [DF1](../phase-024-delayed-axis/FOCK.md)
$$
 a=e^{-t/2}t^{m/2}/\sqrt{m!},\qquad
 b=a(m-t)/\sqrt t,\qquad c=a((m-t)^2-m)/(\sqrt2\,t).
$$
Only $a$ is necessarily positive. The two Q vectors on the register are $av_0+cv_2\pm bv_1$, and the two P vectors are $av_0-cv_2\mp i bv_1$, up to sector phases. These follow by rotating the displacement and retaining both input and output phases. Sign reversal acts by the parity of the input index after the common output phase is removed.

If $p_1=0$, all signs are blind. Otherwise $v_1/\sqrt{p_1}$ is perpendicular to the even span. In the upper-right block convention of [DB1](../phase-024-delayed-axis/PARITY.md) the columns for the two weighted half differences are
$$
 u=\tfrac12 b\sqrt{p_1}(av_0+cv_2),\qquad
 v=\tfrac i2 b\sqrt{p_1}(av_0-cv_2).
$$
Apply DB2, (4), including its polar construction of the effects in DB1. With $R=\Re\rho_{02}$,
$$
 K_{4,m}=|b|\sqrt{p_1/2}\,
 \sqrt{a^2p_0+c^2p_2+2|ac|\sqrt{p_0p_2-R^2}}.                 \tag{1}
$$
Indeed the imaginary overlap is $b^2p_1(a^2p_0-c^2p_2)/4$. Sum (1) over $m$ with the full common menu. All sums converge by Cauchy–Schwarz on the unit columns $a,b,c$.

**Claim.** A quantum record strictly improves on every classical ensemble with four reports if and only if $p_0p_1p_2>0$. This includes the completely diagonal marginal. At zero step all scores are chance.

For the proof, write a normalized pure flag component as $(\alpha,\beta,\gamma)$ after a global phase chosen to make $\beta\ge0$. Put $\mathbb E$ for the ensemble average. Its optimized contribution after averaging is
$$
 K_{{\rm cl},m}=\tfrac12 |b|\,\mathbb E\beta
 \left(\left|a\Re\alpha+c\Re\gamma\right|
       +\left|a\Im\alpha-c\Im\gamma\right|\right),             \tag{2}
$$
where the expectation includes both factors. This is the sum of the two absolute weighted scalar half differences, divided by two. If only one even component is present, choose its amplitude $\pm e^{i\pi/4}\sqrt{p_j}$ with equal weights and $\beta=\sqrt{p_1}$. This attains (1) in every sector. If both even components vanish there is no signal.

Suppose all populations are positive and $R\ne0$. For sufficiently large $m$, $c>0$, $b>0$, and $a/c$ takes infinitely many distinct positive values decreasing to zero. Divide (1) and (2) by $|bc|$. The finite optimal ensemble from WN1 gives a piecewise linear function of $a/c$ with finitely many pieces. The quantum expression is a strictly convex function on this interval, the norm of $(a/c,1)$ in a positive definite quadratic form times a positive constant. The determinant of that form is $R^2$. A line cannot agree with it at three distinct points. Hence common attainment is impossible.

For $R=0$, (1) is proportional to $a\sqrt{p_0}+|c|\sqrt{p_2}$. The triangle inequality in (2), followed by $|\Re z|+|\Im z|\le\sqrt2|z|$ and Cauchy–Schwarz on each of $\mathbb E\beta|\alpha|$ and $\mathbb E\beta|\gamma|$, gives exactly that bound. In any sector with $bc\ne0$, equality forces $|\alpha|/\sqrt{p_0}=|\gamma|/\sqrt{p_2}=\beta/\sqrt{p_1}$ almost surely, and equal absolute real and imaginary parts for each even amplitude. Each real part is then nonzero. The real triangle equality requires $\Re\alpha$ and $c\Re\gamma$ of the same sign. At $m=0$ one has $c>0$, whereas at $m=\lfloor t\rfloor+1$ one has $c<0$ and $b\ne0$ since $0<m-t\le1$ and $(m-t)^2<m$. No fixed ensemble satisfies both. This sign change defeats a putative saturation by preparing phases at forty-five degrees, even when the marginal is diagonal.

## WN3 · PROVED · Binary reports and a two-level witness

The best quantum binary gain is the larger of $\sum_m\|u+v\|$ and $\sum_m\|u-v\|$. Opposite pairs suffice by [DA1](../phase-024-delayed-axis/DECISION.md) for both rivals, also for the classical experiment on $(l,m)$. For each pair the sector formula replaces the last term under the outer root of (1) by one of $\pm 2ac\Im\rho_{02}$, with a common sign across sectors. The classical contribution is (2) with the absolute value taken after combining the two signed real arguments. Thus for positive populations and $|\Im\rho_{02}|<\sqrt{p_0p_2}$ the same strictly convex versus piecewise linear argument applies for either fixed pair. If $|\Im\rho_{02}|=\sqrt{p_0p_2}$, then $v_2$ is a purely imaginary multiple of $v_0$. For either pair the column $u\pm v$ lies on one fixed real line in the complex even space, since $(1\mp i)/(1\pm i)=\mp i$. Measure the same two spectral projections for all $m$, swapping guesses when the line coefficient reverses. This is a common classical parent by WN1. The same construction applies with one even index missing. This settles the binary comparison.

For a stronger comparison take the rank-two marginal
$$
 e=(|0\rangle+|2\rangle)/\sqrt2,\qquad
 \rho_*=(|e\rangle\langle e|+|1\rangle\langle1|)/2.
$$
It has mean one. Purify by attaching orthogonal neutral states to $e$ and $|1\rangle$. Define the nonnegative vector
$$
 w_m=(X_m,Y_m)=(|b(a+c)|,|b(a-c)|).
$$
Then the exact optima are
$$
 P_{{\rm q},2}=P_{{\rm q},4}
 =\tfrac12+\frac{\eta}{4\sqrt2}\sum_m\|w_m\|_2,\qquad
 P_{{\rm cl},4}=\tfrac12+\frac{\eta}{4\sqrt2}
 \left\|\sum_m w_m\right\|_2 .                                 \tag{3}
$$
Indeed $\rho_{02}=1/4$ makes both binary columns attain (1). Use the positive and negative spectral projections of the block with upper entry $b[(a+c)+i(a-c)]/(4\sqrt2)$, deciding $++$ or $--$ respectively, filling zero blocks arbitrarily. No retained qubit is needed after reporting.

Every classical component lies in the support and has form $A e+B|1\rangle$, $B\ge0$. Its contribution summed over sectors is $B[(\sum X_m)|\Re A|+(\sum Y_m)|\Im A|]/(2\sqrt2)$. Two Cauchy–Schwarz inequalities and $\mathbb E|A|^2=\mathbb E B^2=1/2$ give (3). Choose $B=1/\sqrt2$, $A=\pm e^{i\theta}/\sqrt2$ with equal probabilities and $(\cos\theta,\sin\theta)$ in the direction of $\sum w_m$. Both inequalities are equalities. Even the best classical ensemble needs only two preparation tags here. WN2 gives strict separation for every $h>0$ despite granting four reports to the classical side and two to the quantum side. Equivalently, the nonzero $w_m$ do not all point along one ray. Their first coordinate exceeds the second for $c>0$ and the reverse holds for $c<0$.

## WN4 · PROVED · Full rank controls

First let $e'=(|0\rangle-|2\rangle)/\sqrt2$ and replace the even half of $\rho_*$ by the mixture of $e,e'$ with conditional weights $1-\delta,\delta$. For $0<\delta<1$ a neutral qutrit suffices to purify. The quantum binary value in (3) is unchanged since the populations are unchanged and $\rho_{02}$ remains real. For any ensemble, split the even amplitude into its $e$ and $e'$ parts. The triangle inequality in (2) and the same two Cauchy–Schwarz steps as in WN3 bound the classical gain above chance by
$$
 (\sqrt{1-\delta}+\sqrt{\delta})(P_{{\rm cl},4}(\rho_*)-1/2).
$$
The $e'$ term exchanges $X_m$ and $Y_m$, preserving the common norm. This bound is useful near either rank-two endpoint.

Second, for $R=0$ there is a direct quantitative bound even far from those endpoints. Write $A_m=|ab|$, $C_m=|cb|$, $A=\sum A_m\le1$, $C=\sum C_m\le1$. Choose indices $i,j$ with opposite signs of $c$ and nonzero $b$. For a given flag select the signs in (2) and put the two signs divided by $\sqrt2$ into a unit vector $s_m$. The real two-vector of $\alpha$ then pairs with $\sum A_m s_m$ and that of $\gamma$ pairs, up to reflection, with $\sum C_m\operatorname{sgn}(c)s_m$. Both terms have common multiplier $\beta/\sqrt2$. With $d=s_i\cdot s_j$, the squared lengths are at most
$$
 A^2-2(1-d)A_iA_j,\qquad C^2-2(1+d)C_iC_j.
$$
This drops nonnegative deficits from all other pairs. Apply Cauchy–Schwarz between $|\alpha|$ and $\beta$ times the first length and likewise for $|\gamma|$ and the second. The upper bound on the classical gain $K$ becomes
$$
 \sqrt{p_1/2}\left(
 \sqrt{p_0}\sqrt{A^2-2(1-\bar d)A_iA_j}
 +\sqrt{p_2}\sqrt{C^2-2(1+\bar d)C_iC_j}\right),
 \qquad \bar d=\mathbb E(\beta^2d)/p_1 .
$$
Subtract from (1) summed over sectors. Using $A-\sqrt{A^2-z}\ge z/(2A)$ and likewise for $C$, the incident gap is at least
$$
 2\eta\sqrt{p_1/2}\min\left\{\sqrt{p_0}A_iA_j/A,\sqrt{p_2}C_iC_j/C\right\}.
$$
For the diagonal $(1/4,1/2,1/4)$, take $0<t<1$ and $i=0,j=1$. Replacing $A,C$ by one gives the simple lower bound
$$
 P_{{\rm q},4}-P_{{\rm cl},4}\ \ge\
 \frac{\eta}{4} t^2(1-t)(2-t)e^{-2t}.                          \tag{4}
$$
Here $A_0A_1=t(1-t)e^{-2t}$ and $C_0C_1=A_0A_1t(2-t)/2$. Each inequality still allows the classical flag to determine all decisions conditional on $m$.

## WN5 · NUMERICAL · Incident comparisons

The reviewed, deterministic [rational calculation](checks/token.py) produces [these intervals](experiments/token.txt) with Python 3, no external inputs. From this directory run

    python3 -I -S -B -W error checks/token.py

| Step $h$, $\eta=4/5$ | Quantum binary at $\rho_*$ | Best classical four at $\rho_*$ | Rank-two gap | Full rank gap lower bound at $\delta=1/4096$, two vs four | Diagonal gap lower bound (4), four vs four |
|---|---:|---:|---:|---:|---:|
| 1/25 | 0.52341923 | 0.52234701 | 0.00107222 | 0.00072577 | 0.000000255 |
| 4/5 | 0.76181993 | 0.73373056 | 0.02808937 | 0.02446586 | 0.01233671 |

The first three numerical columns are rounded, the lower bounds rounded down. The receipt also restricts **both** devices to fair guessing at $m\ge2$, without dropping those trials. The gap at $4/5$ still exceeds $0.01785$ in that different control. For the full comparisons the quantum receiver can use fair guesses at $m\ge30$ while the classical analyzer remains unrestricted, with less than $10^{-30}$ change to the quantum success in the binary examples.

For the error check, remove $e^{-t}/\sqrt{2t}$ from $w_m$. Its remaining entries are $t^m|m-t|/m!$ times $|\sqrt2\pm((m-t)^2-m)/t|$. The gain multiplier for these entries including erasure is $\sqrt2e^{-t}/(10h)$. The code uses alternating exponential sums through degrees 41 and 42, rational operations, and integer square roots on a $10^{-46}$ mesh. The omitted binary gain in (3) is bounded by $\eta\sum_{m\ge30}(a^2+b^2+c^2)/8$ by the arithmetic-geometric mean inequality. The same bound applies to the change in the classical optimum by the triangle inequality. Subtract the retained squared norms from three by unitarity. The code tests the resulting bound before printing outward to twelve decimal places.

These comparisons require a driven preparation with phases defined relative to the unknown drive axes. Even the diagonal marginal can have coherences in its purification across distinct oscillator charges. Independently dephasing the joint preparation in the input number kills the sign contrast at $D=0$. A charge-neutral qubit permits arbitrary invariant operations within its two-dimensional multiplicity space. A spectator with a resolved energy splitting or a nontrivial rotation representation changes the sector calculation. The predictions assume those controls and do not establish an implemented electron experiment.
