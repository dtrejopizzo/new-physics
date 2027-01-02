# Information versus witness cost in the same record
## Record check
[Design](DESIGN.md), [screen](bibliography/), [UP2508](../phase-2508-unoriented-probes/LAW.md), [CT2500C](../phase-2500-coherent-threshold/LAW.md). The decision bit is now also an estimation outcome. Offset magnitude was selected using the available risk margin.

## PF2509A · CONDITIONAL · Two levels of comparison
Retain the four-rail two-species controlled experiment. Let δ be the true species phase difference minus its bypass estimate, held fixed conditional on that estimate. Apply an additional signed angle t to the species correction, keeping t in the record. Draw it independently before the Y correction and without reference to species. Pool species and other command labels for this comparison. In B–D assume the ideal bath 10 component, clean placements, exact operations and 0<z<1, where z is exchange visibility. E separately treats the measured test with UP2508 noise. Use an independent offset from the same distribution for active probes, conditional on the same bypass estimate.

## PF2509B · PROVED · Conditional likelihood and identifiability
By CT2500C the complementary bit has probability
    q_t(δ)=a+z(1−cos(δ−t))/4,    a=(1−z)/2.
At t=0 the law is even in δ. At alignment its derivative vanishes and its regular Fisher information is zero. The bypass signs themselves measure both quadratures of z exp(i(φ₁−φ₂)), so this blindness concerns the additional bit, not the whole record.

For equally likely t=±θ, 0<θ<π/2, write c=cos θ, s=sin θ. Then
    q_{−θ}−q_{+θ}=z s sin δ/2,    1−q_{−θ}−q_{+θ}=z(1+c cos δ)/2.
Their ratio determines δ uniquely on cos δ>−c around zero, since its derivative is s(cos δ+c)/(1+c cos δ)². Then the sum determines z. Thus the calibrated interval with cos δ≥.956 supports joint reconstruction even without using a supplied visibility value. Empirical proportions conditional on each sign give a consistent inverse at interior points by variance decay and continuous inversion. Globally the ratio need not be injective. Dropping the sign restores reflection ambiguity.

## PF2509C · PROVED · Exact local frontier for pooled angular designs
Optimize over any phase-independent probability law of recorded offsets at the local point δ=0. For a realized probability q=q_t(0) in [a,b], b=1/2, the Fisher information for δ is
    F(q)=(q−a)(b−q)/(q(1−q))
        =1−ab/q−(1−a)(1−b)/(1−q).
The numerator follows by squaring z sin(t)/4. Both reciprocal penalties make F strictly concave. At fixed mean excess witness cost C=E q−a, averaging gives at most F(a+C), with equality precisely for constant cosine. For an upper budget C use the smaller of a+C and the maximizer
    q*=√(ab)/(√(ab)+√((1−a)(1−b))),
obtained by setting the derivative to zero. A symmetric pair with this chosen probability also attains the bound with unknown z: the δ score is odd across settings and the z score even, giving zero cross Fisher term. The visibility diagonal is (1+c)²/(16q(1−q)) for the chosen cosine c. The scalar information upper bound remains valid with nuisance because subtracting a score projection cannot increase norm. This is an exact bound for the specified recorded, species-independent offset designs on pooled bits. It is not a bound for the unpooled experiment or for all POVMs.

## PF2509D · PROVED · A local estimator and scale
For c=.997 and z=.975, q=.01323125 and F(q)=9112311/334238311 per accepted bit per squared radian. At alignment and known z a locally unbiased estimator from n accepted signs and bits B is
    −4 Σ sign(t)(B−q)/(n z s).
Its expectation is sin δ by B and its variance at zero is 1/(n F(q)) by independence. The unknown-z functional in C is a local information statement, not a finite-sample risk guarantee for plug-in inversion. At n=1650 the local information exceeds 44 in inverse squared radians. No Fisher claim for an adversarial calibration bias is inferred from this ideal number.

## PF2509E · PROVED · Same budget under imperfect readout
Keep UP2508's entire decision schedule and thresholds with c=.997. Extend its active power margin to the table with both signs sampled whenever the original estimate satisfies cos δ≥.956. The same uniform command argument applies after adjoining the independent sign. The null phase floor is independent of every correction angle. For the alternative, averaging cos(δ−t) gives c cos δ. Thus the CT2500C clean ceiling increases by at most (1−c)/4=.00075, including the same bath allowance. Substitute .0237+.00075 for .0237 in UP2508D before leakage and lift errors. The resulting upper endpoint is below .036 and the null lower endpoint remains above .0577. The individual signs need not obey the pooled bounds. Use all signs together for the decision and retain them separately for inference.

The original 100000 attempts therefore still give false joint claims below .038777 and missed exclusions below .039476 under the respective UP2508 assumptions. In addition, a reported bypass angle with cosine error below .956 at good parameters requires a coordinate sampling deviation covered by the same phase tail 4 exp(−175·.19²), less than .008. By union bound even adding this failure to the false joint claim keeps it below .05. This is an unconditional bound on issuing a false claim or a bad angle on success, not a conditional coverage assertion. No guaranteed positive incremental Fisher information is asserted under the full fault model.

## PF2509F · NO-GO · Missing absolute phase
Shift both species phases by any common angle. The source transformation is implemented by multiplying one marked C orbital per species and rail by that phase. All bypass pair settings preserve total C occupancy across rails, and all signal settings count A separately. In signal records the only coherences connecting different numbers of full C determinants require compensating vacuum/A transitions by the shared twirl. Those are eliminated by the individual A number readout. More explicitly a nonzero initial off-diagonal changes only full determinant labels. Loss on a differing occupied orbital kills that entry. Remaining A differences are diagonal-readout blind, including with independent reporting errors applied after counting. For entries without A transitions, number balance fixes the number of forward minus reverse C changes to zero. The controlled bath is diagonal in input strings. Feedback based on these records cannot recover the missing common angle. This holds for the stated records with other settings independent of the unknown angle. It does not preclude changing the interferometer to mix A and B,C sectors. Even relative phase information in the signed bit can disappear for allowed controls outside power margins, for example a constant randomized output.

## PF2509G · NUMERICAL · Controls
[Checks](checks/control.py) certify the rational local example and re-evaluate the full decision bounds. The phase tail inequality follows also from the exponential routine. No priority or experimental claim.
