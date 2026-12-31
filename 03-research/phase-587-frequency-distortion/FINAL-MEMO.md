# CLOSED · Distributional stability and coherent frequency locking

## Record check

[586-1](../phase-586-bounded-phase-monitor/FINAL-MEMO.md) reopens with explicit distortions. [Search limits](bibliography/README.md). Constants and attack path chosen after design. All results concern the auxiliary monitor. No priority claim.

## FDM1 · PROVED · Extremal cosine response

Fix x>0. A normalized uniform frequency t in [0,1] is mapped into [0,1] by any measurable f with |f(t)−t|≤η. At x=2πn for a positive integer n, the exact supremum of the mean of cos(x f(t)) equals

    M(d)=(d+sin d)/π,   d=min(πη·2n,π).

Indeed at phase θ=xt choose the closest multiple of 2π and move toward it by the smaller of d and its distance. This is feasible at both endpoints and maximizes cosine pointwise. The envelope equals cos(max(dist(θ,2πZ)−d,0)). Integration over one symmetric period gives the formula. The map is nondecreasing, with ties resolved consistently. In particular if d=π one obtains exact invisibility. For arbitrary x the same envelope with d=min(xη,π) gives an upper bound even at a truncated endpoint. A partial period contributes at most 2(d+1) by bounding the positive part over a period. Thus the mean is at most M(d)+2(d+1)/x. For small x the simpler upper and lower errors relative to sinc(x) are xη by Lipschitz continuity. At x=0 the mean is one.

## FDM2 · CONDITIONAL · Two distinct tolerances

Keep [BPM2](../phase-586-bounded-phase-monitor/FINAL-MEMO.md), Ω=32·10⁶ and b=10⁻⁹. Require the [DSR3](../phase-581-dispersion-slew/FINAL-MEMO.md) slot ceilings X_k≤(1+100b)A_k+5·10⁸, with nonnegative areas. Then |2X_k−X_{k−1}|≤434·10⁹ for every pair by taking the larger term. The same locked gain and displacement assumptions give |z|≤440·10⁹.

For each fresh independent draw first apply an increasing absolutely continuous map of [0,1] into itself with derivative ≥0.99 almost everywhere. The inverse on its range is 1/0.99-Lipschitz by integration, so the output density is at most 1/0.99. Its overlap integral with uniform is at least 0.99 since min(p,1)≥0.99p. Hence any bounded cosine after subsequent processing changes in mean by at most 0.02. Next allow an arbitrary normalized displacement η≤39·10⁻²¹ within the interval. This second stage includes 64-bit midpoint rounding. Finally allow an extra phase error ≤0.01 radians per draw, costing ≤0.01 in mean. The same realized frequency must drive both legs apart from these stated errors.

Put x=Ω|z|. For x≤200 total deviation from sinc is at most 0.03+200η. In the inner region x≤Ω·42.38b, so the mean exceeds 0.66 by the integrated quadratic cosine bound. In the outer region x≥Ω·85.1b and the upper bound 1/x plus this deviation is below 0.40 for x≤200. Above 200, d≤0.55 and FDM1 gives at most 1.10/π+3.1/200+0.03<0.40. Thus BPM2's 4000 trials and 0.53 threshold retain their two decision margins even though the stronger uniform sinc approximation need not hold. The [check](checks/distortion.py) bounds the total wrong-decision cost including the coarse arm below 2·10⁻¹². BPM3 follows under the same yield, timing, independence and transfer contracts. The arbitrary displacement allowance is a fraction of full scale, not a fractional slope tolerance.

## FDM3 · NO-GO · A fixed monotone distortion can mask an invalid path

Let L=2π·10¹⁸/Ω, between 190 and 200 billion graph units. Take X_1=A_1 and X_k=(1−L/A_1)A_k thereafter. This scales down every later nominal waveform at unchanged duration and respects amplitude and slew bounds. Only Y_2=−L is nonzero. No branch fit of radius 90b exists since that would force |Y_2|≤270b. Set gain one, zero offsets, and use the FDM1 maximizing map for n=10¹⁸ and d=1.2, fixed before all draws. Its displacement is below 2·10⁻¹⁹ of full scale. The mean on pair two exceeds 0.66 by sin d≥d−d³/6, and all other fine comparisons accept certainly. Even if strict monotonicity is required, blend the map with the identity at weight 0.001. This changes the phase by at most 0.0012, smaller than the available margin since (2.4−1.2³/6)/(22/7)>0.67. With an ideal coarse arm as in BPM1, the bad path passes with probability above 1−2·10⁻¹² by the same concentration bounds. This defeats the monitor certificate, without asserting acceptance by the subsequent electron test.

## FDM4 · NO-GO · Independent leg jitter can reject a clean path

Even with exact uniform frequencies and nominal areas, let the first leg gain on pair two differ from unity by a fresh independent equiprobable ±10⁻¹⁸ and the second remain exact. At fixed frequency the response is insensitive to this sign since the intended difference vanishes. The mean becomes sinc(Ω A_1·10⁻¹⁸), of magnitude below 1/13. Thus the clean pass probability for this comparison alone is below 2·10⁻¹² by BPM2 concentration. Zero mean mismatch does not imply high yield. The [receipt](experiments/distortion.txt) distinguishes the safe and adversarial frequency scales. Neither is a universal experimental accuracy threshold.

## OPEN

Can a balanced control sequence cancel inter-leg jitter without also cancelling the electronic area difference? Distinguish slow shared drift from independent innovations and account for the extra interrogation time.
