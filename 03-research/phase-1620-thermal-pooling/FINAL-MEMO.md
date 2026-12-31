# CLOSED · Paid, slot-dependent calibration on a shared bath
## Record check
[Screen](bibliography/). Reopen [1619 C](../phase-1619-dyadic-drift/FINAL-MEMO.md). Strengthen [1614 B](../phase-1614-drift-relations/FINAL-MEMO.md) to conditional centering and match its amplitude by a second independent setting type. The two-bit pilot was selected during analysis. Priority OPEN.

## TP1620A · PROVED · Two local operator identities
Use N slots of the [1612 A](../phase-1612-causal-standard/FINAL-MEMO.md) passive cascade. In slot i the four local returned annihilators are √t_i times their corresponding incident dot operators plus environment terms, in aligned coordinates. The common rail power t_i lies in [τ,1] for known fixed τ>0 and can vary arbitrarily before private settings. Allow arbitrary joint even bath state independent of preparations, with disjoint local CAR mode sets and no cross-slot signal mixing. The dot and loss terms are included in the environment. The assumption is on the resulting passive rows, not knowledge of how to tune an unknown channel. In particular fixed controls with unknown common post-capture loss bounded away from zero fit. Use fresh independent sources, ideal local rotations and counting. Drift rotates the two coherences by the same exp(iφ_i) on the incident source before the channel. No reference to φ_i is supplied.

In each slot independently flip a fair coin. On signal use the [1614 B](../phase-1614-drift-relations/FINAL-MEMO.md) randomized complementary-unit measurement and private source quarter turn, omitting division by t_i². Double its weighted vector and set the calibration reading to zero. On calibration set the vector to zero. Draw independent fair bits p,q, occupy rail 1 if p else 3 and rail 2 if q else 4. Read occupations n₁,n₂ of the first two outputs. Return
    R_i = 8(2p−1)(2q−1)n₁ n₂.
Both settings spend one two-electron preparation. Call the vector W_i. Write λ_i=t_i². After averaging all private settings and tracing the local preparation, the two first moment operators on the bath are
    W_i ↦ λ_i exp(iφ_i) z I,      R_i ↦ λ_i I.
Indeed the tagged signal trace selects the source coherence, requiring all four factors to change the complementary occupations. All environment terms drop out. For the pilot the diagonal source trace kills terms with unmatched source factors. The surviving dependence on p,q is constant, linear or the product t_i² p q from all four source factors. The signed weight extracts this last coefficient since each bit has signed first moment 1/2 and the setting probability is 1/2. No factorization of bath occupations is assumed.

For every bounded function of all other local settings and outcomes either centered variable has zero expectation against that function. For a product of event indicators this follows by inserting the zero bath operator into the product of commuting even local effects, then by linearity for this finite record. Settings are fixed independently before measurement. This statement would fail for a later setting that explicitly records an earlier outcome. In particular, given any pilot stretch of full records, products in a separate stretch with any singleton centered slot still integrate to zero. There is no assertion of conditional independence.

## TP1620B · PROVED · Normalize the same temporal rectangles
Use [1617 A](../phase-1617-lag-products/FINAL-MEMO.md) rectangles in a stretch of m slots with product cap P. Compute H from W as there, and D by averaging R_a R_b R_c R_d over exactly the same rectangles. Use the full deterministic list, retaining zero contributions. Let d₀ be the average product of their λ values, so τ⁸≤d₀≤1. Conditional on any earlier stretch, the means are d₀ρY and d₀, with X=zz*, s=||z||², Y=sX and ρ the λ-product-weighted average cosine of the rectangle phase. Therefore 0≤1−ρ≤κ²P²/2 under absolute second differences ≤κ. A ratio of unmatched averages would not in general cancel the same varying transmissions.

With L(P)=P log(eP), the conditional squared fluctuations obey
    Var(H) ≤ C[(s³+s²)/m + 1/(mL(P))],    Var(D) ≤ C/m.
Use Frobenius variance for H. In each centered expansion different error supports leave at least one singleton and hence are conditionally orthogonal by A. A support of size j in H has individual squared contribution before averaging ≤C s^(4−j) by boundedness. For D it is ≤C. Apply the incidence counts of 1617 A. No fourth or higher bath moment is discarded.

Set F=H/clip(D,[τ⁸,1]). Then
    E||F−ρY||² ≤ C_τ[(s³+s²)/m + 1/(mL(P))].
Indeed the norm error is at most τ^(−8)(||H−d₀ρY||+s²|D−d₀|) and s≤2. This controls the ratio without asserting unbiasedness. All estimates hold conditionally for any cap chosen from earlier records.

## TP1620C · PROVED · Adaptive rate and limits
Let B=min(N,1/κ), taking B=N at zero, 0≤κ≤1/4, and A=1/N+κ⁴+1/√(NL(B)). For A above a fixed small threshold use I. Otherwise take two nearly equal stretches, a=√A, P₀=floor(B/10), and
    d=max(a,min(2,√||F₀||_F)),    P=max(2,floor(P₀√(a/d))).
The first F uses P₀, the second P. Both attenuations exceed 1/2. By B the first squared deviation is ≤C_τ(s²/N+A²). Thus E d²≤C_τ(s²+A) and for s≥a the event d<s/2 has probability ≤C_τ(1/(Ns²)+A²/s⁴), by comparison to the first target norm ≥s²/2. Since L(P₀)/L(P)≤4d/a, averaging the conditional second bound yields squared deviation ≤C_τ(A s²+A²).

Apply the positive projection and radial inverse of [1617 B](../phase-1617-lag-products/FINAL-MEMO.md). Its expected squared deviation from √ρ X is O_τ(A) by Jensen for s<a and dividing the preceding squared deviation by s² otherwise. Attenuation costs at most s² for s<a. For s≥a the bad event costs O_τ(A) after multiplication by s². Else P≤2+P₀√(2a/s), so s²κ⁴P⁴≤C A. This proves uniform risk O_τ(A) with exactly N occupied slots including all calibration and strength estimation.

The source lower bounds still apply because the whole randomized protocol is a parameter-independent channel on N rotated signal inputs: discard and replace an input whenever calibration is selected. Calibration states are diagonal and reveal no drift. Fix any allowed parameter-independent bath and transmissions for the lower test. Thus for B log⁵(eB)≤N or B log(eB)≥N the minimax order is Θ_τ(A) by 1619 C and the regular and jitter tests of [1616 C](../phase-1616-hidden-resets/FINAL-MEMO.md). In particular this covers all fixed sublinear powers from 1619 with arbitrary thermal correlations in this architecture.

The constants can be very large at low transmission. This does not certify a useful 100000-shot gain. Unequal rail losses, setting-dependent response, interslot signal leakage, unknown readout errors and baths revealing the source phase are outside this guarantee. Next test whether the matched calibration observable exists for rail-dependent passive losses. All gates OPEN.

## TP1620D · NUMERICAL
[Exact columns](experiments/local.txt) check all bath matrix entries at two rational passive amplitudes for the pilot and both complementary pairs in both orientations. The finite check tests the local identities, not a continuum approximation.
