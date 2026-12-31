# CLOSED · Storage protection for a self-normalized shared record

## Record check
[Design](DESIGN.md), [screen](bibliography/), [1739](../phase-1739-reflected-meter/FINAL-MEMO.md), [1740](../phase-1740-meter-pulses/FINAL-MEMO.md), [1820](../phase-1820-streaming-disk/FINAL-MEMO.md). Reopen on imperfect storage. The unequal shifts, charge denominator and counterexample concern the disk experiment of 1820. Sizes and tolerances were selected after deriving the bounds. Priority OPEN.

## NR1821A · PROVED · Correlated phase paths

Keep ST1820A exactly, including N=99990, M=66660, q=η²/2, f=η(2−η)/2, w=2/3, g=(1+w)q, L=q+w²f, unknown fixed η in [.79,.81] and independent input planes. Keep its two-axis estimator and charge flags, but use 165 blocks of B=404, n=1600 binomial order, signed 4096-position register. The excursion 800+3B=2012 precludes wrap. Use ST1820B overlaps c(k), variance V and weights j/3 with shifts j=3,2. Before each slot, including inactive ones in a block, allow a waiting phase exp(iδ_i Q) for signed position Q with |δ_i|≤d=.0003 radians per step. The entire path can be correlated but is exogenous, fixed independently of outcomes, input samples and private coins. Direction inversions are independent with probabilities ≤p=.0001 conditioned on the path. Use one independent fair bit per slot to conjugate the waiting interval by bitwise complement or identity. Complement sends Q to −1−Q, reversing the phase up to a scalar. Condition on the exogenous path throughout.

The X marginal still samples independent shifts plus initial noise. For Y the squared Fourier amplitude gives the initial angle P. By commuting diagonal phases past translations, at slot i the rotation angle is 2j times P plus 2j times the sum of preceding signed kicks including the current wait. This follows on the integer line as in RM1739B since every occupied path stays inside the register. Inversions leave cosines unchanged. Conditional on all angles, the Y experiments are independent. After correction by c(2j), each gain mean lies in [1−D/2,1], D=36Bd², by multiplying cosines and using cos t≥1−t²/2. The maximum corrected cosine variance is bounded by

    W = [(1+c(12))/2−c(6)² + D((1−c(12))/2+D)] / c(6)².

Indeed adding a fair signed angle t updates cosine variance to cos²(t) times the previous variance plus sin²(t) times the previous sine second moment. The latter moment grows by at most t². The initial variance term for j=3 dominates j=2 (direct rational comparison below). Thus summation gives W. Each corrected X or Y mean gain differs from unity by at most e=max(2p,D/2).

## NR1821B · PROVED · Joint pricing of bias and normalization

For coordinate θ_j subtract (1+w) times the first-flag indicator times θ_j from its raw site report as in ST1820A. The mean residual has modulus at most ge|θ_j|. The diagonal second moment is at most the original raw second moment minus

    q [1−w²−2(1+w)e] θ_j²,

by expanding the square and using the first-flag gain lower bound. Distinct X sites have zero covariance before adding register noise. The within-block Y residual covariance is at most g²W y² by conditioning on the common angles, averaging flags, then applying Cauchy–Schwarz. Different blocks have zero conditional covariance. Charging all squared biases, projecting and using the same bad-denominator event as ST1820D gives the following disk risk upper bound with h=1/25,

    [L(1+c(6)^(−2))+V/(9B)+max(0,J)] / [M((1−h)g)²] + 4(3/8)^24,
    J=(B−1)g²W + Mg²e² − q[1−w²−2(1+w)e].

This uniform bound can be averaged over any allowed classical path. The gain covariance credit is important when the register is reset frequently.

## NR1821C · CONDITIONAL · Finite electronic controls

Apply MP1740A–B to twelve dual-rail register qubits. The frequency phase angle is multiplied by j, changing no gate count since the Pauli angles are reduced modulo π up to scalars. Per slot at most 326 local and 144 ZZ rotations include reflection pairs. Use the five-pulse local and 35-pulse ZZ compilation there, with fractional gain error at most u=10⁻⁶ common within each specified composite group. Require ideal flags, logical decoding, timing, initialization, terminal measurements and no leakage. Each local replacement costs E=(8u)³/[6(1−2u)] in operator norm and each ZZ costs 7E. Allow additionally integrated residual operator norm in units of ℏ after subtracting scalars at most 10⁻¹⁰ per block during drives and padding. This stringent control assumption is separate from the much larger waiting kicks.

With nominal angular peak G and slew S the triangular pulse width can be max(2π/G,2√(π/S)), allowing a factor 1+u on actual caps. Serial drive needs at most 6670 widths per slot, 444622200 across the run, excluding acquisition and ideal operations. The memory must hold through 404 full slots per block. By Duhamel, unitary telescoping and trace-distance contraction the extra risk is at most

    4[M(326+7·144)E + 165·10⁻¹⁰].

The factor four is the range of projected squared loss. This does not establish feasibility at a physical clock rate. In particular a general always-on bath need not satisfy the drive allowance.

## NR1821D · NO-GO · Unprotected reuse of this estimator

Remove reflections, set every wait to +d, η=.8, θ=(0,1), and take otherwise ideal gates. Let U be the total corrected Y numerator and R=(1+w)K the denominator. Put μ=Mg. The angle correction in slot i leaves the factor cos(2jid). Since 6Bd<1, using 1−cos t≥11t²/24 for |t|≤1 gives

    μ/2 ≤ E U ≤ μ(1−a),
    a=(11/24)d²(B+1)(2B+1)(36+16w)/(6(1+w)).

Independent blocks give Var U≤MB/c(6)² by bounded block sums. For m=E U>0 the negative part of U is at most (U−m)²/(4m). Projection guarantees R times the reported y is at most the positive part of U, including at R=0. Therefore Cauchy–Schwarz gives squared risk at least

    [a−B/(2Mc(6)²g²)]² / [1+(1−q)/(Mq)],

where the bracket is positive. This exceeds .002696, whereas the known-gain separate split of SD1819B achieves below .000090010. The obstruction applies to this uncorrected protocol, not all alternative calibration methods.

## NR1821E · NUMERICAL · Interval checks
[Replay](checks/local.py) and [output](experiments/local.txt). As in 1820, use 200 transmission intervals with upper endpoints in increasing positive terms, lower endpoints for g in the denominator and the subtracted q term. The separate lower bound uses the upper endpoint. At each common transmission the certified reduction exceeds 10.6 percent. The comparison uses different proofs of risk than 1820 and does not infer that adding noise improves performance. A smaller trial with 202 slots and 11 qubits had less margin. Next test dephasing during control itself and the pooled-plane alternative. No priority or hardware clearance.
