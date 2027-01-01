# The price of identifying the spectator channel
## Record check
[Design](DESIGN.md), [screen](bibliography/), [jitter collision and tomography](../phase-2185-rotation-chords/LAW.md), [continuum model and prior](../phase-2184-orbital-orbit/LAW.md), [matched budget](../phase-2183-click-extrapolation/LAW.md), [angle cost](../phase-2182-joint-audit/LAW.md), [binomial rule](../phase-2180-source-audit/LAW.md), [adaptive comparator](../phase-2179-singlet-feedback/LAW.md), [exchange moments](../phase-2172-exchange-symmetry/LAW.md). Internal derivations. Control counts, coefficients and cutoff exploratory. No priority claim.

## RF2186A · CONDITIONAL · Two information budgets
Use RC2185A's independent two-orbital pairs in the positive-band embedding. The unknown marginal s ranges over |s|≤.15 with equal registers and a fixed physical correlation tensor T throughout that ball. Put h=−tr(T)/3. Each independent Bernoulli p spectator, .47≤p≤.53, rotates its site by π+δ+ξ_i when occupied. The common offset satisfies |δ|≤.2. Fresh site jitters are independent and symmetric about zero, independent of flags, with |ξ_i|≤b≤.2. Their distributions may differ by site. The independent click efficiencies are unknown, in [.95,1] with no false positives. Keep the logged fair switch and q=.9702 independent signal survival per site.

First allow n pairs with one flag per site and m independent true Bernoulli p occupation samples from the same stationary loading law. These samples do not include incident signal states. Then remove that external information and change the detector by recording redundant syndrome bits of the same classical occupation. The two experiments have different resources. All readout is after the collision. No recovery claim here concerns a single unknown copy.

## RF2186B · PROVED · A calibrated inverse without knowledge of the phase law
Condition on a fixed detector assignment and bypass feedback. From the click probability x_i=pη_i and p, obtain g_i=(1−p)/(1−x_i). With C_ab the normalized signal state in flag cell a,b, use RC2185D's signed sum

    ρ=Σ l₁(a) l₂(b) C_ab,    l_i(0)=1/g_i,    l_i(1)=1−1/g_i.

Indeed the silent channel is g_i I+(1−g_i)U_i, where U_i is now the occupied channel averaged over the jitter, also present on clicks. Subtraction cancels U_i exactly. The argument requires conditional independence of detection and the signal action given occupation. It works for arbitrary independent occupied channels. Negative coefficients implement an estimator on tomography data and need not define a physical inverse channel.

Using cell tomography as in RC2185E gives uniform mean squared cell error O(1/n). Estimate p and x_i by frequencies clipped to their allowed intervals, using a fixed interior default if m=0. With the physical detector labels the frequency squared errors are O(1/(m+1)) and O(1/n). The weights are bounded and Lipschitz on this rectangle since 1−p≥.47. Expanding the plug-in error and using bounded true density norms gives squared risk O(1/n+1/(m+1)) for the marginal. Correlation of fitted rates with cell observations does not affect this deterministic norm bound.

## RF2186C · PROVED · Sharp rate for external calibration
The minimax squared marginal risk, uniformly for n≥1, m≥0, 0≤b≤.2, has order

    1/n + min{b⁴, 1/(m+1)}.

For the second upper option, fit the closest tuple of noiseless unitary cells as in RC2185E, with rotations π+δ. The least rotation magnitude exceeds π−.21. On a local Pauli expansion the averaged channel contracts the two perpendicular directions by c_i=E cos ξ_i∈[1−b²/2,1]. Its induced Hilbert–Schmidt norm difference from the noiseless channel is at most b²/2. Telescoping the two contractions shifts each cell by at most b². Thus the fitted coherent tuple is within twice empirical error plus twice b² of the true coherent counterpart. The uniform Lipschitz estimate RC2185E gives O(1/n+b⁴) without using m. Choose the better bound using the declared noise envelope.

For necessity the 1/n prior bound of OO2184G with full input access holds on a fixed isotropic subfamily even given the nuisance. For b>0 use RC2185G with c=1−u,

    u=min{b²/4, .01/√(m+1)}.

This lies on the matched path since c≥.99 and cos b≤1−b²/4. The complete post-collision signal and flag laws coincide. Only the m calibration samples differ, with |p_A−p_B|=u/(4c). Square-root Bernoulli vectors have squared distance at most 2|p_A−p_B|²/(4×.47) by rationalizing each difference. Product total variation is at most √m times their distance by Cauchy–Schwarz on sums and differences of square roots and the product overlap. It is below .01. The transverse marginals can be .15u apart. Nearest-point testing gives risk at least (.15u)²(.99)/8. The maximum of the two lower bounds dominates half their sum. At b=0 the first bound suffices. In particular fixed positive jitter requires calibration sample size of order at least n to retain the 1/n rate in this experiment. Arbitrarily many bare click counts cannot replace these labels.

