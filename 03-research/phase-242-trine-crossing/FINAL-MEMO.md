# CLOSED · A three-letter sender crosses the benchmark only with unrestricted polar decoding

## Record check

[241-1](../phase-241-polar-price/FINAL-MEMO.md) reopens using two quadratures in a three-letter channel. Compare [JFD2](../phase-224-joint-flag-decoding/INTERIM.md) on four letters and [FPT1](../phase-222-finite-phase-test/FINAL-MEMO.md) on bypass. [Search](bibliography/). Priority OPEN.

## TRC1 · PROVED · Exact planar norm for the trine

Let P₀,P₁,P₂ be three distinct standard Bell projectors and ω a primitive cube root of unity. Set H=Σ ω^j P_j over j=0,1,2. Its trace norm is three. The maximum real pairing with a passing unitary of zero message partial trace is 1+√3.

Indeed by PPR1 it suffices to maximize the trace norm of the off-diagonal projection over message axes. Write H=Σ c_i σ_i tensor σ_i. Each Pauli product has two signs of each kind in the Bell basis. Among the three retained rows exactly one has the minority sign per column, and the minority rows are distinct (each Bell row differs from the omitted row in exactly two columns). Thus c_i is a signed permutation of 1,ω,ω² divided by two.

Choose orthogonal real unit vectors u,v transverse to the dropped axis n. Put h_i=u_i+i v_i. The two off-diagonal blocks have Pauli coefficients c_i h_i and c_i conjugate(h_i). Each has squared Frobenius norm one since Σ|h_i|²=2. The two determinant moduli are the two nonconstant unnormalized three-point Fourier magnitudes of (h_i²), divided by four, since det(z·σ)=−Σ z_i². The constant coefficient vanishes by orthonormality. By summing the squared magnitudes using 1+ω+ω²=0, the determinant moduli D₁,D₂ satisfy

    D₁²+D₂² = (3/16) Σ (1−n_i²)² = (3/16)(1+Σ n_i⁴) ≤ 3/8.

Hence D₁+D₂≤√3/2. The projected norm is √(1+2D₁)+√(1+2D₂) by the two singular values of each block. Concavity bounds this by 2√(1+√3/2)=1+√3. Dropping a coordinate gives squared entries 1,−1,0 up to common phase and permutation, attaining equality. Necessarily the dropped axis is a coordinate by the fourth-power bound.

## TRC2 · PROVED · Unconditional separation at fixed sender

Use the ideal ACP1 trial and normalize mean cosine by 1/(2√2). Write k=2b², p=1/4+k², m=1/2−p. On early pass measure the two signals in the three-point Fourier basis of the symmetric subspace. In excitation order the signal amplitudes are (1,√2 exp(ix),exp(2ix))/2. The Fourier vectors have entries exp(2πijr/3)/√3 at excitation r for outcome j. The two adjacent products therefore give first harmonic ω^j/(3√2) for ω=exp(−2πi/3). Complete the measurement arbitrarily off the code. Apply the corresponding one of three Pauli letters on the early reference rail. With probability 1−η instead completely depolarize that rail using a uniform Pauli. On early failure send one signal unchanged. Always send one fixed-charge qubit, with no auxiliary flag. All randomization is local and η is code visibility, not detection efficiency.

Let F be the single-copy first harmonic, of trace norm 1/2. The late pass harmonic is

    J = η k H/(3√2) + m F tensor I/2.

Indeed the double-pass white term is invariant, the known ideal Bell part is permuted among the letters, and the early-failure late-pass reference is maximally mixed. Early pass with late failure carries no harmonic since the transmitted reference there is maximally mixed. The two late failures together contribute p to the normalized score from the unchanged signal. The pilot factor gives total score p+2‖J‖₁ or p+2P(J) in PPR1 notation.

A Bell-diagonal unitary matching the three phases and assigning any unit phase to the fourth pairs to zero with the fallback since Tr F=0. Thus

    full score ≥ p+√2 η k,
    restricted score ≤ p+m+√2 η k (1+√3)/3.

The second bound uses TRC1 and the triangle inequality. It holds even if early failures use other signal-only qubit channels, by the FPT1 unassisted bound on each such harmonic. Both formulas are exact when b=1/2 since m=0. There the precise range with full advantage and restricted score at most one is

    1/√2 < η ≤ 3/[√2(1+√3)].

For η=3/4 throughout 0.493≤b≤0.5, the full score exceeds 1.001 and the restricted score is below 0.984 by monotonicity of both displayed bounds and the [rational check](checks/trine.py). No trials are removed. At η=1 the bounds alone do not imply this crossing at b=1/2, where both scores exceed one.

## OPEN

This excludes any lossless fixed-sender reduction even if only strict advantages matter. Different senders in the planar class already beat bypass on this interval by OGE2. The comparison does not lower the optimized coherence threshold. Next test whether changing the sender can always restore the unrestricted optimum. Hardware implementation and priority remain open.
