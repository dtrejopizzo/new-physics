# CLOSED · Memory need only be relatively protected

## Record check

[796](../phase-796-matched-memory/FINAL-MEMO.md) MME1–4 assumes a lossless memory. Unlike the ensemble process of [658](../phase-658-memory-reset-law/FINAL-MEMO.md), here the stored fermion itself can disappear. Retain [794](../phase-794-finite-survivor-risk/FINAL-MEMO.md) FSR2–4 for finite statistics. [Search limits](bibliography/README.md), [check](checks/lifetime.py), [receipt](experiments/lifetime.txt). The memory intervals and pooled survival refinement were selected during analysis. No device or priority claim.

## FSL1 · PROVED · Shared decay and relative capture

Assume MME1's eight exposed and eight initially empty storage modes, fixed number-preserving controls and independent Markov vacuum losses. Add uniform memory removal rate μ≥0 throughout transfer and holding. The exposed rate is γ>0. There is no separate phase noise. Both receivers have the same exposure T, hopping norm G and slew S with zero initial hopping. Write η=exp(−γT).

For μ≥γ put p=η. Otherwise let δ=γ−μ, r=min(1,G/δ,S/δ²), and set

    p = exp(−μT) min(1,exp(−δT)+r²).

With ideal downstream access, known rates, MME2's internal gate resources and the same LPM1 nonparametric experiment, the minimax order is

    min(1,(Nb)^(−2β/(2β+1))+1/(Nb h²)),

where b=p⁴ for passive dynamics and b=p for interacting dynamics. The constants are uniform through equal lifetimes. At μ=γ the value is exactly η for the population survival fraction whatever the program. The displayed rate is still only up to constants.

Indeed expected populations X,Y obey X'=−γX−j and Y'=−μY+j with |j|≤2g√(XY) by the MME1 current bound. If μ≥γ, total population is at most its initial value times η and leaving storage idle attains that fraction. Otherwise multiply both population variables and the current by exp(μt). The resulting system has the MME1 flux inequality with exposed rate δ and no storage loss. This bounds retained fraction by

    exp(−μT) min(1,exp(−δT)+min(2G/δ,4S/δ²)²) ≤ 16p.

The rescaling is a population argument. It does not commute a loss channel past an arbitrary interaction. MME2's passive contraction and interacting vacuum simulations now give the corresponding lower risk bounds.

For attainment ignore storage if μ≥γ or δT<1 (then η≥p/exp(1)). Otherwise, for the passive transfer after any initial processing, the single-particle amplitude generator splits into −μI/2 and the residual exposed damping −δP_E/2 plus hopping. The scalar commutes with this linear propagator. The MME2 triangular pulse of length 1/(2δ) and peak δr/8 therefore gives at least exp(−μT)r²/4096 stored survival when used from time zero, counting the hold. The better of storage and direct survival attains order p.

For the interacting arm perform the two LDC2 gates at peak 40γ in the exposed space only. Their duration D<.08/γ leaves time for the triangle because δ≤γ and δT≥1. Earlier signed contrast includes exp(−γD) and the stopped sine factors bounded away from zero. Subsequent transfer and holding multiply the vote by at least exp(−μ(T−D))r²/4096. This gives order p on choosing the better route. When relying on direct exposure only, use the same conversion if γT≥1 and the passive readout otherwise. Second moment of the vote is O(p) by the population bound. The quadrature and chain argument of MME2 applies. In particular a fixed positive μ eventually precludes constant survival as T grows even for fast capture.

## FSL2 · CONDITIONAL · Finite common receiver

Retain the MME3 operating box, including γ in [1,1.01], T=8, four electrons per attempted pair, eight modes in each space, the same reset, mask and angle assumptions, common hopping cap ρ=.105 and block slew cap 5.25. Now allow unknown stationary μ in [0,.10] in the same inverse time units. The protocol never uses μ or γ. Both candidates use the MME3 pair gates at peak 40, followed by the same six-unit trapezoid with ramp time .02. Exposure continues until T. Read only the stored outputs. Use 10000 equal-setting pilots per candidate followed by eight bins of 5000 trials per quadrature. These are the 100000 attempts of MME4, including selection.

For a memory-rate cell [a,b] write l=1−b and h=1.01−a. For the residual exposed rate δ in [l,h], the constant square pulse of length L=6 gives stored amplitude

    y(δ) = ρL exp(−δL/4) sum_{j≥0} v^j/(2j+1)!,
    v = ((δ/4)²−ρ²)L².

Indeed the residual real equations x'=−δx/2−ρy and y'=ρx with x(0)=1,y(0)=0 give y''+(δ/2)y'+ρ²y=0. Removing the first derivative gives the displayed series. Bounds use opposite endpoints for the exponential and the positive series. Duhamel's identity between two contractive propagators bounds the trapezoid correction by the integrated amplitude difference ρ·.02. Denote the resulting positive amplitude bounds by y_l,y_h.

The actual stored one-electron fraction for either program is

    s=exp(−μT−δD) y_trapezoid²,
    exp(−bT−hD) y_l² ≤ s ≤ exp(−aT) y_h².

Here the pre-transfer independent slot survival is exp(−γD), while the scalar attenuation acts over T−D. The post-gate passive transfer thins all occupied slots identically and independently, so the stopped vote calculation and conditional variances used by MME4 remain valid. For passive competitors the uniform simulator uses p_cap ≤ exp(−8)+exp(−aT)4ρ²/l² from FSL1, allowing any later measurements. This is a bound on the optimal passive arm, not merely on that trapezoid.

The check encloses negative exponentials by reciprocal Taylor sums and a geometric remainder, and the positive series through j=9 with the remaining ratio bounded by v/(22·23). It propagates the survival interval through FSR3, partitioning the possible worse gain into 100 intervals. The header's percent units denote hundredths of the reference inverse time unit, not a per-trial death probability. For μ≤.10 all stored fractions lie within [.016,.038]. The pooled refinement subdivides this range into cells of width .001. These are proof partitions only, requiring no oracle parameter or extra trials.

| Memory rate | Passive risk above | Selected risk below |
|---|---:|---:|
| [0,.01] | .666594 | .419783 |
| [.04,.05] | .775452 | .532492 |
| [.09,.10] | .823083 | .664500 |

The last upper bound uses the pooled refinement. For each of the first seven cells through .07 the direct paired bounds give gap above .18. For [.07,.10] the passive bound is at least .810328 and the pooled upper bound is .664500. Thus at each common memory rate in the certified range the gap exceeds .145828. This comparison is between worst-case expected integrated squared chord risks, not confidence or single-shot success. The same procedure works throughout. Even the smallest passive lower bound across all cells exceeds the pooled upper bound. Cells beyond .10 in the receipt are exploratory and their loose direct bounds do not prove a reversal.

For μ=.10 the survival over eight units of a particle stored at the outset would be exp(−.8), about .449. The memory is initially empty in the protocol. No physical unit of time, measured decay constant, thermal background or independent lifetime validation is claimed. Next distinguish survival from phase retention by adding memory dephasing during transfer and storage.
