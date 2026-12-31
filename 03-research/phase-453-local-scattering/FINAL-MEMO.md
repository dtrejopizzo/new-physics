# CLOSED · Local readout versus the transmitted field

## Record check

[452-1](../phase-452-sea-exchange/FINAL-MEMO.md) reopens by replacing whole-field rotations with streaming interactions. [085](../phase-085-capture-action/FINAL-MEMO.md) supplies the one-port identity. [170](../phase-170-repeated-stream/FINAL-MEMO.md) is a related scalar protocol. [Search](bibliography/). Priority OPEN. The third release, operator-norm test and numerical control budget were added after formulating the cascade.

## LSC1 · PROVED · Simultaneous register couplings

Use dimensionless retarded time in the lossless chiral Markov model with no feedback upstream. In one [CEC](../phase-451-causal-code/FINAL-MEMO.md) block let W be the r-column compact isometry and w(t) its row. Set ε>0 below one, λ=1−ε. A register at a point obeys

    x′=−bb* x/2 + b y,    y_out=y−b* x.

These are one-particle equations, with number-conserving CAR dynamics obtained by the unitary change of one-particle coordinates. Norm flux follows by differentiation and the inverse solves backward after substituting y=y_out+b*x. For capture put R(t)=√λ w(t)*. Solve U′=RR* U^(−*)/2 backward from I, b=U^(−1)R. Then UU*=I−∫_t^end RR*≥εI, giving global continuation and the terminal propagator equation U′=Ubb*/2. Terminal capture is √λ W*, initial memory survival is √ε times a unitary, and integrated action ∫‖b‖²=r log(1/ε) by the determinant derivative. Zero residual at finite action is impossible in this model.

For emission use the inverse capture evolution in reversed time on the reversed target. Substitution in the inverse above gives the same forward form with coupling minus the reversed capture coupling. Its outgoing memory-to-field column is √λ W by adjunction. Cascade emission into capture down the same line with compensated propagation delay. The transfer from initial source memory to final reader is λI. The incoming sea need not be empty, uncorrelated across time, or quasifree. To implement the count experiments release the reader after capture into an independent empty rail with the same emission rule, translated in time. This adds one more action and one more full block duration, plus propagation and classical setup. No change to the unknown inputs or counting algorithms is required. This protocol retains r source and r receiver modes per block. It removes whole-field storage, not register storage.

## LSC2 · PROVED · A conditional record guarantee

In the final W coordinates the row from the input source is λ^(3/2) I, and the remaining row has Gram matrix (1−λ³)I by unitarity. Output modes perpendicular to W are vacuum because the release input is empty. For any fresh pure Slater input choose register coordinates diagonalizing its occupation projector. The environmental terms are independent of the fresh preparation in the sense of a product input at that history. Odd cross means vanish. For each occupied or empty target coordinate its probability of wrong occupation is at most 1−λ³, since the normalized residual is a CAR mode. These occupations commute. A union bound gives probability at least 1−r(1−λ³) of the desired determinant. This also bounds squared fidelity with the pure target. No independence of the residual modes is assumed. Mixed independent slot preparations follow by coupling their pure decompositions. The protocol excludes entanglement of new source inputs with the incoming noise.

At a fixed past the classical affinity with the ideal readout is thus ≥√(1−r(1−λ³)), by Cauchy–Schwarz for each effect and purification of the actual output. This bound is uniform over the conditional state of the future sea. For adaptive block sizes, induct on the remaining mode budget R₀. If r modes are spent next, the future affinity is at least √(1−(R₀−r)(1−λ³)) by induction. Multiplication gives at least √(1−R₀(1−λ³)). Include all past raw classical variables if the detector carries classical memory, and then coarsen. Consequently TV ≤√(299970(1−λ³)) for the full transcript.

For ε=10⁻¹⁶ the [check](checks/) gives TV ≤.000009487. Transferring bounded loss from CEC3 with L=3600 gives fine risk ≤.124984973 and adaptive coarse risk ≥.128353027 at 26 blocks. This comparison fixes the interface and allows no extra observations of the source, residual sea or controller memories. It does not upper-bound hardware error outside the model.

## LSC3 · PROVED · Control price

Total three-stage action is below 33159884 in the [receipt](experiments/local.txt). A conservative peak bound follows from band evaluation on the original V. Cauchy–Schwarz over the three bands of total width 4/3 gives row norm ≤√(4/3), and derivative row norm ≤2π(29/9)√(4/3) at carrier 2. The CEC1 taper and inverse square root with E<10⁻⁶ therefore give ‖w‖≤1.2 and ‖w′‖≤25 almost everywhere. Hence

    ‖b‖≤1.2/√ε,    ‖b′‖≤25/√ε + (1.2/√ε)³/2

by differentiating b and using the propagator equation. Zero endpoint values permit Lipschitz extension. Physical units multiply these by T^(−1/2) and T^(−3/2). Such upper bounds are large. Neither necessary peak power nor suitability for a specific chip follows.

## LSC4 · NO-GO · Undelayed field exchange

In the common retarded clock the desired buffered field-to-field map from SEXC1 is Q=I−WW*. Any causal linear map D has zero block from future to past at every cut. For the past projection J the cross block of Q has norm ‖JW W*(I−J)‖. Its squared norm equals the largest eigenvalue of A(I−A), A=W*JW, by the singular-value identity for the two restricted frames. As the cut traverses the interval the largest eigenvalue of A varies continuously from zero to one. At a half crossing the norm is 1/2. Thus ‖D−Q‖≥1/2, regardless of action. A delayed target has different causality constraints.

There is also an exact scattering price for the first two stages. Write D=I−K. In the combined state equation the input column is B=(b₁,b₂) stacked, output is y−B*x and the generator has diagonal blocks −b_j b_j*/2 and lower block −b₂ b₁*. Its Hermitian sum is −BB*. For the state propagator Φ, K(t,s)=B(t)*Φ(t,s)B(s) for s<t and zero otherwise. Integrating first over t by the state norm derivative gives

    ‖K‖²_HS = ∫‖B‖² − tr(I−MM*),

where M is the initial-to-terminal combined memory matrix, since the input-to-terminal Gramian is I−MM* by unitarity. The triangular M has two diagonal √ε unitary blocks and lower block λI. Hence

    ‖D−I‖²_HS = r [2 log(1/ε) − (1−ε²)].

This diverges as transfer improves. It measures one-particle scattering, not electron-hole production. In particular the small residual hole budget of phase 452 cannot be assigned to this cascade without a separate calculation.

## OPEN

Determine the actual sharp-sea excitation price of this local map, including scattering across the Fermi edge. Test whether a smaller action or smooth control can retain the gap at realistic bandwidth.
