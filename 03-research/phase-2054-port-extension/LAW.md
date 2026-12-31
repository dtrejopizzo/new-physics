# Shared delay support with auxiliary capture clocks
## Record check
[Design](DESIGN.md), [screen](bibliography/), [two-port theorem](../phase-2048-global-support/LAW.md), [coordinates](../phase-2024-passive-delay/LAW.md), [budget](../phase-2053-matched-budget/LAW.md). The residual construction, clock interval and equality test were selected during analysis. Priority open.

## PE2054A · PROVED · Scope
Permit the IS2049 passive signal network to feed any finite number of distinct counted ports with identical independent background, at clock centers from {0,1,h₁,h₂}, where each additional center lies in [.25,.75]. Repetition and unused outputs are allowed. Thus two auxiliary ports can be reassigned to separate intermediate gates while the original clocks remain at the endpoints. At any phase in [−.8,.8], either derivative sign σ and p=.017, the sharp maximum of Σ(σv_j−pt_j) is still λ of GS2048A with the usual sign reflection. The number and distribution of delays remain arbitrary. This does not yet cover four unrestricted clocks.

## PE2054B · PROVED · Common feature bound
Use GS2048B and conjugate if necessary so h in its matrix is positive. Write a=√(.5+d), b=√(.5−d), u=(a,−ib), X the swap. The normalized matrix is dominated by
    H₀ = 2uu*−I−rX
since removing the negative trace increases the lower eigenvalue of the part before subtracting rX to −1. More explicitly that part has eigenvalues 1 and (x+y)/λ−1. Here −.27≤d≤.225 and 0≤r≤.25 by H. It suffices to prove the bound at r=0,.25, holding u fixed, by affine interpolation.
Write w(s)=(α,β) at distance s. For each clock j choose a majorizer F_j F_j* ≥ H₀. Suppose the scalars w(|x−h_j|)ᵀ F_j are contractions of one common vector Z(x) of norm ≤1 by fixed rows of norm ≤1. Then the sum of scores divided by λ is ≤1. Indeed apply each physical recombiner row to the vector-valued input ψ(x)Z(x) before applying the corresponding fixed contraction. Depending on the row convention conjugate all factors together. Bessel bounds the sum of squared output norms by the integral of ‖Z‖² under the splitter probability. This works for continuous arms and repeated clocks.

## PE2054C · PROVED · Endpoint interpolation
Take f=(I−rX)u, entries f₀,f₁. Then ff*≥H₀ by the kernel and trace test of GS2048B. Write
    G(x)=(w(x)ᵀf,w(1−x)ᵀf), C=I−rX, L(x)=1−G* C⁻¹G.
The first two coordinates of Z are C⁻¹ᐟ²G. Rows of C¹ᐟ² recover the endpoint functions with unit norm. At x=0,1 the slack L vanishes.
For an additional clock H let V=H₀(1,−it)ᵀ, n=(1,−it)*H₀(1,−it)ᵀ (column convention), with t real as in H. When n>0, VV*/n dominates H₀: the difference kills the test vector and has positive trace. Set z(x)=w(|H−x|)ᵀV. Choose complex c₁,c₂ so cG=z at both endpoints. Explicitly
    c₁±c₂=(z(0)±z(1))/(f₀±f₁).
Denominators have magnitudes 1∓r. Hence c C c* equals |z(0)+z(1)|²/(2(1−r))+|z(0)−z(1)|²/(2(1+r)). Write S=n−c C c*. For each additional center append to Z one coordinate (z−cG)/√S. The row with first block c C¹ᐟ²/√n and private coefficient √(S/n) recovers z/√n with unit norm. Thus it suffices to check
    S>0,    2|z−cG|² < L S   for 0<x<1.
With two such centers the squared norms fit strictly within the slack. The residuals vanish at the endpoints.

