# A finite phase test with three counters

## Record check

12 December 2026. Read the [design and later choices](DESIGN.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [phase review](bibliography/), [KD1–KD4](../phase-022-positive-kernels/DISPLACEMENT.md), [QT1–QT3](TAGGED.md), [hidden reporting](THREE.md) and [finite signs](SIGNAL.md). This changes KD2 by requiring symmetry and charging the reference. The coherent amplitudes, bias allowance and incident count were selected analytically after the local calculation. No measurements, fits or device performance data enter.

## QE1 · PROVED · Exact response at nonzero displacement

Take one first-excited transverse electron as in KD1 with $L=100$ nm. Supply a fresh matched oscillator with amplitudes $r=(1/2,1/\sqrt2,1/2)$, a mean of one quantum and a hard cap of two above vacuum. The reference cost is additional to the signal cost. Use the same three QT2 rows on signal levels zero, one and two within **every** total excitation sector, including sectors dormant at the origin. Compress to existing coordinates, send higher levels uniformly to the three outputs, forget the total charge and keep erasures as zero. This is one fixed number-conserving POVM. The reference is independent of the unknown shifts.

Write $z=(Q+iP)/\sqrt2$, $u=|z|^2$. Displaced signal components zero through two are
$$
 e^{-u/2}(-\bar z,\ 1-u,\ z(2-u)/\sqrt2).
$$
Indeed the normalized displaced vacuum solves $aW|0\rangle=zW|0\rangle$ by the graph identity in QS2, which gives coefficients $e^{-u/2}z^k/\sqrt{k!}$ up to a common phase. Apply $a^\dagger-\bar z$ to get the displaced first excitation. Code the three outputs by $\zeta_i=e^{2\pi i\,i_{\rm label}/3}$ where the first i in the exponent denotes the imaginary unit. Before efficiency, in a sector with three joint amplitudes x,y,w the component of the complex mean from these rows is
$$
 \frac13\sum_{\zeta^3=1}\zeta\,|-\zeta x+y+\bar\zeta w|^2
 =-y\bar x+w\bar y-x\bar w .
$$
Higher levels sum to zero in this statistic. Summing across sectors introduces the adjacent coherence $V=r_0r_1+r_1r_2=1/\sqrt2$ and the distance-two coherence $U=r_0r_2=1/4$. The exact mean per incident is
$$
 \mu(z)=\eta e^{-u}\left[Vz(1-u)\left(1+\frac{2-u}{\sqrt2}\right)
             +U\bar z^2\frac{2-u}{\sqrt2}\right].
$$
In particular the even term survives at finite shifts. Symmetric differences cancel it. The central masses before loss are one third. The first derivatives of the three probabilities follow by Fourier inversion, $p_j=(1+2\Re(\bar\zeta_j\mu/\eta))/3$. Thus $F=\Lambda I/2$ at zero for $\Lambda=3+2\sqrt2$. A dephased reference has both coherences zero and the mean vanishes for every displacement. Independent phase randomization of the drive also removes both harmonics.

Let $B_h$ be the real matrix of symmetric differences of mean vectors divided by $2h$ at the four settings $(\pm h,0),(0,\pm h)$. Then
$$
 B_h=\frac{\eta}{2} e^{-h^2/2}(1-h^2/2)\left(1+\frac{2-h^2/2}{\sqrt2}\right)I .
$$
For the Gaussian rival allow any analyzer and the same independent reference. Tracing it out gives a signal POVM with identical statistics. KD2 therefore applies, with the same physical coordinates, *one fixed* single-mode Gaussian input of mean excitation at most one, and no correlated preparation record.

## QE2 · NUMERICAL · Certified separation

At $\eta=4/5$ the local rms product in this three-output design is about $0.42893219\hbar$. For $h=0.1$ the smaller finite singular value lies between 0.95466457921 and 0.95466457922, against less than 0.74341 by [KD3](../phase-022-positive-kernels/experiments/displacement.txt). These are dimensionless response slopes. The [calculation](checks/ladder.py) uses integer square roots, positive rational bounds and alternating exponential brackets. [Receipt](experiments/ladder.txt).

**NUMERICAL QE3.** With sector tags, number one and arbitrary references at the given cap, the first D allowing strictly over 90 percent and 99 percent of free local precision are 8 and 29 respectively. Precision denotes $\sqrt{\det F}$, with equal loss on the two sides. At D 29 the supremum itself is not attained. The calculation compares every earlier size and both parities by testing leading minors of $xI-M^\top M$. These fractions are unrelated to probabilities of correct classification.

## QE4 · CONDITIONAL · Blind test

Randomize independent incidents in balanced design groups with $1{,}750{,}000$ per setting, seven million total, including every miss. Apply displacements of $\pm10$ nm or momentum impulses $\pm\hbar/(1000\ {\rm nm})$ along the two calibrated axes. Keep the receiver blind to the setting. Use the smaller singular value of the empirical matrix and the threshold 0.85. A value above threshold favors the specified coherent response over either rival. A third model could also pass.

Assume the entire systematic bias in each incident mean coordinate, including preparation errors, phase drift, leakage, nonlinear drive, loss and readout, is independently bounded by 0.001. For each bounded coordinate in $[-1,1]$ the argument of KD4 gives error probability at most $2\exp(-1750000\,(0.003)^2/2)$ outside a random allowance 0.003. Summing over eight coordinates gives less than 0.006083 by the positive Taylor lower bound for the exponential in the receipt. Under this event of accurate estimates the matrix error in operator norm is at most the Frobenius bound $2(0.003+0.001)/h=0.08$. The lower coherent prediction then exceeds 0.87466 and the rival stays below 0.82342. The error bound applies separately under each model.

Calibrate the axis scales, oscillator matching, reference populations and coherences, erasure by mode, sorter phases at the edges and the uniform high-level ports. Check the dephased control at every setting with a separate sample. Reversing the adjacent reference phase by $\pi$ flips the odd response and leaves the even one. A failure after independently meeting the error assumptions rejects the specified implementation model. No bias certificate, electron–oscillator interaction engineering, aggregate preparation energy bound, experimental counts or validation of the abstract optimum is supplied.
