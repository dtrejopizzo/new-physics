# CLOSED · Private phase cycling with imperfect commands

## Record check

[Coverage](bibliography/). Reopen DC1290D under a calibrated bound on phase distortion. All results DERIVED. Pulse count and tolerances selected during analysis. The model prices register actuation after mode preparation. It assumes coherent storage during control.

## PC1291A · PROVED · Exact false positive under unrestricted distortion

Use the six modes, binary readout and two input types of DC1290. In world one the science state is the equal positive superposition of A,B, the probe is the equal rail Slater product, the gate is exact and the observable exchanges A and B and is zero elsewhere. The conditional score means at angle t are cos(6t) and cos(6t)/4 respectively.

In world two the actuator applies 3t. The science state is a Slater product with only the first pair in equal superposition and the remaining two in their lower rails. The probe is unchanged. The observable exchanges the two first-pair alternatives only when the other two are lower, zero elsewhere. It measures a first-pair X conditioned on direct counts, with a fair binary score outside that sector. Both means are identical to world one because the last two probe rails pass with probability 1/4. Every conditional binary distribution therefore agrees including on pilots. This survives any number of additive private commands with a common tripling. No statistic of these transcripts alone can certify correct actuation. The false science coherence is zero.

## PC1291B · PROVED · High-order alias suppression

Let q=2L and choose m independent commands t_j uniform on the 2q+1 root angles. Apply the Q rotations successively and score X=2Y exp(−iqΣt_j). Conditional on the past allow a latent table of errors and an analyzer drawn jointly before the private choices. Assume the net physical angle is

Σ_j (t_j+e_j(t_j)) + r(t_1,...,t_m),

where |e_j|≤ε and |r|≤δ. The functions may differ across pulses and trials. They can be statistically correlated. The table and observable must be common to both input types. The residual covers bounded history dependence within a sequence. All rotations must preserve Q sectors and act as the indicated scalar phases there.

For an arbitrary input define a_d by expanding the binary mean at physical angle θ as Σ_{d=−q}^q a_d exp(idθ). Each |a_d|≤1 by Fourier integration of a bounded mean and 2a_q=g z by DC1290A. For r=0 the coefficient multiplier after scoring, apart from 2, is

Π_j E_t exp(i(d−q)t+id e_j(t)).

For d≠q root orthogonality after subtracting the undistorted term bounds each factor by |d|ε. For d=q the product κ has modulus at least cos(qε)^m provided qε≤π/2 by real parts. The residual shifts the score expectation by at most 2qδ: the difference of the two conjugated observables is at most 2‖Q‖δ=qδ by integrating the commutator. Thus

|E X − gκ z| ≤ b = 2 ε^m Σ_{d=−q}^{q−1}|d|^m + 2qδ.

This holds conditional on the latent table. Averaging replaces gκ by its conditional mean G, which can vanish by phase cancellation. The common gain cancels in the interleaved estimating equation. The magnitude bound on κ alone does not guarantee power.

The exponent m cannot generally apply to unrestricted joint errors. Take the lower-order Slater science and observable from A with net angle T+δ sin(4T), T=Σt_j, and no individual errors. Its score expectation is δ plus a remainder of modulus ≤4δ². Indeed expand 2 cos(2T+2δ sin(4T)) to first order. The linear term is 2δ(cos(6T)−cos(2T)), and T is uniform on the 13 roots for every m. This exhibits a linear floor.

## PC1291C · PROVED · Uniform coverage and conditional power

Keep DC1290B's weights, 5000 pilots and 19750 interleaved runs per block, four blocks. Assume exact relative probe preparation. Choose L=3, m=5, ε=.02 rad and δ=.0001 rad, so b<.00131. Conditional means of S−zC increments have modulus ≤5b since the probe coherence is 1/4. Centering each projection preserves its range length 20. The same conditional concentration proof gives coverage above .994 for

|z|≤1,   |S−zC|≤.184+5b.

Reject the convex Gaussian null when |S|>.5|C|+.184+5b, using DC1290C. False rejection remains below .006 for arbitrary predictable drift in the allowed model.

For power assume |z|=1 and the effective G is constant within each block with |G|≥.96. This includes fixed tables within a block with |g|≥.999 and the stated errors, since cos(.12)≥1−.12²/2. Each pilot mean has bias at most 4b from G after scaling. As in DC1290C the chance any pilot misses its π/6 cone is at most 8 exp(−5000(.96/2−4b)²/128). Except for a further exp(−79000·.13²/200) probability, Re C≥.96√3/2−4b−.13>.695 on good pilots. Eight projections of the centered residual give |S−zC|≤.15+5b except with probability 8 exp(−79000·.15² cos²(π/8)/200). These deviations are from predictable means without conditioning on future pilot outcomes. Since .695/2>.184+.15+10b, rejection follows. Total miss probability is below .01 by [exact bounds](checks/local.py). These are prospective model guarantees.

## PC1291D · PROVED · Command duration and trust boundary

Implement the nominal rotation with Hamiltonian −ℏ u(t)Q. For each signed principal angle |t_j|≤a=12π/13 start and end u at zero, with |u|≤M, |u'|≤J, M,J>0. In a slot of length T the largest area equals the integral of min(M,Jt,J(T−t)) by endpoint domination, attained by this envelope. Therefore the minimum common slot length is 2√(a/J) when a≤M²/J and a/M+M/J otherwise. Scaling and signing the envelope fills every command in the same time without exposing its duration. Five slots per run require 495000 nominal pulses for 99000 runs. This optimum is for separate reset slots. Combining commands into one removes the separable-error guarantee.

Actual amplitude and slew need hardware headroom or independent verification. If a separate check bounds integrated absolute waveform error per slot by ε with only command-local dependence then the angle bound follows by integration. The proof supplies neither such metrology nor a coherence lifetime. For zero joint residual the maximum tolerable alias bias need not decrease with additional pulses if qε≥1.

## OPEN

Certify actuator errors without trusting the same detector, include storage decoherence, and recover multiple harmonics. No claim of a realized device or universal uncertainty principle.
