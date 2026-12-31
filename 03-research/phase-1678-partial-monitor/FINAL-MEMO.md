# CLOSED · Partial bath monitoring
## Record check
[Screen](bibliography/). Reopen [1677 C](../phase-1677-coherent-echo/FINAL-MEMO.md) at interior monitoring strength. Boundary contraction argument selected during analysis. Priority OPEN.

Use the spin of 1677 C at θ=π/4. Each gap is W = CZ (I ⊗ A), followed by independent discarded bath Z measurement with probability δ in [0,1]. Thus the averaged bath map D multiplies X,Y by a=1−δ and fixes I,Z. Permit arbitrary instantaneous memory rotations before, between and after gaps. No intermediate instruments or active signals during storage. Fix normalized Hilbert–Schmidt inner product tr(U*V)/4 on both spins together. Pauli words are orthonormal, memory first.

## PM1678A · PROVED · Boundary bound
For a maximally mixed independent bath the optimal entanglement fidelity for a maximally mixed memory through four gaps is
    (1+a²)/2.
In fact the upper bound holds at every length at least four. The reduced Bloch matrix G has entries obtained by propagating local input Pauli words forward and pairing with local output words. Use orthonormal input axes absorbing the first rotation. Forward through gap one the transverse words become XZ,YZ while ZI stays fixed. Through the intervening memory rotation and the second gap each transverse input has bath factor Z before the bath rotation, hence X up to sign before CZ. Conjugating by CZ preserves the bath transverse subspace (it commutes with IZ). D therefore shrinks both by a. The third input has bath factor I before CZ, hence only I,Z afterward and keeps norm one. The three propagated words remain orthogonal.

Backwards from the output, absorb its terminal rotation and propagate through the last gap and also the D immediately preceding that gap. The intervening memory rotation commutes with this D. The last gap adjoint sends XI,YI to ±XX,±YX respectively and ZI to ZI. The preceding D gives lengths a,a,1.

For length at least four the two sets are disjoint, and intervening operations are contractions. Thus for any paired orthonormal input and output triples, the sum of their pairings is ≤1+2a² by Cauchy on the two triples (sum of squared norms is basis independent). This bounds tr G. Expanding the Bell projector as Σ Pᵀ⊗P /4 over I,X,Y,Z gives fidelity (1+tr G)/4.

## PM1678B · PROVED · Exact repeated channel
Apply X after gaps two and four as in 1677. In reverse propagation each transverse local word has successive bath factors X,Y,Z,I up to sign after the four successive W adjoints. Indeed the memory factor stays transverse, CZ multiplies the bath Pauli by Z up to phase, and A* interchanges X,Z up to sign and fixes Y under conjugation. Thus exactly two D factors attenuate. ZI is unaffected except for two cancelling signs. All final signs are positive by 1677 A at a=1. Hence on the memory algebra the adjoint sends
    XI → a² XI, YI → a² YI, ZI → ZI.
This attains A. The operator identity gives the reduced update for every joint input, even entangled with a reference or conditioned on preceding readings. Iterating needs no bath independence across cycles beyond fresh discarded monitoring coins. [Controls](experiments/local.txt) check all four matrix units.

## PM1678C · PROVED · Reading threshold for the fixed echo link
Use one active slot every four, zero coupling on idle slots and no other access inside the link. The effective experiment for every adaptive sequence of active memory instruments is identical to the independent unital link with singular values 1,a²,a² by B and induction on conditional reduced states. Apply [1675 B](../phase-1675-unital-lifetime/FINAL-MEMO.md) with ceil(n/4) active arrivals and proportional paid gain pilots. The necessary and sufficient binary memory reading order for uniform O(1/n) summed squared error on the calibrated square is
    Θ(log n + n[1−(1−δ)^4]) = Θ(log n + nδ),
since δ≤1−a⁴≤4δ. Thus logarithmic order survives precisely for δ=O(log n/n). Any fixed positive monitoring probability forces linear order here. Assume known δ and trusted controls.

Fidelity optimality does not give a reading converse for other controls with retained bath correlations or signals inside cycles. Next test whether arbitrary control can exploit such correlations to beat this order. Hardware, priority and all gates OPEN.
