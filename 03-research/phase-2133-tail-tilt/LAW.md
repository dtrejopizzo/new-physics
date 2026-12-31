# Pricing the boundary by a radial change of input
## Record check
[Design](DESIGN.md), [screen](bibliography/), [BE2132](../phase-2132-boundary-exclusion/LAW.md), [PR2130E](../phase-2130-projected-replacement/LAW.md), [UB2127](../phase-2127-unknown-bath/LAW.md), [FR2128](../phase-2128-finite-risk/LAW.md), [PT2131G](../phase-2131-projection-transform/LAW.md). Shift size and the radial envelope were chosen during analysis. Priority open, including comparison to likelihood-ratio risk inequalities.

## TT2133A · CONDITIONAL · Decision setting
Keep the projected PR2130 experiment and the four UB2127F rational fits. The incident Bloch vector is r n with n unit, 0≤r≤R=100000^(−1/4). The estimator y before projection uses the gains α+k H_{−i} and orientation subtraction λT. Work first with the line readout at fixed bath, multiplier, and independent Gaussian diffusion within the cap. Include the outer frame in the record and express y back in incident coordinates. B=83 batches contain m=1200 independent copies each, with fixed balanced proper signed loader permutations in every batch. No quantum memory crosses a batch boundary. Classical postprocessing can couple all batches.

Compare the record laws P at r and Q at r+δ, δ=.008, in the same direction with the same receiver. This auxiliary input lies inside the physical unit ball, even when outside the decision region. It is used only in the proof. No extra samples or calibration oracle are supplied.

## TT2133B · PROVED · Directional lower bound on projection savings
Write Π for projection onto the local ball. The projection inequality gives

    E_P[|y−rn|²−|Πy−rn|²] ≥ E_P[(n·y−R)₊²]
        ≥ (E_Q[n·y]−R)₊² / E_P[(dQ/dP)²].

The first step uses the squared distance to the ball, which dominates squared distance to its supporting halfspace. The second applies Cauchy to the nonnegative excess times the likelihood ratio. Absolute continuity follows from full-rank incident densities and the same channel and measurement. This bound remains finite for vanishing inward bias. It can vanish if the auxiliary response does not reach the supporting plane.

## TT2133C · PROVED · Batch collision bound
For a faithful state σ let Sσ(H)=(σH+Hσ)/2 and write Iσ(D)=tr D Sσ⁻¹(D) for Hermitian perturbations. It equals the supremum of 2 tr DH−tr σH² over Hermitian H by completing the square. It contracts under channels: pull back the test and use the unital adjoint square inequality, obtained by inserting the complementary projection in an isometric dilation. For an arbitrary measurement the same proof uses bounded scalar tests and then truncation, giving the classical integral of squared density perturbation divided by the original density. For a difference of normalized laws this integral equals the likelihood second moment minus one.

Expand the tilted product of m output triples minus the original product into singleton terms δD_j on one site and the remainder with two or more differentiated sites. The inverse S of the singleton sum is the sum of local scores tensored with identities, by direct substitution. Every higher-order term has zero pairing with this sum because at least one untouched derivative in its trace is traceless. Distinct singleton scores also pair to zero. Thus the metric cost is the sum of singleton costs plus the remainder cost, before measurement.

The remainder is the channel image of the corresponding incident remainder. In the radial eigenbasis the two incident states commute. The single-site density ratio is 1+δL with mean-one ratio, E L=0 and E L²=1/(1−r²) from probabilities (1±r)/2. Products on different subsets are orthogonal under the initial product law. Consequently the incident remainder cost is exactly

    (1+z)^m−1−m z,    z=δ²/(1−r²).

Contraction bounds the output remainder by this number. Orthogonality after measurement is neither required nor assumed.

## TT2133D · PROVED · Balanced singleton cost
Write σ for the central triple, D(v) for its directional derivative at loaded unit direction v, and A_v=Sσ^(−1/2) S_{D(v)} Sσ^(−1/2). Affinity and positivity at opposite inputs imply −I≤A_v≤I, as in PR2130E. For |r|<1 the spectral inequality

    (I+r A_v)⁻¹ ≤ (I−r A_v)/(1−r²)

follows by multiplication on each eigenspace. Sandwich with Sσ^(−1/2)D(v). The linear correction in r is a homogeneous cubic in v. Its average over the 24 proper signed permutations vanishes: even sign flips remove all monomials except the product of the three coordinates, and its sign changes under odd permutations with compensating sign. The quadratic term averages to one third the central trace information. The same estimate holds conditional on any outer frame. Opposite individual directions need not both occur in the orbit.

