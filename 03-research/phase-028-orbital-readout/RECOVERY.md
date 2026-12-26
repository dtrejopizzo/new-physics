# One four-report measurement on a delayed pair and on a spatial pair

## Record check

12 December 2026 · extension after GL3 and GL6. Rechecked [the goal](../../05-meta-and-planning/05-GOAL.md), [brief](../../01-context/RESEARCH-BRIEF.md), [phase 006](../phase-006-modular-reconstruction/FINAL-MEMO.md), [phase 027](../phase-027-memory-witness/MOTION.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md) through 027-27 for translated cells, trine measurements, Fourier records, joint tomography and pulse copies. Web searches included electron wave-packet tomography, HOM overlap measurements, double-slit momentum readout, binned phase measurements, compatible POVMs and spatial qubits. See [the earlier tomography collection](../../00-references/modular-reconstruction/) and [the present review](bibliography/). Standard informational completeness and trine measurements have prior art. This tests the separate spectral phase promised by the design against the actual collision lower bound. No exhaustive priority review of the combined reconstruction is claimed.

## GX1 · Definitions · What is reconstructed

Use a single spatial guide before the comparator, in the positive-momentum sector of $L^2(\mathbb R,dx)$ with Fourier convention $e^{ikx}$. Use the usual self-adjoint X on $x\psi\in L^2$ and $P=-i\hbar\partial_x$ on $H^1(\mathbb R)$ on the full line. Probabilities on the promised band are the compressed spectral measures. There is no self-adjoint derivative on a restricted interval asserted here. The energy above the empty threshold is $\hbar^2 k^2/(2m)$ with maximal multiplication domain. Write $\ell_0=\hbar/\sqrt{2m E_0}$, $\kappa=k\ell_0=\sqrt u$, and $\varphi(u)$ for the common WM1 cosine on $[.05,2.05]$. The normalized state in $d\kappa$ is $\sqrt{2\kappa}\varphi(\kappa^2)$. The states below have a weak square-integrable momentum derivative since the truncated amplitudes vanish at both edges. Time refers to an applied delay of the free packet. The full-line temporal mode profile is the modulus squared of the Fourier transform of the zero-extended energy amplitude with the corresponding normalization, with no claim about every possible arrival detector.

Assume a lossless spectral isometry to the incoming lattice mode F of [GL1](COLLISION.md), preserving u and all phases with the stated flux factors, and an independently calibrated reference. This is an intertwining map between the indicated simple energy bands by change of variable. Reflectionless lead conversion over the whole band is a physical assumption. Lattice quasimomentum is not the canonical momentum of the continuum lead. Without this interface the energy-space calculation is still exact in the lattice model and describes no calibrated free-space position distribution.

Take one of two known codes with basis vectors $f=\varphi$ and $g=e^{i\theta}\varphi$ in energy representation. Each receiver is set before the trial, with the same contact, orbital reference and report count on both codes. The energy postprocessing template is chosen for the prescribed pair.
- Temporal pair. $\theta=2\pi u$, a delay by T in the convention of WM4.
- Spatial pair. $\theta=-32\sqrt u$, a translation by $32\ell_0$ at fixed laboratory time. For the [nominal parameters](TRIAL.md) this is about 3.75 micrometers. The momentum law is unchanged. The spatial and temporal phase functions differ on every open part of the band.

Write $m_j=\int |\varphi(u)|^2 e^{ij\theta(u)}\,du$, $m_1=m_*$. The temporal moments $m_1,m_2$ vanish by WM4. In the spatial case the density in $\kappa$ is
$$
 p(\kappa)=2\kappa\cos^2(\pi(\kappa^2-1.05)/2).
$$
It is unimodal. As a function of u the log of $2\sqrt u\cos^2(\pi(u-1.05)/2)$ is strictly concave on the open band, with zero density at both ends. Its maximum is less than three. Integration by parts gives $|m_j|\le6/(32j)$ for positive integer j by the total variation bound. In particular both pairs are linearly independent. This is a uniform analytic estimate, independent of sampling.

## GX2 · PROVED · Injectivity and stability from a one-sided certificate

Assume the ideal collision effect Q on the signal satisfies GL3 and $q_f=\langle f,Qf\rangle\le0.000141$ as assured by [GL6](LENGTH.md). Then $q_g\ge (1-|m_*|^2)/4$, and $|z|=|\langle f,Qg\rangle|\le\sqrt{q_f}$ by positivity. Calibration of the two diagonal probabilities and this complex matrix element can use the two pure inputs and the normalized sums $f+g,f+ig$ by polarization. Require fixed probabilities known for the inversion. Four preparations cannot certify the whole continuum guarantee.

