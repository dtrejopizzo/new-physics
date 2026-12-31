# CLOSED · Finite pilot settings and differential phase

## Record check

[861](../phase-861-local-phase-feedback/FINAL-MEMO.md) uses continuous phase settings. [693](../phase-693-local-phase-feedback/FINAL-MEMO.md) optimizes coherence transfer, not conditional measurement laws. [859](../phase-859-shared-phase-budget/FINAL-MEMO.md) assumes identical offsets. Retain the 32-pilot allocation and permit pilot offset α+β while the disk signal experiences α, both fixed during a run. See [limits](bibliography/), [certificate](checks/finite.py), [receipt](experiments/finite.txt). Settings below were selected after design.

## QFBC1 · PROVED · Finite coarse controls

Choose one of 23 Fourier bases uniformly on each of the first sixteen ports. Basis b has angles 2π(b+23j)/4439 for j from 0 through 192, b from 0 through 22. This is exactly the uniform 4439-point phase POVM by root orthogonality. Add independent classical circular noise with density

    |sum_(j=0 to 4095) q_j exp(i j t)|²/(2π),

where q is the normalized sine vector of length 4096. Its integral is one. The resulting continuous output has precisely the covariant error law of the first stage of 861 convolved with that noise. Indeed its moments above 4095 vanish. For lower orders the Fourier sum over the grid cannot alias since 4095+192<4439. Hence its moments are the original autocorrelations multiplied by the q autocorrelations, zero above 192. This identifies the density by its finite Fourier expansion. The long vector is a classical sampling kernel only. Exact classical randomization is assumed.

## QFBC2 · PROVED · Binary phase alphabet

Use sixteen equatorial axes at angles jπ/16 for j=0,...,15. Outcome reversal supplies the antipodes. The convex hull of the resulting 32 unit vectors contains the disk of radius cos(π/32)>0.99. For any requested direction, intersect its ray with the adjacent chord, mix its endpoints to realize that intersection, and dilute with a fair output to radius 0.99. The conditional mean becomes exactly 0.99 sin(192X) because Born probabilities are affine in the effect. Conversely for M fixed projective axes with randomized selection and binary classical decoding, the largest uniform visibility is cos(π/(2M)) for M≥2. Each axis offers its two signed vectors and zero by classical postprocessing. A gap of at least π/M between consecutive signed directions forces support at most cos(π/(2M)) at its midpoint. Equal spacing attains it. This concerns exact simulation of all requested unsharp quadratures from one read, not optimality of this estimator.

The recurrence of PFBX2 therefore multiplies just its sine term by 99/100. PFBX3's integer enclosure remains valid with initial error 10^10/S. For the longer classical vector the same step bound gives norm error below 10^5/S for 4096 steps. Each product error is below 3·10^5/S and the squared norm is 4097/2, giving autocorrelation error below 10^7/S including division. Multiplication of the two moment arrays and rounding is covered by the initial allowance. Subsequent row norms do not increase. Thus the final pilot penalty is below 0.275117 in scaled units.

## QFBC3 · CONDITIONAL · Differential drift

Write w=exp(iα)z and v=exp(iβ)w. Independence and the exact pilot first moment a give scaled risk equal to a² times the scaled signal risk relative to v plus 100000(1−a²)|z|², by SPB2 with the pilot offset. Let r=|z|. Before both projections and separately charged faults, the signal estimate U has mean g w with g=(1+λ/L)/2≤1.01 by equal axis counts and the common kick law of [850](../phase-850-audited-collective-gap/FINAL-MEMO.md). Terminal reference readout preserves the mean. Consequently the change in unscaled risk on replacing target w by v is exactly

    2g r²(1−cos β) ≤ 1.01 r² β².

Using a coarse factor two initially gave an upper bound above 3.94. The common real gain matters here. We do not assume that the nonlinear guarded output has this mean.

Set b=1/5000 radians per bin and assume |β|≤b. On the event that the ideal primary H is within s−b of w, v belongs to the radius-s guard ball since |v−w|≤b. Both projections therefore reduce or preserve distance to v. On selected secondary faults the guarded distance is at most 2s there (the check conservatively uses 2s+b). Outside this event charge loss four as before. The exponent with s−b still exceeds 24. Interface and storage allowances are unchanged. Thus subtract an additional 100000·1.01 b² in the quadratic reserve h of PFBX4. The rational check gives scaled risk below 3.939603 using 100000 electrons under the inherited controls. Classical computation, switch times and calibration of b are unpriced.

## QFBC4 · NO-GO · Absolute drift cannot be inferred internally

Even granting exact w=1 and pilot angle zero, the two choices β=±b, α=−β, z=exp(iβ) have identical transcripts. Their equal mixture has minimum squared risk sin² b by the midpoint identity. For an allowed interval of half-width b≤π/2 this is tight with oracle apparent coordinates since the whole unit arc lies in the ball of radius sin b about cos b. In particular b≥0.0063 already precludes the target by taking the pair at 0.0063 and using sin x≥x−x³/6. This does not identify the intermediate transition.

## OPEN

A shared physical witness for differential drift, latency through the sixteen feedback steps and imperfect basis synthesis remain unverified. The finite menu does not bound switching speed. All four gates and priority remain open.
