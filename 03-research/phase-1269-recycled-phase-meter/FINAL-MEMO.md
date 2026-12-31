# CLOSED · A reusable finite Fourier meter for individual arrivals

## Record check

[Design](DESIGN.md), [screen](bibliography/), [CB1268](../phase-1268-composable-block-phase/FINAL-MEMO.md), [CP1263](../phase-1263-centered-phase-routing/FINAL-MEMO.md), [FS1264](../phase-1264-finite-stream-controls/FINAL-MEMO.md). Fixed flagged survival p>0, N launches, sine reference d/√N→λ>0, ideal invariant instruments, relative rail charge. Unlike CB1268, every bit is processed immediately. The block partition now schedules meter resets. We use larger blocks than in CB1268.

## RM1269A · PROVED · Per-slot implementation and exact cancellation

Take B=ceil(log⁴ N), m the largest even integer with n=Bm≤pN−N^0.7. Use the first n survivors, passing excess and erased slots unchanged, reporting arbitrarily on shortage of negligible probability by the bounded increment estimate. Set L=log n, P the smallest even integer ≥√m L^0.6, σ=√m/L^0.6, and J=ceil(L^1.8). Eventually 2J<P. Use signed charges with a common fixed offset. Begin at l. In block b<B write a=1−1/(B−b+1). Initialize a neutral meter on integer modes |j|≤J with normalized real amplitudes

    v_j ∝ exp(−4π² σ² j²/P²).

Use no meter in the last block. For bit x send a predetermined rail bit y and update charge by x−y. Record angle φ with amplitude exp(−ixφ) against Haar measure and multiply meter component j by exp(i g_j a x), g_j=2πj/P. Integration of φ kills distinct parent bits, so this is isometric with the record included. The meter is the only retained neutral register.

In the first block emit m/2 units. In later blocks emit the previous meter outcome s_{b−1}, distributed by the floor schedule of FS1264B. At block end let Q be the physical signed charge. Multiply mode j by exp(i g_j (1−a)(Q+m/2)) and measure the meter by the Fourier frame with amplitudes exp(−i g_j s)/√P for integer s in [m/2−P/2,m/2+P/2). All schedules are feasible eventually since P<m. The measurement is complete by finite character orthogonality. Reset the meter. The last block needs only the slot pointers. Trace the final charge.

Define virtual q_0=l and q_b=q_{b−1}+k_b−s_b, where k_b is block weight. Then Q=q_{b−1}+k_b−m/2 at block end by telescoping emissions. Thus the meter amplitude at s is

    P^(−1/2) Σ_j v_j exp(i g_j (C_b−s)),   C_b=k_b+(1−a)q_{b−1}.

First omit charge limits. In the slot pointer marginal the exact conditional densities are independent 1+cos(φ−θ−ξ−δ_b) against Haar measure given the following latent variables. The independent ξ has the reference Fourier law of CP1263. Draw independent G_b=g_j with probabilities v_j² for b<B, put G_B=0, and set

    δ_t=G_t−Σ_{b≤t} G_b/(B−b+1).

Indeed in paired histories final charge equality forces the initial difference to be minus the sum of all bit differences. Consequently the center difference in block b is the block bit difference minus the sum of differences from b onward divided by B−b+1. It is independent of earlier common meter outcomes. Summing meter outcomes backwards therefore gives the characteristic functions of G_b at these differences by exact orthogonality, even for wrapped outcomes. Summing reference pairs and the bit histories gives the displayed mixture. In particular Σ_t δ_t=0 identically and max |δ_t|≤(2+log B)2πJ/P=n^(−1/2+o(1)).

Use the balanced pilot and polynomial estimator of CP1263B with K=floor(√log n). Both pilot and main mean phase offsets vanish exactly. The Taylor remainder in the conditional first harmonic is O(max |δ_t|²)=n^(−1+o(1)), and higher harmonics vanish. These are precisely the noise bounds used in CP1263B, with the same pilot size asymptotics. Thus its second and fourth moment bounds give the ideal leading risk. Finite slot grids of even size 2(4(K+2)+2) preserve all required polynomial moments by FS1264C because each conditional slot angle enters the probability with degree one and never feeds back. A uniformly chosen antipodal basis and binary sign implement each grid. Meter readout already has P outcomes.

## RM1269B · PROVED · Uniform control of the signed charge

