# CLOSED · Jitter before and after the aperture

## Record check

[420-1](../phase-420-digital-thinning/FINAL-MEMO.md) reopens for timestamp noise. [Search](bibliography/). Priority OPEN. Guard intervals and variable gain tails were added after inspecting the unrestricted translation bound.

## JTO1 · PROVED · Quadratic transfer without smooth decision edges

Keep the SPD3 source and static passive router and TIK3 table. Use u=t/T and one attempted electron per trial. In the displaced clock frame (CBR2) add a fresh error D to the true timestamp before digital processing, with fixed law independent of port, input, clock, actual time and history. Require |E D|≤b and E D²≤s². Initially allow true timestamps outside the nominal aperture to enter. Apply the aperture, cell assignment and thinning to the reported timestamp. No assumption of Gaussian tails or symmetric law is needed.

On the full occupied spectral support, not just the packet span, the translation generator G is multiplication by 2π(E−E_mid)/Δ where E_mid bisects [E₀,E₀+5Δ/2]. Its norm is K=5π/2. The static router does not broaden support. Translation by d acts by unitary multiplication exp(±idG), with sign chosen to translate the time density and irrelevant global phase removed. On trace-class X the translated X(d) has first derivative ±i[G,X(d)] and second derivative −[G,[G,X(d)]] by norm convergence of the bounded exponential. The trace norms are bounded by 2K||X||₁ and 4K²||X||₁. Taylor integration before taking the measurement therefore gives

    ||E X(D) − X||₁ ≤ (2Kb+2K²s²)||X||₁.

Any fixed time record, including discontinuous cells and private acceptance, contracts this bound on Hermitian inputs by decomposing into positive and negative parts. The same generator improves the separate common shift cost to 2K/27000 by the first derivative. Independence allows composition by triangle inequality. This prices the law of the observed letters, not the probability of relabelling a particular click.

## JTO2 · PROVED · Finite analog capture guard

Now capture true times only on [−1/2−g,1/2+g] in the displaced frame before the timestamp error. Assume a classical gate on the detection record, with no change to the incoming dynamics and no inter-trial overlap. Only events that would have shifted into the digital window are lost. For a fixed shift d the total length removed from its translated preimage is at most (|d|−g)₊. The sum of port densities per unit u is ≤3/2. Indeed in energy units Δ the Fourier integral has unitary normalization for kernel exp(−2πieu), and Cauchy bounds its vector norm squared by total occupied length 3/2 times the incident squared norm. Extend by mixtures. Thus the retained ℓ1 difference at unit efficiency is ≤(3/2)B(s,g), where

    B(s,g) = s                    if g=0,
             min(s,s²/(4g))       if g>0.

Use E|D|≤s and (a−g)₊≤a²/(4g) for a≥0. For s≤2g the latter expectation bound is sharp given the moments alone, using total mass s²/(4g²) split equally at ±2g and the rest at zero. This does not assert sharpness of the density bound. The guard consumes extra capture time on both sides even though the reported alphabet is unchanged.

## JTO3 · NO-GO · Clipping first can destroy cancellation

Take the ideal step splitter and the first packet, unit efficiency, zero clock shift and D=±s equiprobably. The only port is zero with density q(u)=sinc²(πu/2)/2. With g=0 and s<1/25 the missing entries relative to unrestricted capture are in the first and last cells. Their summed mass after acceptance is exactly

    (w_left+w_right)/2 · ∫_{1/2}^{1/2+s} q(u) du,

using evenness and the positive TIK3 endpoint weights. It equals a strictly positive constant times s plus O(s²) by bounded derivative near the edge. The unrestricted change from zero noise is O(s²) by JTO1, so the total acceptance change after clipping is linear to leading order. Hence a universal centered quadratic response bound fails even at the nominal reference. This does not lower bound estimation risk. More generally for g≤αs with fixed α<1 the missing integral starts at 1/2+g and still has linear order.

## JTO4 · PROVED · Sufficient timing budgets

In TIK3 replace ε by

    ε* = 24((22/7)²/32)^9 + K/27000 + 10^−8 + Kb + K²s² + 3B(s,g)/4

using B=0 for unrestricted capture. The retained discrepancy is ≤2ε* by the preceding arguments and CBR2. Fixed noise laws preserve the frozen-offset proof under predictable phase resets. In CLD3 use the event η−gain≤2ε*/c+.016 by the same centered indicator inequality, so the RMS multiplier is 1+(2ε*/c+.016)/.8. Keep the same nine letters, N=100000, eight resets, and all other assumptions. The [rational check](checks/) rounds π upward and gives [bounds](experiments/jitter.txt) on squared orbit risk.

| Guard per side | Mean magnitude budget | RMS budget | Risk upper |
|---|---:|---:|---:|
| 0 | 0 | .00025 T | .124737 |
| T/25 | 0 | .00175 T | .124873 |
| T/25 | .00001 T | .001 T | .124219 |

All separate from the .125 marginal floor. At .0018 T centered with the same guard the bound .125007 is inconclusive. These are sufficient budgets, not observed performance or a physical failure threshold. Timestamp noise differs from analog bandwidth, timing offset, carrier temperature and finite pulse spacing.

## OPEN

Can finite repetition time and the tails of neighboring electronic packets coexist with the guard, without assuming trial isolation or erasing fermionic exchange?
