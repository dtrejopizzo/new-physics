# CLOSED · A constant, not extensive, coincidence increment
## Record check
[Screen](bibliography/). Reopen [1731 B–C](../phase-1731-resolved-words/FINAL-MEMO.md). The conditional projection and centering by minus number were chosen during analysis. Priority OPEN.

## CL1732A · PROVED · The readout space
Keep the aligned 1730 bank of g pairs with perfect capture and work at zero. For x use all statistics
    f(P) + Σ_r h_r(P) d_r
where P is the pair of plus spin totals and d_r is the indicator of a double at minus frequency r. Functions are arbitrary real functions on their finite domains. Define the captured energy as squared norm of the orthogonal projection of the full x score onto this space under the central law. Equivalently maximize twice the derivative of the mean minus the second moment. This measures linear score extraction from the indicated features. It does not allow arbitrary nonlinear processing of the doubles. The baseline x score from all four totals is 4U/3, already in this space, with U the plus imbalance. Write Δ_g for the projected energy above 4g/3.

For the joint law of these features only, replace the plus measurement by the pre-Fourier plus word H (which determines P), and use the common X basis on both arms as in 1731 B. This replacement is valid because P is conserved by plus Fourier mixing and minus double indicators are spin invariant. H is a refinement in this marginal experiment, not a simultaneous observation with the resolved plus word. Its score is 4U/3 by the single-pair table. Conditional on H, the minus input is a classical mixture of X occupation words. For each word a cyclic translation of output frequencies acts by diagonal phases on input sites. The law of the d_r is therefore cyclically invariant also off center along x. Averaging the trial statistic over cyclic shifts preserves its derivative and cannot increase its second moment. Thus only the sum D=Σ d_r is needed, even allowing coefficients based on H.

## CL1732B · PROVED · Conditional slope and variance
Let m count plus singles, s_i=±1 their signs, U=Σ s_i, M the minus number determined by P, A,B the two minus X counts before mixing. At zero m is binomial with parameters g,3/4 and the signs are independent fair given the single sites. Conditional on H each single's minus spin has mean s_i/3 and derivative 8/9 by dividing the probabilities in 1731 B. The spins are independent. Other sites contribute zero imbalance. Since E[D|input words]=AB/g and 4AB=M²−(A−B)², the conditional slope is
    r(H)=∂_x E[D|H]=−4(m−1)U/(27g).
Here the squares of individual spins are constant and only the cross products differentiate. The conditional projection gain for H is E[r(H)²/Var(D|H)], taking zero on constant supports. This follows by centering D within H and optimizing its coefficient. It upper bounds Δ_g. Moreover
    E r² = 16 [g(g−1)(g−2)(3/4)³+g(g−1)(3/4)²]/(729g²)
since E[U²|m]=m. Thus E r²/g tends to 1/108.

Conditional on both input words let K,L be the Fourier transforms of the diagonal spin occupation projectors. Put a=A/g,b=B/g. Using the two-row minors and spin independence as in 1731 B gives the identity
    Var(D|words)=g a(1−a)b(1−b)+Z,
    Z=Σ_{r≠s}|K_rs|² |L_rs|².
Indeed the diagonal sum is gab(1−ab), and the negative cross terms are −b²g a(1−a) and −a²g b(1−b) by idempotence. This lower bound is essential because a variance upper bound alone cannot cap score recovery.

## CL1732C · PROVED · Upper limit
On |U|,|M−g|≤g^(2/3) the conditional means of A,B are (M±U/3)/2 and their conditional variances are ≤g/4. Thus E[(a−1/2)²+(b−1/2)²|H]=O(g^(−2/3)) uniformly. Expanding the product in B and dropping the nonnegative fourth-order term gives Var(D|H)≥g[1/16−O(g^(−2/3))]. Off this event use r²/Var≤4g²: the complete pre-Fourier table score is bounded by 2g, and conditional Cauchy applied to its covariance with D yields this bound. Each of U and M−g sums independent centered symmetric variables bounded by one. Their exponential moments are bounded by exp(g t²/2) by cosh t≤exp(t²/2), giving exceptional probability ≤4 exp(−g^(1/3)/2) by optimizing the exponential Markov bound. Consequently limsup Δ_g≤16/108=4/27.

## CL1732D · PROVED · Attainment in the original space
Use T=U(D−M/2+g/4), which needs only P and D. Its pairing with the residual score equals E[U r(H)]=−(g−1)/12. Its second moment is at most 3g²/64+O(g). To see this, conditional on the words the mean of the parenthesis is (A−g/2)(B−g/2)/g. Its contribution after squaring and weighting by U² is O(g) by Hölder with exponents 3,3,3: each centered sum has sixth moment O(g³) by expanding and eliminating singleton indices. The first variance term of B contributes at most g E U²/16=3g²/64.

Correction 2026-12-30. The minus strings are dependent across spins, with mass 1/8 on joint occupancy. Each spin string separately is iid fair. For distinct frequencies K_rs is a sum of g independent centered fair bits times Fourier phases divided by g (the constant part cancels). Thus E|K_rs|⁸=O(g⁻⁴) by expanding and discarding singleton indices, uniformly in r,s. The same holds for L. Hölder with exponents 2,4,4 gives E[U² |K_rs|² |L_rs|²]≤(E U⁴)^(1/2)(E|K_rs|⁸ E|L_rs|⁸)^(1/4)=O(g⁻¹) since E U⁴=O(g²). Summing proves the required O(g) bound without independence between spins. The superseded paragraph is preserved below.

Cauchy on the residual against T gives liminf Δ_g≥(1/12)²/(3/64)=4/27, matching C. The same holds interchanging arms and axes. The combined trace gain of these two axis-specific projections tends to 8/27 per bank, or (4/27+o(1))/g per input. This rules out extensive improvement through these statistics, even with arbitrary plus-total weights. It does not bound the full Fisher information of the recorded word, arbitrary nonlinear functions of D, or coefficients depending on both resolved arms.

## CL1732E · NUMERICAL · Replay and next decision
[Exact replay](experiments/local.txt) enumerates 16 through 1024 pre-Fourier plus histories for g=2 through 5 and checks the conditional derivatives and moment constants. OPEN — determine whether the full spin-resolved two-arm correlations evade this constant-gain limit. No hardware or priority claim. All pillars open.

## Superseded paragraph · RETRACTED 2026-12-30
The joint fair-product premise and resulting conditional factorization and moment formulas were incorrect. See the corrected D above. Historical text follows.

> For Z, at zero the two minus occupation strings are independent fair bit strings by the table. Given both strings the plus imbalances are independent with means half the local minus imbalance and variances ≤1. Thus E[U²|strings]≤g+(A−B)²/4. Given A,B the strings are independent uniform subsets. For r≠s, E[|K_rs|²|A]=a(1−a)/(g−1) by summing the Fourier phases with equal indices separated from distinct ones (the full nonzero harmonic sums to zero). The same holds for L. Hence E[Z|A,B]≤g/[16(g−1)] for g≥2. Since E(A−B)²=g/2, the Z contribution is O(g), proving the moment bound.

