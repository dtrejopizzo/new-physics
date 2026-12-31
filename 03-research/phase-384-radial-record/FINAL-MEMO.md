# CLOSED · Pricing the radius instead of granting it

## Record check

[383-1](../phase-383-biased-loss/FINAL-MEMO.md) reopens for hybrid access. [Search](bibliography/). Priority OPEN. Keep the BLC1 budgets, release class, disk and common loss. On each fresh unknown trial, after any previous classical reports, choose between the signal-only POVM of BLC1 and **any** phase-invariant field POVM. Invariance means every effect is unchanged by applying a constant relative phase to the whole second output channel. This includes time or energy count records without interchannel phase mixing and their coincidence processing. The branch returns classical data only. No common quantum storage, coherent reuse of a copy, or independent side samples. The parameter is unchanged throughout.

## RDR1 · PROVED · Exact radial quantum information in the enlarged lossless experiment

Give the invariant branch perfect capture and the VLE1 purification. The actual invariant statistics can be computed by averaging the two input memory modes over the relative phase **before** encoding. Indeed independent real emitters and gauge-invariant baths intertwine that phase with a channel rotation of the output, including after loss. Thus we may first average the input and then grant additional environment modes, undo detector loss as an upper experiment, and allow arbitrary measurements there. No inverse lossy channel is physically required. Attenuation and the partial trace can always be applied to simulate the original statistics.

Writing t=||θ||, the input occupations after this average have probabilities 1/4−t² for equal bits and 1/4+t² for unequal bits by the two-mode determinant. This is a classical mixture of occupation products. It need not itself be Gaussian. For rail i write R_i for its enlarged two-mode output at half input occupation and Δ_i for the output at occupation one minus that at zero. The output after averaging, omitting the parameter-free complement, is exactly

    R₁⊗R₂ − t² Δ₁⊗Δ₂.

The products are of even states. Use the VLE1 two-mode basis in which the one-body matrix has diagonals 1/2 and real cross √(1−l)/2 at release l>0. In sectors 0,2 the entries of R_i are l/4 each and those of Δ_i are −l/2,+l/2. In sector one, R_i has diagonals (2−l)/4 and the original cross, and Δ_i is diag(l/2,−l/2) in the port basis. These follow by subtracting the double-occupation determinant from the one-body block and noting its derivative l/2 for unit input occupation change.

In the eigenbasis of R_i the two single-sector eigenvalues have product l²/16 and sum (2−l)/2. The difference operator is off-diagonal there. Hence Δ_i=2√R_i U_i √R_i where U_i gives opposite signs on the two fixed sectors and interchanges the single-sector eigenvectors. Set R=R₁⊗R₂ and x=4t². The output is √R(I−x U₁⊗U₂)√R. It splits into fixed coordinates and two-cycles of the signed permutation.

For the scalar parameter x a fixed coordinate of central mass p and sign s contributes p/(1−s x) to Fisher information. The opposite signs have equal total mass. A two-cycle of masses p,q has constant trace p+q and off-diagonal ±x√(pq). Its information contribution is 4pq/[(p+q)(1−x²)]. Indeed its normalized Bloch vector has constant longitudinal component (p−q)/(p+q) and transverse component 2x√(pq)/(p+q) up to sign. For a Bloch vector b the symmetric score αI+v·σ solves α+v·b=0 and v+αb=b′, yielding information ||b′||²+(b·b′)²/(1−||b||²). Apply this formula and multiply by the trace. Consequently the exact Fisher trace in the two original coordinates is

    64 t² D/(1−16t⁴),

where D is the sum of fixed masses and of 4pq/(p+q) over two-cycles. This follows by the chain rule and includes t=0. The case of a zero release has zero information since either remaining input bit alone is fair.

## RDR2 · PROVED · A uniform price in drive units

Let r_i=l_i/(2−l_i). The fixed-fixed mass is l₁l₂/4. The fixed-single contribution is this mass times r₂: each first-rail fixed weight multiplies the second-rail harmonic expression 4(l₂²/16)/[(2−l₂)/2]. Similarly single-fixed contributes the fixed mass times r₁. For single-single use 4pq/(p+q)≤2√(pq). Both cycles have √(pq)=l₁l₂/16. Therefore

    D ≤ l₁l₂ (2+r₁+r₂)/4 ≤ (861/2200)(c₁+c₂)/2,

where c_i=−log(1−l_i). To verify the second step, the [check](checks/radial.py) gives l²≤.41c using the 24-term logarithm polynomial divided by l and the VLE2 Bernstein test. If either l≤.9 the bracket factor is ≤(3+9/11)/4. Use the arithmetic mean of the squares. If both exceed .9 then l²/c decreases there: its derivative has the sign of 2c−l/(1−l), negative at .9 (log 10<3) and decreasing. The bound .81/2.29 suffices by the lower log series at .9.

## RDR3 · PROVED · The paid gap survives branch selection

Use z=t²/.35² and the same nodal envelope M_j as BLC2. The check verifies at all eleven nodes

    985 · 64 t² (861/2200)/(1−16t⁴) ≤ M_j.

The left side is convex in z by the geometric series with positive coefficients. Its interpolation is therefore bounded by the same signal envelope. Each branch spends the mean of the two arm costs, with the same pointwise bound on trace per unit cost. Conditional scores add in trace for adaptive classical transcripts. Sum the costs along each path before averaging: the total mean-arm budget is below 985, not twice that amount. The BLC2 prior proof now applies unchanged.

Thus the hybrid minimax risk exceeds .001219 even allowing lossless phase-invariant records on selected fresh trials. The BLC4 assisted upper bound remains below .001203 with its actual common loss and paid calibration. This comparison uses a disk prior to lower bound worst-case risk and does not grant exact radius for free. The restriction to separately invariant records matters. Invariance only under a common rotation of multiple copies would preserve coherences between different copies' relative-number sectors.

## OPEN

Challenge the separation with joint phase-invariant records across trials or with physically asymmetric detector response. Actual timing, counter and peak-rate constraints still need a matched review. No claim of a universal information law or priority follows.
