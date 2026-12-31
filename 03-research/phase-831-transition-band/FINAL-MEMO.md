# CLOSED · Transition width and slew do not bound spatial complexity

## Record check

[830](../phase-830-energy-factor-access/FINAL-MEMO.md) EFA1–3 give a fixed faithful experiment on an eventually-vacuum string space. [826](../phase-826-expectation-transfer/FINAL-MEMO.md) EXT1 transfers a common record through a dominated expectation. Here we change the physical energy assignment of EFA and explicitly implement the records. [Priority limits](bibliography/). Results independently derived.

## TBW1 · PROVED · Positive continuum with a fixed transfer cap

Fix energy width Δ>0, lower edge E*>0 and duration T>0. Model one right-moving channel in the spectral representation H=L²([E*,E*+Δ],dE), with free energy H₀ multiplication by E on all H (bounded self-adjoint). This is an invariant one-particle band of the positive dispersion E=ℏvk for v>0, using the constant change-of-measure normalization. Faithfulness is on this band. Map EFA ordered basis strings indexed j≥1 to the complete Fourier basis

    Δ^(−1/2) exp(2π i (j−1)(E−E*)/Δ).

Transport its entire family and nested algebras by this one unitary. Scores, risks, strong density and faithfulness are unchanged by conjugation. In particular a fixed smooth circle with compatible full estimates violates every power along the transported prefix factors. For any bounded coupling on this band and a degenerate pointer the spectral blocks between energy sets separated by more than Δ are zero, including for the exact propagator. One may extend the coupling by zero outside the band. This prices allowed energy differences, not temporal Fourier support.

## TBW2 · PROVED · Uniform laboratory control and exact readout

At each access stage let A denote the allowed von Neumann algebra in the interaction picture, either a prefix or the full algebra. Allow bounded interactions in A tensor the pointer algebra, a fresh initially pure pointer with zero free Hamiltonian and a final pointer PVM. Such protocols give effects in A: time-ordered products are in the algebra by norm convergence for norm-continuous controls and taking the initial pointer matrix element preserves membership. Access is specified in the rotating frame. In the lab the admitted algebra tracks the known free dynamics.

Conversely let (F_j) be any finite or countable POVM in A. Use one fixed pointer with ready vector |0> and orthogonal result vectors |j>, j≥1. The partial isometry

    V = sum_j sqrt(F_j) tensor |j><0|

converges strongly by the POVM sum, has initial projection onto the ready sector and range orthogonal to it. K=V+V* is self-adjoint of norm one, with square the sum of initial and range projections. Hence exp(−iπK/2) on the ready sector equals −iV. Pointer counting then gives precisely the required probabilities.

Use angular frequency envelope g(t)=π sin²(πt/T)/T on [0,T], zero elsewhere, and laboratory interaction

    H_int(t) = ℏ g(t) exp(−iH₀t/ℏ) K exp(iH₀t/ℏ),

with pointer identities implicit. The envelope is continuously differentiable across the joins and integrates to π/2. The interaction-picture generator is ℏgK, so the propagator above is exact and final free motion does not affect pointer statistics. Subtract the band midpoint from H₀ inside the commutator. The resulting norm is Δ/2, giving

    sup ||H_int|| ≤ πℏ/T,
    sup ||dH_int/dt|| ≤ π²ℏ/T² + πΔ/T.

The latter has units of energy per time. Both bounds are independent of the stage and the number of outcomes. Any strictly positive prescribed amplitude and slew budgets admit a single sufficiently large finite T. No claim is made for an arbitrarily short independently prescribed T.

For the two bounded targets clip estimates to the square. A finite mesh of coordinate error h changes summed squared error by at most 8h by factoring differences of squares. Coarse-graining any record thus shows equality of physical and algebraic infima under this control class. Prefix separate spectral records are finite and EFA full commuting scores have a countable joint spectral decomposition from the finite blocks and zero padding. Exact compatibility at full access therefore needs no limiting argument.

## TBW3 · PROVED · Discrete comparison under a tail readout assumption

Keep the same transition cap but take the EFA box with levels E₀ j². Choose n so E₀(2n+1)>Δ. All allowed couplings have zero entries between distinct levels whenever one index exceeds n. Products and propagators retain that block structure. Hence effects lie in the envelope M₀=B(ℂⁿ) direct sum the diagonal tail. This is only an upper envelope: the cap can also exclude some direct transitions inside the head.

Compare algebraic access within M₀ to any unital head subalgebra direct summed with the unchanged diagonal tail. Use a fixed faithful mean and compatible full scores in M₀. The trace-orthogonal projection on the head subalgebra is a unital completely positive bimodule projection: cyclic trace testing gives bimodularity, and testing any positive input against a negative spectral projection of its image excludes negative spectrum. The same argument at each matrix amplification applies since the amplified map is the trace projection there. Extend by identity on the tail. If the mean head density has smallest and largest eigenvalues m and M, then for positive head X its projected mean is at most M tr X ≤ (M/m) w(X). EXT1 therefore gives J≤(M/m)L uniformly in the head subalgebra. This comparison assumes all algebraic records allowed and unchanged tail access. It does not prove that every band-limited box protocol attains the envelope optimum.

## OPEN · Resource boundary

The continuous construction retains a fixed but infinite pointer, arbitrary joint matrix synthesis and nonlocal energy kernels. Fourier basis indices encode unbounded time shifts on scale 2πℏ/Δ. A finite pulse duration here bounds the externally applied coupling interval, not the spatial reach of an interaction or the arrival support of a wave packet. No bound was imposed on independent waveform channels, gate count, spatial aperture, pointer preparation, reset cost or detector noise. These assumptions preclude interpreting TBW2 as a realizable electronic capture device. Next test finite local mode access or a spatially supported coupling with a trace budget. No claim of independent priority or closure of the hardware gate.
