# CLOSED · Causal Markov emission with a paid phase reference

## Record check

[888](../phase-888-finite-passive-aperture/FINAL-MEMO.md) FPA3 keeps timestamps but assumes synchronization. [528](../phase-528-one-bit-beat/FINAL-MEMO.md) uses a different two-input control problem. Here the same continuously labelled source feeds both records. [Search](bibliography/), [check](checks/calibrate.py), [receipt](experiments/calibrate.txt). Pulse, margins and budget selected after design.

## CMPC1 · CONDITIONAL · Finite control in a causal dilation

Assume four independent empty Markov output channels in the single-excitation sector, ideal reset, no reabsorption and a common trigger. Use s=δt/ℏ and L=8π. The initial rail coefficients are exp(ij(θ+β))/2 for j=0,...,3 with an unknown fixed reference offset β. A rail excitation has surviving amplitude c_j obeying c'_j=−(ij+κ²/2)c_j and output κ c_j. This is a causal isometry on the prepared subspace: differentiating the surviving inner product of any two inputs gives minus the instantaneous output inner product. Equivalently each time slice attenuates by exp(−∫κ²/2) and emits the remaining norm into a fresh orthogonal temporal interval with the specified phase. No excitation is counted twice.

Take q=9/10 and f(s)=M sin²(s/8) on [0,L], zero outside, M²=q/(3π). Integration gives mass q. Set

    S(s)=1−∫_{−∞}^s f²,     κ=f/√S.

Then S≥1/10, the survival factor is √S and the emitted amplitude is f times the free rail phase. As M²<1/10, κ<1 and |κ′|≤M/(8√S)+κ³/2<5/8 including the joins. The rate (δ/ℏ)κ² is below δ/ℏ and its physical slope below (5/4)(δ/ℏ)². This is a slew bound, not compact frequency support. Discard the remaining excitation. Use a stationary four-port Fourier mixer and phase-independent efficiency η=4/5, counting every loss. The gate accepts the full emission interval. Detector time errors affect reported times only.

The model uses a rotating-frame white continuum with no exact lower energy edge. It replaces the source in 888 and does not implement its two compact-band targets. A hard causal output has spectral tails. This construction alone gives no bound on Fermi blocking or on the error of a positive-energy realization.

## CMPC2 · PROVED · Record separation within CMPC1

The port density is η f² |sum_j exp(ij(θ+β−s−α_l))|²/16 with α_l=πl/2. All nonconstant terms integrate to zero: sin⁴(s/8) contains only 0, 1/4 and 1/2 in angular frequency and [0,8π] is a whole period for integer multiples of 1/4. Hence each port has mass ηq/4 for every θ, even with β known. Time alone has density η f² independent of θ. Loss has probability 1−ηq. Neither marginal, nor separate marginal measurements on independent fresh Haar phases, can give a nonzero expected cosine for an individual phase, even with arbitrary processing of the entire marginal-only trial sequence. This statement excludes retaining matched pairs or changing the mixer.

On detection let Z=exp(i(α_l+s_report)), and set Z=0 on loss (equivalently average over uniform fallback). For independent additive timing error ξ the exact conditional mean is

    E[Z | θ] = (3ηq/4) exp(i(θ+β)) E exp(iξ).

Summing the four roots selects j−k=1 and −3. The latter integrates to zero by the same Fourier cancellation at frequency 4. With symmetric independent jitter supported on [−1/4,1/4], the mean coefficient is at least (3ηq/4)(31/32)>0.52. In physical units this is a timing error cap ℏ/(4δ). It is sufficient, not necessary. Constant timing bias can instead be included in β for the first moment. No uniformity over source-dependent jitter is assumed.

## CMPC3 · PROVED · Pilot-inclusive finite guarantee in this model

Spend 10000 trials on θ=0 and 90000 on independent Haar phases. Assume independent trials with identical reference and noise. Let z be the pilot average, u=z/|z| (use 1 at zero), m the population mean at θ=0. Since |Z|≤1, E|z−m|²≤1/10000. With probability at least 0.99 the error is at most 0.1. Then |u−m/|m||≤2(0.1)/|m| by the reverse triangle inequality. The conditional mean cosine for reporting arg(Z)−arg(u) on detections with independent uniform fallback on misses is at least

    |m|−2(0.1)²/|m| > 0.48.

For the realized average of the 90000 test cosines, conditional variance is at most 1/90000. Chebyshev and a union bound give probability above 0.98 of exceeding 0.44. This is an ensemble performance prediction. Scoring the realized errors requires held-out phase labels, not available in blind deployment. Pilot phase preparation and a stable clock are resources, charged here in trials but not in power or drift-control hardware.

## CMPC4 · NO-GO · Independent reference scrambling

If β is replaced by an independent uniform hidden phase at every shot, averaging the input kills all off-diagonals for each θ. Even the entire quantum output is then independent of θ, so no pilot count rescues the cosine score. A common unknown offset and per-shot scrambling are distinct nuisance models.

## OPEN

Bound the error of a positive-energy finite-band reservoir approximation, charge synchronized preparation and compare optimized signal-plane receivers. The gain here is against specified marginal records, not every allowed receiver. Neither hardware feasibility nor any pillar is certified.