## RF2186D · PROVED · Two readings remove the exact ambiguity
Suppose a site supplies two flags A,B with no false positives and independent detection errors conditional on the same occupation. Each has fixed efficiency ≥.95. Then

    p=Pr(A=1) Pr(B=1)/Pr(A=B=1).

The denominator exceeds .42. Use frequencies with the denominator clipped below at .42 and the result clipped to [.47,.53]. The same Lipschitz argument gives O(1/n) squared error. Use B for the rate fit and keep A on every trial for the ordinary single-flag tomography in B. The 1/n lower bound still holds. This establishes the rate without an independent calibration source. If all reported bits are copies of one noisy flag, their joint law contains no extra information and RC2185G still applies. Conditional independence is a physical assumption, not certified by counting duplicate bits.

An ideal charge-conserving realization of redundant records starts each ancillary dual rail in |10〉. A controlled swap of its rails conditioned on the original number projector writes the occupation into the second rail. Algebraically this is (I−P)⊗I+P⊗X on the one-electron pointer sector, extended by the identity on other sectors. It is unitary and preserves total charge. With control diagonal in the previously coupled occupation, reading the target rail samples the classical bit. Three such pointers and the original destructive reading yield four opportunities, without copying the electron's arbitrary quantum state. Independent misses, faithful writes, storage and the absence of unwanted back-action on the signal are assumed. This circuit is a model, not a device validation.

## RF2186E · PROVED · Finite four-reading audit
Use N=88000 pairs and the logical OR of four conditionally independent readings at each site. Miss probability given occupation is at most 1/20⁴. Assume stationary read efficiencies, independent across sites conditional on the assignment, and use detector banks exchanged by the fair switch. For a silent site the posterior occupation probability is at most (.53/.47)/20⁴. Thus conditional on two silent sites the chance of any occupation is below .000015. No phase correction is applied to these pairs. Their cube singlet probability differs from (1+3h)/4 by at most .000015 regardless of jitter. All complete two-silent pairs enter the cube branch below.

Use the first 17600 such pairs if available and otherwise make no declaration. At h≤.686 the singlet probability is at most .764515, and at h=.70 it is at least .774985. Ignoring assignment in this statistic yields iid selected indicators by independent trials and the identical two-silent branch in both blocks. Apply SA2180F's randomized binomial test at size .05 on these two probabilities. Declare above 13548 singlets and randomize at equality with probability (.05−null upper tail strictly above)/null mass at equality. Availability has mean at least μ=Nq²(.47)². The probability of a shortfall is at most exp(−(μ−17600)²/(2μ))<1/390000 by the same binomial estimate as SC2179F. Monotonicity in the singlet probability gives the uniform guarantees in H.

## RF2186F · PROVED · Unequal jitter and the exchange pilot
For reconstruction assume h≥.686. Write k=−(Txx+Tyy)/2, z=−Tzz, a_s=(Txy−Tyx)/2. By XS2172B, .679≤k≤.70, z≤.70. We also need |a_s|≤.25. In the Bell basis consisting of the singlet S and triplets j=(σ_j⊗I)S, the singlet diagonal is s₀=(1+3h)/4 and triplet entries t_j=(1−3h−2Tjj)/4≤.0855. The singlet-z entry has magnitude |a_s|/2 by the Pauli product rule. Compress to S,y,z at marginal ±.15 along x. The marginal term couples y and z with imaginary magnitude .075 and opposite signs, with zero singlet row. Conjugate the negative-marginal compression by diag(1,−1,1) and average. This removes the fixed S-y and y-z entries and keeps the marginal coupling and S-z entry. Positivity by the Schur complement gives

    |a_s|²≤4s₀(t_z−.075²/t_y)≤4×.775(.0855−.075²/.0855)<.25².

Here t_y>0 follows from the nonzero retained y-z coupling.

Use the first 1500 pairs for click calibration and cube acquisition. On the main n=86500 pairs keep JA2182's signed exchange pilot with probability α=.17 on discordant OR flags only, before any correction. Else apply a trusted π flip to clicked registers and take the cube record. Keep complete pairs only. Let c̄=(c₁+c₂)/2 with c_i=E cos ξ_i≥.98. Compare to an ideal routing using actual occupations. Its discordance probability is P=2p(1−p)≥.4982 and data probability w=1−αP≥.915. A pair's routing or correction can differ only on a miss event of probability ≤1.06/20⁴=:ε. Actual data and pilot probabilities before survival are ≥.914 and ≥α×.498 respectively. For a statistic bounded by B in modulus the conditional mean changes by at most 2Bε divided by the actual branch probability: couple the two subprobability laws, remove their common mass and renormalize. This also applies to conditional population multipliers of modulus ≤1.

