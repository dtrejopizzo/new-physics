# How much of a displacement must survive until the question?

## Record check

13 December 2026. [Decision](../03-research/phase-039-training-cost/DESIGN.md#delayed-binary-signs-in-passive-storage), [priority screen](../03-research/phase-039-training-cost/bibliography/), [register through 039-290](../05-meta-and-planning/ROUTES-INDEX.md), [context](../01-context/). Change [GMP1](PASSIVE.md) from a simplex reward to delayed binary signs. Change [024](../03-research/phase-024-delayed-axis/FINAL-MEMO.md) from a fixed classical word to late choice of measurement. The two questions may demand incompatible decoders. No claim of joint sharp values, priority or observed performance.

## GMS1 · PROVED · Minimum empty memory

A finite list of questions i has probabilities $p_i>0$. Each has two equally likely one-electron states on a common separable space. Put $D_i=\rho_{i+}-\rho_{i-}$. Use one fixed contraction K into k empty modes, inaccessible losses and a visible vacuum as in GMP1. No flag or earlier report survives. After storage disclose i only. With probability $1-\eta$ independently replace the input by vacuum. All trials count.

Write $H_i=(s_iD_i)_+$ for the positive part, where $s_i=\pm1$ is the answer on a particle effect and the opposite answer is assigned to vacuum. Deterministic vacuum answers suffice by linearity. Let P be the initial support projection of K. Any pulled-back particle effect satisfies $0\le E_i\le K^\dagger K\le P$. Conversely all effects below P are attainable together as alternative settings by isometrically storing P and discarding its complement. Hence
$$
 P_k^{\rm succ}=\tfrac12+\tfrac\eta2
 \sup_{\operatorname{rank}P\le k,\ s}\sum_i p_i\operatorname{tr}(P s_iD_i P)_+ .
$$
Indeed the gain for one question before weighting is $\eta\operatorname{tr}(E_i s_iD_i)/2$ and the compressed positive spectral projector maximizes it. The trace denotes the trace of the positive part. These are bounded trace-class differences. The finite-k maximum exists even for infinite inputs. Take a maximizing sequence of contractions into a fixed k-space, pass to weakly converging rows and converging finite decoder effects and signs. The limit is contractive by weak lower semicontinuity on row combinations. Trace-class inputs are compact so all row matrix elements of the compressed differences converge.

For $\eta>0$ the exact minimum k to match early unrestricted discrimination is
$$
 k_*=\min_s\operatorname{rank}\left(\sum_i p_i H_i\right).
$$
Indeed $\operatorname{tr}(H_i)-\operatorname{tr}(E_i s_iD_i)$ equals
$\operatorname{tr}[(I-E_i)H_i]+\operatorname{tr}[E_i(-s_iD_i)_+]$.
Both terms are nonnegative. Equality requires the support of every selected positive part inside P. Their closed span suffices by using those support projections directly. The rank may be infinite. More quantitatively the success deficit is at least $\eta/2$ times the minimum over signs of the eigenvalue tail past k of the weighted sum. This follows by dropping the second term and maximizing the retained trace in the eigenbasis, where the diagonal weights lie in $[0,1]$ and sum to at most k.

For two pure pairs each nonzero difference has one positive and one negative eigenvalue by rank and zero trace. Two modes always suffice. For one mode the exact gain above chance is
$$
 \tfrac\eta2\max_s\left\|\sum_i p_i s_iD_i\right\|_{\rm op},
$$
since one occupation gives a single bit and global sign reversal is allowed. This same bit can be read before disclosure. The two-mode conclusion concerns delayed quantum readout only.

## GMS2 · PROVED · A finite position and momentum test

Take a transverse electron on the line, $Q=X/L$, $R=LP_{\rm phys}/\hbar$, maximal multiplication domain and Sobolev $H^1$ respectively in coordinate $q=x/L$. Start with $\pi^{-1/4}e^{-q^2/2}$, external phase access and no finite oscillator reference restriction. Translate by $\pm h$ with $\exp(\mp ihR)$ or kick by $\pm h$ with $\exp(\pm ihQ)$, equally likely axes, $h=\sqrt{2\pi}$. These Schwartz states encode a sign of an applied displacement. At $L=100$ nm the shifts are $100\sqrt{2\pi}$ nm or $\sqrt{2\pi}\hbar/(100\,{\rm nm})$. This changes the step and phase resources of [DN1](../03-research/phase-024-delayed-axis/PRIMARY.md).

Order the four columns V cyclically as positive translation, positive kick, negative translation, negative kick. Writing $r=e^{-\pi}$, the Gram diagonal is one, adjacent entries are $-r$ and opposites $r^2$. Completing the Gaussian square gives cross overlap $\exp(-h^2/2\pm ih^2/2)$ and opposite overlap $\exp(-h^2)$. The common signed sum without prior factors is $VJV^\dagger$ with $J=\operatorname{diag}(1,1,-1,-1)$ up to cyclic permutation and overall sign. For $G=V^\dagger V$, the two diagonal two-by-two blocks are $A=I-r\sigma_x$ and both off-diagonal blocks are $B=r^2 I-r\sigma_x$. They commute and $A^2-B^2=(1-r^2)^2I$. Thus $(JG)^2=(1-r^2)^2I$, proving independence and giving norm $1-r^2$ for the signed sum. Each individual difference has eigenvalues $\pm\sqrt{1-r^4}$ from its squared trace norm calculation $\operatorname{tr}D_i^2=2(1-r^4)$ and zero trace. Consequently
$$
 P_1^{\rm succ}=\tfrac12+\tfrac\eta4(1-r^2),\qquad
 P_2^{\rm succ}=\tfrac12+\tfrac\eta2\sqrt{1-r^4}.
$$
Store a top eigenvector of the signed sum for one mode. For two, orthonormalize the two positive eigenvectors of the individual differences and measure the corresponding original ray after disclosure. The strict gap forces $k_*=2$ despite four independent input states. No energy cutoff or small-step expansion enters.

## GMS3 · PROVED · Fixed temporal output with a sea

Use exactly [DT1–4](../03-research/phase-024-delayed-axis/TEMPORAL.md) at a fixed capture plane, including per-mode efficiency inside $S_i$ and no extra erasure. Keep either one rotated output mode and discard the other without a record, or retain both until disclosure. A single mode is gauge diagonal. For a unit row represented by v the occupation difference is $v^\dagger S_i v$ because the fixed background cancels. Further empty attenuation cannot help. Maximizing the weighted absolute differences by the same signed sum as GMS1 and using DT1 gives
$$
 2P_1^{\rm succ}-1=A+\sqrt{A^2+\delta\sum_i p_i^2},\qquad A=\sum_i p_i|a_i| .
$$
Indeed the scalar part is $\sum p_i s_i a_i$ and the squared Pauli length is its square plus $\delta\sum p_i^2$. Align signs and use the extremal eigenmode. With two retained modes the full optimum is DT4's separate value. In each setting the empty and double sectors are scalars and a passive rotation diagonalizes the one-particle difference. Counting both occupations then implements its sign rule. No assumption of a pure Fock output is needed. The sea can affect this second value through the separate word probabilities. GMS1's rank formula applies to the empty input model only.

## GMS4 · NUMERICAL · Independent benchmarks

At efficiency .8 the spatial pair gives 69.962651 and 89.999930 percent rounded. On reflected C at equal priors the temporal pair gives 60.764462 and 65.770570 percent. The latter uses [DT4's receipt](../03-research/phase-024-delayed-axis/experiments/temporal.txt). The intermediate **early** two-occupation readout with three classical labels achieves 61.895246 percent there. Negate the direct-frame Y decisions on reflection. The one-mode temporal result concerns discarding one output of C, with no reoptimization of the incident aperture. It differs from capping the number of classical labels.

The [verification script](../05-meta-and-planning/verify.py) in fault_and_budget uses rationals, the alternating atan series in Machin's formula, the exponential series and squared endpoints. It checks rounded probabilities using [C word intervals](../03-research/phase-009-information-disturbance/experiments/plane.txt) and DT4's determinant interval. No sampling or hardware data.

## GMS5 · CONDITIONAL · Electronic rejection test

Keep the [DT7 controls](../03-research/phase-024-delayed-axis/TEMPORAL.md) at 100 ps and 112 GHz, fresh equal random axes and signs, isolate the output before disclosing the axis and verify retention and switch timing independently. Require absolute total success bias at most .003 per arm including memory decoherence, missed events, source error and readout. For 12,000 independent launches per arm use cut .632 before data. Both margins exceed .021 after bias. Each wrong-side probability is at most $\exp(-24000\cdot .021^2)<.000026$ by Hoeffding. A high single-mode score challenges the restricted model or calibration. A low two-mode score challenges the proposed implementation under the stated tolerance. Include every launch. This test assumes late coherent rotation with negligible additional error within that budget. The capture pole alone does not provide it. Neither a successful test nor a violation identifies constituents.

## GMS6 · PROVED using DT4 · Excluding all early classical reports on C

Post-analysis control. The 61.895246 percent value restricts the measurement to rotated counts. [DT5](../03-research/phase-024-delayed-axis/TEMPORAL.md) shows that arbitrary early POVMs can beat it. Allow unlimited classical information with no surviving quantum system, no axis leak and the same fixed C output. Any decision pair reduces to four labels by classical processing. Use DT5's dual, where the scalar sectors contribute $(c_X+c_Y)/2<.048$ to $2P-1$. Set $\gamma=.196$ and take the minimum norm vector z with $\ell_i\cdot z=\gamma u_i$. The Gram matrix dominates $\delta I$, so $\|z\|^2\le\gamma^2\|u\|^2/\delta$. For every sign pair,
$$
 |b_s-z|^2-(\gamma-A_s)^2=|b_s|^2-A_s^2+\|z\|^2-\gamma^2
$$
by cancellation. Direct C intervals give $|a_X|+|a_Y|<.051$, $|u_X|<.011$, $.068<|u_Y|<.069$. Therefore the right side is at most
$$
 .071/2+.051^2/4-(.068-.011)^2/4
 +.196^2(.011^2+.069^2)/.0708-.196^2<0 .
$$
Since $|A_s|<.04$, this certifies every dual constraint. The unrestricted early success is below .622. Thus at least 3.57 percentage points separate every early classical record from optimal late readout on the same two modes. The bound need not be tight.

## GMS7 · CONDITIONAL · Timing control

Under GMS5 conditions compare early versus late on **both** captured modes. Fix cut .640 and 35,000 independent launches per arm before acquisition. After the .003 allowance each specified margin exceeds .0125. The one-sided error is below $\exp(-70000\cdot .0125^2)<.000018$ per arm. This comparison controls for mode count. It requires verified classical isolation after early readout, identical capture, and no advance information about the axis beyond the state. A failed late implementation cannot establish the absence of an ideal advantage.
