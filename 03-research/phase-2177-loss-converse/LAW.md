# Shared losses and a fitted contrast
## Record check
[Design](DESIGN.md), [screen](bibliography/), [prior and information](../phase-2170-matrix-converse/LAW.md), [prefixes](../phase-2169-free-tensors/LAW.md), [trace slabs](../phase-2171-coupled-gap/LAW.md), [source](../phase-2172-exchange-symmetry/LAW.md), [singlet cells](../phase-2174-coincidence-inverse/LAW.md), [pilot and variances](../phase-2176-polar-contrast/LAW.md). Exploratory choices include the prior radius, pilot size and correction. Independent review pending.

## LC2177A · CONDITIONAL · Experiment
Use PA2176A at lower envelope .95. Risk is 40000 times mean squared Bloch error, worst over |s|≤R=.15, p in [.47,.53], occupied rotation π+δ with |δ|≤.2 and two unknown fixed spectator efficiencies in [.95,1]. Each of 20000 independent pairs has equal marginals and the same fixed physical correlation tensor T throughout the ball. Signal survival q=.9702 per electron is independent. Compare input singlet mass ≥.7375 with tensors separable on the entire ball. Keep trusted axes, fair routing, conjugate tetrahedral or exchange readout and erasure of incomplete pairs. Source costs excluded.

## LC2177B · PROVED · Centered separability
At every s a separable representation has random local Bloch vectors a,b with means s and E abᵀ=T. For a positive matrix H,
tr(HT) ≥ sᵀHs−‖H‖(1−|s|²)
by centering and Cauchy–Schwarz. Choose s along a top eigenvector at radius R. Hence τ=tr T≥−1+.045. In FT2169B the rank-two projector term gains .045, improving the matched second prefix by .03. The three-line sum has norm 4/3, improving its prefix by .06. Also every unit v satisfies vᵀTv≤(1+τ)/2 by contracting with the reflection 2vvᵀ−I at s=0. Thus prefix three is at least the full sum minus 1+(1+τ)/2.

On CG2171C slab i take t=max(.045,i/20). Matched prefix floors are .3, 13/15+.03, 5/3+.06 and 8/3+4t/3, raising the third as just described with the lower total and upper trace for i<10. Mixed prefixes retain CG2171C except that the total is at least 4+4(2Tzz−τ)/3 with Tzz≥−.70 by whole-ball positivity. Use the larger of this guaranteed floor and 8/3. The code checks ordered increments (the mixed last increment only increases).