In the ideal pilot the two possible occupied sites are equally likely. XS2172C gives mean k c̄ sin δ plus a signed skew term of magnitude ≤|a_s| |c₁−c₂|/2≤.0025. The actual signed mean μ_H therefore differs from k c̄ sin δ by at most .0025+.00017. Its magnitude is below .146 and its second moment ≤.85 since z is unchanged.

## RF2186G · PROVED · Shared reconstruction bound
In ideal data the occupied fraction per register is d=.5+(p−.5)/w, hence |d−.5|≤.034. The conditional transverse multiplier is m₀=1−d+d c̄ exp(iδ). Actual multiplier m differs by ≤.000016. Its modulus lies in [.984,1] by projection onto the half-angle direction. Each cube coordinate has second moment at most

    V=1−h+(2/3)(.70×.031+.25×.001)+.00003.

Indeed the relative cosine loss averaged in ideal data is bounded by .04[p²+(1−α)P]/w<.031 since both c₁c₂ and c_i cos δ exceed .96. The relative sine mean is bounded by (1−α)p(1−p)|c₁−c₂||sin δ|/w<.001. Apply the rotated trace formula XS2172C and the cube moment 4(1−singlet probability)/3, bounded by 4/3 on each configuration. The miss perturbation then costs less than .00003.

From complete initial pairs estimate x, the mean OR click probability per site, by the mean of both flags. Put ℓ̂=1.6 x̂−.07, ℓ=1.6x−.07. Rotate the main cube transverse mean back by ℓ̂ times the signed pilot mean, divide the transverse part by .992 and keep the axial mean unchanged. Project onto the ball and return zero on any empty required sample. The audit is still performed. Since |x−p|≤.53/20⁴, .915≤w≤.916 and |p−.5|≤.03, we have |d−.684ℓ|≤.0009 and 0<ℓ≤.778.

Put f=d c̄/(1−d+d c̄). Then |f−d|≤.0051 and |2f−1|≤.079. The ideal angle is δ/2+atan((2f−1)tan(δ/2)). Its distance from fδ is ≤.079(.1/.995−.1)+(.079×.1/.995)³/3. The actual angle changes by at most arcsin(.000016/.984)<.000017. Thus the total distance to fδ is ≤.000080. Since |k c̄−.684|≤.019 and |sin δ−δ|≤1/750, the absolute bias in the estimated angle is at most

    E=.000080+.006/5+.778(.019/5+.70/750+.0025+.00017).

Let F(j,r)=(1+3/(jq²r))/(jq²r), Vℓ=1.6² F(1500,1)/8. The initial click average has the stated variance bound after detector ordering. By JA2182C the pilot angle variance with positive counts costs at most

    L=(.778²+Vℓ) .85 F(n,α×.498)+Vℓ×.146².

Conditional on counts the three samples are independent. The polar squared chord inequality and empirical variance bound give scaled unconditional risk at most

    2N V (1+2/.992²) F(n,.914) + 3960[(.008/.992)²+(L+E²)/.992]+10⁻⁹.

All three required counts have means above 1400, so the last allowance covers empty counts by the exponential estimate. This finite procedure uses a fixed envelope for amplitude. The asymptotic estimator of D is a different procedure.

## RF2186H · NUMERICAL · Decision and accounting
[Replay](checks/control.py), [output](experiments/control.txt). Integer binomial recurrence at the exact randomized boundary certifies power ≥.951004 including availability. The scaled worst risk 2N times mean squared Bloch error at h≥.686 is ≤3.130017. Conditional on declaration at h=.70 it is ≤3.185697 by division of the unrounded endpoint bound by the power floor. The unconditional adaptive separable floor 3.326019 of [2183](../phase-2183-click-extrapolation/experiments/control.txt) still applies to the fixed terminal menu with fresh fair coin: even granting the comparator all occupations, jitter realizations and read bits leaves a mixture of independent local rotations before the cube or exchange. These labels carry no marginal score. This gives over 5.89 percent separation relative to the floor. No unrestricted separable POVM comparison is made.

The construction uses 88000 pair shots, 176000 incident signal electrons and up to 704000 spectator bit readings. The D implementation requires 528000 prepared pointer electrons and controlled swaps in addition to the original spectators, up to 176000 clicked corrections and 88000 pair analyses. This does not certify gate speed, total energy feasibility or a macroscopic advantage within 100000 individual electrons. Next test whether a shared spectator blind event can be identified or bounded independently. Priority and hardware validation remain open.