On each independent input take a fair private choice. In one branch run the collision and retain its rejection bit. In the other measure energy and stochastically assign label j with probability
$$
 w_j(u)=\big[1+\cos(\theta(u)-2\pi j/3)\big]/3,\quad j=0,1,2 .
$$
These are bounded positive functions summing to one, stationary and spin independent. The fresh reference can be budgeted on both branches and discarded in the energy branch. Let r be the energy-branch label law and q the collision rejection probability. Merge collision acceptance with label zero, returning only four probabilities
$$
 P_{\rm out}=(q/2,\ r_1/2,\ r_2/2,\ (1-q+r_0)/2).
$$
This is one fixed parent POVM with classical randomization. The first event alone gives a binary marginal of parameter $q/2$. Joining the first and fourth events gives the zero bin of a second marginal $((1+r_0)/2,r_1/2,r_2/2)$. These attenuated observables are jointly measurable by construction. Recovering q and r uses affine inversion of frequencies. In particular the coefficient two for the first event is not a probability of reporting a collision rejection in a one-shot postprocessing. In particular $r_0=1-r_1-r_2$ remains recoverable. No report reveals two simultaneous sharp values.

Every orbital density matrix on the promised span has unique real a,b and complex c such that
$$
 \rho=a|f\rangle\langle f|+b|g\rangle\langle g|
       +c|g\rangle\langle f|+\bar c|f\rangle\langle g|.
$$
The basis need not be orthogonal. Trace gives $a+b=1-2\mathrm{Re}(m_*c)$. Direct expansion of the three trigonometric weights gives
$$
 y=2\sum_{j=0}^2 r_j e^{2\pi i j/3}
   =\int e^{i\theta}\,d\Pr_\rho(u),\qquad
 y-m_*=(m_2-m_*^2)c+(1-|m_*|^2)\bar c .
$$
The minimum singular value of the real-linear map on c is at least
$1-|m_2|-2|m_*|^2\ge 1-6/64-2(6/32)^2=0.8359375$. Indeed the reverse triangle inequality bounds the modulus from below, and the two terms can be put in opposition by choosing the phase of c. The remaining equation is
$$
 q=q_f+(q_g-q_f)b+2\operatorname{Re}[(z-q_fm_*)c] .
$$
The coefficient of b exceeds 0.241. Hence the output law uniquely determines the orbital state, even when the actual incident electron is entangled with an inaccessible internal space and the orbital marginal is mixed.

**Condition estimate.** For any two such input states let $\delta$ be total variation of their four-report laws. Then $|\Delta q|\le2\delta$ and $|\Delta y|\le4\sqrt3\delta$. For the latter use the diameter of the values $0,4(e^{2\pi i/3}-1),4(e^{4\pi i/3}-1),0$ against a signed measure of mass zero. It follows that
$$
 |\Delta c|\le8.30\delta,\qquad
 |\Delta b|\le[2+2(\sqrt{.000141}+.000141\cdot6/32)8.30]\delta/.241
 <9.14\delta .
$$
By the triangle inequality on the four rank-one terms and the trace constraint,
$$
 \tfrac12\|\rho-\rho'\|_1\le|\Delta b|+(1+|m_*|)|\Delta c|<20\delta
$$
for distinct states, with equality zero for identical states. All spectral laws, including the two canonical marginal laws in the continuum model, differ in total variation by at most this trace distance. A separately specified independent 4/5 whole-report retention with fixed replacement multiplies output differences by 4/5. A safe inverse coefficient then is 25. This differs from the per-occupation loss in the original experiments.

**Error tolerance.** For a fixed actual four-effect detector acting on this orbital code and trivially on every spectator whose forward law is within total variation $\xi$ of the ideal uniformly on states, the error map on a difference of states has total variation at most $2\xi$ times the input trace distance. Use the normalized positive and negative parts. Thus $\xi<1/40$ preserves injectivity, with inverse coefficient at most $1/(1/20-2\xi)$ before independent loss. A spectral approximation by finite bins of width $\Delta u$ with center evaluation costs at most $\sup|\theta'|\Delta u/8$ in output total variation by the mean value bound for cosine and the half branch. The spatial derivative is at most $16/\sqrt{.05}$ and the temporal derivative $2\pi$. For 2000 equal bins over the common support the bound is less than 0.009 on either code. Access to this energy resolution and stationary readout is assumed. Inverting an actual device requires its calibrated effects.

## GX3 · PROVED · A matched failure and its scope

