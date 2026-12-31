# CLOSED · A certificate for accepted data, not the ensemble mean

## Record check

[Independent calibration](../phase-181-unsigned-memory/FINAL-MEMO.md), [correlated model](../phase-183-correlated-memory/FINAL-MEMO.md), [code](../phase-187-redundant-storage/FINAL-MEMO.md), [literature](bibliography/). Route 187-1 reopens with a single correlated block. Priority OPEN.

## CRC1 · NO-GO · The marginal floor need not be learnable

Allow a single joint block, no independent repetitions of the entire channel. Consider the identity on all slots and the product of the rail-one π signs on all slots. Both have absolute marginal contrast one. Their equal mixture has zero marginal contrast in every slot. For any test issuing a positive absolute marginal certificate, its issue probability on this mixture is the average of its issue probabilities on the perfect channels, by linearity. This also holds for causal adaptive tests against these pre-sampled histories by conditioning on the history. Therefore a uniform false issue probability at most α forces mean power on the two perfect channels at most α. Even if negative marginal signs are excluded but zero is included, power on identity is at most 2α. The obstruction is for ensemble marginal coefficients, not a latent contrast conditional on a realized history. In particular the iid USM2 calculation cannot be applied to an arbitrary joint channel.

## CRC2 · PROVED · A floor-free accepted-map bound

Keep the RSTG2 trusted sector interface with n slots, private label selection and bit Pauli randomization, private random parity code and k=n−1−r logical qubits. Let Φ be any fixed joint channel independent of these seeds, without marginal promises. Test the stabilizer syndrome. If no Pauli of weight ≤t has this syndrome, discard the block and return an erasure flag. Otherwise correct one such representative, with a fixed tie rule. All claims average over the secret controls, without disclosing them as part of the output.

Write A for the accepted trace-decreasing map after decoding and V=Σ_{j=0}^t binomial(n,j)3^j. There is a state-independent pass probability p and a channel B such that

    A = (p−b) id + b B,       0≤b≤min(p,V 2^(−r)).

Indeed after the private twirl the entire joint noise on bits is an input-independent Pauli mixture as proved in RSTG2, before applying the linear accept instrument. Fix any physical Pauli, of arbitrary weight. Its syndrome is deterministic given the code, independent of the logical input. If correction is accepted and differs from the physical error by global parity or identity up to phase the result is exact. Otherwise a low-weight representative with a nonzero quotient difference has collided, unless the difference anticommutes with parity in which case collision is impossible. RSTG2 bounds the former event by 2^(−r) per candidate. Union over the V candidates works for every actual error, including those outside the correction radius. Averaging yields the claimed decomposition with all remaining accepted branches trace preserving after removing their scalar weights. This is a bound on maps, not a claim that individual observed successes are known good.

The accepted map differs from p id by at most V 2^(−r) in half diamond norm. Adding the same erasure branch on both sides preserves this bound. For p>0 the conditional guarantee divides by p. A single success supplies no positive statistical lower bound on p valid for arbitrary correlated noise.

## CRC3 · CONDITIONAL · Availability under a separate promise

If the stable-sign marginal floor c_n is supplied independently, RSTG2 gives a residual error of weight at most t except with probability n(1−c_n)/(t+1). Global parity leaves the syndrome unchanged. Every such low-weight branch is accepted, even if correction chooses a different representative. Thus p≥1−n(1−c_n)/(t+1).

For the [1000-slot check](../phase-187-redundant-storage/experiments/packing.txt) with k=885 and t=10, the counting definition of r gives accepted-map error at most 2^(−20) without a floor. With c_n≥0.9999 independently guaranteed, p≥109/110 and conditional error at most 110/(109·2^20). The code assumes arbitrary sector controls, trusted syndrome readout and no leakage of current seeds. It neither verifies these assumptions nor promises high acceptance under all noise. Next determine whether the overhead for a uniform accepted-error guarantee is necessary, even for protection only against a stable unknown sign.
