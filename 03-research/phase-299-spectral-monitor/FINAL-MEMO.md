# CLOSED · A spectral price for missed alarms

## Record check

[298-1](../phase-298-isolation-monitor/FINAL-MEMO.md) reopens with a nonuniform monitored contraction. [Search](bibliography/). Priority OPEN. Keep the ISO2 trusted reduced core, private number dephasing and commitment assumptions.

## SPC1 · PROVED · Exact reduction of the alarm inequality

Let Q be the one-particle counted effect, a positive contraction, and H a nonnegative self-adjoint cost with form domain D(√H). Use passive splitting with vacuum auxiliaries and count any excitation in the monitored output. On the n-particle sector the alarm effect is

    G_n = I − (I−Q)^{⊗n}

restricted to the appropriate symmetry space, by pulling back the all-uncounted projection. For κ≥0 the form inequalities

    I/2 − 5G_n/8 ≤ κ Σ_i H_i     for every n≥1

are equivalent to the n=1 case. Indeed G_n dominates Q in each slot on the full tensor product since the remaining no-count factors are contractions. Average these inequalities, apply the one-body bound and use positivity of costs. The argument extends on the intersection of slot form domains by spectral truncation of H. No commutation of Q with H is needed. The second-quantized cost is the direct sum of the sector sums, zero on vacuum, on the operator domain with square-summable sector images. The best nonnegative constant is the positive part of the supremum of the one-body form ratio, with infinite cost constant if a zero-cost vector has positive numerator. This is sharp for the operator comparison only.

For the ISO2 pilot the forward excess on a normalized nonvacuum block is at most 1/2−5q/8 where q is the actual alarm probability. For a signal the excess is at most (1−q)(u−l)−q(l−.96), using its factor endpoints. Since u−l≤.03 and l−.96≥.0075 this is bounded by .06(1/2−5q/8). These are affine comparisons before taking expectations. They allow coherence across frequencies and entanglement with the core. The vacuum contributes no excess. Thus one may charge the pilot cost at κ and the signal cost at .06κ, without replacing an operator by its positive part.

## SPC2 · PROVED · Finite response and finite readout

Model the port by L² of the real time line, with incident packets supported on [0,T]. Use unitary angular-frequency Fourier transform with negative exponent. Fix Ω>0 in radians per second. H is multiplication by |ω|/Ω in frequency representation on the domain where that product is square integrable. The cost uses the first absolute spectral moment. For signed envelope frequencies this is a detuning cost, not automatically a physical energy. On a positive-frequency spectrum the multiplier would be energy in units ℏΩ, but no simultaneous exact positive-frequency and compact-time assumption is used.

The monitored causal impulse is √.9 Ω exp(−Ωt) for t≥0 and zero earlier. Its full-time effect has multiplier .9/(1+x²), x=|ω|/Ω. The complementary causal amplitude 1−(1−√.1)Ω/(Ω+iω) completes an isometric column by direct modulus squaring. Monitor only through T+2/Ω. On the incident subspace the discarded tail has squared norm at most .45 exp(−4) times input norm squared: apply Cauchy to the convolution at T using kernel squared integral ≤.45 Ω, then integrate the exponential ringdown. All later outputs are counted as unmonitored. Use fresh filter channels per slot or guarantee equivalent reset. Finite readout alone does not reset a cavity.

For x≤2 the full multiplier gives

    (1+x²)[x/4 − 1/2 + (5/8) .9/(1+x²)]
      = 1/16 + x(x−1)²/4.

For x≥2 the bracket is at least (5/8) .9/(1+x²) but this latter estimate alone would lose uniform slack. Instead the bracket is increasing there: its derivative is 1/4−(9/8)x/(1+x²)² ≥ 1/4−(9/8)/8 > 0. Hence the bracket is everywhere at least 1/80. The readout correction is below 9/1600. This proves SPC1 with κ=1/4 on the incident subspace, using the restricted H form (closed on the intersection with the time subspace, dense by smooth compactly supported functions). In the tensor proof one can equivalently use this restricted form in each slot. The counted effect itself is compressed to that subspace.

## SPC3 · CONDITIONAL · A bandwidth requirement for 100000 slots

Let C_j be the history-conditional mean incident total spectral cost, averaged over the private slot choice, with weights one on pilots, .06 on signals and zero on dummies. Under the Gaussian null assume Σ C_j≤6 almost surely. Equivalently, for a fixed incoming ensemble the sum of the corresponding weighted absolute angular-frequency moments must not exceed 6Ω. No pointwise bandwidth cutoff is required.

By SPC1–2 the conditional forward factor is at most 1−b0+C_j/4 with b0 from ISO3. Multiplying the running product by exp(j b0−Σ C_i/4) gives a nonnegative supermartingale. False rejection is bounded by exp(−100000 b0+1.5)<.05. The ISO3 miss proof used only reciprocal ranges on nonvacuum blocks, so the same <.05 guarantee holds under its separate throughput, disagreement and predictable nonvacuum assumptions. [Rational check](checks/band.py), [receipt](experiments/band.txt). The incident cost bound is an assumption, not inferred from clicks.

## SPC4 · NO-GO · Two spectral obstructions

Without a cost restriction, modulate a fixed normalized smooth incident pulse to carriers tending to infinity. Its full counted probability tends to zero: for any tolerance first discard a Fourier tail of smaller squared mass, then the multiplier tends uniformly to zero on the translated remaining compact band. Finite readout only decreases this probability. Thus even a bounded aperture does not imply uniform detection.

Conversely, on the unrestricted line a monitor blind in a neighborhood of zero admits normalized packets supported in shrinking frequency bands there. Their numerator is 1/2 and mean cost tends to zero, ruling out every finite κ. This second construction does not assert exact compact time support. A low-frequency blind region needs a separate time-concentration analysis at fixed T.

## OPEN

Determine the sharp dependence of the restricted form ratio on aperture and low-frequency blind width, and whether the assumed incoming moment can be priced independently. No universal thermodynamic ceiling or device validation follows.
