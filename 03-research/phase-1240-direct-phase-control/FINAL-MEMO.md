# CLOSED · A direct receiver beats the cyclic receiver in global risk

## Record check

[Design](DESIGN.md), [priority](bibliography/), [loss law](../phase-1239-loss-fisher-crossover/FINAL-MEMO.md). Estimate one fixed unknown equatorial signal phase from 100000 independent launches with squared chord loss 2−2cos(error). Use known independent retention η=4/5 and trusted phase shifts. Post-design strengthening: allow predictable phase offsets on both arms of the comparison. No phase-dependent background or collective storage across launches.

## DC1240A · PROVED · Every cyclic estimator has worst risk above 0.0000176

Use the LF1239 cyclic target and network. For any fringe a+b cos x with 0≤b≤a, its pointwise Fisher contribution is bounded by twice its uniform average. Indeed with p the fringe and d=√(a²−b²), it equals 2a−p−d²/p≤2(a−d). Dark events can be omitted at isolated zeros. LF1239B gives average information at most η³/2+η²(1−η)·0.216 since g(0.1)<0.0008. Capture noise before thinning need not be postprocessing of thinned counts. To handle this ordering we use the ideal risk bound first and then transfer by coupling below.

In the ideal experiment each conditional score has zero mean, so adaptive scores add in second moment by conditioning. The total information is at most J=200000[η³/2+η²(1−η)·0.216]. Settings are chosen by parameter-independent rules given history. Conditioning on all external randomness reduces the likelihood to a finite tree of smooth periodic products. Integrate the derivative of likelihood times sin(estimate−θ) over a uniform period. This gives E cos(error)=E[score sin(error)]. For average risk R, Cauchy-Schwarz gives (1−R/2)²≤JR since sin²(error)≤2−2cos(error). Thus worst risk is at least R≥1/(1+J)=5/283653. The bound covers biased estimators.

## DC1240B · PROVED · Direct risk below 0.0000142

Mix the two signal orbitals on a balanced splitter with reference angle α. Projection on their normalized sum and difference with relative phase α gives signed click Y=±1 with probabilities η(1±cos(θ−α))/2 and zero on erasure. The same two ancillary electrons may bypass the splitter and be ignored. This receiver has phase-sensitive one-port means, outside the blind class.

On 10000 pilots draw the horizontal or vertical unit vector u uniformly and independently and set α to its angle. Average 2Yu/η to obtain a vector of expectation the true unit direction. Along any unit axis the variance per draw is ≤2/η by the second moment and centered magnitude ≤2/η+1. In both true radial and transverse coordinates the error is at most 0.11 except with probability ≤4 exp(−22). Indeed for centered bounded variables with magnitude b and variance ≤v the exponential series and k!≥2·3^(k−2) for k≥2 bound the log moment by vλ²/[2(1−λb/3)]. Taking λ=t/(v+bt/3) gives each tail ≤exp(−nt²/[2(v+bt/3)]).

Let β be the pilot angle (zero at the origin). On success the residual angle lies in the principal arcsine interval with sine magnitude ≤11/89<1/8. For the remaining 90000 launches choose α=β+π/2. Estimate θ by β plus arcsine of the mean Y/η clipped to [−1/8,1/8]. Before clipping the estimate of the sine is unbiased conditional on pilots, with variance ≤1/(90000η). Clipping contracts distance to the true sine on success. Squared chord loss is bounded by squared angular error, so risk is at most

    1/[90000η(1−1/64)] + 16 exp(−22).

For either receiver use the same LF1239C sine eighth-power positive-band packets and identical capture. Couple histories until the first discrepancy. Each conditional total variation error is ≤δ=10/25¹⁶ by commuting identical capture through the passive network, including the direct splitter. Risk changes by at most 4·100000δ in either direction. The [exact check](checks/risk.py) uses ten times this allowance. Both strict thresholds survive.

## Scope

This rules out superiority over all signal-only receivers for this particular cyclic source and phase task. It does not optimize all networks, exclude a blind advantage or price the phase actuator. Post-design adaptive comparison assumes fast feedback and known efficiency. Next determine the reference restrictions under which direct interference is physically excluded or loses its advantage.
