# A passive simulation and a finite-risk reversal
## Record check
[Sources](bibliography/), [finite carriers](../phase-2690-finite-carriers/LAW.md), [density conversion](../phase-2689-interacting-counters/LAW.md), [passive plane](../phase-2679-rotation-calibration/LAW.md). Reopen FB2690F with labeled choices. The channel below is one explicit member of the previous physical class. No universal ranking of interacting measurements follows.

## PS2691A · CONDITIONAL · Comparison
Use FB2690 with c=16/25, WT≥200, the same sharp or thermal sea, ideal incident transmission D=1, fixed gate angles |α−π|,|β−π|≤0.2 and ideal final counts. Specialize the independent spectator to the gauge-invariant quasifree sea compression. Both receivers have the same four aperture modes and two simultaneous occupations, no cross-copy quantum storage. The interacting arm uses the specified gate and fixed Fourier pair only. The passive arm may select and label a passive basis per trial. Switching time and cost are not priced. No claim against adaptively redesigned interacting receivers.

## PS2691B · PROVED · Exact balanced aperture
In FB2690B notation prescribe residual covariance C with diagonal 1/2 and only off-diagonal C₂₃=0.43i and its conjugate, in the convention of IC2689. Its spectrum lies in [0.07,0.93]. Require U perpendicular to F,B and PR (P the sea multiplier) to eliminate cross terms. Then U*PU must equal J=A^{-1}(C−R*PR)A^{-1}, up to transposition if using the opposite covariance convention. Since A²=I−R*R, both J and I−J are at least (0.07−0.171²)I by the same subtraction bound for P and I−P.

Use 24 rather than 12 Dirichlet harmonics per carrier ±4W. Construct four vectors per carrier as before, satisfying at most 12 real constraints from F,B,PR and seven from earlier vectors. Each four-dimensional carrier span obeys the tail estimate for every unit vector with ε=24²·10/400²+1/2500=0.0364. The compression of P to their eight-dimensional sum has four eigenvalues ≤ε and four ≥1−ε by the two subspaces and min-max. Pair low and high eigenvectors disjointly. For each eigenvalue of J take a normalized combination of a different pair with that expectation (squared weights by linear interpolation). Cross terms vanish. Rotate the four columns to recover J. This gives exact C in the window. The derivative norm of any captured superposition remains below 13W: the eight-dimensional padding map has norm at most √2(4W+24π/T) after differentiation by grouping the two orthogonal carrier subspaces before differentiation. The more conservative factor 2 also passes. The design assumes the sea multiplier known to construct the modes.

## PS2691C · PROVED · All four interacting probabilities
Write u,v for the planar slopes of the two means and w for the coincidence slope. By IC2689 and FB2690 they have |u|=|v|=G, u·v=−G²/2 with G≤G₀=8c²(1−c)·0.43/9 (the length statement concerns u,v only). Put P₀=1/4−c²/12. At the disk center the probabilities 00,11 are each P₀ and 10,01 each 1/2−P₀. Indeed the centered source is occupation diagonal. Tracing captured mode 3 leaves the 1,4,2 occupations diagonal even after the diagonal gate: the only possible spectator coherences exchange 2 and 3. The reduced three spectator modes are independent half-filled by Wick. Each captured pair then has mean coincidence c²/6+(1−c²)/4 and each marginal is 1/2. Passive mixing within these three preserves these first and second moments since the corresponding reduced matrices are scalar.

For the coincidence, expand the rank-one wedge of the counted vectors on 1,4,2. The coefficient of E n₂, E=a₁†a₄, equals the coefficient of E in the sum of the two means. Indeed for the rank-two projection P' onto the counted plane the cofactor is P'₁₄ P'₂₂−P'₁₂ P'₂₄=P'₁₄ by P'=I−rr* (with conjugation according to row convention). The other off-diagonal terms carry no slope: a₁†a₂ n₄ after conjugation can add n₃ but needs spectator coherence 34, which vanishes; a₄†a₂ n₁ can add only n₁ again. Diagonal terms are constant. The multiplier of E n₂ relative to E in the varying part is exp(−iα)/(exp(−iα)−1) by FB2690D. Its real part is 1/2 and imaginary magnitude ≤0.05/0.995<0.051. Consequently with a=(u+v)/2, b=(u−v)/2, e=w−a, the word slopes are

    11: a+e,    00: −a+e,    10: b−e,    01: −b−e,

where |a|=G/2, |b|=√3 G/2, |e|≤0.051G. This includes the information in the coincidence, not just the single-counter means.

## PS2691D · PROVED · Stochastic simulation
The passive X eigenplane of RC2679B and its first-coordinate phase rotations give coincidence slopes c²/6 in any direction by PT2688C. Parity (even event) doubles this slope to L=c²/3. Its center probability is invariant under the direction rotation: the first spectator is independent and diagonal, and the whole center state is invariant under phase on captured mode one. Choose either opposite direction equiprobably and complement the event in the negative branch. The effective bit has center 1/2 and slope L in the desired direction.

To implement a transfer of slope h from one word to another, spend |h|/L probability on this bit oriented along h, assigning its outcomes to the two words. Transfer a between 11 and 00, b between 10 and 01, and e twice, from 10 to 11 and 01 to 00. Each transfer subtracts |h|/(2L) from the target center budget at each endpoint. The remaining center masses are nonnegative and sum to the remaining probability by G₀ and the checks below. Generate those words at random independently of the state. This simulates the full fixed record for every point of the disk using known response parameters. The map need not work for unknown angles without calibration.

## PS2691E · PROVED · Strict finite minimax comparison
Allow an unknown common input phasor of modulus in [0.99,1] multiplying the coordinate and a standard |w−1|≤0.01 in the unit disk. Radius of unknown inputs is 0.1. Use the passive symmetrized bits along two orthogonal axes, divided equally within 92000 unknown and 8000 standard trials. Subtract 1/2 and divide by L. Each batch gives a complex estimate of its rotated coordinate with squared fluctuation ≤1/(M L²) for batch size M. The regularized inverse of RC2679D with floor 0.99 gives worst risk at most

    U=[1/(92000 L²)+0.01(1/(8000 L²)+0.01²)]/0.99².

For the fixed interacting readout grant the exact angles, phasor one and all 100000 trials on signals. Put A=G₀/2, B=1.733A and E=0.051G₀. The trace Fisher information is at most

    H=2(A²+E²)/(P₀−0.1(A+E)) + 2(B²+E²)/(1/2−P₀−0.1(B+E)).

Sum the two squared slopes within each group using cancellation of the cross term. The radial prior and integration by parts of HP2684B lower-bound worst squared error by 4/(100000 H+2400), including biased estimators. This is a comparison for the fixed readout even if classical processing uses every outcome. The lower bound uses a submodel of the stated unknown nuisance class.

## PS2691F · NO-GO · Interpretation
Strictly better guaranteed precision from the fixed interacting receiver against all labeled two-counter passive strategies is false on this matched instance. The strict rank benefit in 2690 remains valid for a single fixed basis. A receiver allowed to switch the interaction off and change basis includes the passive benchmark and is outside the negative claim.

## PS2691G · NUMERICAL · Bounds
[Exact check](checks/control.py), [output](experiments/control.txt). U<0.000665 versus lower bound >0.000821 and risk ratio <0.81. The finite design uses exact control of the aperture subspace, not a measured device transfer.
