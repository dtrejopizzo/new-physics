# Subset parity controls simultaneous thermal scores
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2014](../phase-2014-thermal-frontier/LAW.md). This changes the reference and modular action. The same transverse Clifford family may be used at every bias in the following comparison.

## TS2015A · PROVED · Normalization
Take a finite or countable product of spins in the product reference ω with site densities (I+b_i Z_i)/2, 0≤b_i<1. Write g_i=√(1−b_i²), Γ_i=Z₁⋯Z_{i−1}X_i. Use finite-support perturbations ω_θ=ω+Σ θ_i ω({Γ_i,·})/2. On any finite prefix with density R the perturbed density is
    √R (I+Σ θ_i Γ_i/g_i) √R
by the single-spin off-diagonal entries. Hence Σ θ_i²/g_i²<1 suffices for faithfulness. The remaining tail is unchanged. Every finite direction is therefore available locally. The symmetric logarithmic derivatives Γ_i and their identity real Gram are independent of b. The modular log population ratios are log((1+b_i)/(1−b_i)) on the single-site flips, with opposite signs for the reverse. The signed density derivatives themselves change with b.

For any finitely supported real unit v, Γ(v) is a symmetry. Its Jordan functional has norm one by testing Γ(v) and bounding both products by one on contractions. Thus any disclosed sign ±sv has optimal success (1+s)/2 for admissible s, at every bias. We compare one pre-disclosure classical POVM. This is a spin experiment. Use of odd strings as electron observables would require an explicit parity reference.

## TS2015B · PROVED · Necessary subset constraints
Let f_i be the diagonal entries of the classical Fisher matrix at zero. For every finite subset S,
    Σ_{i∈S} g_i² f_i ≤ 1−∏_{i∈S} b_i².
Slice the POVM to a finite prefix covering S using the tail state. Sandwich effects by √R and divide by their trace law, obtaining a posterior density matrix per outcome (entrywise Radon–Nikodym derivatives in finite dimension), of mean R. The score is its Γ_i expectation divided by g_i. The symmetry P_S=∏_{i∈S}Z_i anticommutes with every Γ_i in S. Hence their squared expectations including P_S sum to at most one by the Clifford norm. Average and apply Jensen to P_S, whose mean is ∏ b_i. This proof is valid for non-diagonal Fisher matrices and general outcome spaces.

## TS2015C · PROVED · Sufficiency on finite lists
Choose an ordered sublist and measure the commuting symmetries
    M_i=Γ_i ∏_{j preceding i in the sublist} Z_j.
For a pair the extra Z on the earlier site cancels the sign of Clifford interchange. Each nonempty product flips exactly its selected sites, so all signs are independent fair at the reference by expansion of joint projections. In the Jordan derivative for index i only the singleton M_i survives the trace by the same flip rule. The score is the observed sign times ∏_{j preceding i} b_j, zero on omitted sites. This yields diagonal Fisher information.

Put y_i=g_i² f_i. For nonnegative linear weights arranged in decreasing order, summation by parts bounds the weighted sum of y by the corresponding nonnegative combination of prefix bounds in B. This ordered measurement saturates every prefix because the terms telescope. For arbitrary weights omit nonpositive indices, which cannot improve the upper bound. Thus the convex hull of ordered sublist points equals the region by finite separation. Mixing measurements and retaining the random choice realizes every point with zero off-diagonal entries. Therefore the best summed locally unbiased variance is exactly the minimum of Σ1/f_i on B for a finite list: inverse diagonal bounds give necessity and rescaled scores give attainment. For common bias b and m sites, permutation averaging and the full subset bound give m²/(1+b²+⋯+b^(2m−2)), strictly below the tracial m² for b>0.

## TS2015D · PROVED · Countable diagonal attainability
Given a sequence obeying B, realize its first n entries as in C and report the score vector padded with zeros on K=∏_i [−1/g_i,1/g_i]. Coarsening to this vector preserves the first n scores by conditional expectation. The associated positive unital maps from continuous functions on K to the product von Neumann algebra have a point-ultraweak cluster subnet by compactness of the bounded coordinate balls. The limit defines a POVM: apply scalar Riesz representation to each normal functional and use linearity and the uniform norm bound on the resulting measures to define each event in the algebra by predual duality. Positivity and ultraweak countable additivity follow by testing positive normal functionals. For each fixed i and continuous φ the identity derivative_i(φ)=ω(readout of coordinate_i times φ) holds eventually and passes to the limit. Uniqueness of measures gives the score identity. Products of two coordinates are continuous, hence all prescribed Fisher entries persist. This is a single countable-coordinate record, not a finite device or an infinite sum of finite variances.

## TS2015E · PROVED · Two distinct gaps break simultaneous invariance
Choose b₁=9/10, b₂=4/5, with distinct log ratios log 19 and log 9. Take s=1/4 so all planar directions are admissible. The order (1,2) reads X₁ and X₂. Its scores are independent signs times 1 and 9/10. Its summed variance is 1+100/81<4. At the tracial reference the best possible value is 4. In fact this order is optimal here: the supporting weights for maximizing the negative reciprocal objective in y coordinates are 1/(g_i² f_i²) at the candidate (1,81/100). The first is larger, so C and concavity prove optimality.

For any unit v the delayed contrast is E|v₁σ₁+b₁v₂σ₂|=max(|v₁|,b₁|v₂|). Its minimum is 9/√181, strictly larger than the tracial optimum 2/π from 2012C (already π>3 suffices). For axis-only questions its minimum 9/10 exceeds the tracial 1/√2. Thus one measurement improves both criteria, although the isolated optimum in A is unchanged. The sign success is (1+sD)/2, not D. The thermal all-direction optimum is only lower bounded here.

## TS2015F · NO-GO · Interpretation control
Any fixed pair of affine signed directions held fixed as functionals would give the same delayed sign contrasts for each POVM as the reference changes: the common midpoint cancels. Consequently a pure midpoint change at fixed derivatives cannot explain E. Here the scores are fixed but the Jordan derivatives depend on the reference. In particular the second physical X readout derives its sensitivity from the first site's Z expectation. Distinct frequencies are not necessary for a gain, as the same readout works for equal large biases. The construction refutes extension of 2014's invariance under fixed symmetric scores, not that earlier theorem. Neither fermionic implementation nor a universal uncertainty principle follows.

## TS2015G · NUMERICAL · Controls
[Exact enumeration](checks/control.py) checks every ordered sublist on four sites, all subset inequalities, the supporting weights and the comparison constants. [Output](experiments/control.txt) is a finite control.
