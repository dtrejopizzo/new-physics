# CLOSED · Project the monitor onto capture sensitivities

## Record check

[1005](../phase-1005-time-monitor-budget/FINAL-MEMO.md) route 1005-1 reopens with a different acceptance region. Keep its H³ residual budget, fixed repeatability, unbiased monitor frame, common unknown orthogonal map, independent resets and per-coordinate Gaussian noise. Use [1003](../phase-1003-physical-transfer-envelope/FINAL-MEMO.md) PTE1–4 and the [1002](../phase-1002-stationary-orientation/FINAL-MEMO.md) estimator. [Design](DESIGN.md), [search](bibliography/), [arithmetic](checks/operational.py), [receipt](experiments/operational.txt). The first proposed residual radius 0.0011 failed the projection inequality. The certified radius 0.0012 and decision thresholds were selected during analysis.

## OPM1 · PROVED · What to measure

Use the real two-component L² space on the aperture. For each command monitor an orthonormal basis of the span of the following tests, directly on the realized coupling minus its nominal value c.

* Legendre orders zero through two on each of 12 unit bins and each component (72 coordinates).
* For science commands only, the two real gradients at c of the injected endpoint click excesses with unit efficiency and zero timing shift, for the two known profiles of [999](../phase-999-aperture-phase-ceiling/FINAL-MEMO.md).

These are classical integration weights. No endpoint packet is injected. More explicitly write w(c)=c H_c in the carrier frame of PTE1. For envelope ψ the derivative of |〈ψ,w〉|² along f is

    2 Re [conj(〈ψ,w〉) 〈ψ,H_c(f−c J)〉],
    J(t)=∫_t^6 Re(conj(c) f).

This bounded real linear functional has norm at most one by PTE1 (the packet projector ignores the vacuum coordinate). It specifies the weight by Riesz representation, equivalently by exchanging the integrals. Orthogonalize the span and omit dependent directions. A common phase rotation does not change the excess and a reflection interchanges the two nominal endpoint profiles up to a phase, since both underlying envelopes are real in time. Thus the same two tests cover either physical orientation. This use of both gradients is essential to the argument.

Use 512 independent monitor trials per command, with independent standard deviation 0.0005 on each orthonormal coordinate. This assumes a programmable linear monitor with that noise model, not compression after dense sampling. Let P be this projection, y the sample mean. Require ‖y‖≤b+ρ and every measured gradient applied to y to have magnitude ≤a+ρ, where

    b=0.00035,   a=0.00011,   ρ=0.00001.

Under any fixed residual the noise vector has norm ≤b except with probability exp(−12) by the central bound TMB1 with d≤74. Each scalar gradient error is ≤a except with probability 2 exp(−12) by the Gaussian moment bound. Thus all tests obey their noise bounds except with probability ≤12 exp(−12)<0.000075. If every residual norm is ≤ρ, all pass on that event. Conversely acceptance on that event implies ‖Pf‖≤2b+ρ and both true derivative magnitudes ≤2a+ρ. Outside these deterministic conditions the unconditional probability of passing is below 0.000075. This is not a posterior error probability.

## OPM2 · PROVED · Residual remainder and invisible directions

For projection onto degree two on a unit bin the squared remainder is at most the squared third derivative norm divided by 64·720. Indeed on [−1,1] let L_j be orthonormal Legendre polynomials. The polynomial operator −D³(1−x²)³D³ is symmetric by three integrations by parts with vanishing boundary terms, preserves degree filtrations and has leading factor (j+3)!/(j−3)! for j≥3. Hence it diagonalizes on L_j by orthogonality. The weighted third derivatives (1−x²)^(3/2)D³L_j divided by the square root of this factor are orthonormal. Bessel applied to the weighted third derivative of the residual bounds the sum of squared coefficients from degree three on by its unweighted derivative energy divided by 720. Integration by parts holds for H³ by smooth approximation. Rescaling gives the factor 64. Summing over bins and components and enlarging the projection only improves the bound. Consequently

    ‖f‖² ≤ (2b+ρ)² + (1/5)²/(64·720) < δ²,    δ=0.0012.

The two gradients alone do not control the nonlinear mapping. For example f=iαc has zero first derivative for every packet because J=0 and the row derivative is a phase. Yet the squared captured row norm changes from 1−exp(−‖c‖²) to 1−exp(−(1+α²)‖c‖²). Arbitrarily small nonzero α respect the H³ budget. This example concerns row energy. The coarse projection supplies independent remainder control.

## OPM3 · PROVED · Excess precision

On c+t f for 0≤t≤1 the coupling norm is at most C=1.2 by PTE2 and δ. The first derivative of the field row has norm ≤δ by PTE1. Its second derivative equals H times

    −2 f J + (c+t f)(J²−∫_s^6 |f|²),

at time s with J formed from c+t f. Since |J|≤Cδ this has L² norm at most [2C+C(C²+1)]δ²<6δ². The norm of the field row is ≤1. Differentiating the squared packet overlap twice and integrating the Taylor remainder therefore costs ≤7δ².

For source timing offset s, remove the common carrier phase. The packet changes in norm by at most |s| because its centered spectrum lies in [−1,1]. Replacing it in the first derivative costs at most 4δ|s| by the two overlap factors. The nominal excess changes by at most 0.75 s² by evenness as in PTE3. For either endpoint and their mixtures, with |s|≤0.012, the full excess error is bounded by

    e=2a+ρ+4δ·0.012+7δ²+0.75·0.012² < 0.00041.

This prices the difference of signal and matched blank means. Common background terms cancel because the coupling is repeatable and the background is identical within each pair. Independent blank drift is excluded. For the reference commands the direct PTE1 norm bound suffices. With the PTE4 thermal loss, orientation contrast exceeds 311649/819200−0.03−4δ>0.34.

## OPM4 · PROVED · Budget and decision

The total is 2048 monitor trials, 800 orientation trials and N=97152 science and blank trials. At most 151552 scalar monitor readings replace 15360000 in TMB2, a reduction exceeding a factor of 100. The guarantee is for the operational task, not certification of the old 0.00018 waveform radius.

For a fixed response satisfying the deterministic bounds above, use the [1001](../phase-1001-blank-calibrated-coherence/FINAL-MEMO.md) BCC2 rule on fresh data. Each sign excess has error ≤e. Their weights in D−kθZ have absolute sum one, so this numerator has bias at most e and the denominator kZ loses at most ke. The conditional variances and bit ranges are unchanged. With τ=0.057, k≤0.36 the rejection exponent N(0.064−τ−ke)²/(2k²) exceeds 16 and the centered numerator standard deviation is below 0.0035. Thus conditional on acceptance at any such fixed response the worst mean absolute loss is at most

    (0.0035+e)/τ + 2^(−16) + 2·2^(−11).

For residuals of norm at most ρ even adding 0.000075 for a zero fallback on monitor rejection gives less than 0.070. Outside the certified region the protocol may abstain. No small unconditional risk for arbitrary hardware follows.

## OPEN · Scope

The basis measurements require actual analog integration weights or equivalent direct sensing. A dense digitizer followed by software projection does not automatically reduce acquisition cost. The gradient channels have ideal precision and no bias here. Price finite realization of these weights, or eliminate the custom channels, before making a hardware claim. No advantage over matched signal-plane access or independent priority clearance follows.
