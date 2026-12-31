# CLOSED · Selective calibration by core scans

## Record check

[477-1](../phase-477-intensity-certification/FINAL-MEMO.md) reopens by testing dangerous zeros and exterior mass. [Search](bibliography/). Priority OPEN. Counts, grid, peak and thresholds are post-design. This is selective inference with a fixed control promise.

## CSC1 · PROVED · Certificate with paid samples

Use the real unit Lipschitz class of ICT1 at θ=5, b=.0001 with the added peak limit |g|≤A, A²=1/(2(L−4r/3)), L=.03, r=.0003 as in [NIC1](../phase-476-noisy-intensity-core/FINAL-MEMO.md). The nominal two adjacent intervals are known, but neither intensity proximity nor actual support or signs are known. Grant 16000 direct independent samples from g², followed on acceptance by 42000 fresh NIC2 balanced trials per lobe. No calibration data are reused as monitored trials.

Reject with abstention if any direct sample is outside the two intervals. Also reject if any scan window has fewer than 16 hits. In each interval use local centers 225+50j for j=0,...,591, radius 120, in millionths of the unit window. The core runs between first and last centers inclusive.

If exterior mass exceeds .0004, acceptance probability is ≤exp(−6.4). If any core has a zero, fix one such zero before sampling. The nearest scan has mean count at most

    16000 · 2w · 15000² (w²/3 + (s/2)²) < 5

by integrating the squared Lipschitz cone, w=.000120, s=.000050. Its probability of reaching 16 is at most exp(11)(5/16)^16. This is a single necessary window for that fixed g, so no multiplicity penalty applies. Together the probability of accepting an unsafe g is below .002161.

For either nominal sign choice exterior mass is zero. At most 16 scans intersect ramps. Their means are at least the integral at the first center times 16000 by monotonicity and reflection. All others have mean 16000·2wA². Summing lower-tail bounds exp(15−μ)(μ/15)^15 over scans gives rejection below .001832. Both tails follow by applying Markov to exp(tX) for a binomial X and bounding its mean exponential by exp(μ(exp(t)−1)), choosing exp(t)=threshold/μ. The bounds worsen toward the threshold. No independence between overlapping scans is needed.

## CSC2 · PROVED · Uniform control of returned errors

For safe g (no core zero, exterior mass ≤.0004), let u be its restriction to the two nominal intervals and v the nominal trapezoids signed by the respective cores. Write D=.06A−.9996/A. The integrated deficit from the flat height A over both intervals is ≤D since |u|≥u²/A there. This uses the peak promise essentially.

The [NIC2 monitor](../phase-476-noisy-intensity-core/FINAL-MEMO.md) has supremum below 11 by summing its sine coefficients and slope below 1720. Against a flat signed lobe its oriented overlap exceeds .67. Amplitude deficit costs ≤11D. Wrong signs within distance t=.000225 of either edge cost ≤2A·1720t² by integrating the slope bound from the endpoints. Replacing g by h costs ≤1/9999. Hence the oriented overlap exceeds .63. The NIC2 binomial union bound at m=42000 uses the sharpened central factor 1/√(3m+1): induct from zero by multiplying by (2m+1)/(2m+2), whose square is ≤(3m+1)/(3m+4). With z=.0063 the probability of either sign error is below .085197.

For the thermal cost the exterior truncation costs at most .0051 by [IAC3](../phase-475-intensity-cut/FINAL-MEMO.md) with omitted norm ≤.02. Inside, ‖u−v‖₁≤D+2Ar+8At by the flat deficit, the four nominal triangular ramp deficits and worst sign flips at four edges. The kernel is bounded by 5 log 2 <3.5 by direct integration (exp(.7)>2 by the cubic Taylor sum). Also ‖u‖₁+‖v‖₁≤2√.06<.49. Bilinearity therefore bounds the cost difference by 3.5·.49 times the L¹ error inside, plus the exterior term. Including .010 for the NIC2 nominal evaluation yields error below .038037. Return .134 for equal estimated signs and .040 otherwise.

The [check](checks/scan.py) uses exponential series lower bounds and e<2.72 (sum through order six and bound the remainder by 8/(7·7!)). The [receipt](experiments/scan.txt) gives outward millionths for unsafe acceptance, nominal abstention, deterministic absolute error, sign risk, total false-output risk and nominal combined failure respectively. The false-output probability P(return and error >.04) is below .087358 uniformly. At nominal intensity P(abstain or error >.04) is below .087029. Both nominal signs meet the shape caps. Thus even treating abstention as failure there, this separates from the intensity-only worst risk ≥.5 on that pair. The safety bound is unconditional and gives no uniform conditional guarantee given acceptance.

## CSC3 · NO-GO · Uniform availability

Translate the whole nominal pair to a disjoint interval inside the unit window (there is space on at least one side). Peak, normalization and slew persist, while every sample now forces abstention. Thus uniform availability fails for this rule even though translation preserves J. The peak and slew are assumed design limits, and one ideal direct sample per trial, coherent reference and balanced detection still require a hardware model. Neither the ICT certification lower bound nor any unrestricted minimax question is overturned.

## OPEN

Can sample-dependent localization restore availability on a continuous translation family without reusing a selected scan as independent validation?
