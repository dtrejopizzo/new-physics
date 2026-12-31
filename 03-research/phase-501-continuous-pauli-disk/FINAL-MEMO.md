# CLOSED · A two-coordinate Pauli disk and a positive-band comparison

## Record check

[500-1](../phase-500-trimmed-registration/FINAL-MEMO.md) reopens for an unknown one-electron density operator. [Search](bibliography/). Priority OPEN. Layout, band, constants and ratio calibration are post-design. The first separate 2% efficiency errors gave an inconclusive bound above .14. We instead control their sum.

## CPD1 · PROVED · An exact marginal fibre inside a specified family

Use rotating-frame L²(real time) with angular Fourier frequency. Let u be a real unit trapezoid of length L=.03, linear end ramps r=.0003 and height 1/√.0296. Translate it by 0,L,.12,.12+L from an unknown common start y, giving orthonormal modes u₁ through u₄. For complex |z|≤1 take a single electron with density matrix block diagonal in these modes, blocks

    (1/4) [[1, ±conj(z)], [±z, 1]]

with opposite signs. Eigenvalues (1±|z|)/4 each occur twice. Both coordinates are physical coherences, with z=4ρ₂₁. Disjoint interiors give a common time density. At every frequency the two off-diagonal Fourier products are equal by common translation within the second pair, hence cancel with opposite signs. Both marginal laws are constant on the whole disk. This describes a subset of a fibre, with no assertion of exhaustiveness.

Any schedule choosing time or energy on each fresh copy, with classical processing and adaptation but no coherent preprocessing, has z-independent record by induction, even with perfect instruments. Under uniform area on the disk its probability of estimating z to Euclidean distance .18 is at most .18² by the area of a ball, hence its worst-case success is at most .0324. This argument does not constrain signal-subspace tomography.

## CPD2 · PROVED · Compatible port and time readout per setting

Use n=50000 independent copies for each of two settings, with delays 0 and d in [.03,.0301]. The ideal two-path isometry sends ψ to the two output amplitudes

    (ψ(x) ± exp(iγ) conj(q(x)) ψ(x−d))/2

with d replaced by zero at reference. Summing squared norms proves normalization. Its pullback of port and time is a POVM. Use a common repeated unit multiplier q of chord variation ≤10 across the full observation interval, including any fixed compensated carrier phase convention. A separate unknown relative phase would confound z. Choose γ uniformly from 0,π/2,π,3π/2, score twice the port sign times exp(iγ), zero on loss. Averaging gives complex density η q(x)ρ(x,x−d), by cancellation of the constant and second harmonics. Port efficiencies are constant with unknown setting means η≥.8. The unsigned density is η times the average of the two input intensities. Thus total tag probability is η. Allow independent fixed clock translations per setting, full collection and exactly the TRM1 timing kernels (six ticks and arbitrary translations of mass ≤4 per million). Flip averaging gives the same port-weighted kernel for both densities.

Measure from each setting's third timestamp as in TRM1. Take two windows [.031,.059] and [.151,.179] relative to that origin. Negate delayed scores in the second window. On clean plateau interiors the two delayed means after sign correction are η_D A z q and reference means η_R A q, A=1/.1184. This follows directly from the two matrix entries. Both global unsigned densities and complex moduli are bounded by η A before blurring, by positivity. Time labels separate the two fringes that cancel in energy.

## CPD3 · PROVED · Uniform finite risk

Let K=512 equal bins split evenly across the two windows, W=.056 their total length and h=W/K. With m=n−3 use the two vectors X,Y of average scores in these bins after discarding through the selected ranks. Form T=Σ X_j conj(Y_j)/(Wh). Estimate z by disk projection of T/(A² η̂_D η̂_R), using all n attempts per setting for the two observed detection fractions. Declare failure on absent ranks. No true origin, efficiency or survival factor enters the algorithm.