Call errors smaller than every inverse power of n negligible. After integrating slot angles the charge and meter record law is a classical fair bit recursion: unequal bits vanish, and final charge equality then forces equal reference labels. The same calculation works for every prefix. We compare the meter law to rounding-free sampling on the integers with masses proportional to exp(−(s−C_b)²/(2σ²)).

Uniformly for |C_b−m/2|≤P/4 the total variation error is negligible. To see this, extend the meter Fourier sum to all integers before normalizing. The discarded absolute amplitude sum is bounded by a polynomial factor times exp(−Ω(σ² J²/P²))=exp(−Ω(L^1.2)), absorbing polynomial factors. The retained coefficient norm is at least one before normalization. Periodizing exp(−x²/(4σ²)) with period P gives Fourier coefficients (2√πσ/P) exp(−4π²σ² j²/P²) by direct integration. Thus on the readout interval the extended sum is proportional to that Gaussian amplitude up to images with distances at least P/4. Their aggregate norm and the ideal mass outside the interval are negligible since P²/σ²≥L^2.4. Normalizing and squaring preserves negligible error by Cauchy-Schwarz.

In the ideal integer recursion, η_b=C_b−s_b has conditional exponential moment at real t at most

    exp(σ²t²/2) (1+O(exp(−2π²σ²))).

Complete the square and use the uniform lattice normalizer estimate of FS1264A with mesh one. This avoids assuming unbiased integer sampling. Since q_b=a q_{b−1}+η_b, iteration for each fixed b and Chernoff optimization show that with negligible exceptions simultaneously

    |q_b−(1−b/B)l|≤H,     H=ceil(√B σ L^0.55).

Indeed the deterministic later products are bounded by one and the tail is at most 2 exp(−L^1.1/2) times a factor tending to one. Also every centered block prefix count is bounded by P/16 with negligible exceptions by the fair-bit inequality and a union bound.

There is an important late-block issue. The crude H bound alone need not be smaller than P. For b<B put r=B−b+1. In q_{b−1} the coefficients of past errors are r/(B−i) for i<b. Their squared sum is at most 2r by integral comparison. Thus simultaneously

    |q_{b−1}−(r/B)l| ≤ 2√r σ L^0.55

with negligible exceptions by the same argument. Hence |q_{b−1}|/r≤d/B+2σ L^0.55=o(P). All ideal centers are within P/4 of m/2 with negligible exceptions. Coupling until the first discrepancy, the actual virtual meter law inherits the bounds by summing the uniform variation errors over B blocks.

At the beginning of block b>1 the physical charge equals q_{b−1}+s_{b−1}−m/2. Within that block the deterministic discharge removes the latter offset linearly up to a floor error of one, while the centered prefix count adds at most P/16. Block one starts at l. The interval [−H−P−2,d−1+H+P+2] therefore suffices apart from negligible probability. Project after each slot, signaling failure and passing bits through on exit as in FS1264B. Telescoping contractions in the record dilation bounds the successful vector error by the sum of the virtual discarded norms, negligible even over n slots. No extra sharp supplies during acquisition are needed. The common initial offset is sharp.

## RM1269C · PROVED · Resource comparison

Here H=O(√n/L^0.05) and P=o(√n). Thus W/√N→λ and the persistent neutral multiplicity at every slot is at most 2 ceil(log^1.8 n)+1, returning to one at block boundaries. The collective lower bound and RM1269A give N times worst chord risk tending to π²/λ²+1/p. Classical counters, two angle histograms, schedule and meter result require O((K+1) log N) bits apart from control tables and arithmetic. The P-outcome Fourier frame has many more outcomes than its dimension, and settings and readout resolution grow. No physical gate speed estimate follows.

More generally replace 0.6 in P and σ by 1/2+ε, 0.55 in H and the concentration bounds by 1/2+ε/2, and 1.8 in J by 3/2+3ε, for fixed 0<ε<1/4. Then σJ/P grows as L^(1/2+ε), H/√n=O(L^(−ε/2)), and the same estimates hold. This gives multiplicity O(log^(3/2+δ) n) for any fixed δ>0 by choosing ε sufficiently small.

## OPEN

The readout architecture still uses diverging neutral dimension. Test whether a different noise law or causal correction can tolerate periodic ambiguity with bounded dimension. Finite gate accuracy, bandwidth and priority remain open. The [exact checks](checks/meter.py) test the charge and phase coefficients, not asymptotic tails.
