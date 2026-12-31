# CLOSED · One auxiliary electron and a two-angle readout
## Record check
[Coverage](bibliography/). DERIVED. Reopen 1503-3. Preserve the continuum and ideal phase-stable registers of [1502](../phase-1502-common-experiment/FINAL-MEMO.md). The goal here is the classical label experiment for k=2 and k=0 used by 1503 B. The initial and final electron occupations and frame twirl are trusted. The protocol allows arbitrary local one-body matrices in each specified register, switchable nonnegative cross densities between meter and data, isolation in idle slots and classical feedforward. No general eight-mode unitary oracle. Numerical slot bounds and the minimality test are post-design.

## PR1504A · PROVED · The spectral labels are collective spin labels
Use four ordered pairs (transmitted, reference). On each pair the hopping and occupation difference generate Pauli rotations on single occupancy and act trivially on vacuum and double occupancy (use determinant-one rotations). Even bilinears on distinct pairs commute. Define J_z as half the summed transmitted minus reference number and J_+ as summed hopping from reference to transmitted, J_− its adjoint. Directly [J_z,J_±]=±J_± and [J_+,J_−]=2J_z. Write J²=J_+J_−+J_z²−J_z.

Empty and double pairs label invariant sectors. For l empty, h double and m=4−l−h singles, the incoming number j of transmitted singles equals 2−l because the reference charge is two. Thus the initial weight M=j−m/2 is known from the **final** pair totals. On this slice J_+J_− is jI plus the adjacency of words differing by one exchange. For dimension other than six the adjacency is all ones minus identity. For dimension six it is all ones minus identity minus complementation; its eigenvalues 4,0,−2 correspond to constants, complement-odd vectors and the remaining complement-even vectors. Consequently measuring J² gives exactly the eigenspaces of 1502 B in every case. The resource density is scalar on each such eigenspace, so resolving any additional multiplicity by uniform classical sampling reproduces the tabulated labels. This is a statement about that family, not equality of arbitrary fine-grained instruments.

For clarity, decompose the active pairs into spin ladders. A unit highest-weight vector of weight S killed by J_+ generates successive lowerings, with squared step norm (S+M)(S−M+1) at weight M from the displayed commutators. Thus the ladder ends at −S and J²=S(S+1). Its orthogonal complement is invariant by adjointness, so iteration exhausts the space. In a ladder of length d+1 with d=2S the step norms coincide with those on normalized symmetric words of d bits (count the ways to lower one bit). Hence identical pair rotations have those symmetric-power matrices, independent of multiplicity.

## PR1504B · PROVED · Destructive data counting followed by a meter rotation
Prepare one meter electron with three real amplitudes √w_r, with nodes x_r and weights

    x=(−√(3/5),0,√(3/5)),    w=(5/18,4/9,5/18).

In branch r apply the same spin rotation to each data pair, with single-occupancy matrix in increasing bit order

    [ c  −s ]       c=√((1+x_r)/2)
    [ s   c ]       s=√((1−x_r)/2).

