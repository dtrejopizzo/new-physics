# CLOSED · One pass over the protected digits

## Record check

[389-1](../phase-389-protected-carry/FINAL-MEMO.md) reopens with a measurement-dependent correction. [Search](bibliography/). Priority OPEN. Use PRC3 faults in addition to the following signed-angle model. Count only controlled wire-to-occupation phases, with the same convention as PRC2. [Exact check](checks/).

## PFX1 · PROVED · Prefix identity including the live output

Let j=Σ 2^k b_k with k=0,...,7, b_{−1}=0, and store g_k=b_k XOR b_{k−1} in the repetition blocks, preparing the corresponding permutation of the desired amplitudes. This binary change of coordinates is invertible by the prefix XOR. The finite noise translation remains diagonal in the new coordinates, with its phase evaluated at the decoded index j−128. Decode the labels once before Fourier readout.

In a given field copy call the first observable X and the corrected second Y as in STRP1. Since D and its corrected function share eigenvectors, the four modes split into two channel pairs. Choose the unitary S on Fock space induced by the one-body channel Pauli matrix along the **second** axis on both pairs. It squares to identity, conjugates X to −X, and is diagonal in the second measurement basis. In that basis its eigenvalue is (−1) to the number of occupied negative-axis ports. This remains true in empty and double sectors by exterior powers. Resolve the second readout into the actual occupation string, which refines Y without changing its marginal or the reduced register record upon forgetting the refinement.

Put w_k=2π·2^k/1472. First apply exp(i·2π·128 X/1472−i Σ w_k X/2). For k increasing, apply S controlled by the parity of block k, followed by exp(i w_k X/2). On each stored word, moving all exchanges to the left of the operator product conjugates the kth rotation by S to the power b_k. The resulting unitary is exactly

    S^(b₇) exp(−i·2π(j−128) X/1472).

The [check](checks/prefix.py) tests the signed coefficient on every index. The second readout multiplies the conditional register vector by (−1)^(b₇ n_minus). If the measured negative occupation count is odd, apply the product of all logical Z operators. This cancels the phase since b₇ is the XOR of all g_k. Equivalently track the correction classically through the diagonal interactions. The equality holds for every refined outcome, including when the register is entangled with previous records.

Each S control uses two controlled π phases, one for each negative-axis port. Each wire is visited just once per trial for both ports. All physical register Z faults still commute to the final recovery. Counts become 16d per copy and 203616 for d=9 over the run, versus 407232 in PRC2. This reduction requires perfect tracking of the refined readout sign. It does not halve the whole device cost.

## PFX2 · PROVED · Signed randomization bound

For each controlled π phase with projector P onto wire one and port occupied, draw a private independent fair sign. Assume actual rotations exp(±i(π+δ)P) with the error fixed before the current sign draw and |δ|≤α. In particular both rotations have identical ideal action. In the interaction frame the average channel leaves diagonal blocks in P unchanged and multiplies cross blocks by cos δ. This is exactly a mixture of identity and conjugation by I−2P with probability sin²(δ/2)≤α²/4. This identity holds with an arbitrary reference system. The error sequence may be deterministic. Fresh signs are not reused or included in the inference.

With G controlled phases the probability of any such fault in the mixture is at most Gα²/4 by sequential conditioning, assuming no hidden memory retaining the random signs. Add this to the PRC3 wire failure probability. Clipping final reports bounds the added risk by .49 times the sum. For d=9, α=.000002 radian gives risk below .000656964. For d=11, α=.0000035 gives risk below .000656973. Both are below CMP3. The guarantee is for the randomized strategy averaged over private choices. Neither value is a necessary threshold.

## Limitations

The opposite-sign pulse must reverse the error as well. An additive phase bias with the same sign for both commands survives the average as a coherent rotation. Field basis changes, classical tracking, register initialization and final syndrome readout remain idealized. No hardware feasibility or general threshold claim follows. Test composite cancellation with fewer assumptions on phase precision.
