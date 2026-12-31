# Four rails for collective readout
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SO2154](../phase-2154-shared-offset/LAW.md), [ramp model](../phase-2148-priced-kick/LAW.md). All constructions below are internal derivations. Priority open.

## TT2155A · CONDITIONAL · Interface
Adopt SO2154A–E including independent corrected survivors of Bloch vector v=λs, uniform losses and a shared fixed offset. Assume storage, feedforward, arbitrary adjacent orbital U(2) gates by second quantization, adjacent density phases and resolved terminal occupations. The collision itself is separate. No extra occupied rail for readout.

## TT2155B · PROVED · Singlet sorting
Order the rails A0,A1,B1,B0. Encode ij by creating Ai then Bj on vacuum. Apply H on B, a minus sign on joint A1,B1 occupancy, H on B and H on A, where H is the normalized real Hadamard in logical order. The first three gates flip B conditioned on A. Thus (00±11)/√2 go to 00,10 respectively and (01±10)/√2 to 01,11.

Exchange the first two orbitals and follow their labels. Only one is occupied so no exchange sign occurs. On the now adjacent A0,B1 apply H, a joint A1,A0 density sign, then H on A0,B1. With A1 empty the two H cancel even on double occupation since their determinants multiply to one. With A1 occupied the single-particle action is minus the swap. Vacuum is fixed. Hence only 11 moves, into double A up to phase. The remaining three words retain their relative signs.

## TT2155C · PROVED · Four product effects
Finish on each register by a phase on rail 1 (−π/6 on A, π/6 on B) followed by H, fused per register. Double A remains distinct. For output signs a,b from B,A respectively the surviving bra has coefficients (1,a exp(iπ/6),b exp(−iπ/6))/2 on the ordered Bell triplet above (plus, plus, minus in the order decoded to 00,01,10). Its squared norm is 3/4. The normalized ket in computational order is (L,M,M,R)/√6 with

    L=1+b exp(iπ/6), M=a exp(−iπ/6), R=1−b exp(iπ/6).

LR=M² gives a symmetric product. Taking the partial trace gives Bloch vector u=(a,−ab,b)/√3 from twice the real and imaginary parts of (L* M+M* R)/6 and (|L|²−|R|²)/6. Thus the probability is 3(1+u·v)²/16.

## TT2155D · PROVED · Why use a coin
With just these directions the mean of 2u (zero for singlet) has x component v_x−v_y v_z/√3 by summing signs. Instead with probability half rotate both corrected qubits by π/2 about z and undo this rotation on reported directions. This interchanges the two sign parities. Each cube vertex now has probability 3(1+u·v)²/32. The uniform vertex moments of orders one and three vanish and the second is I/3 by independent signs. Therefore E W=v and E|W|²=3+|v|² for W=2u or zero.

## TT2155E · PROVED · Risk transfer
Total charge is conserved even during routing. Zero any record with fewer than two electrons or invalid occupations. Multiplying both moments by q² for survival gives exactly SO2154D after the same normalization. The norm bound is unchanged. SO2154E uses only those moments and conditional total variation relative to the corresponding ideal transcript, so its bound transfers, including the greater than ten percent fixed-p guarantee at .98 capture in SO2154G. No equality of full outcome laws is asserted.

## TT2155F · CONDITIONAL · Price
Four decoder gates, one exchange, three sorting gates and two final rotations cost ten. Add two private input rotations and two fused corrections including frame inversion and the coin rotation. This totals twelve orbital gates and two density phases. At 20000 pairs this budgets 280000 primitives, 40000 signal and at most 40000 spectator electrons. Under PK2148F allow fourteen serial ramps of angle at most π plus storage, collision, synchronization, counting and reset overhead. With rate 2π/ns and slew 4π/ns² a triangular ramp of one ns has area π. Smaller angles use scaled amplitudes. This gives a sufficient fourteen ns unitary allocation per pair under switchable generators of unit norm on the occupied sectors. For a general orbital logarithm the double sector phase may exceed π. Here the two arbitrary frame gates per copy can use SU(2) representatives (one or zero electrons per register), exchange and H have double phase π, and final phase-H gates have eigenangles of opposite signs since each is a π/6 perturbation of H with determinant phase ±5π/6 modulo 2π and principal angles chosen continuously from H toward the corresponding branch. More explicitly for phase θ the eigenvalues are exp(iθ/2)(±√(1−sin²(θ/2)/2)−i sin(θ/2)/√2). For θ positive the negative root takes the branch near −π, for θ negative near π. The summed principal angles have magnitude π−|θ|.

## TT2155G · NUMERICAL · Error allocation
[Exact check](checks/control.py), [output](experiments/control.txt). Half diamond errors telescope by channel contraction and terminal variation is bounded by half diamond distance. With all else ideal 1/140000 per gate suffices. Alternatively reserve 1/20000 for gates equally and 1/20000 jointly for storage, flags and detection conditional on history. These are sufficient tolerances only.

## TT2155H · OPEN · Physical gate
Test the starved resource next. Can constrained density pulses and finite storage achieve the required error jointly? The synthesis establishes neither minimality nor a device demonstration. The classical phase explanation and independent priority audit remain outstanding.
