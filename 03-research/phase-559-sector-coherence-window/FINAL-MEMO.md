# CLOSED · Sector coherence can concentrate arrival times

## Record check

[558-1](../phase-558-comb-window-occupation/FINAL-MEMO.md) reopens with coherent sectors. [Search limits](bibliography/README.md). The unsorted test is an additional design, separate from the earlier assignment receiver. This is a continuum source witness, not a many-body non-Gaussianity test. Priority OPEN.

## SCW1 · PROVED · A hierarchy for the continuum

Use the 256 orthogonal frequency sectors of CWO2. Define sector coherence number at most K by membership in the trace-norm closed convex hull of pure states supported on at most K sectors, with arbitrary within-sector waveforms. No energy outside the specified cells is admitted. For any stationary transfer M of CWO1, the regional occupation in one period is at most K/2048 times the all-time occupation. Indeed split each pure input by sector. Cauchy–Schwarz bounds the squared window norm of the sum by K times the sum of the squared window norms. Apply CWO2 separately. All-time cross terms vanish by disjoint spectral support. Both forms are bounded on this band, so mixing and closure preserve the inequality. In particular for any contractive stationary terminal amplitude this gives an absolute click probability bound K/2048 with no normalization by successful clicks.

For a fixed device the exact maximum absolute window probability over this class is the maximum of the CWO1 compressed top eigenvalues over all K-sector subsets. Each pure state belongs to such a subspace, mixtures cannot improve a linear functional, and each eigenvector is admissible. The simpler K/2048 need not be sharp.

## SCW2 · PROVED · Equal energy density, different time concentration

Take j=0 only, δ=1/4096, w=2⁻²³, d=256. Let f_q be the translate to qδ/d of √(2/w) cos(πv/w) on |v|≤w/2 and zero outside. Compare the pure packet g=Σ f_q/√d with the uniform mixture of the f_q. Both have the same energy density by disjoint support. They are not promised to have the same time marginal. This changes the source class from the linear ladder benchmark.

Center a period of length 2π/δ at zero. For the unit transfer, write the amplitude as a carrier times ∫g/√(2π) times the characteristic function of the positive density g/∫g. Its variance is at most δ²/12+w²/4 by independent uniform centers and symmetric detuning. The squared characteristic modulus averages cos(t(X−X')) for independent draws. Using cos z≥1−z²/2 and integrating uniformly over the period gives a lower bound 1−π² Var(X)/(3δ²). Also (∫g)²=8dw/π². If the multiplier differs from one by at most ε after removing a constant phase, the normalized amplitude changes by at most ε, costing at most 2ε in squared modulus since the original modulus is at most one.

Use the [TAB1](../phase-545-terminal-absorption/FINAL-MEMO.md) stationary scattering comparison with a direct lead, no sector sorter, H=2 and κ=32. Its normalized click multiplier is A(k) exp(2ik). On this packet 0≤u<δ and 0≤k−32≤δ by the derivative. Thus |1−A|≤r²<10⁻⁶ and the phase variation after removing exp(64i) is at most 2δ. The [check](checks/sector.py) uses the looser ε=0.005. The coherent click probability exceeds 0.072449, while the mixture gives at most 1/2048. This is an absolute separation above seven percentage points with ideal input and stationary terminal.

The regional statement also holds on the incident lead over x in [0,1] with this terminal at 2. In energy normalization its multiplier is √(32/k) times [exp(ikx)+r exp(ik(4−x))]. After removing exp(i32x), the departure from unity is below 0.005 by the same derivative estimate, |r|<0.001 and 1≥√(32/k)>0.998. Integrate the same lower bound over unit length. The all-time occupation is at most (1.001)² by Plancherel. Hence even the regional fraction exceeds 0.072. No estimate here identifies occupation with click probability in general.

## SCW3 · NO-GO · Resolving the sector first

If a reader sends each sector to an orthogonal port and its effects are block diagonal in those ports, every record probability equals that for the dephased input by expansion of the trace. This includes timing conditioned on each ideal label and all classical postprocessing. The resolved ideal reader therefore cannot distinguish this pair. Residual coherent leakage in a physical device is outside this exact statement. The direct terminal avoids recording the label.

## SCW4 · CONDITIONAL · Fixed sample test

Use the [design](DESIGN.md) with the unsorted terminal and count all attempts, scoring missing events as zero. Assume known time origin, independent trials, exact band support and a uniform absolute probability discrepancy ≤0.001 from the stationary prediction per trial including launch, timing, absorption, loss and false clicks. These are hypotheses, not calibrated device data. Reject coherence number ≤120 at 6600 or more in-window clicks out of 100000. The null mean fraction is ≤120/2048+0.001 and the coherent alternative mean is ≥0.072449−0.001.

For a Bernoulli variable the centered log moment generating function vanishes with its derivative at zero and its second derivative is a tilted Bernoulli variance ≤1/4. Integration bounds it by λ²/8. Independence, exponential Markov and λ=4 times the absolute mean gap give each tail ≤exp(−2N gap²). The [receipt](experiments/sector.txt) checks the exponential by a positive partial sum using the unrounded lower bound. Each error is below 0.005. Rejection concerns coherence across at least 121 sectors under the null model assumptions. It cannot rule out classical waves producing the same intensity. This separately budgeted experiment does not include a calibration run or combine with the previous phase protocol as one shot budget.

## OPEN

Price the source and detector calibration without a support oracle. In particular quantify out-of-band coherent contamination and timing jitter that can invalidate or preserve the witness.