Under the same incoming resource, elastic routing, allowed fresh reference and an unrepresented orthogonal internal label on the signal, [GD2](PASSIVE.md) makes f and g exactly indistinguishable for the entire passive class. The energy-only branch is also blind to the two populations. The four-report parent distinguishes them with total variation $(q_g-q_f)/2>0.1205$ in both codes. With equiprobable preparations the optimal decision from these reports has success $1/2+(q_g-q_f)/4>0.56025$ by choosing the larger likelihood in each report. The passive optimum here is exactly one half. This uses the absence of reference coverage and no clock capable of mixing individual energies. The [finite-alphabet control](KNOWN.md) changes that promise.

The difference in resources is the priced interaction. Removing it at unchanged spectrum and ports gives the blind control in GL3. This result is a sufficient recovery guarantee for a specific compatible measurement, without an optimality claim over all interactions. Many copies determine distributions. The single-shot outcome is only one of four reports. No general uncertainty law, microscopic constituent or improvement in sharp canonical preparations follows.

## GX4 · NUMERICAL · Finite compressed effect

**After inspection.** The 81-site example in [GT3](TRIAL.md) motivates computing the entire two-state compression at the same $M=40,U=2000$. The [independent calculation](checks/recovery.py) uses the symmetric and antisymmetric solutions for the orbital magnitude interchange. For a signal h define $z_h$ by (1) of [GL5](LENGTH.md) with the exchange-even incoming $W_+(h\otimes F)$. In this sentence exchange refers to A. Resolve K parity into cosine and sine components, corresponding to $C=\pm1$, and call the resulting projections $z_h^+$ and $z_h^-$. Polarizing the GL5 identity and using GL3 gives the matrix element
$$
 \langle h,Qk\rangle=
 \big(\langle h,k\rangle-\langle z_h^+,z_k^+\rangle_w+
                       \langle z_h^-,z_k^-\rangle_w\big)/2 .
$$
In particular $z_f^-=0$. Both the identity and the correction are evaluated with the normalized incoming spectral amplitudes. The calculation transforms the source back to individual energy, solves complex symmetric systems, and checks the inverse on coherent superpositions. The [outputs](experiments/recovery.txt) are finite estimates.

| Pair | Reference target rejection | Other packet rejection | Equal-prior success from four reports |
|---|---:|---:|---:|
| Delay T | 0.0000182305 | 0.5000002014 | 0.6249954927 |
| Translation by 32 natural lengths | 0.0000182305 | 0.4999926614 | 0.6249936077 |

The common limit 5/8 in a hypothetical perfect orbital exchange with orthogonal signals follows by taking $q_f=0,q_g=1/2$ in GX3. The actual signals of the spatial test overlap slightly. The finite numbers are neither a claimed optimum nor a certified error interval at this length. Read [the controls](checks/) before interpreting their precision. [Explore the four output frequencies and inversion](../../05-meta-and-planning/14-RECOVERY.html) at these numerical inputs. The display inverts expected frequencies. Finite sample noise requires separate estimation.

## GX5 · PROVED · Finite incident requirement with an exactly calibrated detector

**Extension after the inverse check, 12 December 2026.** Checked the register for finite-sample inversion and the context for recovery requirements. Web searches for finite-alphabet empirical deviation and total variation locate [Weissman et al., 2003, Theorem 2.1, (7)–(8)](../../00-references/orbital-readout/HPL-2003-97R1.pdf), a related and sharper distribution-dependent estimate. The following standard direct argument charges samples for the specific inversion above.

For n independent identical incident preparations on one promised code, let the estimator minimize total variation to the observed four-category histogram over positive trace-one code matrices using the known report law. This minimum exists by compactness and is a convex optimization. The empirical total variation exceeds t only if some nonempty proper subset of reports has a positive empirical excess greater than t. There are 14 such subsets including complements. Apply the one-sided bounded-increment argument of [YT1](../phase-027-memory-witness/TEST.md) to the indicator of each subset. The failure probability is at most $14\exp(-2nt^2)$. Off that event, the minimizing output law lies within $2t$ of the true law by the triangle inequality. Apply GX2.

At four million independent incidents **for one reconstruction**, $t=0.001$ gives a failure bound $14e^{-8}<0.005$. With a known 80 percent whole-report retention and the stated fixed replacement, the reconstructed state has trace distance at most $25(2t)=0.05$ from the true state off the failure event. The same upper bound holds for total variation of each inferred spectral distribution, including position and momentum under GX1. At unit retention the bound is 0.04. This is a sufficient sample size under the exactly known recovery law of GX2, separate from the cut test's incident budget. It includes no estimated model parameters, systematic errors or finite collection effects. It is not a claim that all four million trials can presently be acquired or that they are necessary.
