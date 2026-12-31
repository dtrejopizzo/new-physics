# CLOSED · Low-frequency blindness, finite readout and the onset of spectral cost

## Record check

[299-1](../phase-299-spectral-monitor/FINAL-MEMO.md) reopens at fixed aperture. [Search](bibliography/). Priority OPEN. All claims concern the ISO2 alarm comparison, not a necessary threshold for every possible decision rule.

## BAP1 · PROVED · Sharp aperture law

Take B>0 in angular frequency units, input supported on [0,T], L=BT. The counted amplitude is √.9 times the causal high-pass with impulse δ(t)−B exp(−Bt) for positive times (delta at zero). Read through T+g/B, g≥0, allowing infinite g as a limit. The unscaled high-pass and complementary low-pass B/(B+iω) have squared moduli summing to one. A further passive split implements .9. There is a soft zero at DC, not an exact spectral gap.

Let a=tanh g and k₀=√8. Uniform detection with probability at least .8 on every nonvacuum sector holds exactly when

    L ≤ L* = [atan(1/k₀)+atan(a/k₀)]/k₀.

Indeed rescale time to [0,L] unitarily. The counted effect is .9(I−K), with kernel of K

    [exp(−|x−y|) + exp(−2g) exp(x+y−2L)]/2.

The first term is the full low-pass squared effect by integrating the product of two shifted exponential impulses. The second is the lost high-pass tail after L+g, where the direct input vanishes. For u=Kf differentiation gives −u''+u=f weakly, u'(0)=u(0), u'(L)=−a u(L). Conversely the homogeneous problem has only the zero solution by integration by parts. The differential operator has domain H² with these boundary conditions and is the inverse of the bounded injective self-adjoint K on its range, hence self-adjoint. Its form exceeds the identity strictly on each nonzero vector by the derivative and boundary terms.

The compact positive operator K has top eigenvalue λ=1/(1+k²), where k is the smallest positive solution of

    kL=atan(1/k)+atan(a/k).

Indeed the left-end condition gives a multiple of cos(kx−atan(1/k)). The right condition adds an integer multiple of π to the right side. Negative integers give no solution, and the zero branch is unique by strict monotonicity. Thus the top eigenvector is simple and positive, attaining the worst detection. λ increases strictly with L from zero to one. Requiring λ≤1/9 gives the formula. The no-count tensor product from SPC1 bounds missed probability by .2^n, and one particle proves necessity. The same .8 threshold is necessary for the zero-cost pilot operator inequality.

[Exact alternating-series enclosures](checks/aperture.py) in [the receipt](experiments/aperture.txt) give L* between .120150491 and .120150492 for zero guard, and between .240300983 and .240300984 for full readout. The middle row uses a=1/2. Finite g can approach but cannot attain the full-readout endpoint.

## BAP2 · PROVED · Logarithmic onset above threshold

Fix g, let L decrease to L* from above, and write d=λ(L)−1/9. For the SPC1 cost H=|ω|/B on zero-extended packets let κ be the optimal nonnegative comparison constant. In unit-interval coordinates let φ_L be the positive normalized eigenfunction from BAP1 and C_L=(|φ_L(0)|²+|φ_L(1)|²)/π. Then

    κ = (9 L* / (16 C_*)) d/log(1/d) (1+o(1)),     C_* = C_(L*).

Below and at threshold κ=0. This is a form-bound transition, not a statement about measured error rates. The implicit equation has finite strictly positive λ derivative at threshold (differentiate the zero branch), so d is first order in L−L*.

**Proof.** With unitary Fourier normalization put E(f)=∫ |ξ| |f̂(ξ)|² dξ on unit-interval zero extensions. The physical cost is E/L. For normalized f the numerator is (9/16)(〈f,Kf〉−1/9) in the rescaled representation. The spectral gap stays uniformly positive by the next integer branch. Hence every positive-numerator vector differs, up to phase, from φ_L by O(√d) in norm. Constants below are uniform near threshold by the explicit cosine and normalization.

Two integrations by parts give the leading Fourier term (φ_L(0)−exp(−iξ)φ_L(1))/(iξ√(2π)) with remainder O(|ξ|⁻²) for |ξ|≥1. Thus truncated E through frequency M is C_L log M+O(1), since the cosine cross integral is bounded by integration by parts. In particular the ideal extremizer has infinite first absolute moment. At M=1/d the truncated weighted norm of the difference from f is at most √M O(√d)=O(1) by Plancherel. The reverse triangle inequality gives E(f) ≥ C_L log(1/d)−O(√log(1/d)). The numerator is at most 9d/16.

For the reverse bound taper φ_L linearly to zero over width ε=d/log²(1/d) at both ends, then normalize. The norm change is O(√ε), so the eigenvalue deficit is O(ε) by resolving along the top eigenvector. Through M=1/ε the weighted norm change is O(1) as before. Above M the energy is bounded by M⁻¹ times the squared derivative norm, O(1) since the zero extension belongs to H¹ and the derivative norm squared is O(1/ε). Hence E≤C_L log(1/d)+O(√log(1/d)+log log(1/d)). Together these bounds give the limit with relative error O(1/√log(1/d)), using smooth dependence of L and C_L on d. SPC1 lifts the same constant to all nonvacuum sectors.

## BAP3 · CONDITIONAL · A finite upper response scale

The direct high-pass term has unlimited upper bandwidth. Cascade the unscaled high-pass with the unit-gain causal low-pass Ω/(Ω+iω), Ω≥B, and retain .9 overall collection. Assume fresh channels and L≤.2. The full-time high-pass deficit is at most L/2≤.1 by the first kernel and Cauchy. The additional full-time deficit is bounded by the expectation of |ω|/(2Ω), since x²/(1+x²)≤x/2 for x≥0.

Read through T+12/B. Split the intermediate high-pass output at T+6/B. The late part has norm ≤exp(−6) for unit input by the exponential tail calculation. Its filtered norm cannot increase. For the early part the final tail norm is at most exp(−6Ω/B) by the same calculation with the low-pass impulse and intermediate norm at most one. Thus tail probability before .9 scaling is ≤4 exp(−12). The receipt checks .9(.9−4 exp(−12))>.8. Consequently SPC1 holds with cost |ω|/Ω and κ=9/32. In the ISO3 risk calculation a predictable weighted sum of these moments ≤16/3 costs at most 1.5 in the exponent, as in SPC3. This sufficient design retains the earlier core, dephasing and power assumptions. Modulated packets still defeat any unconditional uniform alarm floor for finite Ω.

## OPEN

A finite interval of exact blindness is different from a causal first-order zero. Determine the corresponding onset for a hard notch as a spectral benchmark and compare with implementable causal approximations. The spectral budget, reset and device feasibility remain unverified.
