# CLOSED · Polarized flags at the classical junction

## Record check

[963-1](../phase-963-visible-spin-spectrum/FINAL-MEMO.md) imposed tracial trusted spin conditional on every flag. The extra strategies are scalar sign choices. [Design](DESIGN.md), [sources](bibliography/). No priority claim.

## PFR1 · PROVED · Statement

Use a centered cone as in VSS3. The unit axes are n_j=c e+s v_j with v_j perpendicular unit vectors of weighted mean zero, c²+s²=1 and 0<s²≤1/3. Suppose each query weight w_j≥s². Allow a finite direct sum of visible qubits with arbitrary conditional trusted states. Keep the tracial trusted average and the fixed faithful full memory marginal. The entire worst-family root frontier is the [961](../phase-961-paired-cone-frontier/FINAL-MEMO.md) curve

    F(t) = [(1+t/c)^(3/2)+(1−t/c)^(3/2)]/4             for t≤c,
    F(t) = (1−q)^(3/2)+q^(3/2), q=(1−√((t²−c²)/s²))/2 for t≥c.

In particular this covers the equally weighted three azimuths separated by 120 degrees, including the endpoint s²=1/3. No assumption on the number of flags or on the full hidden algebra is needed. The lower certificate also applies to arbitrary memory admitting a bias-preserving flagged qubit readout per member, without the conditional traciality of VSS2.

## PFR2 · PROVED · Deterministic weight controls the operator norm

In any flag, choose optimal sign symmetries U_j. On a qubit each is ±I or traceless. In a tie choose a traceless one when available. Let w be the sum of weights of the scalar choices. For the branch score S=Σ w_j (n_j·σ) tensor U_j and frame M=Σ w_j n_j n_jᵀ with largest eigenvalue κ,

    ||S||² ≤ max(κ,1−w).

Indeed test on any pure vector of the two qubits. Write a for its trusted Bloch vector and L for the real correlation matrix. Schmidt form gives LLᵀ=(1−||a||²)I+aaᵀ: for Schmidt coefficients cos α, sin α the correlation diagonal is (sin 2α,−sin 2α,1) and the trusted polarization is cos 2α along Z. Local rotations preserve the identity. For a traceless guess the squared expectation is at most 1−||a||²+(n_j·a)². For a scalar guess it is exactly (n_j·a)². Weighted Cauchy–Schwarz gives

    |〈S〉|² ≤ aᵀ M a + (1−w)(1−||a||²).

Take the supremum over pure vectors. This is an operator bound valid regardless of the actual conditional state. The same norm bound holds with arbitrary memory dimension if the designated scalar choices act as scalars on the entire branch: compress every other guess to the at most two-dimensional Schmidt support of the test vector. For a contraction the maximal bias is the trace norm of the signed matrix, namely max(|n_j·a|,||Lᵀ n_j||), equal to the latter by the pure-state identity.

Here κ=c² by centering. Thus any scalar weight w≥s² forces ||S||≤c.

## PFR3 · PROVED · Single channel across the two kinds of flags

For a branch of positive mass the signal and reference flag probabilities coincide. The reference conditioned on that flag is still tracial on the trusted side, even if the signal is polarized. Write t_j for the optimized branch bias (using j here as a flag index).

If scalar choices have sufficient weight, the two effects (I±S/c)/2 form a POVM. The reference gives probabilities 1/2 and the signal gives (1±t_j/c)/2. Their contribution to the measured moment certificate of [953](../phase-953-general-modular-recovery/FINAL-MEMO.md), with the qubit factor 1/2, equals F(t_j). This step applies even to a higher-dimensional branch covered by PFR2.

Otherwise all chosen answers are traceless under the stated weight condition. Each optimized norm then equals the correlation length ||Lᵀ n||, since a traceless maximizer attains that length. The Bell test of VSS1 still has probabilities determined by the signed correlation diagonal: both local Bloch terms have zero expectation in any maximally entangled vector. Hence the synthetic-pair bound VSS3 gives at least F(t_j) even for a polarized conditional signal.

Assemble the tests as one flag-refined POVM. Data processing for the sandwiched moment applies to this finite measurement, also when pulled back through a normal readout. Its bound averages branch contributions with the common flag weights. Convexity and monotonicity of F give the result at the global threshold. The measurement witnesses do not alter the common channel. The unflagged Bell families of PCF4 give the matching converse. If multiple flags are required, append an independent faithful flag and discard it for the converse.

## PFR4 · NO-GO · The norm argument has an exact cutoff

For any prescribed subset of weight w<s² the bound ||S||≤c for all choices scalar there and traceless elsewhere is false. Use a pure Schmidt vector with trusted polarization √(1−x) along e. Predict the scalar plus on that subset and choose optimal traceless signs elsewhere. The achieved mean is

    g(x)=w c√(1−x)+(1−w)√(c²+s²x).

It equals c at zero and has right derivative (s²−w)/(2c)>0. Choose any sufficiently small positive x. This controls a score operator, not a counterexample to PFR1 or a proof of a lower recovery frontier. For this witness the forced scalar signs would actually be suboptimal.

For smaller weights the proof still works whenever each branch admits optimal signs with scalar mass zero or at least s². It also works for any convex mixture of centered query lists of the same cone angle each satisfying PFR1: one component reaches the aggregate bias and the common recovery is independent of the query distribution. This permits arbitrarily many distinct directions, for instance unions of independently rotated equal trines at fixed elevation. The remaining obstruction within flagged qubits is an unavoidable light scalar subset. General higher memories without such readouts remain open.
