# Infinite-dimensional midpoint bound and attainment
## Record check
[Screen](bibliography/), [exterior quotient](../phase-2832-exterior-relaxation/LAW.md), [partner update](../phase-2831-loss-planes/LAW.md), [profiles](../phase-2812-tail-design/LAW.md), [ideal terminal metric](../phase-2804-lorentzian-bank/LAW.md). Reopen 2832-7. The dual certificate has finite support but its residual is bounded on the entire space. Exploratory sizes 40 and 48 and the residual cutoffs were chosen after inspection. A preliminary lower-witness check incorrectly demanded signal amplitude above .1. Only positivity after rounding is needed, verified above .01.

## SC2833A · CONDITIONAL · Model
Keep the ideal Lorentzian derivative metric of EX2832 at carrier ω=11.8, sharp sea, centered coherence y=0, and independent .8 intensity transmission. Drop all polynomial restrictions. Use the real Hilbert space of complex H¹₀(0,1) profiles satisfying f(1−t)=conjugate(f(t)) in the physical time basis. A pair means a real two-plane, permitting complex output rotations afterwards. The ideal row profile, after both design and physical transmission factors, is .8 times each H-orthonormal column. Here

    H(f)=.8[λ²||f||²+||f'+iωf||²]/D,
    λ=245/16, D=(147/8)(49/4).

This follows from LB2804C by using the .8 design intensity before independent loss. The metric is for the continuum bank and the ideal aperture response. It does not assume every finite bank obeys this metric. Use the same midpoint form M and signal overlaps W as LP2831B. Real symmetry makes all these forms real. For any two-plane, orthonormalization in H saturates the available ideal row budget. Any weaker terminal contraction in the same span is obtainable by passive postprocessing with vacuum. The information considered is quantum Fisher information per incident trial for y, not a calibrated risk.

## SC2833B · PROVED · Existence
For H-orthonormal columns let t be the trace of compressed M. Since H≥.83 times the L² metric and M≤.64 times it, M≤.8H. EX2832B–C give information r/(1+r/2) with r=N²/Q, Q≥.2t and N²≤4 det M≤t². The signal N is .64 times the overlap determinant. The construction below gives a strictly positive supremum.

Take a maximizing sequence of ordered H-orthonormal pairs. Pass to a subsequence weakly converging in H and strongly in L². Indeed H bounds the derivative and the zero traces give uniform boundedness and a common square-root modulus of continuity by Cauchy. The limiting H Gram is ≤I by weak lower semicontinuity applied to every combination. The midpoint and signal compressions converge by L² continuity. If t tends to zero the information vanishes. If the columns lose rank with t positive then N tends to zero, again impossible. Thus the limit pair is independent. Its response with the original scaling attains the limiting value since Q stays positive in the original output coordinates. Orthonormalizing the pair in H can only increase information: the previous output is a contraction of the normalized one with vacuum completion. Hence a maximizing plane exists. Neither uniqueness nor a closed form follows.

## SC2833C · PROVED · Dual bound
Write e_j=(−i)^j P_j(2t−1) and b_j=e_j+e_{j+2}. These functions vanish at both ends. Their derivatives are −2(2j+3)(−i)^j P_{j+1}, a complete orthogonal system for derivatives in this symmetry class: zero mean removes the constant polynomial and reflection fixes the coefficient phases. Thus in these coordinates derivative energy is diagonal with D_j=4(2j+3). Completing the square in H gives H≥α diag(D_j), α=.0022, since .8λ²/[D(λ²+ω²)]>α.

Use skew arrays indexed once by i>j with the Euclidean pairing on those entries. On z=x∧y the signal array N has entries .64 times the two-row overlap minors. Write

    LZ=M Z (H−M)+(H−M) Z M.

Then 〈z,Lz〉=Q by expansion. This form is positive on all skew arrays by positivity of M and H−M, first on finite arrays by the tensor product and then by continuity in the derivative norm. For any finite dual array Z put C=〈Z,LZ〉 and ε=||N−LZ|| weighted by 1/√(D_i D_j) in each coordinate, divided by α. H-orthonormality implies Σ D_i D_j z_ij²≤α⁻² by the derivative Gram determinant. Cauchy gives |N(z)|≤√(CQ)+ε. Since r≤25Q, every positive r satisfies

    √r ≤ [√C + √(C+20ε)]/2.

This step does not invert a compact operator or assume a gap.

## SC2833D · NUMERICAL · Finite residual
The [certificate](checks/control.py) uses binary64 Jacobi vectors only to propose an antisymmetric 48 by 48 array, rounding it to a grid of 10⁻²⁰. It verifies skew symmetry and entrywise absolute sum below 21. All bounds use integers or fractions with upward square roots. In the first 288 indices use the TD2812 degree-70 source approximants (error below 10⁻¹⁹ per orbital), truncating matrix entries at 10⁻²⁰. The signed sea entries use the same π approximation as EX2832D. Because ||b_j||≤2 and overlaps are below 2, errors in H,M,N entries are below 10⁻¹⁷. With matrix entries below 10 and the checked array sum, expanding the two products gives residual entry error below 10⁻¹⁴ and dual cost error below 10⁻¹². The weighted finite norm adds 288·10⁻¹⁴ before division by α.

For the infinite tail use the same polynomial replacement globally. Its L² error contributes below 10⁻¹² to the derivative-weighted residual before division by α: in derivative-normalized coordinates the synthesis into L² has norm ≤1 by integrating from zero, so overlap operator error is below 2·10⁻¹⁹, M and signal errors below 10⁻¹⁷. In these coordinates ||H||≤2 by the triangle inequality and ||M||≤1. The rescaled dual has norm at most 21 max_{j<48} D_j<9000. Expanding L gives error below 10⁻¹² including the signal. The finite block above already covers its own approximation error. The separate tail allowance is included in the replay.

## SC2833E · PROVED · Infinite residual
For i≥K=288 and j<48, H_ij and the polynomial signal overlap at i vanish. The exact sea between b_i,b_j vanishes at equal parity. Otherwise it is up to sign the mixed difference of 1/[π(x−y)] at x=i(i+1), y=j(j+1), advancing each index by two. The rectangular integral of the absolute mixed derivative gives

    |M_ij| ≤ .64·2(4i+6)(4j+6)/[π(i²−49·50)³] ≤ 400/i⁵.

Put T=400²/[80(K−1)¹⁰], bounding Σ_{i≥K}(400/i⁵)²/D_i by integral comparison. For the high-low block of LZ use M Z (H−2M) since the high H rows vanish against Z. Let P=Z(H−2M) on columns j<K. Its contribution is at most √T times the weighted Euclidean norm of the column absolute sums of P, weights 1/√D_j. The replay adds 10⁻¹⁰ there for entry rounding by the array sum bound. For the high-high block use −2M Z M, costing at most 2T times the absolute sum of Z. This covers all omitted indices, including arbitrarily rapid oscillations.

## SC2833F · NUMERICAL · Continuum bracket
The [output](experiments/control.txt) gives C<.033732052. Substitution in C and conversion to information give an upper bound .03318174. For the lower witness start with H inverse applied to the first overlap column in the same 48 directions. Use fifteen LP2831B updates and take one more partner. Round coordinates to 10⁻¹². The replay verifies the compressed H determinant above .99, total coefficient absolute sum below 100 and compressed entries below 2. Thus 10⁻¹¹ signal and 10⁻¹⁰ denominator pads suffice by the entry bounds in D. The quotient is basis invariant. Its information exceeds .03304286, strictly over 99.5 percent of the continuum maximum. This lower witness needs only zero values at the endpoints. Its slopes need not vanish.

## SC2833G · OPEN · Transfer
The 28-coordinate ideal ceiling .032096 fails on the larger space. The finite-bank estimate EX2832F used endpoint derivatives and a uniform bound on second derivatives unavailable on the H¹ unit ball. A finite-bank claim requires a separate transfer argument. Next test whether small exterior leakage forces an approximate derivative budget on arbitrary finite-bank rows via the inverse Volterra equation, without imposing polynomial endpoint jets.
