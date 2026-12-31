# CLOSED · Uniform vacuum attenuation changes the pooled optimum

## Record check

[381-1](../phase-381-pooled-information/FINAL-MEMO.md) reopens with loss. [Search](bibliography/). Priority OPEN. Use the same independent real emitters and two caps as PIF1, 98000 data slots with 2000 slots reserved, now with **known** identical vacuum transmission η=.955 on every accessible field mode before any receiver measurement. Passive mode selection commutes with this loss by linearity of the covariance map C↦ηC. There are no protected pre-loss channels, detector offsets or uncertain efficiencies. The results are for a known channel, not the paid drift class of SWC3. No common numerical hardware cap on pulse derivatives is imposed. [Exact check](checks/) independently certifies the inequalities below.

## VLE1 · PROVED · A purification upper bound valid at every mode count

At the disk center and for one unit tangent, the maximum information per trial for arm releases λ₁,λ₂ is bounded by 8√(f(λ₁)f(λ₂)), where for l∈(0,1]

    d=η(2−η),  q=η²(1−l),
    f(l)=(l/2)[(d−q)/((2−η)²−q)+η²l/(d+q)],    f(0)=0.

To see this, enlarge each independent incident environment with covariance F to a pure Gaussian projection with blocks F, √(F(1−F)), √(F(1−F)), 1−F in row order. Its square equals itself. Allow observation of the added modes subject to the same loss. This is an upper bound by simply ignoring them. Apply the original passive evolution, identity on the added modes. The only discarded coordinate per arm in the enlarged experiment is the final memory. By the release unitary, the outgoing signal coordinate is √l times the input dot plus √(1−l) times a unit bath coordinate x. The rest of the enlarged output, orthogonal to the signal coordinate, is unitarily equivalent to the entire complement of x in the bath: the final memory and signal output exhaust the input dot and x plane. By SPF1 the occupation of x is 1/2 for real emission. For the bath projection P, y=2Px−x is a unit vector orthogonal to x, and P interchanges these coordinates up to the matrix with all entries 1/2. The complement reduces P. Thus only one additional mode per arm is necessary in the upper experiment. The independent remainder stays parameter-free after loss. Zero releases give zero directional information and follow separately.

The two eigenvalues per arm after attenuation are p_±(l)=η(1±√(1−l))/2. The signal coordinate has equal squared overlap with the eigenvectors. Each off-arm entry of the tangent in this basis has magnitude η√(λ₁λ₂)/2. By PSC1 the information divided by eight is

    η²λ₁λ₂/4 Σ_{i,j=±} 1/[1−a_i(λ₁)a_j(λ₂)],     a_i=1−2p_i.

Indeed the symmetric weight is (1−a_i a_j)/4 and both conjugate entries contribute. Expand the denominator geometrically. This expression is the inner product of real square-summable sequences with entries ηl(a_+^n+a_-^n)/2, n≥0. Cauchy gives the claimed bound since the diagonal sum simplifies to f(l) by collecting the two equal cross terms. It is not necessary to assume equal allocations to get this upper bound.

## VLE2 · PROVED · Global pooled certificate

The [program](checks/loss.py) proves f(l)≤.42046[−log(1−l)] for every 0≤l<1. It replaces the logarithm by its lower series through degree 24, divides by l and clears the two positive affine denominators. For power coefficients p_i of degree m the Bernstein coefficients on [0,1] are Σ_{i≤j} p_i binomial(j,i)/binomial(m,i), by expanding each monomial with (l+1−l)^(m−i). Repeated midpoint averaging gives the coefficients on the two half intervals by binomial expansion. All coefficients are positive after adaptive subdivision into six intervals. Equality at zero is handled separately.

By arithmetic averaging VLE1 and summing the two pathwise drive bounds, directional information divided by eight is less than 414.14 even with adaptive release and quantum storage as in SPF2. On the signal bank alone the central block is ηI/2 with tangent scaled by η. Thus PIF1 gives the **exact** signal optimum divided by eight as ηS/(2−η), where S is the 784-slot optimum. It remains attainable by passive counts. The full upper bound is over all finite mode choices and does not assume the PIF3 construction.

## VLE3 · PROVED · Finite lower certificate and common schedule

Use 1414 active data slots, λ=.501702 on both arms and the PIF3 real pulse with carrier index 64. Both caps hold by the logarithm series with geometric upper remainder. The control is nonsingular since 1−λ>.49. Grant the same number of slots to both designs and idle the unused ones. Take independent identical stationary seas with τT≤1.25. By the CME2 tail argument ε≤(4/32)¹⁶+exp(−32/1.25)<10⁻¹⁰. The actual central four-mode covariance after loss differs in operator norm by at most ε from the ideal purified two-pair matrix of VLE1 after a fixed quadrature phase choice, since only the cross entries change by η√(1−λ) ε. The tangent is unchanged.

For axis j use the PSC1 quadratic score H_j of that ideal matrix and tangent. Count its four orthogonal eigenmodes on the two actual outgoing pairs. Specifically in channel times temporal coordinates the center is identity on channels times a common matrix, the tangent is σ_j times ηλ times the first temporal projector, and H_j=σ_j⊗D with the same Hermitian D for both axes by the entry formula. Denote the ideal directional information per slot by J=8f(λ). The mean of dΓ(H_j) is exactly J θ_j because of the channel trace and linear dependence on θ. At the center the ideal variance is J. Both ideal occupations and holes exceed .13. Thus J≥.13²||H_j||²_HS. Replacing each covariance factor in the variance trace one at a time changes it by at most 2ε||H_j||²_HS by contraction of the other factor. Put b=1+2ε/.13². The actual central variance is ≤bJ, so by score Cauchy the directional information of 1414 slots all assigned to one axis divided by eight is at least 1414 f(λ)/b>414. The gap to the upper certificate is less than .14 in these units. This lower certificate exceeds 1.129 times the optimized signal value.

For a common record assign 707 slots per axis. Estimate each coordinate by its group mean score divided by J. Linear terms in each variance vanish by the channel trace. The quadratic term is proportional with the same coefficient to Tr[(θ·σ)σ_j(θ·σ)σ_j]=2(θ_j²−θ_other²), hence cancels on summing. Total disk risk is ≤4b/(1414 J). The exact locally unbiased adaptive single-copy signal risk lower bound is 1/[2ηS/(2−η)] at the center: in PIF4 the one-particle block of the central state is now η(2−η)I/4 and both derivatives acquire η. Thus the same trace argument applies. The bound is attained throughout the disk with the equal 784-slot allocation and the matched half-difference estimator divided by ηλ, by the same cancellation. The assisted risk is therefore below 1/1.129 of that comparator. This comparison is not a claim for arbitrary bias under loss.

## OPEN

Uniform attenuation and the source transfer are assumed calibrated. A shared memory implementation can realize the required finite bank by DPA4 with bounded controls, but no comparison under identical numerical slew caps follows here. Test the gain under uncertain transmission and biased strategies. The global certificate does not cover unequal loss between selected modes or active preamplification.
