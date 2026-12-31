# CLOSED · Exact residual from a finite bank on a causal aperture

## Record check

[346-1](../phase-346-monitor-memory/FINAL-MEMO.md) reopens under explicit bandwidth and energy pricing. [Search](bibliography/). Priority OPEN. Unlike BAP1 we observe only the causal low-pass output through the aperture, with no tail. Numerical parameters were selected after deriving the spectrum. This is a setting-leakage receiver model, distinct from electron capture bandwidth.

## CPL1 · PROVED · Sharp continuum minimax

Rescale the real aperture to (0,1) by unitary dilation. Let β=ΩT>0 with Ω the angular half-power frequency of the single pole. A zero-initialized filter gives

    y(t)=(Kx)(t)=β ∫₀ᵗ exp(−β(t−s)) x(s) ds.

Here x ranges over all real square-integrable waveforms. This is a soft roll-off. Both tap and leakage receiver stop at time one and reset between trials. A bank means d fixed bounded real linear functionals per shot, with no packet restriction. Measure energy by half the squared norm in whitened coordinates.

The minimum over banks of the worst output energy invisible at zero noiseless readings, at input energy ≤E, is exactly E ρ_(d+1), with

    ρ_j=β²/(β²+κ_j²),   κ_j cot κ_j=−β,
    (j−1/2)π < κ_j < jπ,    j=1,2,...

Indeed K is compact by its square-integrable kernel. It bijects L² onto H¹ functions vanishing at zero, with inverse y+y′/β. The squared inverse norm form is

    ||y||² + ||y′||²/β² + |y(1)|²/β.

The inverse of KK* is self-adjoint on its range domain Ran(KK*) because KK* is positive, injective with dense range (the range of K is dense). Explicitly K* solves the reverse equation z−z′/β=f, z(1)=0 by interchanging the integrals. Thus the inverse is I−∂²/β² on H² with y(0)=0, y′(1)+βy(1)=0. Substitution into the two first-order equations proves both domain inclusions. The form exceeds ||y||² for nonzero y. Eigenfunctions are consequently normalized sin(κ_j t), with exactly one root per displayed interval since κ cot κ falls from zero to minus infinity there and is nonnegative on the intervening intervals. Compact self-adjoint spectral decomposition gives a full output basis u_j. The vectors v_j=K* u_j/√ρ_j are orthonormal and complete by injectivity of K.

On the first d+1 right modes any d readings have a common nonzero kernel vector by dimension, with squared gain at least ρ_(d+1). Conversely read b_j=⟨u_j,Kx⟩ through j=d. The residual energy is bounded by

    ρ_(d+1) [E − Σ_{j≤d} b_j²/(2ρ_j)].

For every feasible reading vector equality is attained by placing all remaining input energy along v_(d+1). This also proves the lower bound for any reconstruction at zero readings by considering opposite invisible inputs. The same energy inequality sums over arbitrary bursts. Each optimal tap can accumulate its weighted integral causally, assuming the monitor can sense the filter signal before leakage receiver noise.

## CPL2 · NO-GO · A pole alone leaves an unlimited blind channel

Every finite bank leaves a direction with nonzero output by CPL1. Without an input bound, rescale along that direction so a projection of the noisy output has the twelve setting means separated by arbitrarily large spacing, with all noiseless monitor readings zero. The [MEMG4 coupling](../phase-346-monitor-memory/FINAL-MEMO.md) gives arbitrarily accurate simulation at any fixed sample count. This assumes access to that output projection, finite unit noise there, unbounded amplitude and no other monitor. It is not an assertion about every hardware receiver.

## CPL3 · CONDITIONAL · A finite bank with memory and noise

For a precise classical simulator allow independent standard normal noise on every output coordinate u_j. Its total divergence charge from the zero-input law is ||Kx||²/2. Indeed with m_j=⟨u_j,Kx⟩ the partial likelihoods exp(Σ m_j G_j−Σ m_j²/2) converge in L² under the reference product law: their squared norms are exp(Σ m_j²) and the inner product of two truncations equals the shorter squared norm. The limit integrates to one and gives the shifted cylinder probabilities. The linear sums converge in L² under either law because m is square summable, so the log likelihood under the shift has mean Σ m_j²/2. This uses a product output, without treating white noise as an L² sample. Apply SEN1 with this charge, input selected before the fresh innovations.

Set β=3 and assume total input energy ≤1000 on every path, including the null. The [rational check](checks/pole.py) brackets π by alternating arctangent sums. Since 1000ρ₉<13<1000ρ₈, eight is the minimum fixed bank dimension for residual ≤13. This is a residual requirement, not an optimality claim for every possible statistical test.

Use eight parallel MEMG2 responses to the eight ideal output readings with zero prehistory and the same coefficient bounds. Conditional innovations are independent across taps with the MEMG1 assumptions scaled to v=.0099/8, V=.0101/8 and R=.03/8 per tap. Those are additional device requirements. The pathwise lower and upper gains .99 and 1.01 hold by summation. Denote ideal measured energy by P. In the MEMG1 product proof the divergence charge is at most P+13, the compensating response contribution is at least λP and the noise correction becomes 8nc. Thus the total exponent on measured energy ≤508 is at least

    n(λk+8c)−13λ−508a > 0.

Here a=.0633, c=av(1−aR/4)/2. The [receipt](experiments/pole.txt) verifies all constants. Size remains ≤10⁻⁹ under SEN1 isolation and the stated energy bound. The total energy certificate is an external assumption, not supplied by the eight taps.

For the independent MLG2 honest benchmark further assume P≤225 pathwise. MEMG3 with 8n scalar innovations bounds overflow by exp(−508−4n log(1−V)+225·1.01²/(1−V)) < 10⁻⁸. Hence power exceeds .626432 with 3350 trusted local retrievals and 400000 additional scalar monitor samples over 50000 trials. No simultaneous validation of these noise levels, filter shape or honest energy budget is claimed.

## OPEN

Can a directly enforceable amplitude or slew constraint replace the external energy certificate, and can a smaller fixed monitor bank exploit physically admissible waveforms without a hidden finite-dimensional promise?