Require each reported origin relative to its clock start in [−6,306] ticks. For the upper tail the clean expected count through 300 latent ticks exceeds 16 even on the half-intensity delayed edge by integrating the squared ramp. Binomial comparison at probability 16/n bounds fewer than three by 145 exp(−15) per setting. For the lower tail charge at least three gross errors in one setting: the union bound for at least three is 2(np)³/6, p=4·10⁻⁶. This term is additional to the upper-tail bound. The physical clean offsets thus lie in [−12,312] ticks and all windows remain on the stated plateaus.

Condition as in TRM1. Write S_D,S_R for the survival probabilities above the selected times. Analyze U=T S_D S_R/(A² η_D η_R). Its mean differs from z by at most

    b=10/512 + 10·324/56000 + 4p.

Indeed for fixed clean shifts, compare q values first across each bin and then across the relative translation. The disjoint translated bins sum to variation ≤10. The integrated translation error is ≤10 times displacement by the variation measure argument of REG1, integrating over the union only once. Average over shifts. Replacing the contaminated part in each kernel by zero displacement changes each normalized complex density by ≤2p, hence the product by ≤4p.

After survival and intensity rescaling each vector mean entry has modulus ≤h. Each covariance is bounded by 4h/(mη A) times identity since a shot occupies at most one bin and squared score is four. Expanding into two linear terms and one centered product as in PTB2 gives conditional complex variance ≤2s+512s², s=4/(.8 A W m).

The probability that either S falls below .9996 is ≤2·221 exp(−19), by counting uniforms below .0004 in the quantile representation of each time law (missing times placed last). For relative detection fraction errors e_i, Hoeffding bounds either |e_i|>.02 or |e_D+e_R|>.02 by 4 exp(−25)+2 exp(−12), using squared range sum ≤2/(n·.8²) for the sum. On success the denominator multiplier S_D S_R (1+e_D)(1+e_R) differs from one by ≤δ=.0212. No independence from T is used. Thus a centered error ≤.18(1−δ)−δ−b suffices by triangle inequality and nonexpansive projection. Apply conditional second-moment Markov and add all exception probabilities.

## CPD4 · PROVED · Positive compact band at the same copy count

Project the envelope onto angular frequencies [−B,B], B=10⁸ per normalized time unit, and normalize the projected density by its trace. Translate the physical carrier to 2B, giving support [B,3B] above zero. Compare to the same carrier on the ideal model, compensating the known delay phase in the interferometer (equivalently implementing the rotating-frame POVM). The actual optical phase must be locked across settings. The time observable on the band is the compression of the full time POVM. This is a single-excitation model with an ideal band-selective input, without an interacting sea or a finite-slew implementation.

Every unit vector in the four-mode span has weak derivative squared norm 2/(r·.0296) by disjoint interiors and endpoint zeros. Plancherel bounds excluded probability by l=2/(r·.0296 B²), also for mixtures. Purify the ideal state and project its system factor, then normalize. Squared overlap is the pass probability. For 100000 copies the pure trace distance is therefore ≤√(100000 l)<.0016 by diagonalizing the difference on the two-vector span and using Bernoulli's inequality. Discarding the purifying registers and any measurement or classical channel cannot increase this distance. The projection defines the source family directly, with no heralded attempts removed from the readout budget. Its normalization is common by the energy identity. The parameter remains the input disk label. Projection is injective on the span by the uniform loss bound, so the label still specifies distinct states.

The [rational certificate](checks/disk.py) and [output](experiments/disk.txt) bound worst failure below .078437 on the band and worst-case success for any marginal-only schedule by .034. Energy stays identical. Time need only be close at this budget. This is a minimax comparison between measurement classes on fresh copies, not simultaneous sharp values, a gain against all coherent receivers, or evidence of a Fermi-sea mechanism.

## OPEN

Can the positive-band disk be realized with exact marginal blindness at materially lower bandwidth, while preserving the paid contrast? The carrier, state preparation, phase lock and band filter remain unpriced physical assumptions.