Central trace information is convex in the joint state and derivative tuple by the variational expression in C. The tuple is a bilinear interpolation of the four bath corners. The [check](checks/control.py) solves their central score equations exactly using the PR2130E conventions, including the imaginary coefficient pairing, positive pivot test above 10⁻⁸ and 10⁻⁹⁰ root allowance. The central trace divided by three is below H=.288 or .329 at .9 or unit capture. Therefore the singleton cost per batch is at most m z H.

Conditional batch independence before postprocessing now gives

    E_P[(dQ/dP)²] ≤ [1+m z H+(1+z)^m−1−m z]^B.

The common frame has identical law and the bound is uniform in it. The public record may include all marks. Replacing z by its outer-radius upper bound and rounding the batch cost upward gives total bounds 7.910793 and 10.211985. Applying a single unrestricted input-product bound instead would lose the output information reduction in the leading term.

## TT2133E · PROVED · Response and radial envelope
The exact line mean along n at any physical radius r' equals r' times

    ρ=(α+k h)c t − λ h/3.

The gain excludes its own batch, the tag mean h is unchanged by balanced loading, and the outer frame averages the response as in JM2126B. This is an affine-channel identity, so no local extrapolation of a fitted response is needed. In the UB2127 matrix notation the first factor c t is minus entry (0,3) divided by squared radius, with zero-based indices. The replay uses a nonzero outer endpoint and the same contractions as UB2127. The three response errors below 2·10⁻¹⁵ each and gains below 31 fit the 10⁻¹¹ allowance. Degree-four interpolation in each bath variable and exact Bernstein enclosure in c give a global positive lower bound ρ₋.

Let u=r/R. Enclose the three radial Bernstein controls of the raw line risk separately over the full nuisance box as in UB2127E, including its matrix allowance. Radial variable is u². Independent additive diffusion only increases raw squared risk, and the mean stays fixed. If the increasing upper controls are C₀,C₁,C₂, set S=min(C₂−C₀,2(C₂−C₁)). Comparing the three controls bounds the raw risk by C₂−S(1−u²). The uniform perturbation is added to all controls because they form a partition of unity, not by assuming small coefficient error.

## TT2133F · PROVED · Finite apparatus and adverse errors
Use FR2128 with the 30-bit midpoint offsets. The finite unmasked projection saving differs from the line saving by at most 10⁻¹⁴‖(α,k,λ,1)‖²+10⁻¹¹ by FR2128C and PT2131G. The finite raw upper costs a further 10⁻¹⁴ times that squared norm. Together these are below 10⁻¹⁰ for the displayed fits. The probability of any paired mask is at most 3Bq with q=15m(7·10⁻⁶)²/4. Flags are independent of the ideal acquisition under the exogenous model. On masked records use nonnegative projection savings, on the no-mask event retain the unmasked lower bound. Charge the raw paired increase by FR2128F with the verified RMS gains and absolute gain bound 31. Finally add 4R²·.00002 for projected full-record TV. This argument does not assume mask monotonicity of the projected risk.

With R₋=.056234, R₊=.056235, a=ρ₋R₋, d=R₊−ρ₋δ and F=(1−3Bq) divided by the collision upper bound, the credit against C₂ before additive costs is at least the minimum of

    S(1−u²)+F(a u−d)₊²,    0≤u≤1.

The check verifies 0<d<a and F a²>S. The expression decreases until d/a, then has a convex quadratic branch minimized at min(1,Fad/(Fa²−S)). This handles the interior maximum of projected risk without assuming a boundary optimizer.

## TT2133G · NUMERICAL · Strict comparison across decision classes
[Output](experiments/control.txt). Squared errors in trillionths, outward rounded. The last column is the FR2128G lower bound for the entire unprojected joint family with no additional faults beyond diffusion. The projected upper includes the larger full-record TV budget and paired phases.

| Capture | Fit | Uniform credit lower | Projected worst upper | Raw joint minimax lower |
|---|---|---:|---:|---:|
| .9 | Baseline | 1357350 | 193099598 | 194089602 |
| .9 | Joint | 1356990 | 193037075 | 194089602 |
| 1 | Baseline | 1244873 | 168686741 | 169579461 |
| 1 | Joint | 1243894 | 168630605 | 169579461 |

At either capture, a projected baseline with no orientation term beats every unprojected affine joint fit in worst risk, even giving the latter the smaller noise class. Both estimators use the tag count. This is an advantage from exploiting a known local state constraint. The two projected upper bounds do not establish an ordering of the two projected optima.

## TT2133H · OPEN · Next test
A projected lower bound must now account for the boundary saving. Test interior radial priors and conditional moment bounds against these upper certificates. Independent priority and the four-pillar verdict remain open.
