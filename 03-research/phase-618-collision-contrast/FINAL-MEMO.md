# CLOSED · Conditional collision phase

## Record check

[617-1](../phase-617-chiral-reversal/FINAL-MEMO.md) reopens with an observed partner. [Search limits](bibliography/README.md). The finite strip, probability choices and star extension were selected after design. [Check](checks/collision.py) and [receipt](experiments/collision.txt) test rational bounds and projection identities. No priority claim.

## CCT1 · PROVED · Continuum collision and observable phase

Use two distinct chiral leads A,B with velocities u>w>0, each with two rails. Work on the one-electron-per-lead sector of the fermionic Fock space in fixed A then B order, isometric to L²(R²) times the four rail words. On word ij use free generator −iℏ(u∂_x+w∂_y) on the Fourier multiplier domain where (uk_x+wk_y) times the wavefunction is square integrable. Add ij V(x−y), V real smooth of compact support. The self-adjoint domain is unchanged: the phase gauge exp(−i ∫_{−∞}^{x−y}V(z)dz/[ℏ(u−w)]) on word 11 preserves the directional derivative domain by the bounded product rule and conjugates the free generator to the stated one.

In the interaction picture the potential along a free characteristic is multiplication by ij V(x−y+(u−w)t). The evolution from −T to T multiplies by the exponential of its integral times −i/ℏ. Dominated convergence against any squared packet gives strong scattering as T grows. The exact outgoing multiplier is exp(iθij), θ=−∫V/[ℏ(u−w)]. This is an effective linear chiral model, unbounded below, with positive-frequency asymptotic packets allowed. No interacting filled sea is assumed.

Input independent plus states on both rail pairs and allow arbitrary fixed one-body phases α,β. The output amplitudes are

    c_ij = exp(i[αi+βj+θij])/2.

The phase of c_11 c_00 conjugate(c_10 c_01) is θ modulo 2π. Single-particle coherences (row 1, column 0) are exp(i[α+θ/2]) cos(θ/2)/2 and the β analogue. The complete one-body density, including zero cross-lead entries by fixed number, is unchanged by (θ,α,β) → (−θ,α+θ,β+θ). Thus independent marginal experiments cannot generally infer the sign, though the magnitude may be visible. Recording joint outcomes even of local measurements changes this experiment.

## CCT2 · PROVED · Sharp information after removing local phases

More generally consider finitely many independent plus-state partners indexed by a fair bit string Y, and signal bit X. Allow arbitrary nuisance phase g(Y) and signal offset α. The phase on word (X,Y) is

    g(Y)+X[α+θ·f(Y)]

with known real vector f. Such diagonal interactions include a star of CCT1 pair potentials with the signal faster than all partners. Their characteristic multipliers commute. For fixed nominal parameters and any target direction h, efficient classical information after nuisance projection for every POVM is bounded by

    Var(h·f(Y)).

Indeed put F=h·f. Subtract the nuisance phase X E F and the partner function (F−E F)/2 to leave (X−1/2)(F−E F). This residual is orthogonal to all nuisance generators in the uniform word measure. The horizontal state derivative has squared norm Var(F)/4. For each positive effect the squared probability derivative divided by probability is bounded by four times the derivative vector's effect expectation by Cauchy–Schwarz. Summing gives the bound since projection can only reduce information. For independent identical copies this upper bound adds even for joint effects by orthogonality of centered derivatives.

Measure Y as occupations and X in a uniformly rotated equatorial basis with angle recorded. Given Y the sign mean is cos(α+θ·f(Y)−axis). The conditional phase Fisher is one except at a null set of axes. Eliminating α subtracts the mean of F, and g never appears. Thus the same fixed record attains the entire covariance matrix simultaneously for every θ. All counts commute within each setting. Global aliases are exactly shifts Δ with Δ·(f(y)−f(y₀)) in 2πZ for every word y, since conditional first harmonics recover the phases. For f(Y)=Y the answer is I/4 with only ordinary 2π aliases. For one partner the conditional phases are α and α+θ, removing the offset without an external bypass. This is per prepared pair before loss.

## CCT3 · CONDITIONAL · Bounded collision strip and finite readout

Use the one-partner setup with synchronized temporal spectra from DTR1 at γ=0 and period τ, carrier strictly above zero. The free crossing times t_A=−x/u and t_B=−y/w have mean zero and second moment τ²/16 by Fourier differentiation of the normalized sine envelope (derivative norm π/2 in dimensionless frequency). The coordinates are free intercepts at time zero. The meeting position is uw(t_A−t_B)/(u−w). Assume support of V within |x−y|≤R. Multiply V by a smooth cutoff in x equal to one for

    |x| ≤ [uw·1000τ + uR]/(u−w)

and zero beyond an additional finite transition region. Multiplication is bounded self-adjoint and the same characteristic solution applies. For |t_A−t_B|≤1000τ the full phase integral survives, since throughout interaction the A position differs from the meeting position by at most uR/(u−w). Otherwise the joint packet mass is at most 1/(8·1000²) by independence and Chebyshev. Only word 11 changes, with amplitude 1/2, so the outgoing vector difference is at most 1/(1000√8)<1/2000. All record total variation distances obey the same bound by pure-state trace distance contraction. This large length is sufficient, not optimized. Spectral tails after finite scattering are allowed in the full envelope detector.

Use the separate vacuum leads and finite taper of [617](../phase-617-chiral-reversal/FINAL-MEMO.md) with independent 0.95 transmission. In the infinite-strip comparison the probability of two detected electrons with partner label j is at least (0.95(1−1/256²))²/2>0.45. For margin, the same expression exceeds 0.4505 by direct substitution. Thus the actual probability exceeds 0.45. Given either label and successful counts, the conditional record differs in total variation from its ideal counterpart by at most 2/(2000·0.45) by the quotient rule. Each complex first harmonic 2 times sign times exp(i axis) consequently has mean within 4·2/(2000·0.45) of the ideal unit phasor.

Use 50000 independent pairs with stationary phases, deterministic inputs and trusted axes. Keep the first 20000 coincidences per label, abstaining on shortage. The extended independent subsequence at each label has the conditional law. With simultaneous component tolerance 0.07 the shortage and deviation union probability is at most

    2 exp(−50000/200) + 8 exp(−20000·0.07²/8) < 0.0001

by Hoeffding. The statistical disk alone has angular radius below 0.1 by the receipt. Including strip bias the radius in the complex plane is at most √2·0.07+8/900<sin(0.11) by √2<10/7 and sin x≥x−x³/6 here. Thus the difference of arguments estimates θ within 0.22 radians modulo 2π. This is an estimation bound with no witness selection claim. The receipt's 0.20 applies only before the strip correction.

## CCT4 · NO-GO · Classical tag and aligned error

Dephasing every partner in the occupation basis before the collision gives the identical joint conditional record for every axis. In the ideal collision each conditional signal is then just a rotated orbital with a classical tag. Even an apparatus applying the corresponding phase from that tag can simulate the record. Any uncontrolled additional phase ξij also shifts the measured θ by ξ exactly. The protocol separates additive one-body offsets from a mixed phase. It cannot establish the microscopic origin of that phase or exclude Gaussian mixtures by these settings alone.

## OPEN

Find the optimal shared record when it must also distinguish coherent partners from the dephased simulator. Price the partner-basis changes and ask whether the covariance bound is still attainable.