## PE2054D · NUMERICAL · Pulse coordinates with derivative bounds
[Control](checks/control.py), [output](experiments/control.txt). With q=s² and D=q(1−q), write α=1−q−A(q)D, β=q+B(q)D. The certified bounds are .053≤A≤.055, .055≤B≤.057 and both derivatives have absolute value below .002.
To reproduce, use the moments of IS2049H. Changing the second basis component from 7t²−1 to t² preserves the coordinates. For j≥2 take the cosine-series coefficient of q^j in α, or its negative in β, and multiply by 1+…+q^(j−2). Summation yields A or B by endpoint interpolation. The code uses j=2 through 7. Each integral entry has error below 10⁻¹¹ by the displayed cosine tails and integration against 1−t². Exact entries have magnitude ≤4 by the integral representation. Each two-product determinant has error below 2·10⁻¹⁰, denominator magnitude above .05, numerator magnitude ≤32. For j≥2 division by (2j)! then gives coefficient error below 10⁻⁷ by these crude bounds; more sharply the ratio without factorial for j=2,…,7 has magnitude below 2 by the computed coefficients (checked in code), giving error below 10⁻⁹ after division. The tail including derivative weights is bounded by twice 640·8²/16! by successive ratios. Combined error below 10⁻⁶ is included.

## PE2054E · NUMERICAL · Strict residual certificate
Reflect clocks about .5 to take H in [.25,.5]. Test both x and 1−x with x in [0,.5]. For deviations of G(x) from (f₀,f₁) divided by x use the D formulas, e.g. (α(x)−1)/x=−x−A(x²)x(1−x²). Calling these two complex deviations s,p, evaluate
    L/x = −2 Re(u*(s,p)ᵀ)−x (s,p)* C⁻¹(s,p)ᵀ.
For the middle response use q₀=H², q=(H−x)². The α difference divided by x is (2H−x) times
    1+A(q)(1−q−q₀)+J q₀(1−q₀)
with |J|≤.002 by D. Use the analogous negative expression for β. Reflection interchanges c₁,c₂ and replaces H by 1−H. Check L/x>0 and (L/x)S>2x|(z−cG)/x|² including continuous endpoint bounds. Subdivide d,H and x by closed bisection. On a d bin [l,u]/10000 use t=max(150,420−floor((l+u)/20))/1000. The two r endpoints pass on 1362 and 1629 parameter boxes respectively. A trial extension to H=.10 failed this choice of t near d=−.27. That does not prove a physical violation.

## PE2054F · PROVED · Equality requires endpoint capture
Equality forces splitter mass entirely at delays 0,1 by strict interior slack. At these delays every intermediate port has zero signal response in an optimizer. Indeed its private feature coordinate vanishes and the first-block contraction has norm strictly less than one since S>0. Equality in Bessel and the row contractions forces its vector output to vanish. The endpoint feature vectors are independent because f₀±f₁ are nonzero, so both arm coefficients vanish. For intermediate r equality is required at both extreme r values by interpolation.
Group remaining effective columns by clock. In global delay order their outer products sum to at most diag(p₀,1−p₀) for first delay probability p₀. In local clock order each column must be proportional to u: at r=0 use H₀≤I with equality only on u and the trace bound one. At r=.25 the same argument uses H₀≤I−rX, invariant under swapping the two coordinates and positive definite. Equality forces the global sum to equal the diagonal budget. The opposite imaginary cross terms of u and Xu then force equal total weights 1/2 at each clock, hence p₀=1/2. The balanced two-port construction attains this value.

## PE2054G · PROVED · What equality says about counts
Within each clock group choose a unitary concentrating its proportional rows into one bright output. The remaining modes have only scalar thermal background. The original counts can be simulated from the two bright occupations and the same number of additional independent background bits by randomly permuting each bright label into the group according to the squared normalized row amplitudes. Indeed the gauge-invariant covariance is bI+ww* and its count law is affine in each |w_j|² with no mixed excess products: expanding each occupation moment as a principal determinant leaves only constant and rank-one terms. Inclusion-exclusion gives every cell. This proves the permutation representation, including the joint record across groups. Background bits are not free when b is unknown.
Linear equality alone cannot determine Fisher information. Splitting a bright label uniformly across two ports with a thermal partner preserves the summed score. Even with known b it loses strict information when the bright mean has nonzero derivative and both means are interior. The two possible original single counts have different scores and become indistinguishable, giving strictly positive conditional score variance.

## PE2054H · OPEN · Risk
The common support controls a sum, whereas four-bit information depends on every cell. Off-face receivers and arbitrary clock placement remain to be bounded before transferring MB2053. Independent priority is open.
