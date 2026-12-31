# CLOSED · Four live pointer qubits for the deterministic audit

## Record check

[565-1](../phase-565-absorptive-alias-rejection/FINAL-MEMO.md) reopens with sequential synthesis. [387](../phase-387-streaming-pointer/FINAL-MEMO.md) prices a different input family. [Search limits](bibliography/README.md). Semiclassical Fourier measurement and sequential state generation are background techniques. Error allocations selected after design. No priority claim.

## SSA1 · PROVED · The exact taper across binary cuts

Set N=2⁵⁸, m=2⁵⁵. Ignore the global normalization until preparing the state. Its jth amplitude counts ordered eight-tuples from {0,…,m−1} summing to j. At bit i, incoming carry a and outgoing carry b, put

    T_i(x)[a,b] = binom(8, 2b+x−a)

for output bit x, with out-of-range coefficients zero. For i≥55 instead use the indicator of 2b+x=a. Carries run from 0 through 7 since floor((7+8)/2)=7. Multiplying these matrices from low to high bit with initial and final carry zero counts each tuple once by binary addition. At every cut the amplitude matrix therefore has rank at most eight, also in reverse order.

The high-three versus low-55 cut has rank exactly eight. The [rational elimination](checks/streamaudit.py) checks a nonsingular minor on j=im+r for 0≤i,r<8. It computes each entry twice, by the recurrence and by the coefficient of (1−z^m)^8/(1−z)^8 using the binomial expansion. All eight pivots are nonzero. For exact sequential generation of the pure taper in this order without revisiting emitted qubits, the memory dimension must be at least eight: expansion through a smaller memory at the cut would factor the minor through that dimension. This lower bound does not concern arbitrary implementations of the measurement.

For sufficiency at every cut choose an orthonormal basis of the span of remaining suffix vectors after fixing prefixes. Start with the normalized state itself. Expand each basis vector in the next bit times the next suffix basis. This defines an isometry on the active memory because the parent vectors are orthonormal. The final suffix is scalar. The bases can be computed without enumerating prefixes: propagate reachable carry vectors from the high end by transposed bit matrices, retaining a basis after each step. Contract the low-end matrices in two copies, summing over each common bit, to obtain the Gram form of suffix vectors on carries. Discard its null space on the reachable subspace and orthonormalize in this form. Complete each isometry on unused states to a unitary with one fresh bit initialized to zero. These are amplitude maps, not a stochastic sampling of summands.

## SSA2 · PROVED · Equality of instruments before the terminal

Emit bits i=57,…,0. On emitted x apply the phase exp(−2πi u 2^i x/B), B=2²¹. At step r=57−i the lower r output bits encode l₀ modulo 2^r. Measure the bit with rows indexed by y=0,1 having entries

    2^(−1/2) exp(2πi x(l₀+2^r y)/2^(r+1)).

The rows are orthonormal by the sign on x=1. Append y as output bit r and reset the measured bit. For any final l the row factor equals 2^(−1/2) exp(2πi x 2^i l/N) since unobserved higher digits contribute only whole turns. Multiplication along a fixed transcript and summation over emitted x therefore give the exact Kraus multiplier

    b_l(u)=N^(−1/2) Σ_j h_j exp(−2πi ju/B+2πi jl/N),

where h is the normalized taper. No intermediate normalization is inserted. Thus the conditional electron amplitudes agree for every input, including spectral coherences and spectator entanglement. Recording the transcript before the absorbing terminal preserves every joint bin and click-time probability because its operation is identical on each bin. This does not reproduce a subsequent coherent recombination of bins.

The cost is three live memory qubits, one reusable working qubit, 58 binary measurements and a 58-bit classical transcript per spectral shot. The electron itself and control electronics are separate. The maximum controlled delay remains 2π(N−1)/B by summation. Pad each round to an outcome-independent duration and use the AAR clock convention after removing known common delays. This assumes ideal energy-diagonal interactions and storage during feedback. No physical reset latency, circuit depth for arbitrary unitaries or coherent lifetime is certified.

## SSA3 · CONDITIONAL · Robustness with a nonideal terminal

Assume the [AAR](../phase-565-absorptive-alias-rejection/FINAL-MEMO.md) direct scattering lead with common κ in [31.99,32.01]. Use energy-preserving isometric round dilations (including measurement records) differing in operator norm by at most 3·10⁻⁶ each from aligned ideal dilations uniformly in energy and history. Common ancillas can be padded. Telescoping gives vector error ε≤174·10⁻⁶, since controlled histories form direct sums. This is an assumption on entire rounds, not a tolerance on raw delay times over unbounded energies.

On the nominal j=0 packet the reflection modulus is below 0.00017 by |k−κ|/(k+κ). The derivative bound for AAR2 still holds by |dA/dk|=A|κ−k|/(2k(κ+k))<1. Hence ideal clean flag probability is bounded by 0.00017²+3·10⁻⁹+(9·10⁻⁵)² < (1/4000)². Apply the square root of the failure effect to the two states before taking norms. The perturbed flag probability is then at most (1/4000+ε)². No smoothness of the implementation error is needed for this finite-window step.

Outside the enlarged first-label cells and below B−1 the ideal accepted pointer norm is at most √(3·10⁻⁹)<55·10⁻⁶ by AAR1. Thus the perturbed squared norm is below 0.012. At and above B−1, the full-time terminal survival itself is ≤4κ/k<0.012 even with arbitrary lossless energy-preserving routing to that same terminal. The full-time effect remains diagonal and dominates the finite window, so the flag lower bound is 0.988 times the outside population before other errors. Allow up to 3·10⁻⁷ additional absolute binary discrepancy. The [receipt](experiments/streamaudit.txt) gives a clean flag bound below 5·10⁻⁷ and flags above 8/40000 for outside mass at least 0.000204. The AAR2 test and its remaining CSW assumptions therefore retain both errors below 0.005 at 100000 attempts.

## OPEN

A small timing error can produce order-one phase error at unbounded energy. Replace the uniform round hypothesis with a bound on the relevant energy range and explicitly price feedback resolution, storage dispersion and delay drift. The physical pilot transfer and independent priority audit remain open.