## LC2177C · PROVED · Missing occupations
Grant known p=.5, δ=0 and both efficiencies .95, reveal the assignment and restore site order. Do not reveal occupations. For cube lines v=(x,y,1)/√3 with x,y signs, let Z flip both planar signs. Put u=1+vᵀTv, w=1+vᵀTZv and denote their partners at Zv by u',w'. A missed site has posterior occupation 1/21. Conditional vertex probabilities are 3(d±2h·s/√3)/32 with h=(ax,ay,1). Averaging independent posterior rotations gives the following rows (mixed rows interchangeable).

    flags   weight ×1600       d                            a
    00      441                (400u+u'+20w+20w')/441       19/21
    11      361                u'                           −1
    10      399                (20w+u')/21                  −1/21
    01      399                (20w'+u')/21                 −1/21

Singlet and exchange scores vanish for fixed T. As in MC2170C even adaptive instrument choices are bounded by always reading the tetrahedra. Use its prior proportional to (1−|s|²/r²)² at r=.14. The scaled risk is at least twice the inverse trace sum (trace of the inverse) of the per-pair integrated information including prior 14/(20000r²)I. Each line and flag adds q² times flag probability times hhᵀ/4 times the prior average of the antipodal reciprocal.

## LC2177D · PROVED · Reduction to permutations
For exact information M=∫zzᵀ/d' include antipodes with actual affine denominators d'=d±2h·s/√3 and absorb weights into z, adding three constant prior rows. These denominators stay positive even for fictitious permutations since .3>2r and .173>2r/√3 before mixing. For any vector b,

    bᵀM⁻¹b = min { ∫ f² d' : ∫ f z = b }.

The minimizer is zᵀM⁻¹b/d' by expanding the square. Thus the inverse trace is increasing and concave in both lists together. Each feasible list dominates a convex mixture of permutations of its prefix increments. Otherwise separation from their convex hull plus the positive orthant gives a nonnegative price vector with strictly smaller cost. Ordering prices decreasingly, the opposite ordering minimizes cost by swaps and summation by parts contradicts the prefix bounds. Take product mixtures. It suffices to bound the exact functional at permutation pairs. Only then replace averaged reciprocals by MC2170B's upper j(d,|h|²/3), round coefficients upward at 10¹⁰ and invert by cofactors. This order avoids assuming concavity of a truncated series.

## LC2177E · PROVED · Cross fitting
Use PA2176C with 1800 exchange pairs and two independent halves of 9100 terminal pairs. For each half record the contrast Ĉ of PA2176B and singlet frequency difference Ĵ between 11 and 00. Write g_i=(1−p)/(1−pη_i), g their average, g₀=.47/(1−.53×.95). With v the complex transverse marginal, CI2174B gives

    C=g cos(δ/2) exp(iδ/2)v,   J=D t,
    t=2g(1−g)+(g₁−g₂)²/2 ≤ 2g₀(1−g₀),   .61875≤D≤.70.

Average (A+B Ĵ₁) Ĉ₂ and its swap with A=1.006,B=.75. Rotate back by the independent estimated half angle. Average the two PA2176B axial estimates, project to the ball and return zero if any needed count vanishes. Conditional on positive counts the mean before rotation is cC with c=A+BJ. For λ=cg cos(δ/2), squared bias including pilot noise is bounded in expectation by R²[(λ−1)²+λL] using PA2176C's L. The replay encloses λ on 100 equal g intervals using monotonicity of 2g(1−g), cosine ≥.995 and |g₁−g₂|≤1−g₀.

## LC2177F · PROVED · Variance with dependent outcomes
Condition on counts. Write X=Ĉ−C, Y=Ĵ−J. In one half let K₀,K₁ be extreme counts, μ_j transverse population means, S_j singlet probabilities and V_j the PA2176D coordinate second moment bounds before reciprocal counts. Then

    E|X|² ≤ Σ (2V_j−|μ_j|²)/(4K_j),    EY² ≤ Σ 1/(4K_j),
    E[XY] = Σ S_j μ_j/(2K_j).

The last identity uses zero vertex vector on singlets. For the linear term cX+BCY use μ₁=−exp(iδ)v and μ₀=[g−(1−g)exp(iδ)]v. The cell 1 cross term is nonpositive and B²|C|²≤c²|μ₁|². For cell 0 use S₀≤.775, |μ₀|≥(2g₀−1)|v| and |μ₀|,|C|≤|v|. Hence beyond c²Σ V_j/(2K_j) allow

    R²[B²/4+.775 B cmax−A²(2g₀−1)²/4]/K₀,

where cmax=A+1.4Bg₀(1−g₀). Average independent linear terms, halving their variance bound. The remaining product B(Y₁X₂+Y₂X₁)/2 is orthogonal to both linear terms by centering. Jensen and independence bound its second moment by B² times the product of the two single-half second moment bounds dropping negative terms. These products use counts in separate halves.

## LC2177G · NUMERICAL · Finite comparison
Replace reciprocal counts by PA2176C's f with 9100 trials and add half the PA2176D axial variance at that size. The corner argument PA2176E extends to the product because both factors are positive sums of reciprocal powers of affine probabilities, hence log convex separately by Hölder. All seven required counts have success probability above .18 and at least 1800 trials, so the empty probability is below 7 exp(−324)<10⁻¹². The [exact replay](checks/control.py) gives [slab floors and upper ceiling](experiments/control.txt) in millionths. The separable minimax floor is 6.616969 and the paired minimax ceiling is 6.547732. The gap exceeds one percent of the floor.

## LC2177H · OPEN · Boundary
The ordering concerns worst risks under this fixed instrument menu. It gives neither pointwise dominance nor a classical impossibility witness. Next allow basis selection on the separable side and test whether the common prefix argument survives adaptive rotations. Physical realization and priority remain open.
