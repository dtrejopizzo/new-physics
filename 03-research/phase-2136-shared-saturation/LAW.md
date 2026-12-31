# When the mean commutator vanishes but the record loses information
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SS1717A](../phase-1717-shared-score/FINAL-MEMO.md), [AL1847](../phase-1847-angle-law/ANGLES.md), [CF2135](../phase-2135-curvature-floor/LAW.md). The occupation witness and occupancy comparison were chosen during analysis. No independent priority claim.

## SS2136A · CONDITIONAL · A pointwise test
At the center s=0 fix the minimum-product bath, the two prescribed capture settings separately and the CF2135 loaders. Each batch has m=1200 independent output triples with each of 24 proper signed permutations equally represented. There are B=83 independent batches and N=mB sites. A joint POVM within a batch is arbitrary. Conditional on the known independent outer frame, the batch records are independent and all further processing is classical. The first-order obstruction also applies to one unrestricted joint POVM on all N outputs with the same loading.

Let σ be one central triple, D_j its three loaded derivatives, L_j the symmetric scores satisfying σL_j+L_jσ=2D_j. Write a for one third the trace of the symmetric information matrix and b for one third the sum of tr D_j σ⁻¹D_j. The single-site state is faithful. A balanced block of n sites has exact central information F_n I with F_n=n a by signed averaging. This removes the inflation in CF2135's uniform first-order bound. The mean of each commutator of total scores vanishes: the local commutator is an alternating bilinear form and the rotated cross products sum to zero.

## SS2136B · PROVED · A record defect inequality
For orthonormal parameter directions v,w write A,C for their total scores and ρ=σ tensor-powered n times. Let e_v,e_w be F_n minus the corresponding classical Fisher informations of any one POVM. Then

    e_v+e_w ≥ ‖√ρ [A,C] √ρ‖₁²/(8 F_n).

Indeed use the measurement isometry V and the commuting classical score multipliers X,Y on its output. For a finite POVM the components of V are the effect square roots. For general outcomes use their densities against the trace of the POVM and direct integration. Faithfulness bounds the score ratios at fixed n. Put U=VA√ρ, W=VC√ρ and U₀=XV√ρ, W₀=YV√ρ. By the real score projection identity of SS1717A, the squared Hilbert–Schmidt residuals are e_v,e_w. The four norms are at most √F_n. The difference U*W−W*U is the sandwiched commutator, whereas U₀*W₀−W₀*U₀ vanishes. Expand U*W−U₀*W₀ using (U−U₀)*W+U₀*(W−W₀), apply trace-norm Cauchy and take the antisymmetric part. This gives 2√F_n(√e_v+√e_w) as an upper bound, proving the claim. No lower bound on a many-site eigenvalue is used.

## SS2136C · PROVED · A local flag detects the obstruction
Let P be occupancy of the first retained mode (indices 1,4,5,7 in the replay). It commutes with σ. Set p=tr σP, V₀=p(1−p), H=[L_x,L_y]/i and g=tr σ(P−pI)H. The central density and longitudinal derivative preserve this occupancy, and the transverse derivatives switch it. The same parity holds for the scores by uniqueness of the symmetric score equation under conjugation by I−2P. Thus commutators involving one longitudinal and one transverse score have zero trace against either occupancy block.

For loader O_i put c_i=(O_i(v×w))_z. Proper signed balance gives Σc_i=0, Σc_i²=n/3 and |c_i|≤1. Test the Hermitian sandwiched commutator divided by i on the joint occupancy pattern of all n sites. The sum of absolute block traces lower bounds its trace norm by choosing the block signs as a contraction. Commuting the flags through √ρ shows that this sum equals

    |g|/V₀ · E |Σ_i c_i (D_i'−p)|,

where D_i' are independent Bernoulli(p) variables for this trace test only. Indeed the two conditional values of H are its mean plus g(D_i'−p)/V₀. The constant term cancels, and distinct sites commute. This is a dual test, not an additional measurement available to the receiver.

The sum has variance V₀ n/3. Its standardized fourth moment is at most 3+max(0,1/V₀−6)/(n/3) by expanding independent centered terms and using Σc_i⁴≤Σc_i². Interpolating the first and fourth absolute moments gives E|Z|≥(E Z²)^(3/2)/(E Z⁴)^(1/2). Consequently every orthonormal pair satisfies

    e_v+e_w ≥ d_n = g²(n/3) / [8 F_n V₀ (3+max(0,1/V₀−6)/(n/3))].

The bound is strictly positive in both experiments by G. A preliminary attempt to assume Bernoulli kurtosis above three failed. Taking its positive excess is essential when using an upper bound on the fourth power sum.

## SS2136D · PROVED · Response rank and the first-order price
Let λ₁≥λ₂≥λ₃≥0 be the eigenvalues of JᵀJ for the mean Jacobian J of a vector estimate. Let V be its central trace variance and F=N a. With Δ the gap between F I and transcript information,

    V − ‖J‖²_Frobenius/F ≥ tr(JᵀJ Δ)/F²
      ≥ B d_m min(λ₂+λ₃,(λ₁+λ₂+λ₃)/2)/F².

