# CLOSED · Coherent mixing between capture and readout

## Record check

Reopen [1188-3](../phase-1188-six-mode-control-budget/FINAL-MEMO.md). The general error averaging idea also appears in [184](../phase-184-error-cosets/FINAL-MEMO.md). Here the accepted sector is a two-electron wedge with bank rejection and a delayed Pauli label. See [screen](bibliography/) and [check](checks/mix.py). The additional waiting interval was charged after first checking the instantaneous error model.

## RBC1189A · PROVED · Accepted channel and visibility

Use the six-mode source of [1185](../phase-1185-late-weyl-record/FINAL-MEMO.md). In the vacuum comparison, retain only trials with one detected electron in each bank. Suppose an unknown fixed one-body unitary W on all six register modes acts after capture, independent of the control choices. Let J embed the 2 by 4 tensor product as the ordered one-in-each wedge. Write

    K=J* (exterior square of W) J = Σ_{a,b} k_ab P_a ⊗ P_b,

with Hermitian Paulis including identities on the two and four dimensional factors. Coefficients are normalized Hilbert–Schmidt inner products (trace divided by eight). The same accepted-channel argument works with any fixed contraction K arising by projection, provided lower-number inputs cannot trigger a coincidence.

On each trial choose independently and uniformly one Pauli per bank, followed in the logical input order by the following convention: the actual encoding matrix is G=(P⊗Q)(S^j⊗I), where S=diag(1,i) and j is an independent fair bit. Implement G by direct sum on the single-particle modes. Decode with its inverse absorbed into the bank measurement bases. On the accepted sector the error becomes G*KG. This identity holds with the projection because bank rotations commute with bank number. Other sectors cannot pass through later bank-preserving rotations and losses into a coincidence.

Averaging the accepted density matrix over P,Q cancels every unequal Pauli pair by orthogonality of conjugation signs. Thus the acceptance probability conditional on both captured particles and no other loss is

    s=Σ |k_ab|²=Tr(K*K)/8.

The state conditional on acceptance undergoes a Pauli mixture with weights |k_ab|²/s followed by the averaging of conjugations by S^j. Assume s>0. For Alice's two quadratures this last step exchanges X and Y signs in the diagonal channel, giving identical attenuation factors A_a=1,0,0,−1 in order I,X,Y,Z. Bob measures the true delayed nonidentity Pauli U. The average sign for a fixed Bob error b over the fifteen uniform U is B_b=1 for identity and −1/15 otherwise. The ideal product expectation for each U is the same selected coordinate by U²=I. Consequently after forming the bit and discarding frame and label, its expectation is the ideal one times

    c=Σ |k_ab|² A_a B_b / s.

This formula uses independence from the fresh label. The accepted bit remains binary, so the mean determines its law. In particular the worst multiplier per erroneous component is −1. The initial check assumed a three-axis average of −1/3. The final check uses −1 because the implemented swap averages only two axes.

## RBC1189B · PROVED · Quadratic tolerance

If ||W−I||≤e in operator norm, telescoping the tensor square and restricting gives ||K−I||≤2e. Leakage from the accepted sector has norm ≤2e by the same argument before compression. Hence

    s≥1−4e²,    Σ_{(a,b)≠(0,0)} |k_ab|²≤4e²,    c≥1−8e²/(1−4e²).

The middle estimate follows by projecting K−I off the identity in normalized Hilbert–Schmidt norm. A sufficient physical hypothesis is an integrated operator norm ≤e of the unwanted Hermitian angular-frequency generator in the interaction frame, by integration of its unitary evolution. No expansion in e is used.

## RBC1189C · CONDITIONAL · Charged timing and calibration

Use 1188 with a slot of five aperture lengths T. After capture insert a waiting interval T with the mixing W and uniform one-body vacuum loss rate ≤1/(2000T). This loss commutes with passive rotations and costs survival at least exp(−2/2000) on the two particles. Assume no other noise in this extra interval. Then allow T for Alice, T for Bob and T for reset as before. The label still arrives after the common classical record deadline and by the start of Bob's rotation. Combined survival is at least 1−5/2000. Retain the original Bob depolarization during the last two measurement intervals, with exogenous v_j≥0.999. Assume constant loss rates across slots. A sampled offset drift ≤1/(100000T) within each block suffices for the 0.05 arc at this cadence.

To compile the rotations, left multiply the capture kernel by the constant direct sum L of the bank encoders. In 1188A the propagator becomes L W_capture L* and the coupling Lβ, preserving all norms, endpoint conditions and the compensated drive bound. Each decoded final measurement is still a unitary on its bank, so its principal logarithm fits the same pulse caps. This requires exact frame programming. The mixing occurs downstream of capture, not in an uncontrolled distortion of the input temporal functions.

Take e=1/200. Conditional on the path the success probability is constant, at least (1/4)(197/200)²(1995/2000)(9999/10000). The effective slot phasors are c v_j exp(iθ_j). Their diameter is still at most 0.051 since c is a common contraction. Use the [1187 estimator](../phase-1187-interleaved-phase-reference/FINAL-MEMO.md) with its lower visibility replaced by 0.999 times the floor in B. Neither W nor the actual survival probability is supplied to the estimator. With the same 50000 pilot and 50000 signal shots, thermal allowance, normalization 6250 and 0.01 bit classical hint budget, the [receipt](experiments/mix.txt) gives normalized worst risk <2.265492 for the stored arm and >2.280070 for the oracle classical arm. The check computes the exact conservative contrast floor and rounds risk bounds outward. No measured hardware guarantee follows.

## RBC1189D · NO-GO · Frame-dependent coherent bias

For a signal trial let the lab error equal L diag(1,exp(i e),I₄) L* and on pilots let it be identity. Its norm distance from identity is ≤e, yet decoding leaves a signal-only phase displacement e. A real unit coherence has imaginary product mean sin(e) before other attenuation, with derivative one at zero. Even in the noiseless limit the pilot cannot identify this offset: the experiment equals the error-free one with signal x exp(i e). Thus the norm condition alone cannot imply quadratic suppression. This example allows dependence on both frame and slot type and does not refute the stationary result.

## Next decision · OPEN

Price distortion during capture itself where the programmed basis can affect the error, and distinguish source-reference mismatch from a common bank rotation. Independent hardware evidence, priority and the original dense fixed-source question remain open.
