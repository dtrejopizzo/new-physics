# CLOSED · Tomography from the response odd under exchange reversal

## Record check

[659-1](../phase-659-collision-reset-clock/FINAL-MEMO.md) reopens with a coherent incoming density and incomplete memory readout. [Search limits](bibliography/README.md). The Pauli frame, unassisted comparison and pooled calibration allocation were selected during analysis. [Exact checks](checks/exchange.py), [receipt](experiments/exchange.txt). Priority open.

## CMR1 · PROVED · The retained memory cancels from the odd mean

Use CRC1's charge-preserving exchange on one-electron four-rail registers. Each trial supplies an independent auxiliary density σ to be estimated, or a known standard. The previous memory ρ is arbitrary conditional on the recorded past and initially independent of this fresh auxiliary. Neither its state nor its diagonal is required. The auxiliary is discarded after collision. For a privately chosen fair sign b the unitary cos θ I−ib sin θ F yields on any subnormalized memory ω

    E_b(ω)=cos²θ ω + sin²θ tr(ω) σ + ib sin θ cos θ [ω,σ].

Indeed the partial traces of F(ω⊗σ) and (ω⊗σ)F are σω and ωσ. The commutator is absent in the diagonal law and cancels on forgetting b.

For a traceless two-qubit Pauli C on the four rails take any anticommuting Pauli A and B=iAC, so i[B,A]=2C. Regard A,B,C as X,Y,Z on a logical qubit with a two-dimensional spectator. Before the first read uniformly conjugate by the four spectator Paulis and discard this private choice. This is a passive rail unitary on the one-electron sector. It kills all terms except I,A,B,C by Pauli orthogonality. The resulting average is ρ₀=(I+xA+yB+zC)/4. This randomization depolarizes the spectator. It does not reset the logical qubit.

Measure A with Lüders operators K_a=√((I+aλA)/2), a=±1. Commit a before drawing b. After the collision read B with effects (I+cνB)/2, c=±1. For 0<λ,ν<1 even the conditional operators of both Lüders instruments are full rank. The signed first moment is

    Σ_a a K_a ρ₀ K_a = λ{A,ρ₀}/2 = λ(A+xI)/4.

The off-diagonal blocks in A cancel and the diagonal ones give the anticommutator. Therefore

    E[bac | past,C] = λν sin(2θ) tr(Cσ)/4.

The identity term carrying x drops out of the commutator. No averaging over a postulated stationary distribution is needed. For example an initial logical coherence transverse to A survives its nonselective read multiplied by √(1−λ²); with maximally mixed σ it survives the exchange multiplied by cos²θ. The second read preserves its own axis. The experiment deliberately allows memory, without requiring it as a resource.

The fifteen settings identify σ= (I+Σ_C tr(Cσ)C)/4. This is tomography across preparations, not joint sharp measurement of the fifteen operators. A single shot uses two commuting pointer records in chronological order. An ideal continuum implementation uses two fresh CCR1 blocks in distinct time windows. For a measured rail eigenvalue x=±1 coherently rotate the one-electron pointer from its occupied h orbital to Σ_a √((1+aλx)/2)|a⟩, where |a⟩ are the local-plus and complementary-minus orbitals of [650](../phase-650-complete-compatible-record/FINAL-MEMO.md). This controlled unitary preserves number and extends on the unused orbital by orthogonality. Counting the local plus mode gives exactly K_a because conditional on outcome the pointer state is independent of x. Repeat for B and ν. This requires trusted coherent coupling to both orbitals including the nonlocal partner. It does not establish a compact causal circuit for that coupling.

## CMR2 · PROVED · A sharp restricted response and a control

Use the line σ_t=(I+tC)/4, |t|≤1. Among protocols with classical histories, an unassisted memory, no retained quantum ancilla across the collision, and only the output memory measured, the maximum absolute conditional slope of a bounded exchange-odd score bY, |Y|≤1, is |sin 2θ|/4. Here pre-collision branches are fixed when differentiating the current auxiliary, b is fresh, and the score and branch instruments apart from the explicit factor b cannot depend on b. Indeed for each positive branch ω the averaged signed derivative is i sin θ cos θ [ω,C]/4. Its trace norm is at most 2|sin θ cos θ| tr(ω)/4 by the triangle inequality. Sum over branches and use duality with contractions. CMR1 reaches equality at λ=ν=1. The weak design retains fraction λν of this slope. This is not a bound on all Fisher information, sign-even data or quantum-assisted apparatuses.

Replacing the unitary by the stochastic mixture of identity and swap with the same weights gives zero odd response for every input, including with persistent history. In fact any sign-independent current channel gives zero. If ρ₀=I/4 and σ=σ_t, both marginal pointer means vanish for both signs, whereas the conditional product changes sign. Thus coherence of the exchange can be detected against the matched sign-blind control. A classical device informed of b can simulate the conditional record; this is not a contextuality or beyond-Wick certificate.

## CMR3 · PROVED · Paid finite reconstruction

Choose θ=π/4, λ=ν=.9. Allow independent classical bit errors after each true pointer read. If the probabilities of reporting plus given true plus and true minus are e_i≥.90 and f_i≤.01, the reported sign mean has slope e_i−f_i and offset e_i+f_i−1. Randomly exchange the output labels physically before each noisy read and undo that sign in software. The exchange is an ideal pointer operation after coupling; it leaves the corresponding true memory instrument unchanged. Averaging independent fair exchanges kills each offset. With fixed electronics across frames and standards, the signed product has mean G tr(Cσ) where G=λν(e₁−f₁)(e₂−f₂)/4>.16. The first reported bit never controls the pulse sign.

Use 12000 calibration trials with a known +1 eigenstate of one chosen C in its matched frame. Clip the average signed product to [.16,1]. Use 2400 independent fresh auxiliary copies for each of fifteen settings, dividing the average by the common estimated gain. The conditional means above imply centered martingale innovations of variance at most one, even after the standards. Hence each unknown average error is orthogonal to any function of the calibration transcript. Bounding the denominator below before expanding the squared numerator, then projecting the Pauli inverse to density matrices, gives

    E||σhat−σ||²_HS ≤ (15/2400 + 3/12000)/(4·.16²) < .064.

Here Σ tr(Cσ)²≤3 by purity. This does not assume the estimated gain independent of the unknown averages.

There are 48000 collisions and 96000 binary pointer reads. Under CRC3's dimensionless peak and slew, each pulse takes π/4+1/4 time units. If both pointer interactions, capture, rail operations, fresh auxiliary supply and handling together fit in one further time unit per collision, all trials fit inside 100000 time units. This timing is conditional; CRC3's single-read allowance does not imply the two-read assumption. The design optimizes slope per shot, not per unit time.

## OPEN

Charge the coherent controlled pointer coupling, sign asymmetry and frame-dependent gains. Determine whether a memory-preserving protocol can attain the full information rate under realistic restricted access. No universal law or priority verdict follows.