For the first inequality expand the nonnegative mean square between the centered estimate and J times the classical likelihood score divided by F. Their cross moment uses the Jacobian identity. For the second, the three diagonal deficits in the eigenbasis are nonnegative and each pair sums to at least B d_m by independence and averaging the frame. If their minimum is ≥B d_m/2 the half-sum bound follows. Otherwise fix that minimum, put both others at least at its complement to B d_m and minimize the resulting linear cost at an endpoint, placing the smallest deficit against the largest weight. For unrestricted joint readout replace B d_m by d_N. The strict statement requires rank at least two. For identity response the factor is 3/2. These are pointwise statements, not lower bounds for the worst risk of a freely biased estimator.

## SS2136E · PROVED · Higher derivatives cannot absorb all of the gap
Use CF2135C's coefficient formula with exact f=m a, d₀=1, d₁=f and d_j=j! (m√a)^j for j≥2. Call these central coefficients K_k. They are valid because the average central inverse-weighted form is b I by balanced rotation and b<1. In fact the same proof by Cauchy on the site forms permits √(ab) instead of √a. Write K'_k for the smaller coefficients. No assumption of orthogonal classical derivatives is made.

For k≥2, a term in the coefficient product with at least one batch of order ≥2 is reduced by a factor at most b. For 2≤k≤B the ratio of the weight with one double and k−2 singletons to the all-singleton weight is

    k(k−1)/[2(B−k+1)a] ≥ 1/[(B−1)a].

For k>B every term has a repeated batch. Thus K'_k≤(1−ε)K_k for all k≥2, with ε=(1−b)/(1+(B−1)a). Order one is unchanged. Applying the simultaneous variance bound with K'_k gives

    V − Σ_{k=1}^N ‖∂^k μ‖²/K_k ≥ ε (V−‖J‖²_Frobenius/F).

Combining with D leaves a positive residual for any response of rank at least two. The first-order loss in D is a measurement obstruction. The retained fraction ε here depends on the chosen majorants. This argument does not assert a strict residual for every tighter choice of higher-order coefficients.

## SS2136F · PROVED · Equality classification
For the central K_k of E, equality holds exactly for a constant estimate at the center or a rank-one response with efficient first-order readout. More precisely, in the rank-one case write J=u vᵀ with v unit. The record must preserve all information F in direction v and the centered estimate must equal u times the classical v-score divided by F almost surely. Necessity follows from E and the squared residual in D. Sufficiency follows from first-order equality and the nonnegativity of all higher terms. If J=0 equality forces V=0. Faithfulness makes null events common to the interior experiment.

For existence, measure each batch total v-score spectrally and add the readings. The summed score has variance F, and its expectation at s is F v·s because each local expectation is affine and the balanced Gram is scalar. Scaling by u/F realizes the stated response with all higher derivatives zero. For ball-valued estimates centered at zero choose a sufficiently small nonzero u since the finite total score is bounded. This does not realize a full-rank response. The original CF2135 uniform constants are strictly larger at order one and no smaller at higher orders, so equality there at the center requires zero variance.

## SS2136G · NUMERICAL · Certificates
[Arithmetic](checks/control.py), [output](experiments/control.txt). The first four quantities per capture are truncated diagnostics in millionths. The central density has no rounded roots and is checked above 10⁻⁸ I. Each derivative error from root rounding has Hilbert–Schmidt norm below 10⁻¹⁰⁷. Hence each score error is below 10⁻⁹⁹ in that norm. The computed score entries have modulus below two. Cauchy in the traces and the product rule bound errors in a,b,g by 10⁻⁸⁰ each. The imaginary score is stored as its real antisymmetric multiplier, so the displayed real commutator in code already divides by i. The outward allowances use the unfavorable endpoint in every quotient.

| Capture | Pair Fisher deficit per 1200-site batch at least | Retained fraction at least | First-order excess for J=I at least | Central hierarchy excess for J=I at least |
|---|---:|---:|---:|---:|
| .9 | .002300 | .060261 | 1.163077·10⁻⁹ | 7.0089·10⁻¹¹ |
| 1 | .002641 | .051206 | 1.003666·10⁻⁹ | 5.1394·10⁻¹¹ |

The first column also holds for one unrestricted 99600-site block, without multiplying it by 83. The last two columns concern independent batch records. The retained fraction is a fraction of the first-order excess certified to remain, not a percentage of total information lost.

## SS2136H · OPEN · Next decision
The shared classical readout fails to attain the exact first-order quantum matrix even though every averaged commutator vanishes. The certified block deficit is constant in absolute units here, so its fraction of the extensive information can vanish. Determine the sharp block-size scaling and whether a version uniform away from the center affects the projected minimax comparison. Independent priority and the four-pillar synthesis remain open.
