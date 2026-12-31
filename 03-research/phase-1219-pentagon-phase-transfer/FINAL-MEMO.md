# CLOSED · Cyclic phase transfer on a common ten-port frame

## Record check

[Design](DESIGN.md), [screen](bibliography/), [uniform Gaussian certificate](../phase-1218-uniform-pair-frame/FINAL-MEMO.md), [reward convention](../phase-1209-blind-network-gap/FINAL-MEMO.md), [gate](../phase-1207-exchange-phase-transfer/FINAL-MEMO.md). Independent equatorial electron with unknown uniform phase θ and two ancillary particles on four modes with γ=I/2. Four extra inputs are empty. One fixed passive network, no branch label, all occupation strings counted. Scores are mean directional rewards with unit-ball reports.

## PT1219A · PROVED · State and embedding

Let s be the real uniform unit vector on five rows and V any real five-by-four orthonormal basis of its orthogonal complement. Send the two signal columns to (s,0),(0,s) and the four ancillary columns to (V,V)/√2. Complete to a unitary on ten ports. Every row sees at most one signal rail and hence its mean is phase blind.

Index rows modulo five. Define the skew matrix W by W_jk=c_{k−j}/√10 with

    c=(0,1,i,−i,−1).

It has zero row sums. Its cyclic row autocorrelations before normalization are 4 at zero and −1 at offsets one and two (the other offsets follow by conjugation). Hence WW*=(I−ss*)/2. Take the two-electron amplitudes on ordered pairs a<b to be the upper triangle of F=Vᵀ W V. Then FF*=I/2, so the sum of squared amplitudes is Tr(FF*)/2=1, and the particle density is I/2 by annihilating one orbital in the wedge expansion. The state is orthogonal to the signal orbitals and has fixed charge. A possible ideal preparation starts in any basis determinant e, phases the target ψ to make ⟨e,ψ⟩ real nonnegative and writes ψ=cos α e+sin α f with f orthogonal and normalized. The bounded Hamiltonian iℏg(|f⟩⟨e|−|e⟩⟨f|) rotates e to ψ at gt=α. Each determinant transition on this sector is a two-creation two-annihilation monomial. This specifies a packet model only.

## PT1219B · PROVED · Strict common-receiver separation

In output coordinates each of the four blocks of the skew ancillary matrix is W/2 since VFVᵀ=W. For left rows j<k and right singleton l, the two basis-signal amplitudes in signal-first creation order are

    u=(W_kl−W_jl)/(2√5),      v=W_jk/(2√5).

These follow by expanding the three-row wedge. A common sign from a different fixed creation order has no effect. For each outcome put z=u conjugate(v) and report (Re z,Im z)/|z| for nonzero z, zero otherwise, using the analogous amplitudes on the opposite sector. The probability is constant plus Re(exp(−iθ)z). Thus the mean reward contribution is |z|/2. Extreme left counts contribute zero because only one branch is possible. Swapping the two sides interchanges the branches, leaving absolute products unchanged.

For j=0,k=1 the five moduli √10 |W_kl−W_jl| are 1,1,√2,2,√2. For j=0,k=2 they are 1,2,1,√2,√2. Translation and reversing the pair cover all ten pairs. Therefore summing over both sectors with the factor one half gives

    H_coh = 10(4+2√2)/200 = (2+√2)/10 > 341/1000.

This improves the previous constructive benchmark 1/3. On this identical frame every matched convex Gaussian input, even with its own optimized decoder, satisfies

    H_G ≤ √(1+1/√2)/4 < 327/1000

by UP1218B. The ratio of the coherent score to that ceiling is strictly greater than 1.04 by the rational bounds. The separation does not establish optimality of this state or an advantage over a different unrestricted network.

## PT1219C · PROVED · Independent thinning and finite validation

Retain the fixed ideal decoder above and report zero on records with fewer or more than three detections. For independent output thinning of common known efficiency η with no spurious counts the ideal three-electron score scales by η³ because a retained triple requires every particle to survive. The same scaling holds for this decoder on the matched null. This need not be the best decoder for noisy controls.

For a concrete validation model use the gate of EP1207B on all ten independent channels with ΩT₀=200π, common gate and matched spectral projection. The signal and ancillary input packets are the normalized positive-band projections, with four additional empty packets. Each captured annihilator combines its packet with an independent residual, with squared overlap p≥1−1/40000 by the sine envelope second moment. The product residual state is gauge-invariant Gaussian with scalar one-body matrix since channels are independent and identical. The passive mixer therefore commutes with capture in distribution by rotating the residual modes as well. In the ideal output occupation basis the captured law is an independent bit channel with empty click b and occupied click p+b, 0≤b≤1−p. This follows by pulling back products of distinct occupation projectors and using inclusion-exclusion. Coupling to ideal counts changes any bit with probability at most 1−p. Subsequent common thinning cannot increase the coupling error. Hence the score differs from the thinned ideal by at most 20/40000=1/2000, using reward range two. The control cost per temporal mode is RMS angular frequency √(Ω²+π²/T₀²). No device bandwidth in hertz is inferred without T₀.

Set η=97/100 and compare the empirical mean to (334/1000)η³. Both expectation margins exceed 57/10000 since η³>91/100 and (7/1000)(91/100)−1/2000>57/10000. Use independent uniform phases or independently randomized quadrature probes at multiples of π/2, hidden from the receiver and revealed only to evaluate the score. Each outcome probability is affine in (cos θ,sin θ) by linearity on the independent signal density. Both priors give the same mean and second moment of the reward since odd moments through degree three vanish and the second matrix is I/2. Thus the reward has variance at most 1/2 for either hypothesis. There is no filtering of shots.

For completeness let Z be either signed centered reward, |Z|≤2. For 0<t<3/2, expanding the exponential and using k!≥2·3^(k−2) for k≥2 gives

    log E exp(tZ) ≤ t²/[4(1−2t/3)].

Independence and exponential Markov with t=d/(1/2+2d/3) bound each one-sided error at margin d by exp(−N d²/(1+4d/3)). For d=57/10000 and N=100000 the exponent magnitude exceeds 3, hence each error is below 1/20 (the exponential series for exp(3) through degree eight already exceeds 20). This is a predicted validation budget conditional on trusted source independence, calibrated unitary, fixed charge and one-body matrix, common gate and known loss. It budgets no separate calibration shots and does not establish a realistic hardware gate.

## OPEN

A matched Gaussian competitor may change the network. The target for excluding all such competitors is now (2+√2)/10. Determine whether arbitrary empty-port dilations can meet it, and price calibration errors and resources. No contextuality conclusion follows from a trusted fixed network alone. No experimental data or priority claim.
