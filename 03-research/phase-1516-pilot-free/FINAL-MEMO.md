# CLOSED · Randomized cancellation without a pilot
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1515-4. The randomized channel, extension to other count laws, disk information calculation and dead-time budget are post-design. Keep [1515](../phase-1515-record-resolution/FINAL-MEMO.md) independent event detection at efficiency η, unknown unit marks, no access to the field except detected times and marks. Remove the pilot completely on the marked arm. The source is private, and after [1471](../phase-1471-joint-disk/FINAL-MEMO.md) continuum collection and frame averaging the conditional state is σ(Wz), where W is the product of all phase marks. Charge-preserving orbital phases implement multiplication of its complex harmonic. No other entry varies. Trials are iid.

## PF1516A · PROVED · Exact robust experiment
Write q=1−η and a=2η−1. Suppose η≥1/2. Independently for each detected mark w, apply its inverse with probability a/η and apply a fixed minus sign with probability q/η. For an actual event, averaging over detection and this private coin gives net multiplier

    q w + a w conjugate(w) − q w = a.

Hence for any finite count K, even conditional on all event times and correlated marks independent of detection, the corrected average multiplier is a^K. After discarding the record the experiment is exactly σ(G(a)z), G the count probability generating function. This extraction requires no knowledge of the mark distribution. For homogeneous Poisson mass Λ the attenuation is c=exp(−2qΛ).

For the converse take all marks −1. Given the detected record, the hidden count is independent Poisson of mean qΛ by splitting. Its parity mean is c. Thus from σ(cz) simulate the entire joint record and signal by sampling detected events of mean ηΛ, reporting minus marks and flipping the harmonic by detected parity. This works for every z and bath, extends by iteration to adaptive quantum processing and implies equality of minimax risks for every bounded loss on z at fixed known Λ. This exact comparison assumes ideal marks and immediate access or retained quantum outputs. It does not apply unchanged to dead time. At η=1 it gives full recovery. Below 1/2 the proposed probabilities fail; for a constant single-event response b one would need |b conjugate(w)−q|≤η for every w, impossible since the maximum is |b|+q. This only rules out that local construction.

## PF1516B · PROVED · Beyond Poisson and a limitation
For a known general event process define D as detected times and h(D)=E[(−1)^(K−|D|) | D]. If h is nonnegative almost surely and c=G(a)>0, then E h=c by independent detection. A record-dependent multiplier h(D)/c may exceed one, so positivity alone does not justify simulation from the averaged state. In fact for the all-minus field the corrected conditional state is σ(h(D)z). Its angular information at unit radius in the bath of C is E[h²]/28, strictly above c²/28 whenever h varies. Thus that converse requires constant h, which is also sufficient by the same simulation. Example: K=1 almost surely gives h=±1 and for η strictly between 1/2 and one gives strict excess. A nonnegative varying example is Bernoulli K of parameter 1/2 with a fixed candidate time: h=1 on detection and η/(2−η) otherwise. These failures concern the all-minus simulation, not a proof about the optimal competing mark law.

## PF1516C · PROVED · A stronger unmarked lower bound
Grant the timing comparator all event times, the 1515 pilot and arbitrary collective measurements. By 1515 A use fair independent marks, leaving only the empty fraction p=exp(−Λ) informative. At the isotropic charge-three bath the informative block has equal diagonal P=56/625 and coherence Hz with H=1/25. Rotate coordinates so z has radius r on the real axis. The radial derivative commutes with this block, with eigenvalues ±H against P±Hr. The transverse derivative is off diagonal in that eigenbasis, with logarithmic derivative equal to the derivative divided by P. Thus the two information entries sum to

    H²/(P+Hr)+H²/(P−Hr)+2H²/P ≤ (1+1/(1−(25/56)²))/28 = L.

The formula extends to zero by continuity. Under density 3(1−r²)²/π the prior information trace is 24. By [1512 B](../phase-1512-poisson-access/FINAL-MEMO.md) product contraction and integration by parts, worst disk risk is at least 4/(24+NpL). This uses no assumption of separate terminal measurements.

## PF1516D · PROVED · Destructive counts and a finite detector
Use N=100000, Λ=3.2 and η=.85. No storage awaiting detector feedback is required for the following estimator. Randomly select one of the two 1471 quadratures with equal probability per trial. Encode its signed destructive outcome Y as Y/H or iY/H respectively. The conditional mean before correction is Wz since each quadrature mean is twice H times its component. The squared modulus has expectation ≤112 since E Y²≤112/625. Multiply this classical number by the product of the sampled corrections in A, divide by c, average and project to the disk. With perfect marks the variance bound is 112/(Nc²). The coin probabilities are 14/17 and 3/17.

Take a detector whose ideal candidate stream is independently thinned, then impose nonparalyzable dead time T/1000 starting live each aperture of duration T. Round marks to the nearest of 4096 phases, accumulate corrections modulo 4096 and saturate after 15 events, with arbitrary unit correction at overflow. Couple to the ideal stream of mean d=ηΛ. A missed candidate due to dead time requires a pair closer than T/1000. Given the count M, uniform event positions give expected close pairs ≤M(M−1)/1000. Averaging gives d²/1000. The overflow probability is at most exp(−d)d^16/(16!(1−d/17)) = u by tail ratios. Otherwise chord error is at most Mπ/4096. On either failure use the diameter two. Conditional independence of the quadrature readout given the field makes the bias at most

    [dπ/4096 + 2(d²/1000 + u)]/c.

Squaring this bias and adding 112/(Nc²) bounds the final risk. The separation below therefore uses neither a pilot nor a real-time signal phase gate. It requires a 12-bit accumulator, capped event counter, independent random coins, 200000 source electrons and calibrated candidate efficiency and mass. The accuracy of the phase sensor before rounding, dead-time law, live reset between shots and ideal joint quadrature analyzer are assumptions. A detector that only timestamps events cannot implement this scheme.

At these parameters the finite marked upper bound is below .0097 and the unmarked lower bound exceeds .0113. This compares robust risks on the same mark class. No claim of a fundamental uncertainty law or hardware validation follows.

## Decision
The extra resource is the phase-sensitive classical detector. Next test whether mark access can be obtained from an explicit quantum environment with nonorthogonal pointer states, without assuming a classical phase oracle. Priority and all four gates remain open.