Count all eight data occupations destructively. This reveals the locations of empty and double pairs, the initial weight M as above, and the final weight M'. Keep the meter coherent during these counts. Conditional on either weight and the active set, the possible meter directions indexed by S have components

    √w_r d^S_{M',M}(x_r),

where d^S is the symmetric-power entry in A. Measure in the basis of these directions normalized by √(2S+1), completing arbitrarily on any unused dimensions. The basis depends only on the measured occupations, never on g or the bath.

Here is an exact finite proof of orthogonality. Write i=S+M, h'=S+M', d=2S. The entry is √[binom(d,i)/binom(d,h')] times the sum over feasible b of

    (−1)^(i−b) binom(i,b) binom(d−i,h'−b) c^(d−i−h'+2b) s^(i+h'−2b).

This counts surviving ones and flips from zeros. Between any two allowed spins at fixed weights the products have even exponents and are polynomials in x of degree at most four. The node moments are 1,0,1/3,0,1/5. The [finite check](checks/) loops over m=0 through 4, both bit counts 0 through m, and all ladders d=m−2r containing both weights. It expands the two binomials for each product and sums those rational moments. All 86 diagonal and upper-triangular entries equal zero off diagonal and 1/(d+1) on diagonal after restoring normalization.

For an input in one spin sector every final word amplitude factors into the corresponding meter direction times an overlap with the final ladder vectors, summed over multiplicities. Thus the meter reports that spin with certainty. Linearity and positivity give the spectral projectors on the initial weight slice (a positive effect vanishing on a subspace annihilates it). The fine data counts do not need to preserve the electrons. The only feedback is on the auxiliary register.

An initial conjecture was that three directions are necessary within this architecture of controlled shared rotations, destructive word detection and conditional meter discrimination. For m=4,M=M'=0 every word has nonzero projection onto all three spin sectors by permutation symmetry and positive ranks. The three angular factors are 1, x and (3x²−1)/2. If all branches had x=0, spins zero and two would be indistinguishable on these words. If all branches had 3x²=1, spin two never appears at M'=0, but can two branches suffice? At M'=0 orthogonality against spin zero requires E x=0 and E x²=1/3. Orthogonality of spins one and two gives E x³=0. These three constraints permit the symmetric two-node rule at ±1/√3. At M'=±1 the two amplitudes are proportional to √(1−x²) and x√(1−x²), already orthogonal by symmetry. Thus the apparent three-direction lower bound fails. See C for the correction.

## PR1504C · PROVED · Two branches suffice
The preceding three-node rule also normalizes the meter vectors as in an integrated rotation measurement. For discrimination alone the diagonal norms need not agree with those integrals. For distinct spins the product degree is at most S+S'≤3. The two-node rule x=±1/√3 with equal weights has all moments through degree three. Hence it preserves **every off-diagonal zero** in B. Omit zero directions, normalize each remaining vector by its actual Euclidean norm and complete the basis. For any word there are at most two nonzero orthogonal directions. A spin missing at a particular final weight has zero probability of that weight. This proves exact two-rail readout with the same control model. A single branch cannot work: at M'=0 the spin-zero amplitude always survives, and x and (3x²−1)/2 cannot both vanish. This lower bound only covers the stated polar architecture. The rejected three-branch necessity hypothesis is retained to distinguish quadrature normalization from discrimination.

## PR1504D · PROVED · Deterministic fixed-charge preparation
Initially put one electron in each pair, all in reference rails. Prepare the uniform product |s〉 of four local plus states by balanced rotations. Its weight-two component is exactly the desired normalized equal sum up to amplitude √p with p=6/16. Let z be the unit complex number with real part −1/3 and positive imaginary part. Apply phase z first to weight two and then to |s〉 alone. Each undesired component is multiplied relative to the original by

    1+(z−1)(1+p(z−1))=z+p(z−1)²=0,

since z+1/z=2−1/p. The desired components remain equal with unit total probability. Undoing the local plus rotation, phasing the all-reference word and restoring the rotation implements the second selective phase.

For a predicate on transmitted count K modulo d, use one meter electron in d rails. Fourier prepare from rail zero, apply exp(2πi rK/d) in branch r by simultaneous meter-data density couplings, and inverse Fourier transform to write K mod d. Phase the selected meter rail and undo the computation. All negative angles may be reduced modulo 2π since occupations are integers. For K=2 use d=3, and for K=0 use d=5. The latter is applied in the rotated basis on the one-per-pair input sector. Both return the meter to its initial rail, so one five-rail register suffices including the subsequent two-rail detector. Action zero uses direct vacuum transmission and trivial total counting with no entangled preparation.

## PR1504E · CONDITIONAL · A finite slew and time ledger
In a control slot of duration T use an integrated Hermitian generator times 2 sin²(πs/T)/T in angular units. Each one-body unitary has a logarithm with eigenangles in [0,2π); bound its one-particle operator norm, not the total many-body energy. Each density coefficient may likewise use [0,2π). Thus peak per indicated generator is ≤4π/T and slew ≤4π²/T². For caps G,B take T≥max(4π/G,2π/√B). The density terms within a slot commute and act in parallel. In the single-electron meter sector the total active angular interaction is bounded by four times the single-coefficient cap for preparation. For readout diagonalize the shared rotation axis by identical local basis changes and condition the two opposite eigenphases on the meter branch. This costs at most eight times the coefficient cap on the whole Fock space. Exponentiation gives identity on a double pair because the phases sum to zero modulo 2π.

A conservative sequential schedule uses 17 preparation slots (three local layers and two seven-slot predicates), two frame slots bracketing the continuum aperture, then five readout slots (meter preparation, local axis change, controlled phases, inverse change, meter basis after data counting). Thus one use fits τ+24T plus propagation, loading, counting, feedback and reset time, with τ the 1490 A continuum aperture and separate field amplitude and slew caps. At most five auxiliary rails and one auxiliary electron are required beyond the four lines and four references. The ledger assumes independently addressable couplings, arbitrary one-body mixing up to five rails, ideal memory during waits and no uncontrolled evolution. It is not a strict Fourier bandwidth cap or an experimental performance prediction.

## Decision
The near-optimal 1503 allocation has an explicit finite-control implementation at the level of the ideal model. Preparation and analysis both consume interacting pulses. The vacuum comparison from 1503 used equal aperture cost, not equal wall time. Next test how correlated control errors and the shorter vacuum schedule change the advantage. Priority, hardware and all global gates remain open.
