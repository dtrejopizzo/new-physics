# CLOSED · Instantaneous obstruction and dynamical escape
## Record check
[Screen](bibliography/). Test [1774](../phase-1774-spectral-tolerance/FINAL-MEMO.md) in the physical Hermite basis. The quartic construction and extreme frequency ratio were selected after finding the obstruction. Priority OPEN.

## LO1775A · NO-GO · Instantaneous transfer
Use [1768](../phase-1768-canonical-envelope/) domains, X=a+a†=√2 Q, dimensionless time χt. Consider any local differential expression of order at most two in Q, including variable mass, scalar confinement and linear controls. Require a self-adjoint realization containing all Hermite vectors with the expression acting distributionally there. Its third commutator with X vanishes by Leibniz: each commutation lowers differential order. Interpret powers on the left by pairing against Hermite test vectors, so no domain of an unbounded product is presumed (use smooth compact cutoffs tending to one on the test side after the distributional identity).

Let D be the nominal diagonal drift with levels d_n and spacing increments ≥1, plus any nominal linear drive. Then
    ⟨1|ad_X³(D)|0⟩=6(d₂−2d₁+d₀)≥6.
Indeed expand X³D−3X²DX+3XDX²−DX³ using X|n⟩=√n|n−1⟩+√(n+1)|n+1⟩. The linear term drops out. For the difference E between actual and nominal generators the absolute matrix element is at most
    (√105+3√15+9+√15) ‖E P_3‖ < 36 ‖E P_3‖
for nonzero restricted difference, by the norms of X^k on levels one and zero. Thus ‖E P_14‖>1/6 even allowing a scalar shift. Nominal interaction-picture conjugation preserves this norm. The 10⁻⁶ sufficient instantaneous test fails for the entire class, including arbitrarily weak physical anharmonicity after normalization. This does not bound accumulated error from below.

## LO1775B · PROVED · A local alternative
Use contiguous mixing pulses from [1773 A–B](../phase-1773-chirped-analyzer/FINAL-MEMO.md), T=600, nominal drift RN+N(N−1)/2, R≥10. Replace it and its complex drive by the laboratory expression
    (R−1)N + X⁴/12 − 1/4 + (β+conjugate β)X,
    β=f exp(iφ−i(R+j)t)/√(j+1).
This is a real force, peak and slew at most twice the complex bounds. Take the Friedrichs realization of the undriven expression (closed form domain H¹ intersect D(Q²)). Hermite vectors belong to its operator domain by integration by parts. The force is infinitesimally operator bounded by the form bound on Q² and Cauchy, so the common self-adjoint domain is unchanged. Assume the unitary evolution with backward derivative on these vectors, as in 1774 (equivalently use common-domain C¹ evolution since the force coefficient is C¹ in graph norm).

Twice applying X² gives diagonal X⁴ equal to (2n+1)²+n(n−1)+(n+1)(n+2). Hence the diagonal drift agrees exactly. In the nominal diagonal interaction frame the actual generator is fD(t)+W, with D(t) the driven shift of 1773. W consists of quartic shifts ±2,±4 and two counter-rotating shifts from the real force. Quartic frequencies have magnitude at least 2R and counter-rotating raising frequencies are 2R+n+j, with opposite signs for lowering. Divide each by i times its frequency to form the frozen-envelope primitive J. Write J'=W+S.

On inputs through level 18 each quartic shift has norm ≤16·22²/12 by path expansion. Each linear shift has unweighted norm <5. Hence the full generator has restricted norm <3000 and J has restricted norm ≤3000/(2R) (the linear contribution to the generator is ≤40/T). Moreover ∫‖S P_18‖≤120/R since only counter-rotating coefficients vary, with envelope variation ≤4/T and ∫f|φ'|≤20/T².

## LO1775C · CONDITIONAL · Accumulated error
For an ideal prefix through level 12 use the corrected vector w=(I−ifB+iL)Uψ of 1773 B with L=f'B1+f²C1. Differentiating iL cancels the two fast residuals there. The same triangle bounds give ∫‖iw'−fDw‖≤b=351/T²+717/T³ (the former backward derivative term is now −ifDL). Endpoints equal ideal ones. Support stays through 14 and ‖w‖≤1+6/T+45/T²<2 by the primitive bounds. Hence ∫‖w'‖≤21 since ‖DP_14‖≤10 and ∫f≤1.

In the actual backward Duhamel integral for Ww integrate J' by parts. Endpoint cost ≤3000/R, propagator derivative cost ≤2T·3000²/R since Jw stays through 18, vector derivative cost ≤21·3000/R and slow remainder ≤240/R. Total extra per pulse <11·10⁹/R. This argument only differentiates finite vectors against the exact unitary. It does not discard population outside a finite simulation. Telescope with ideal prefixes to use Δ=12(b+11·10⁹/R) in 1774 C under the unchanged preparation, sorter and fault assumptions.

## LO1775D · NUMERICAL · Scope
[Replay](experiments/local.txt) checks coefficients and bounds. An initial arithmetic estimate of 11 million failed the duration-product assertion and was corrected to 11 billion before choosing R=10¹⁵. Using .332 as a rounded upper bound for the original 1773 risk and replacing its squared slack gives ≤.332360. This extreme ratio is sufficient only. It requires 7200R carrier radians for twelve drives alone. No practical device is certified. OPEN — bound attainable gain under a joint carrier, coherence and sorter budget. A dressed basis or other effective dynamics may bypass A.
