# Four threshold ports suffice without a particle-number cutoff
## Record check
[Design](DESIGN.md), [screen](bibliography/), [DC2290](../phase-2290-destructive-counting/LAW.md), [CE2289E](../phase-2289-charge-envelope/LAW.md). Factor constants are sufficient choices selected analytically before any observed data. No priority claim.

## BS2291A · CONDITIONAL · Terminal apparatus
Retain DC2290A's calibrated uniform independent survival η or uncalibrated setting-independent Gaussian-mixture output null. Write q=η² for the calibrated pair survival and for the alternative design sensitivity respectively. Each trial privately chooses Y⊗X, −X⊗Y or −Z⊗Z uniformly and independently of the incoming state. Analyze each rail along its indicated spin axis. Each of the four output ports reports only empty or nonempty, after loss. Include the indicated minus sign in the spin product. This assumes independent addressing of the two ports within a rail, no cross-talk, no dark clicks and loss before the threshold map. Orbitals are never resolved. A fresh choice is required even on empty slots.
Let D indicate both ports clicking in at least one rail. Let V indicate no click anywhere. Define Z=+1 or −2 for correct or incorrect signed product when exactly one port clicks in each rail, zero otherwise. All of these are functions of the four bits. The latent counts below are proof variables only. Use the DC2290 Bell-pair benchmark with independent trials. The question is separation from the full specified Gaussian mixture null, not a device-independent Bell test.

## BS2291B · PROVED · Sharp saturation diagnostic
Let H indicate that at least one rail contains at least two survivors, before spin sorting. In every fixed surviving charge sector with H=1,
    Pr(D=1 | sector) ≥ 1/3.
Choose a rail with at least two and use its antisymmetric first-quantized representation including orbital slots. In the spin measurement of all slots, disagreement of the first two implies a double click. This is an event inclusion in the ordered tensor representation. The physical event is permutation invariant. Partial trace those two spins against all remaining degrees of freedom. Their disagreement probability averaged over the three directions equals the expectation of
    (3I−X⊗X−Y⊗Y−Z⊗Z)/6 = (2I−Swap)/3 ≥ I/3.
The identity follows by direct action on the four spin basis vectors. Each rail sees all three axes, even though their choices across rails are linked. No independence of the spins, or of D from the signed product, is assumed. The charge measurement commutes with the rotations and final effects, and its distribution is independent of the setting. Two equal spins in orthogonal orbitals on one rail with the other empty attain 1/3. Thus Pr(H)≤3 E D and Pr(H and not D)≤2 E D. Both hold conditional on the past. The proof also applies separately to any union of high charge sectors by retaining the same indicator on both sides.

## BS2291C · PROVED · Calibrated factor
Let Z₁₁ denote the number-resolved score of DC2290B, zero outside detected charge 11. On a common refinement Z−Z₁₁≤1_{H and not D}. DC2290C gives E[Z₁₁−2H]≤q/2 by binomial thinning of arbitrary input charges. Consequently
    E[Z−8D] ≤ q/2.
The nonnegative factor L_c=(1+(Z−8D)/10)/(1+q/20) therefore has conditional null mean at most one. It stays positive even for double clicks. No claim of optimal penalty eight is made.

## BS2291D · PROVED · Uncalibrated factor
Write p_ij for the latent post-loss charge probabilities. DC2290B and B imply
    E Z ≤ 2 E D + p_20+p_02+2√(p_00 p_22).
For any 0<t≤1/10 set u=9/10−2t and w=3t²/u. The pointwise factor is
    L_u=1+tZ−(9/10)D−w V.
Indeed 2t√(p_00 p_22)≤w p_00+(u/3)p_22, and t≤u/3. The contributions involving 20,02,22 together are bounded by (u/3)Pr(H)≤u E D. Since V is exactly post-loss vacuum, the conditional null mean is ≤1. The factor is at least 1/10. There is no hidden discrimination of 22 from other double clicks.

## BS2291E · PROVED · Sharp efficiency powers
Reject at product ≥1/δ, using one preselected rule. Conditional mean control implies false rejection ≤δ by iterated conditioning and Markov, also with stopping at first crossing. For the uncalibrated design choose t=q/10 before observation. Null validity does not depend on the actual efficiency. For power assume actual survival η per particle as specified in A. No double or wrong clicks occur for the ideal alternative. With probability ≥1−exp(−Nq/32) the number of 11 records is at least 3Nq/4 by DC2290D. On that event the log products are at least N times
    B_c(q) = (3q/4)(1/10−1/200)−q/20 = 17q/800,
    B_u(q) = (3q/4)(t−t²/2)−w/(1−w).
These follow by integrating the reciprocal function to bound log(1+t), log(1+q/20) and log(1−w). For q≤1, w≤3q²/70 so B_u(q)≥q²(57/800−3/67)>q²/40. Thus the sufficient sample orders at small η are η^(−2) log(1/δ) and η^(−4) log(1/δ). The [DC2290E lower comparisons](../phase-2290-destructive-counting/LAW.md) were proved for strictly more informative number records. Thresholding those records reproduces any allowed adaptive binary protocol. Hence the same lower powers hold here for 0<δ≤1/4. This is a benchmark sample complexity, not a uniform distance guarantee for all alternatives.

## BS2291F · NUMERICAL · Finite designs
For N=100000 and δ=1/2000, [rational controls](checks/control.py) verify both N B(q) and Nq/32 exceed log(2000) for calibrated η=13/200 and separately uncalibrated design and actual η=21/100. Thus each ideal design bounds each error by 0.05%. The examples are sufficient, not minimum efficiencies. They are separate allocations without a multiple-testing claim. The unknown device still needs the specified setting-independent output null.

## BS2291G · NO-GO · Scope of the diagnostic
Fixing the axis before the source is chosen permits a determinant of two orthogonal orbitals polarized along it, giving no double click with perfect detection. More generally a source that knows both settings can send a product with exactly the desired sign and fair local marginals on each trial. Uniform choice independent of the source is essential. No result here covers a single unsorted click per rail. The two opposite spin outputs must remain distinguishable.

## BS2291H · OPEN · Practical boundary
The positive factors allow bounded contamination, but their stated finite examples assume ideal spin sorting. The [dark-count extension](DARK.md) handles known independent false clicks. Next price independent calibration when the false-click probability is unknown. Priority, hardware validation and the four-pillar program remain open.
