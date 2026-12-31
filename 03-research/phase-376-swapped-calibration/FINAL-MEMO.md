# CLOSED · Calibration inside the exposure budget

## Record check

[375-1](../phase-375-quiet-port/FINAL-MEMO.md) reopens for unequal responses. [Search](bibliography/). Priority OPEN. The numerical envelope is a model assumption, not measured device data. [Checks](checks/) use the HYA1 lower bound at the QPT3 constants.

## SWC1 · PROVED · Exposure model and a positive-energy calibration pair

Use the QPT1 source. Before the random settings are drawn, fix a sequence of 100000 nuisance values. Input channels can have different thermal frequencies within QPT2, varying with exposure. Conditional on this sequence the copies are independent. Each physical detector l=1,2 has click expectation d_il+g_il x on true occupation probability x in the selected h port at exposure i. Assume 0≤g_il≤.955, 0≤d_il≤1−g_il. For the arm averages d_i,g_i assume only population means

    mean d_i ≤ .0002,       mean g_i ≥ .90.

A fixed .955 capture into empty memory followed by imperfect classical reporting realizes the subset where d_il+g_il/.955≤1. The bound uses only the stated affine responses. Responses must apply equally to data and pilots and not depend on the private swap. No detector independence within a shot is used. Arbitrary correlated readout over time is excluded.

Set the calibration orbital to k=P₊h/||P₊h||. Use the same k in each input channel, prepared occupied for bright and vacant for dark with the residual state on its orthogonal complement. This takes the same two incident channel slots per calibration shot. Both ports have true occupation within 10⁻¹¹ of their intended bit, since the squared residual norm is ||P₋h||²<10⁻¹¹ and the preparations are products with the residual. Channel rotations preserve the bit block. The rms frequency of k is at most that of h divided by √(1−10⁻¹¹) by projection. This is a specified calibration source requirement. No tunable classical gain or reference level is learned for free.

## SWC2 · PROVED · Randomized design

Uniformly permute 1000 bright, 1000 dark, 49000 x and 49000 y slots. Use the difference of the two pilot means of the average of the arm clicks, clipped to [.90,.955], as the divisor estimate G. For each axis independently on each data shot exchange the output arms with probability one half after the balanced Pauli rotation. Let σ=+1 for no swap and −1 otherwise. Report Z=σ(click₁−click₂)/2, averaged separately for each axis and divided by .005 G.

Indeed the two input background occupations B_i1,B_i2 are individually bounded by b=.00299209 from QPT2. The rotation has equal squared amplitudes so the common baseline is q_i=(B_i1+B_i2)/2+p/2. True output means are q_i±σpθ_j. Averaging over the swap gives

    E Z = g_i p θ_j,     E Z² ≤ (d_i+g_i q_i)/2

since the squared difference of two bits is at most their sum. This removes differential offsets and first-order gain asymmetry without assuming they stay constant between successive shots.

## SWC3 · PROVED · Uniform risk over precommitted drift

For a uniform sample of n indices from a fixed population with independent outcomes in [0,1] and possibly distinct means, the sample mean has variance ≤1/(4n). Each draw has variance at most one quarter and two distinct draws have covariance minus the population variance of their means divided by N−1, by direct summation. This includes deterministic g_i. Let ḡ denote the population mean and ḡ_j the realized axis-group mean. Triangle inequality in L² and clipping toward an interval containing ḡ give

    ||G−ḡ||₂ ≤ 2·.01582+2·10⁻¹¹,      ||ḡ_j−ḡ||₂ ≤ .00226.

No independence of the groups is needed. The QPT1 bounds give |p/.005−1|<.000101. Condition on allocation and pilot outcomes. The squared error decomposes into variance and squared conditional bias. Using G≥.90, summing the second moments from SWC2 over both groups and averaging over allocation bounds the variance contribution by

    [.0002+.955(b+p_max/2)] / [49000(.005·.90)²].

For each axis the conditional bias equals θ_j[(p/.005)ḡ_j−G]/G. Total mean squared bias is at most

    .35² [2·.01582+2·10⁻¹¹+.00226+.000101]²/.90².

The sum is below .0057 and below .66 times the QPT3 hybrid lower bound even when the comparator gets all 100000 signal copies with ideal readout and the radius oracle. This is a uniform upper bound, not a reconstruction of the unknown nuisance trajectory. The two pilot budgets estimate response contrast, not a certification that the population inequalities hold.

## SWC4 · NO-GO · Revealed swap

If detector offsets can depend on the actual post-rotation occupations, the private randomization condition matters. For a concrete setting-dependent rival, fix identical sharp backgrounds and two parameters θ=±(.01,0). Set both slopes to .90. On x data shots choose offsets in the two arms .0001 ∓ σ .90 p θ_x respectively, and elsewhere .0001. They stay nonnegative, preserve the population conditions and give exactly zero mean for the signed contrast under both labels. This defeats the stated estimator's first-moment identification outside the model. It does not establish equality of full click laws.

## OPEN

Realize the required replacement orbitals at nonzero temperature, certify detector and source tolerances independently and examine setting dependence. The hybrid comparator remains that of HYA1. No universal phase-space or device claim is made.
