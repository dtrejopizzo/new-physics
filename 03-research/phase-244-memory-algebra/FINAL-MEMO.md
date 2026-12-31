# CLOSED · When an optimal estimate requires reversible quantum storage

## Record check

[243-1](../phase-243-three-symbol-optimum/FINAL-MEMO.md) reopens by placing a cut before access to the reference. Use [PPR1](../phase-241-polar-price/FINAL-MEMO.md) and [FPT1](../phase-222-finite-phase-test/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN.

## MAL1 · PROVED · Rigidity of a measurement through a memory channel

On a d-dimensional complex input let a measurement have d+1 nonzero rank-one effects with any d defining vectors independent, d≥2. Suppose it factors as a trace-preserving quantum channel to memory dimension at most d followed by a POVM G_i. Then the dimension is d and the channel is unitary conjugation.

**Proof.** For every Kraus operator K the positive contribution K*G_i K is bounded by the corresponding rank-one input effect. Thus whenever nonzero it spans that same line. If K has rank r with 0<r<d, all such lines lie in the r-dimensional range of K*, so there are at most r of them. Their sum K*K has rank r, forcing exactly r. On the range of K the compressed G_i therefore sum to identity with exactly r rank-one nonzero terms (pullback by a surjection preserves the compressed ranks). Those terms are orthogonal projections because the square matrix of their defining columns has product with its adjoint equal to identity. Each represented outcome thus has a unit vector of expectation one for G_i and hence a true eigenvector at one. Different deterministic outcomes require orthogonal vectors by positivity and normalization.

If every Kraus operator is singular in this sense, every outcome occurs in some such range and the memory needs d+1 orthogonal vectors. Hence there is an invertible K. Every G_i is then rank one and its defining vector g_i pulls back by K* to the prescribed line. For any other Kraus L, (K*)⁻¹L* maps each g_i into its own span, possibly to zero. The first d form a basis and the last has all coordinates nonzero in it. Thus this map is scalar. All Kraus operators are proportional and normalization proves the claim. Conversely a unitary permits the measurement by inversion.

## MAL2 · PROVED · The restricted optimum forces a four-outcome measurement

Keep the two uniform signal copies, two pilots, one fixed-charge qubit link and ideal coherence b=1/2. The matching charge flags each weigh one half. On early pass the two signals must enter a memory channel **before** either reference rail can interact with them. No shared entanglement across this storage cut, correlated retained ancilla, measurement record or side channel is free. Count the total Hilbert dimension across classical sectors by summing the sector dimensions. The reference pair is independent and available after storage. Fresh independent work registers and arbitrary local number-conserving operations thereafter are allowed. Early failure may use a separate qubit bypass. The restriction is zero message partial trace of the late passing polar. Scores below are pre-pilot on the ideal double pass unless otherwise specified.

The restricted polar has eigenvalue pairs ±z,±w by TSO1. Pulling its spectral measurement back through all post-storage operations gives a POVM on memory, since the supplied Bell pair is independent of the input. Conversely four estimates with this paired spectrum can be assigned to Bell projectors with zero message partial trace and transmitted as Pauli letters after measuring the memory.

Suppose the upper score 1/√2 is reached. Use the TSO1 isometry representation on the signal with excitation columns a,h,c and diagonal estimate operator Z. Equality of both unit-vector real pairings requires a=Zh and c=Z* h. Thus the distribution of Z in h has first and second moments zero by orthogonality. The second moment forces z²=−w² and equal mass on the two pairs. The first then forces equal mass within each pair. Hence all four estimates form a rotated square with weights 1/4.

Within each outcome the three columns are proportional. Thus the signal effects are rank one, defined up to conjugation and a common coordinate convention by vectors (1,s,s²)/2 for the four square phases s (multiply each row by a phase and reorder columns). Any triple is independent by the Vandermonde determinant. The [check](checks/memory.py) tests completeness and all minors for the unrotated case. MAL1 now forces a unitary on the symmetric signal qutrit if memory dimension is at most three. Conversely store the excitation basis coherently, invert the unitary, measure the square POVM and apply its four Pauli letters. The four outcomes exist only after the cut. A qutrit can be encoded in three fixed-charge rail states, with charge differences from the two-copy input routed into a common fixed ancillary state. This uses the ideal logical operations of ACP1 and makes no bandwidth claim.

## MAL3 · PROVED · Algebra and noise consequences

At b=1/2 the optimal normalized total score is 1/2 plus the conditional pre-pilot pass score, using the optimal failure bypass and pilot. Thus:

* Full coherent qutrit storage reaches (1+√2)/2 with either decoder.
* A qubit plus an exclusive classical sector of dimension one cannot attain this with the restricted decoder. Its block-diagonal output cannot be a unitary image of the full qutrit algebra. For three purely classical states the exact restricted score is 1/2+3√3/8 by TSO1.
* Both of these non-full algebras reach (1+√2)/2 with the unrestricted decoder by measuring the trine before storage and retaining one of three perfectly distinguishable states. A lone qubit cannot do so even unrestricted: the stored first harmonic has trace norm at most 1/2 by FPT1 and subsequent channels with independent resources cannot increase it. Storing one copy attains the normalized total one.

All impossibilities for fixed finite algebras give strict gaps by compactness of finite-dimensional channels (positive Choi matrices with fixed marginal) and POVMs. There is no uniform gap over channels approaching a unitary. For a fixed nonunitary qutrit noise channel inserted between arbitrary qutrit encoding and decoding, equality is impossible in the restricted case. Indeed MAL1 forces the composite through the noise to be unitary, hence the encoding has a channel left inverse. Applying MAL1 to the encoding followed by that inverse and a square POVM forces the encoding itself to be unitary, and thus also the noise. In particular arbitrarily weak nonzero partial dephasing (a positive mixture of identity and complete basis dephasing with positive dephasing weight) destroys exact restricted saturation, whereas classical trine storage in that basis survives unchanged.

## OPEN

Quantify the best score as a function of partial dephasing and relate it to the finite duration of storage. The ideal endpoint does not establish a device advantage or the general coherence switch.
