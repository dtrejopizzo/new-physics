# Finite exclusion across the full deterministic band

## Record check

[737-2](BAND.md) reopens with two independent signs, orthogonal loss components and a different mixed estimator. See [search limits](bibliography/README.md). Design, signs, center radii and support widths are post-exploration. Preliminary floating point grid proposals produced matrix warnings and a singular design. No floating point score enters the proof. The [standalone check](checks/four.py) takes the displayed decimal candidates as inputs, with [receipt](experiments/four.txt). Priority OPEN.

## FBR4 · PROVED · Mixed affine receiver

Use the FBR1 experiment with 100000 independent rested trials, known transfer and common stationary unknown gain and offset. The disk remains continuous. For each row form the click fraction. Multiply it by the two indicated weights, sum and add (.257853,−.261830), then project onto the unit disk.

| Pulse index from zero | Detuning | Trials | First | Second |
|---|---:|---:|---:|---:|
|2|−10|28630|−35.04123|−1.46730|
|2|3.25|34030|45.38603|32.60461|
|2|8.25|29380|44.31678|−37.18047|
|0|10|7960|−29.94925|−10.43056|

Write W for the weight matrix, u for the offset, p for nominal click probabilities and c_i for the nominal second entry of each row. The FDB1 error ε=.000005 changes each mean by ≤3ε. On the disk, before projection, bound squared risk for the random centered estimator plus nominal bias by

    ||Wp+u−z||² + Σ_i ||W_i||² [p_i(1−2c_i)+c_i²+3ε]/n_i,

where W_i is a column. This uses the variance tangent at c_i and independence. The bound is separately convex in disk coordinate, gain and offset. Enclose calibration by its rectangle. Enclose the disk by the hull of ±1.0001(1−t²,2t)/(1+t²) for t=i/128, −128≤i≤128. Angular gaps are at most 2/128 by differentiating twice the arctangent, so the inradius is at least 1.0001(1−1/(2·128²))>1. Only the convex polynomial is evaluated outside the physical disk. Add 3ε times the norm of W's absolute row sums to the maximum root bound by Minkowski, then square. Projection contracts. The result is below .017663.

## FBR5 · PROVED · A four-state prior for a frequency interval

In affine coordinates θ=(d,η,ηz) use uniform independent signs S,T and θ=C+Sv+Tu. For each candidate line (d,x,y,h,k,j,l) in the check let e=(x,y)/||(x,y)|| and set

    C=(.0005,.9495,−l e),  v=(d/10000,.04949,x/10,y/10),  u=(h/10000,0,k/10,j/10).

All four points pass the calibration and disk tests. Decompose squared error along e and its perpendicular. For the first component reveal T, for the second reveal S. Each separate oracle gives a lower bound on the corresponding loss of the original estimator. For a revealed sign the remaining parameters are m±w, where m includes the revealed term. For unit component b the projected half difference is

    Δ = b·(m₁ w_signal − w₁ m_signal)/(m₁²−w₁²),

using index 1 for gain. This accounts for the change of denominator with S.

On an interval of width L use E=ε+L²/32 as in FBR2. For each row a at both endpoints set P=am−E||m[1:]||₁ and H=|aw|+E||w[1:]||₁. Require P≥.0001 and H≤.099P. The maximum q of H²/[P(1−P)] bounds the squared standardized shift throughout by the FBR2 interpolation argument. The failure probability exceeds the click probability by the load cap. Since √(1−x)≥1−.502x for 0≤x≤.01 by squaring, the conditional affinity exceeds or equals 1−.502q. This holds even for arbitrary history-dependent row and frequency choices within the interval. Iterate and apply FDB2. Sum Δ²(1−.502q)^200000 over both components and both revealed signs with factor 1/2. The same four-point prior works for every policy in the interval, including private randomization.

The 56-leaf cover on [7,10] yields risk above .0181. Together with FBR2 this excludes every deterministic fixed frequency in [−10,10]. The additional overlapping cover checks width .04 on a .02 grid above 7. Below 7 extend each FBR2 leaf rightwards by .02, testing again at the lower threshold .0178 with independently chosen pairs. Every prespecified interval of diameter ≤.02 is contained in one such set by its left endpoint, including intervals crossing 7. Thus even the best policy restricted to such an interval has worst risk above .01779.

Arithmetic uses FBR2's 48-digit bounds. In the four-state test all direction normalizers exceed .5, gain denominators exceed .8, P≥.0001 and coefficient magnitudes are below 1000. Rounding below 10⁻³⁵ per bounded expression amplified by 10⁸ for reciprocal sensitivity, 200000 for the power and 10⁵ for aggregation is below 10⁻¹⁶. The upper receipt has slack above 10⁻⁷ and lower conclusions use at least 10⁻⁶ slack from the evaluated minima or acceptance threshold.

## FBR6 · OPEN · Widely randomized initial frequency

A single prior on the entire band is still missing. The maximum over these prior certificates before averaging a private frequency is not a valid lower bound after averaging. Test a mixture of priors with a uniform lower envelope or a different common score. The four states are lower witnesses only. This comparison does not address arbitrary pulse shapes, signal-subspace access, physical switching costs or an interacting advantage.
