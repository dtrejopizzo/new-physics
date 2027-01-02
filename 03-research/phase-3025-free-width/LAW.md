# Thermal exclusion without a fixed aspect ratio

## Record check
[Design](DESIGN.md), [screen](bibliography/), [timing](../phase-3020-delay-covariance/LAW.md), [cold comparison](../phase-3021-parallel-transit/LAW.md), [likelihood](../phase-3023-raw-likelihood/LAW.md), [variance](../phase-3024-scale-frontier/LAW.md). Reopen 3024-7 by allowing arbitrary positive aspect ratios. The exact free branch comparison and numerical margins were selected during analysis.

## FW3025A · CONDITIONAL · Two nested tests
Keep the full thermal experiment of 3024A except that packet width a and interaction duration τ are independent. The launch, encoder and output durations remain τ with plateaux enlarged to cover the packet, transit lasts τ+a, and the two lines remain identical. Use the same energy cap, temperature floor, signal oracle, axis and label randomization, fresh baths and shot split.

Apply the following algebraic screens to the design parameters. Let h₀=22/7+.001, u=a/τ, k=βτ/a², p=24k and

    e₀=k(1+u)[24+32h₀·1.18u+(8π₊h₀·1.18+16h₀²·6.5)u²],   π₊=22/7.
    t₀=.573−1260a−2e₀−3p.

First require positive t₀ and the 3021 replay gain .997²·.98⁴·.707(t₀²−4p)≥.181. The second test additionally requires the 3021 grouped lower risk formula with v=(.032+e₀+p)²+2p and 1000v²<1 to exceed 59 times its upper risk formula at fixed g=.181.

These are necessary for retaining those particular certificates verbatim. The constant .573 includes a timing allowance at the original duration. In 3020D the readout charge before mean delay is √2 K times the capture duration. One must recheck it and the pre-motion estimate before using the cold guarantee at changed durations. No assertion of cold sufficiency at arbitrary widths is needed. A reoptimized cold proof with different constants may fall outside both tests.

## FW3025B · PROVED · Aspect ratio elimination
Since the gain prefactor is below .65, t₀²>.527²+4p. Thus t₀−.527>3.4p by dividing by t₀+.527≤2·.573. In particular 1260a+2e₀+6.4p<.046. The bracket of e₀ dominates 24+118u+1100u². Hence

    1260a+k C(u)<.046,    C(u)=201+284u+2436u²+2200u³.

For every u>0, C(u)/u ≥284+2√(201·2436)>1680. Since β=kau, maximizing a(.046−1260a) gives

    β < .046²/(4·1260·1680).

By the unit conversion of 3022B this forces dimensionless temperature T>25000. Neither endpoint u→0 nor u→∞ is omitted. Also p<.0055 and up<.046·24/284.

## FW3025C · PROVED · Thermal transit
By 3023B and 3024C take ν=.0125, square-root commutator bound .126, local count 1.29, first insertion 1.72 and second insertion 1.72(1.29+2+3·1.14). Indeed the occupation sum uses T>25000 and the commutator squared is at most 200ν/√T. The local count is at most (.736+3.144·.126)². The weak derivative argument of 2991C gives the same polynomial as e₀ with phase upper bound 3.144 and these insertion constants. Both nonconstant bracket coefficients are below twice the cold lower coefficients 118 and 1100. Therefore the selected thermal transit error e satisfies e≤2e₀, so e+p<.046. Curvature on an unselected free packet over any duration D costs at most 24βD/a² by the translated packet residual.

## FW3025D · PROVED · Keep the actual free bra
In 3021B the encoder generator vanishes on the first rail zero. Consequently the actual unselected branch is the product of two identical freely dispersed input packets through their separate launches and outputs, with free baths. Retain this exact bra throughout. Compare only the selected ket with the ideally encoded product propagated through the actual apparatus. Its vector error is at most 2p by 3021B. Each free line misses the ideal output interval in norm by at most (4+u)p<.026 from encoder, launch, transit and exit. Hence the free probability of each four-bit result still dominates .248 times the corresponding free bath probability by the interval argument of 3023D.

Use the actual single free line A and ideal-encoder selected line B in x=|⟨A,EB⟩|. The occupied projection norm on B is at most b+e+p with b=.112>√ν. The centered variance argument of 3024D yields

    P=.01+.98ν,
    S=x²+.98²[b(b+.046)+νx]²/[P(1−P)].

Since the bra is unchanged, the weighted norm perturbation of the likelihood costs only 2p. Indeed for each effect M and ket error δ the squared overlap divided by free probability is bounded by ⟨δ,Mδ⟩, summing to at most (2p)². Thus W=1.005 S+2p suffices. The ideal direct product amplitude has modulus x² and its perturbation costs at most 2p by contraction. Use d=.707 max(0,x²−2p) in 3024E. This comparison allows different spatial shapes in A and B.

## FW3025E · PROVED · Price of the original risk guarantee
For the second screen, v≥.0026 would make (1−1000v²)¹⁰⁰ smaller than 59 times even the first term (2/27500+2/22500)/(3·.181/4)² of the cold upper bound. Hence 2p≤v−.032² implies p<.0008. No thermal information was used to impose this condition.

## FW3025F · NUMERICAL · Uniform comparison
The [replay](checks/control.py) checks the scalar inequalities and the envelope (24+82500 W²)/(4(1+25000 d²)) on 10000 closed equal cells of [0,1], using the upper p in both terms, W at the right and d at the left. The [results](experiments/control.txt) bound signal oracle risk divided by raw risk below 37.637 for the gain screen and below 13.961 for the additional risk screen. These uniform upper bounds give no lower bound on gain.

## FW3025G · NO-GO · What remains
Changing the aspect ratio alone while keeping the original cold certificates cannot restore 59 under the stated thermal prices. The larger bounds relative to 3024 reflect enlarged parameter sets and separate relaxations. The argument cannot exclude a useful smaller gain. To test a positive mechanism, next examine whether a bath count over a spatial region can retain interference from many weakly occupied modes at high temperature, pricing the number of measured modes and keeping thermal calibration explicit.
