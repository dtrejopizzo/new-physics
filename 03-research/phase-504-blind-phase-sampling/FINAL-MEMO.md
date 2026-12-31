# CLOSED · Paid phase regression on the unknown state

## Record check

[503-1](../phase-503-delay-complexity/FINAL-MEMO.md) reopens with unknown response. [Search](bibliography/). Priority OPEN. Cyclic ranks, rates, converse and constants are post-design. Keep DLY3 including normalized band, N cells, leakage ε and padding P. Require aligned accurate times. Each lag has unknown constant mean efficiency at least η₀>0, independent of command, allowing different fixed port efficiencies. A shared unit phase q(x) of chord variation ≤V multiplies all complex scores on the padded interval I. No shared phase assumption outside I is needed. A coarse flag for any detection outside I is required for tomography, without a precise timestamp there. This is an explicit extra detector resource.

## BPS1 · PROVED · Conditional score regression

At each setting randomize the four commands as in CPD2. Conditional on detection the time density is the average of the two path densities, independent of efficiency by flip averaging. The complex score twice the signed phasor has first-moment density q(x)ρ(x,x−d) on I after conditioning on detection. At zero lag its conditional mean given x is q(x) almost everywhere for the time law p(x)=ρ(x,x). Squared modulus is four, hence conditional variance three.

Use a pilot of a zero-lag attempts and take the first M detections in I. For each of N tomography lags including zero use b separate attempts and take the first m detections including outside flags. On shortage return any state. If M<aη₀(1−ε), m<bη₀, shortage probability is at most

    L=exp(−2(aη₀(1−ε)−M)²/a)+N exp(−2(bη₀−m)²/b)

by Hoeffding. Given success the retained marks are independent with their respective conditional laws by first conditioning on the binary acceptance strings. Thus conditioning removes gain without a ratio estimate. The total cost is a+Nb.

For x in I average the k/2 preceding and k/2 following pilot scores in cyclic time order (k even, k≤M), projecting the average onto the closed unit disk. Denote this by g(x). No endpoint periodicity is assumed. With D=min(2,V),

    E ∫_I |g−q|² p ≤ H = 3/k + D(V+D)(k+2)/(4(M+1)).

To prove it draw an independent test time from the normalized restriction of p. Among M+1 ordered times its rank is uniform. Conditional on the times and test rank, projection cannot increase squared error and noise contributes 3/k. By Jensen, squared bias is bounded by the average of squared neighbor chord distances. Each square is at most D times the chord, bounded in turn by the sum along the appropriate rank arc multiplied by D. Total cyclic chord length is ≤V+D including wrap. Summing arcs of length j over all test ranks uses each edge j times in either direction. Average over ranks and neighbors to get the displayed term. Removing normalization costs a factor ≤1. No lower density bound enters.

## BPS2 · PROVED · Joint propagation over all lags

Use DLY3 with the retained samples, scores multiplied by conj(g(x)) for d>0, zero outside I. For the diagonal use unsigned tags. No efficiency divisor remains. Apply the same density projection. Expected trace distance is at most

    L + √ε + ε + √N/2 [N/(πP) + √(8(2N−1)/m + 4H)].

Indeed each entry still has clipping bias ≤1/(πP) relative to the unmodified slice. For the in-window phase error put e=conj(g)q−1. The squared Frobenius bias from this error alone is ≤

    4 Σ_{d=1}^{N−1} ∫_I |e(x)|² |ρ(x,x−d)|² dx ≤ 4 ∫_I |e|² p.

The factor four includes reflection and Bessel's inequality: kernels 2 sinc(2(x−x_i)) are orthogonal with squared norm two. For the final bound sum over all integer d. Positivity gives |ρ(x,x−d)|²≤p(x)p(x−d), and Σ_d p(x−d)=1 by the shifted cardinal basis. This prevents an extra factor N in calibration cost.

The independent uniform grid shift halves the DLY3 variance bound on average. At fixed x the expected squared kernel-vector norm is at most ∫4 sinc²(2v)dv=2 by tiling with the shifted indices. Scores have modulus ≤2. Conditional sampling noise is centered given pilots and shift, so its squared norm adds to squared regression bias in expectation. Apply Minkowski for clipping and the DLY3 trace comparison. Shortage costs at most L.

For fixed V, η₀ and mean target strictly between √ε+ε and 1/2, take k proportional to N, M proportional to N² with sufficiently large constants in that order. Take m proportional to N², padding proportional to N^(3/2) and attempts with constant fractional reserve. This preserves linear fixed lag order and cubic sufficient copies with only a quadratic pilot. The DLY2 obstruction still applies at ideal response. No optimal copy exponent is asserted.

The [certificate](checks/blind.py) and [receipt](experiments/blind.txt) use the nonempty DLY4 example N=4, ε=.0025, P=200, η₀=.8. With 60000 pilot and 4×10000 tomography attempts the mean risk is below .288829 for V=1 and .465724 for V=10 with separately chosen k. These are upper bounds, not experimental accuracies.

## BPS3 · NO-GO · Smoothness without a uniform budget

Specialize to two-path detection. Reopen [PTB4](../phase-496-paired-time-bins/FINAL-MEMO.md) on a positive physical band after restoring the carrier. Choose a unit packet with smooth compact frequency support strictly inside a small subinterval of the envelope band. Translate its spectrum by 0,h,2h,3h so the four copies are disjoint inside the band. Use the CPD1 block matrices with z=±1 in this frequency-translated basis. The two states are orthogonal by opposite rank-one blocks. Energy diagonals coincide by disjoint supports, time diagonals by cancellation of the two equal beat terms. Center in the time window. For any ε>0 these states satisfy concentration for sufficiently large N since their common time law is integrable.

Allow perfect detectors. Before each port choice the output time has common density ≤1 by band evaluation, even for adaptive delays. Randomize a shared phase independently on cells of width w on the line, using smooth interpolation between independent uniform angles on boundary strips occupying fraction δ. Randomly translate the grid uniformly over one cell. Until the first strip hit or cell revisit, averaging over fresh phases removes the full port contrast. In the auxiliary experiment with fair ports the transcript is independent of the grid, so the strip probability is ≤nδ for n trials. Conditional on earlier times the union of visited cells has length ≤nw, giving revisit probability ≤n²w overall. This couples both prior mixtures to the same experiment up to vanishing error. Additional direct energy measurements have common law. Let w,δ tend to zero for each fixed n. The trace triangle inequality forces worst mean error ≥1/2 over smooth phases without a uniform variation budget. The argument allows arbitrary fresh-copy two-path schedules but excludes simultaneous coherent phase side information.

## OPEN

Can the common phase assumption be weakened to a measurable family of delay-dependent phase responses without introducing a source gauge ambiguity? Also unresolved are clipping without outer flags, timestamp jitter and physical implementation of wide delays.
