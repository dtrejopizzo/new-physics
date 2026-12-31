# CLOSED · A blind randomized screen and a fixed fine analyzer

## Record check

[562-1](../phase-562-random-delay-audit/FINAL-MEMO.md) reopens with separate coarse and fine instruments. [Search limits](bibliography/README.md). Counts, tolerances and screen chosen after design. Priority OPEN.

## BDS1 · PROVED · Blind screen on one spectral copy

Keep the first-label audit of FSP2. Write u=E−16 in normalized graph units. After commitment couple one fresh balanced two-level probe by the relative phase exp(−2πisu), recombine in the plus/minus basis and record one bit. Use 32 successive probes on the same electron, allowing at most two minus results. The actual scale s need never be recorded. Assume fresh draws supported on [0,16] independent of the input, with conditional total variation distance at most 0.06 from uniform given the full preceding apparatus history. Here total variation is the supremum over events. The interaction can use the FSP1 multiplication generator restricted to delays zero and 2πs with a padded duration of 32π per probe. It requires a stable carrier reference so that the phase is relative to u, not E. The model grants this Hamiltonian and no recoil or intermediate absorption.

Each bit has diagonal Kraus multiplier (1±exp(−2πisu))/2. Thus the joint probability of a transcript followed by any diagonal fine effect is the integral of the product of conditional probabilities and that effect against the original energy law. This follows by multiplying the Kraus operators before taking the trace, also with a spectator. The trials within a shot need not be independent after averaging over u. Conditional on u, uniform bounds on successive probabilities give binomial domination by coupling each draw to a fresh uniform threshold. All coarse failures count as spectral flags. No extra electron copies or survival normalization enter.

For nominal cells |u|≤1/4096, so each minus probability is ≤(16π/4096)² by the sine bound. The union over triples costs less than 18 parts per billion. For |u|≥0.06 the mean plus probability is at most

    p = 1/2 + 1/(4π·16·0.06) + 0.06,

by integrating cos²(πsu) and using the variation bound on a function in [0,1]. The probability of at most two minuses is bounded by Σ_{j=0}² binom(32,j)(1−p)^j p^(32−j), below 125 parts per million by the [calculation](checks/screen.py). These estimates are uniform over arbitrarily high incident energies.

## BDS2 · PROVED · Tolerance of the deterministic stage

Apply RDA1 with N=2³⁴, actual scale s_f in [16−4·10⁻⁶,16+4·10⁻⁶] and decoder fixed at 16. No precise scale readback is required. Allow variation between shots, but the controlled phase must remain linear in the path index with one common scale per shot. Define w=2⁻²³, g=w/800 and b=1/4096. On the good Fourier outcome the circular error from s_f u is below 20/N, except with probability τ≤2(4/20)¹⁶(1+20/15). Accept the nominal decoder images of width 1.0025w.

For any decoder energy v, |v|≤b. On a nominal input the displacement from 16u is below 20/N+4·10⁻⁶ b <16g, so the good outcome passes. Conversely for |u|<0.06, |s_f u−16v|+20/N<1 excludes any nonzero integer alias on acceptance. Then

    |u−v| ≤ (20/N+4·10⁻⁶ b)/(16−4·10⁻⁶) < g.

Thus the accepted input belongs to the enlarged 1.005w cells. Remote energies were handled by BDS1 without comparing their phase to the nominal decoder. The fractional fixed-stage tolerance is 2.5·10⁻⁷, sufficient rather than necessary.

## BDS3 · CONDITIONAL · One audit within the original sample cap

The [receipt](experiments/screen.txt) bounds the clean flag rate before technical errors by 18 ppb including the fine tail. With total additional binary discrepancy ≤4·10⁻⁷ the clean rate is below 5·10⁻⁷. If e is the population outside the enlarged first-label cells, flag probability is at least (1−0.000125−τ)e−4·10⁻⁷. For e≥0.000204 this exceeds 8/40000. For smaller e the [RDA3](../phase-562-random-delay-audit/FINAL-MEMO.md) direct-test bound applies unchanged. Under the remaining CSW contracts, including pilot transfer, independent attempts and alternative quality, both errors remain below 0.005 with 40000 spectral, 10000 pilot and 50000 direct shots.

This adds at most 1280000 binary probe cycles across the spectral sample. Per spectral shot the coarse interaction costs at most 1024π time units and the fine interaction at most 101N. One resettable two-level system suffices for coarse probing. Fine pointer preparation, measurement, coherence lifetime and reset times are unpriced. No claim of hardware feasibility follows.

## BDS4 · NO-GO · Marginal uniformity is insufficient

Reuse one uniform s in all 32 probes. At u=1/16 with exact fine scale, the fine response is identical to that at zero. When s/16 is within 1/40 of either endpoint of [0,1], even the probability of all pluses is ≥(1−(π/40)²)³². Averaging gives above 0.041 before the fine stage. At the exact alias the fine pass probability is ≥1−τ. By continuity of the finite response and dominated integration, a sufficiently narrow normalizable packet near that energy passes the combined screen with probability above 0.04. This breaks the uniform outside rejection used here. It does not itself forge the direct witness.

A purely digital law has total variation one from the continuous uniform law. RDA4 still excludes a uniform unbounded-spectrum guarantee from countably many fixed delays. Blind operation removes readback but retains a distributional assumption. Next determine whether a testable analog noise model can supply the required suppression without a total variation oracle.
