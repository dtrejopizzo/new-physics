# CLOSED · A continuous hidden coherence at a finite aperture

## Record check

[998](../phase-998-observable-stability/FINAL-MEMO.md) route 998-2 left finite budgets open. [502](../phase-502-carrier-cancellation/FINAL-MEMO.md) used a favorable source. Here the receiver is strengthened to all aperture measurements and the source is adversarial. [Design](DESIGN.md), [search](bibliography/), [exact arithmetic](checks/ceiling.py), [receipt](experiments/ceiling.txt). The packet degree and capture check were chosen during analysis.

## APC999A · PROVED · Local algebra phase bound

Take CAR on the time line, aperture projection Q, arbitrary background state with a unit mode v empty, and a source state ρ. Compare ρ to its rotation by exp(iφ n_v), where n_v=a*(v)a(v). The inequality below in fact needs no emptiness. Set δ=‖Qv‖<1 and w=(1−Q)v/√(1−δ²). The rotation by w commutes with the entire aperture algebra by evenness and orthogonality. In the two-mode algebra n_v−n_w is zero in sectors zero and two and has eigenvalues ±δ in sector one by the difference of rank-one projections. Thus the two rotations differ in operator norm exactly 2|sin(φ/2)|δ, since occupation is a projection.

Use the cyclic state vector in a representation of the full algebra. Applying either rotation gives vectors at distance at most that norm. Their squared overlap is at least one minus the squared distance by orthogonal projection. On N independent preparations use the product vectors (even states with independent copies), whose squared overlap is the Nth power. The w rotation leaves every local record unchanged. The pure vector trace distance formula and 1−(1−x)^N ≤ Nx therefore give

    TV ≤ min(1, 2√N |sin(φ/2)| δ).

This holds for joint aperture effects, hence also adaptive control, shared independent ancillas and paid calibration with identical auxiliary inputs. It needs neither Wick factorization nor a density matrix for the sea. The same proof with different individual angles gives the square root of the sum of squared single-copy bounds. In particular for a smooth phase orbit any regular classical record has Fisher information ≤4Nδ²: its square-root probability vectors have distance at most the distance of the two purification vectors (apply each effect square root and the reverse triangle inequality, then sum). Divide by the squared phase increment and multiply by four. This last assertion concerns the pure rotation parameter, distinct from the mixture below.

## APC999B · PROVED · Finite-energy Pauli family

Use I=[−1/2,1/2], Fourier synthesis exp(iωt)/√(2π), x=ω−2 in [−1,1]. Normalize u₀=1−x² and v₀=g'''' for g=(1−x²)^5 separately in L², extending by zero, to obtain u,v. Four integrations by parts kill all moments of v through degree three, hence u and v are orthogonal. Both vanish at the band ends and their zero extensions have square-integrable first weak derivatives. By Plancherel their time second moments are 5/2 and 117/2 respectively by the linked polynomial integrals. Energy is confined to [1,3] in units of ℏ per aperture duration.

Above any common background empty on these modes (including the independent negative-frequency sea), inject one electron in (u±iv)/√2. The two pure choices are exchanged by φ=π on v. Their mixtures with weights (1±θ)/2 for −1≤θ≤1 form a continuous family with imaginary orbital coherence of magnitude |θ|/2. Both envelopes are real even in frequency and real in time after removing the same carrier. Thus both normalized excess densities are independent of θ. Every schedule sampling only those marginal laws on separate preparations has constant transcript law. The full signal plane with unrestricted global access can instead measure the ± basis and estimate θ by the signed sample mean with expected absolute error ≤1/√N.

The excitation has appreciable local mass. The u integral on I is bounded below in modulus by (7/8)(4/3)/√(2π·16/15) since cos(xt)≥7/8. Half its squared bound exceeds 0.09 using π<22/7. Yet integration by parts gives

    δ² ≤ (∫g)² / (2π ‖v₀‖²) ∫_I t⁸ dt
       < 13/15088550400,

using π>3. No postselection on a click is allowed. These estimates include all tails of the time packets.

## APC999C · NO-GO · Uniform macroscopic recovery

For N≤100000 even the two endpoint transcript laws have TV below 0.019 by APC999A–B. More generally couple the mixture labels for θ and θ' with disagreement probability |θ−θ'|/2 independently on each copy. Conditional on the coupled labels, apply the different-angle bound to the differing copies only. Convexity and Jensen give TV ≤2δ√(N|θ−θ'|/2). Thus every pair on the continuum satisfies the ceiling. Equal-prior endpoint success is below 0.5095. Integrating the sum of the two endpoint absolute losses against the common part of their laws gives worst expected absolute error for θ above 0.981. The exact marginal minimax risk is 1 by the same argument and the zero estimator. Hence even the best local apparatus can reduce this risk by less than 0.019. The global plane benchmark is deliberately stronger than a matched hardware benchmark.

This rules out a guarantee uniform over this band class. It does not rule out a favorable family, and it is not a causal-thermodynamic ceiling. It prices recovery of the normalized global coherence, not a fixed aperture kernel of unit norm. In particular it does not contradict OLS1. The cut must precede all receiving operations. A device importing pre-window field memory, a movable aperture, or interactions encoding the phase upstream can escape this argument. A fixed aperture with vacuum-initialized downstream filters cannot. Next quantify how much upstream transport or additional aperture coverage is necessary and sufficient to restore contrast. Independent proof and priority review pending.
