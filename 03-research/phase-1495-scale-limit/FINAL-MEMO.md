# CLOSED · An intrinsic price for learning absolute scale
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1494-5. Post-design choices include the rational interior bath, the trial cutoffs and extension to a nonzero disk. Use the 1471 four-line collected experiment with 1490 A loader and the same mixed preparation on every trial. Between collection and analysis put homogeneous vacuum attenuation with one-electron probability x and pair survival g=x² in [.992,1]. No environment or source label is accessible. The unknown disk θ and isotropic bath weights π are fixed. For arbitrary fresh identical gauge-invariant baths the upper procedure first uses 1471 frame averaging. Lower bounds use already isotropic baths.

## AL1495A · PROVED · Reduction even with adaptive readout
Allow arbitrary joint measurements after attenuation. Passive orbital rotations, vacuum mixing and disposal before attenuation are covered provided every retained path undergoes the same loss and no pre-loss observation is retained. Indeed the output annihilators of any such retained linear map with contraction L have signal coefficient x^(1/2)L in either order. The vacuum noise rows have identical Gram matrix I−xLL*, hence are related by an isometry on their span (extend with empty modes). This includes 1493 pilot disposal. It excludes sending a known occupied reference through the loss or reading out dumps. History-dependent choices can be deferred branchwise to a channel on the attenuated copies.

At θ=0 the received states are diagonal in one common occupation basis. Every joint POVM is simulated by drawing the complete words and sampling its diagonal probabilities on their tensor product. For general θ the word probabilities are unchanged because the sole coherence connects disjoint words. Write A for 1470 A's charge matrix, B(x) for binomial thinning, q=π A B(x). Outside charge two the words are uniform within each charge by transitivity (exchange of the two complementary words and permutations inside each). Inside charge two the complementary words each have P=(q₂+2g/25)/6 and the four others Q=(q₂−g/25)/6 by 1491 B. Hence for squared error on g the full minimax experiment is exactly the classical word experiment at every sample size. The lower restriction θ=0 attains the same model of word probabilities as the upper procedure for all θ. In fact this reduction works for any loss depending only on π and g.

## AL1495B · PROVED · Finite minimax obstruction
Let R_N denote minimax mean squared error on g. The constant .996 has worst risk R₀=.004². Compare x=.995992 and bath u=(.02,.02,.02,.92,.02) against x'=1 with bath π'=u A B(x) A⁻¹. The [certificate](checks/) verifies positivity, normalization and identical charge laws by exact elimination. Only P,Q differ. Denote their values by subscripts 0,1 in this order.

For word laws p,p' let ρ=Σ√(pp'). Rationalizing square-root differences yields

    2(1−ρ) ≤ D = 2(P₁−P₀)²/(4P₀)+4(Q₁−Q₀)²/(4Q₁).

The N-copy affinity is ρ^N by independence. For equal priors and spacing Δ=1−x² the Bayes squared risk is Δ²/4 times Σ 2uv/(u+v), now using u,v for the two sequence probabilities. This follows by minimizing the quadratic pointwise. Cauchy–Schwarz against weights (u+v)/2 bounds that sum below by the squared affinity. Thus

    R_N/R₀ ≥ (Δ/.008)² ρ^(2N) ≥ (Δ/.008)²(1−ND).

[Exact arithmetic](experiments/) gives R_100000/R₀ > .989288 and R_4500000/R₀ > .5. Even a collective receiver needs more than 4.5 million copies to halve the worst error relative to the midpoint in this experiment. For the two specified hypotheses total variation is ≤√(1−ρ^(2N)) by Cauchy–Schwarz on the product of the sum and difference of square roots. At 100000 shots it is below .105, so equal-prior correct discrimination is below .5525.

The difficulty persists with nonzero signal. Take disk vectors (.5,0) and (x²/2,0) respectively. Their surviving coherences are equal to c=x²/50, so the two states commute in the same symmetric and antisymmetric basis. Replace the first term of D by (P₁−P₀)²[1/(4(P₀+c))+1/(4(P₀−c))]. The check still gives a scale risk ratio above .988. This does not assert the same lower bound when θ is independently disclosed.

## AL1495C · PROVED · Exact asymptotic scale price
Score a complementary word by 25, a cross word by −25/2 and any other by zero. The expectation is 50(P−Q)=g. The variance is

    V=(625/2)(q₂+g/25)−g².

For each pure bath charge it is a quartic in x. The check expands it on [.995,1] in the degree-four Bernstein basis by matching five distinct equally spaced nodes. Uniqueness follows by interpolation and the distinct vanishing orders at the left endpoint. Nonnegative basis weights sum to one. All coefficients are ≤309/2, attained at charge three and x=1. Affinity in bath weights extends the bound to mixtures. Thus the clipped sample mean gives R_N≤(309/2)/N.

For sharpness take θ=0, an interior bath and interior g. In the five charge classes plus the split of charge two all six aggregate probabilities are positive. They range over an open subset of the five-dimensional simplex: recover g by the score, x by its positive root and π=q B(x)⁻¹ A⁻¹ continuously (B triangular with positive diagonal, A invertible by the exact elimination). Denote the score by W and tilt each class probability p_j to p_j(1+s(W_j−g)/V) for small signed s. This stays in the model, has target g+s and Fisher information I(0)=1/V by direct summation. For a smooth prior density λ on a small interval vanishing at both ends with finite J=∫λ'²/λ (e.g. normalized squared cosine), integration by parts against the joint score gives expectation one for its product with estimation error. The score second moment is N∫I(s)λ(s)ds+J by conditional centering and independence. Cauchy–Schwarz lower bounds risk by its reciprocal. First let N grow, then shrink the interval using continuity of I, then approach charge three and x=1 through interiors. This proves

    lim N R_N = 309/2.

The constant is asymptotic. Using it alone at N=100000 would miss the bounded-interval regime.

## Scope and decision
Total-only blindness from 1491 survives as near blindness even with full words at this budget. This rules out expecting precise absolute calibration simply from a richer downstream POVM. The 1494 disk advantage only required a bounded scale and remains intact. The bound does not exclude a different source, extra occupied ports, pre-loss side information or exploiting additional environmental structure. Next test a controlled change of source occupation that breaks the least-favourable bath ambiguity and price its calibration shots jointly with disk risk. No general causal ceiling or priority claim.
