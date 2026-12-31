# CLOSED · A split-sample sector witness

## Record check

[559-1](../phase-559-sector-coherence-window/FINAL-MEMO.md) reopens with calibration. [Search limits](bibliography/README.md). Allocation, flags and threshold precede calculation. Guard width, timing and performance tolerances chosen in analysis. These are sufficient design assumptions, not observed laboratory rates.

## CSW1 · PROVED · Coherent leakage bound

Let P project onto the SCW cells widened about their centers to 1.005 times their original width w. Group by the original q. Test the null that the normalized compression PρP has sector coherence number ≤120, including zero compression by convention. Let e=1−tr(Pρ). For an ideal stationary unsorted click effect E in any translated one-period window, [SCW1](../phase-559-sector-coherence-window/FINAL-MEMO.md) gives

    tr(Eρ) ≤ (√((1−e)u)+√e)²,    u=120·1.005/2048.

Indeed split a purification into P and its complement and apply the triangle inequality after √E. The first term follows by CWO2 with the wider cells, the second by contractivity. No dephasing of leakage is assumed. Treating e as an additive probability would omit the interference term.

## CSW2 · CONDITIONAL · Decision and soundness

Use independent attempts with the same signal density on both source arms and stable electronics. No discarded trials. Randomly interleave the three fixed groups with no source access to the arm choice. The following instrument contracts are required.

* 40000 spectral shots. Flag an estimate outside cells of width 1.0025w, or any missing result. Require the flag effect to dominate I−P. A classical energy smearing after sharp energy readout with absolute error ≤0.00125w suffices by the triangle inequality. This resolution is an input requirement.
* 10000 tagged pilot shots. Require the pilot flag probability f to upper bound the probability of a timing or readout fault on signal shots. A sufficient model is a common independent additive clock error tested against a known pilot timestamp, flagging shifts larger than 10 normalized time units and all identifiable readout failures. Good shots implement the stationary click law with an independent time shift bounded by 10. More generally the actual binary outcome must couple to this bounded-jitter model with disagreement probability ≤f. The pilot must cover any additional discrepancies including spurious clicks and loss. A clock marker alone cannot certify state-dependent detector response.
* 50000 direct shots with the SCW2 unsorted terminal. Count clicks in the centered period, recording missing as zero. Reject only if each audit has at most one flag and at least 3550 direct clicks occur. Otherwise issue no certificate.

If e≥8/40000 or f≥8/10000, the corresponding audit passes with probability at most exp(−8)(1+8/(1−8/n))<0.005 for n its sample size, by binomial monotonicity and 1−x≤exp(−x). Otherwise CSW1 uniformly over clock shifts gives direct mean below 0.066927, including f. These are alternative cases for fixed parameters. Rejection requires all tests, so their soundness bounds combine by maximum. CSW3 bounds the direct tail.

## CSW3 · CONDITIONAL · Power and exact tail verification

For the coherent j=0 packet of SCW2 use the normalized spectral amplitude distribution there. With independent copies X,Y in units of δ relative to the first center, |X−Y|≤1. Averaging over a centered period gives the expectation of sinc(π(X−Y)), where sinc z=sin(z)/z. The alternating series through degree six is a lower bound since the remaining terms decrease. The variance of X is at most v=1/12+1/(4·2048²). The fourth difference moment is at least

    m₄ = 2 Σ_{j=1}^{255}(256−j)j⁴ / 256⁶

by conditional Jensen over the centered detunings. The sixth moment is bounded by the fourth. The multiplier error is below 0.001 by 2δ+10⁻⁶ from SCW2. Thus a lower probability bound is

    [1−π²v/3 + π⁴m₄(1/120−π²/5040)−0.002]/π².

Here 8dw/δ=1. Cauchy–Schwarz on the occupied energy support bounds the time density by dw/(2π), also after contractive transmission. A shift of magnitude ≤10 costs at most 20 times that bound, below 0.00011. For power suppose spectral flag probability ≤5·10⁻⁷ and pilot flag probability ≤2·10⁻⁶. Then the direct mean exceeds 0.077328. A union bound over pairs of flags costs at most 0.0004 across both audits. These stringent clean-source rates are power assumptions only.

For either direct tail at threshold t=3550/50000 and conservative mean p on the appropriate side, exponentiation of the count with parameter log(t/p) and 1+x≤exp(x) gives an upper probability exp(−50000[t log(t/p)−t+p]). The bracket is at least (t−p)²/(2 max(t,p)) by integrating its second derivative 1/x from p. Monotonicity handles means further away. An initial common denominator using 0.08 as the maximum failed the 0.004 tail check. Retaining the actual maximum in each case succeeds without changing the rule. The [rational check](checks/audit.py) lower bounds exponentials by positive partial sums. Both direct tails are below 0.004, giving total miss probability below 0.005 and false certification below 0.005 under CSW2. No data were acquired.

## CSW4 · NO-GO · Nontransferable pilots

Allow arbitrary signal-specific electronics. Feed an incoherent mixture of the same cells, give perfect pilot responses, perfect spectral estimates and fabricate a direct in-window Bernoulli click with the coherent packet's ideal probability. The spectral and pilot data and the direct count then have exactly the same law as the ideal alternative, including under interleaving with separate identifiable pilot tags. No decision on these records can distinguish the two worlds. This obstruction concerns untrusted readout, not the trusted stationary terminal.

## OPEN

Replace the pilot transfer and sharp spectral resolution assumptions by quantified physical instruments. The sector certificate is not a many-body non-Gaussianity certificate or a calibration-free uncertainty principle.
