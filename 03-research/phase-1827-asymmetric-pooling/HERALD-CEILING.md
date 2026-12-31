# A rate obstruction for fixed two-line sea assistance

## Record check

[Design](DESIGN.md), routes 271–272, [JJ–JK](ONLINE-PAIR.md), [IN–IO](SEA-PAIR.md), [1035](../phase-1035-compact-source-leakage/FINAL-MEMO.md), [screen](bibliography/). Remove the .99 cutoff. The one-sided logarithmic estimate, two parity sectors and numerical constants were selected after analysis. Priority OPEN.

Keep JK's independent signal banks, two identical spectator lines, one predetermined normalized aperture row per window repeated on both lines, sharp edge, unit windows separated by center distance at least 12, transmission η=.8, and no other entanglement or quantum communication. Use IN's p,q,z,d,e,W,t and JJ's H,R. The signal metric is the local two-coordinate Fisher trace at the disk center.

## AP1827JL · PROVED · A one-sided interval estimate

Let A be the first interval compression. For y in the later window, the real Cauchy profile h_y(x)=1/(y−x) on the centered first window has squared norm 1/(y²−1/4). Its normalized A spectral measure is uniform on (0,1). Indeed in IO's coordinate a, the transformed profile is

    1/[2y cosh(a/2)−sinh(a/2)].

After normalization this is a translate of the transformed constant profile, so their Fourier moduli agree. Use [Paper 02 Appendix A](../../04-papers/02-optimal-capture-modes/main.tex) for the constant profile. For any δ>0 weighted Cauchy-Schwarz with A+δ gives

    z ≤ η² (p/η+δ) log(1+1/δ) / (36·121).

Here the cross kernel contributes 1/(2π), the gap is at least 11, and the later unit row is bounded by Cauchy-Schwarz after integrating over its unit aperture. Independently z≤η²/(36·121) by the unweighted bound.

## AP1827JM · NO-GO · Relaxing visibility cannot rescue the JK protocol

For a first slope l>0 and second slope k, the successful gain over measuring only the second is at most 2(tl)² since

    2(tl+k)²/3−k² = 2(tl)²−(k−2tl)²/3.

The same upper bound covers an absent second qubit. On failure the JK strategy sacrifices the first score. Hence any positive gain requires 2Rt²>1. As Wt=2z and H=2p(1−p), this implies z>p(1−p)/2 irrespective of visibility. Since p≤.8, JL first gives p<.002. Now take δ=p/(100η). Then

    log(1+80/p) > .998·36·121/(2·1.01η) > 2600.

Thus p<10^(−1100) and H<2·10^(−1100). The [integer and rational check](checks/herald_ceiling.py) uses exp(7/3)>10. This tightens the previous sufficient-setting estimate without contradicting JJ's existence proof.

If the first row has finite RMS angular frequency D in units 1/T relative to the Fermi edge, zero extension puts it in H¹ with zero endpoint traces. By 1035's chart derivative bound and Jensen,

    p/η ≥ exp[−2π(D/4+1/2)]/2.

Indeed the multiplier dominates half the exponential of minus 2π times absolute chart frequency. The previous upper bound forces D>1600. This is a necessary RMS cost, not a sufficient electronics bandwidth. With 50000 fixed attempts even the expected number of first heralds is below 10^(−1094). The figure applies to this protocol, not to every local measurement.

## AP1827JN · PROVED · A ceiling independent of the local decoder

Put w=2(z−de)₊. First bound it uniformly. On the positive branch, e≥(1−η)² by loss, so d<z/(1−η)². Positivity of ηI minus the attenuated two-window covariance gives p+q≤η+d/η. Hence e≥1−η−(1/η−1)d>.199=:e₀. By IO at α=6/7 and sin(π/7)>.43,

    z ≤ C (pq)^(6/7),   C=[(1+(6π/7)/.43)/(2π(12−1/.43))]².

Dropping the favorable η factor and maximizing 2[(1+e₀)C x^(6/7)−e₀ x] over x≥0 yields

    w ≤ (2e₀/6)[6(1+e₀)C/(7e₀)]^7 < 8·10^(−10).

### Charge-preserving local operations

Local charge dephasing of the spectator suffices when the signal is locally charge invariant and operations respect local charge. Only sector 11 can be entangled. Its unnormalized state de I+2z |singlet⟩⟨singlet| has a separable remainder after removing singlet weight w. At z=de this follows by averaging opposite qubit states uniformly over the sphere (the Pauli correlation matrix is −I/3), and smaller z adds white noise. Let B be the JK separable trace optimum. The unrestricted two-signal quantum trace is 2B by summing the two directional qubit bounds over the independent signals and sectors. Grant the mixture tag, which has parameter-independent weights. Every charge-preserving local protocol therefore has trace ≤(1+w)B. This mixture is a proof device, not an observed success flag.

### Local parity alone

Local parity dephasing also leaves an even-even block with coherence of magnitude z between 02 and 20 from the product of two single-rail coherences. Its 00 and 22 diagonal entries are e²,d² and its 02,20 entries are (q−d)²,(p−d)². Mixed-parity blocks are diagonal by total number. In both coherent blocks reduce the off-diagonal magnitudes to min(z,de), keeping the diagonals. Each resulting two-qubit block is separable: for diagonals A,B₁,C₁,D and coherence h between 01 and 10, |h|²≤min(AD,B₁C₁). Choose smaller nonnegative diagonals with both products equal to |h|² by proportionally scaling each pair. This rank-one probability table factors, and a common phase twirl of the corresponding product superposition retains exactly the desired coherence with a suitable relative phase. Add the remaining diagonal mass. Zero coherence is immediate.

The half trace distance to this separable replacement is at most w, since each changed block contributes (z−de)₊. For fixed signal sectors of slopes l,k any record score vector has norm ≤M=l+k: each unit directional derivative at the center lies between ±M times the signal state in operator order. For a test vector function g of norm ≤M the Fisher variational reward per outcome is 2g·score−||g||² in [−3M²,M²]. Evaluated at fixed g the total reward is linear in the ancillary density, so its change is bounded by 4M²w by positive and negative decomposition of the difference. Take the original optimizing score as g and use M²≤2(l²+k²). Granting the signal sector labels and averaging gives trace ≤(1+8w)B. This includes adaptive classical messages within the two-slot experiment and no postselection loophole. It excludes changing the incident row after seeing the first record.

[Receipt](experiments/herald_ceiling.txt). A JK attempt consumes two two-electron signal copies, hence 50000 attempts cost 100000 copies or 200000 injected signal electrons. A 100000-electron budget permits 25000 attempts, excluding the occupied spectator sea and apparatus. With independent blocks the sum of the charge-sector mixture weights is below 4·10⁻⁵ or 2·10⁻⁵ respectively. No product assumption over blocks is needed for the first-herald expectation if their marginals are unchanged. No general correlated-train Fisher ceiling follows from the two-slot calculation.

OPEN. Change the geometry or shared state rather than retuning visibility on this pair. Test adjacent gates or controlled pairing with all failed branches priced. A universal thermodynamic ceiling and a realistic macroscopic protocol remain open.
