# CLOSED · A finite-slew paired receiver with hidden calibration slots
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1489-4 through explicit restricted controls. Numerical margins chosen after design. Use the 1471 mixed disk, independent fresh baths and forgotten random frames. Retain trusted local axes, perfect occupation labels and independent outcomes conditional on the exogenous instrument schedule. Disk loss is squared Euclidean distance on the first harmonic, with no additional promise on its radius.

## CT1490A · PROVED · Loading the measured field
For each independent line of 1467 A in aperture units take b=√(8 log(2)/3) sin²(πu), 0≤u≤1. The emitted normalized field column is f=√2 b exp(−∫₀ᵘ b²/2), by the homogeneous Markov equation and total action log 2. Use an initially empty downstream register with

    D=.2+.8∫₀ᵘ f²,    c=√.8 f/√D.

Its terminal field row is c exp(−∫ᵤ¹ c²/2)=√.8 f since c²=D'/D, D(1)=1. Its initial vacuum amplitude is √.2. Thus the loader implements the original 80 percent collection once, without an ideal storage transfer in series. This requires a one-way line with matched delay, no dispersion, and independent empty capture levels. The full-line bath need not be vacuum. Since b<1.37 and |b'|<4.31, |f|<2 and |f'|≤√2(4.31+1.37³/2)<8. Therefore c<4 and |c'|≤2|f'|+c³/2<48. Both endpoints have zero coupling and derivative. For physical aperture τ the required caps are 4/√τ and 48/τ^(3/2) in Markov amplitude and slew. This bounds slew, not Fourier support.

Allow additional common independent vacuum attenuation ξ_i per orbital between capture and analysis, with .995≤ξ_i≤1 in probability. The charge-two coherence Hθ becomes ξ_i²Hθ, H=1/25. Indeed the only off-diagonal is between disjoint words so no common occupied orbital can be lost. The other input charge blocks are diagonal after frame averaging (diagonal source terms are phase invariant and the sole coherence has four nonzero orbital phase weights). For each two-word diagonal only supersets can feed it. Their total probability is ≤1 and losing at least one specified extra orbital costs at most 1−ξ_i per superset. Hence every such diagonal is ≤ξ_i²(P★+1−ξ_i)≤P★+.005, P★=56/625.

## CT1490B · PROVED · Joint phase randomization
In the logical one-electron-per-pair sector let C be the ideal controlled sign. Slot i applies C followed by an arbitrary random diagonal unitary D_i independent of private coins. Before the pulse apply uniform bit flips X^a on the two rails, after it apply C X^a C (a product of local Pauli operations up to phase). The residual after C is X^a D_i X^a. Expand D_i=Σ d_b Z^b in the four diagonal characters. Averaging the conjugations cancels unequal characters by orthogonality. The residual is a classical sign mixture with probabilities E|d_b|². All controls preserve logical membership. This argument neither reveals the noise nor assumes independent endpoint signs.

Write x_i,y_i for the two mean signs and v_i=(x_i+y_i)/2. Use the local rotations of 1478 A, selecting a uniform coordinate j and privately reversing its sign by polarity σ. Count both X outcomes I,J. Set S=σ(I+J)/2, zero outside the logical sector. The two pulled-back observables are signed XX and −YY with the respective multipliers. Consequently

    E[S | j]=2H ξ_i² v_i θ_j,    E S² ≤ 2(P★+.005).

For the second bound average polarity to remove coherence. The selected equal-sign event has rank two within the logical block, whose remaining density has norm at most P★+.005 by A. No conditioning on successful loading occurs. The signal vector S e_j/H thus has mean ξ_i² v_i θ and second moment ≤118.25.

For a reference load one uniform random logical bit in + and the other in 0 directly before the randomized gate. Read X on the selected bit. The ideal gate acts trivially, so its mean is v_i. Allow actual means within .002 of v_i. This costs a known local Slater preparation and assumes transferable gate noise. A reference bypassing storage cannot certify ξ_i.

## CT1490C · CONDITIONAL · A physical sufficient window
Take diagonal excess phase exp(−iδ_i n₂n₄), |δ_i|≤.28, and additional independent-of-area random endpoint phases whose first moments are real ≥.92 on each rail. They may be mutually correlated. For a flip of one bit the opposite bit is uniformly averaged by the character twirl, giving multiplier at least .92(1+cos δ_i)/2≥.92(1−.28²/4)>.90. A commuting dephasing model with marginal attenuation exp(−Γ_j T) suffices when max Γ_j T≤.08. By 1472 B a sin² interaction pulse with integral π+δ_i fits peak angular rate G and slew B when

    max(7/G,√(22/B)) ≤ T ≤ .08/max Γ_j.

At zero rates omit the upper restriction. Local one-body unitaries can each use one additional T slot by a Hermitian logarithm of norm ≤π with the same normalized envelope, peak ≤2π/T and slew ≤2π²/T². Combine all local operations before and after the interaction into two layers per pair after frame inversion. The model requires the stated storage survival across the entire holding sequence and no unpriced decoherence outside the specified channel. The available control window is a sufficient design condition, not a measured device property.

## CT1490D · PROVED · Finite budget under explicit transfer assumptions
Assume 0≤v_i≤1 with population mean μ≥.90. Use 5000 uniformly hidden reference slots out of N=100000, leaving n=95000 signals. As in 1473 B let d be signal-subset mean contrast, R the reference average, e the reference-subset average mismatch and U=R−e. The subset variance bound there gives

    E[(clip-to-unit-top-tenth(U)−d)²] ≤
    [1−.9²+.004+((N²+5000²)/(n(N−1))−1) .09]/5000 < .0064².

Here population variance is ≤μ(1−μ)≤.09. The reference noise and random allocation are both included. Define w=(1−.995²)/2. Divide the signal vector average by g=clip-to-unit-top-tenth(R)−w and project to the unit disk. Since the true signal-subset mean of ξ_i²v_i differs from d by a value in [−2w,0], its RMS discrepancy from g is at most .0064+.002+w. Conditional signal noise is centered given reference records and allocation. Thus worst squared risk is at most

    [118.25/95000+(.0064+.002+w)²]/(.9−w)² < .00179.

The 1478 B adaptive passive floor exceeds .00194 with all 100000 signals, even before additional storage loss (vacuum attenuation is a passive operation available to that class). This prices calibration of the average gate response, not validation of the transfer premise, source, frame or loader. A common-mode loss bound is essential to this proof. At ξ=0 all signal records are vacuum and a perfect gate reference remains possible, giving identical records for opposite disk points and worst risk at least one by the midpoint identity.

Next replace the externally assumed uniform storage survival by information in the recorded charge sectors, allowing unknown bath weights. No claim of hardware readiness, novelty or universal uncertainty follows.
