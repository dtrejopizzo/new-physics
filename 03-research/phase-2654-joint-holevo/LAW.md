# A double separation for continuous packet estimation
## Record check
[Sources](bibliography/), [sector coordinates](../phase-2648-sector-ceiling/LAW.md), [fixed record](../phase-2650-joint-scores/LAW.md). Reopen the latter comparison with collective quantum rather than passive effects. No novelty claim.

## JH2654A · CONDITIONAL · Contract
Use JS2650's known channel and calibrated ideal rotations, independent packets, η=4/5, X fixed at zero, local Y,Z estimation at zero with W=diag(1,1/200). This previously selected weight favors Y. Compare per-copy Holevo functionals, equivalently costs in units of N times weighted covariance at the local bound. No claim about implementing collective operations, calibration from unknown pilots or finite-shot efficiency.

## JH2654B · PROVED · Joint functional
For the captured state ρ let D_i be derivatives and L_i solve ρL_i+L_iρ=2D_i. Write Q_ij=tr D_i L_j for the two axes only. For centered Hermitian estimators U_i with tr D_j U_i=δ_ij set A=U_Y, B=U_Z/√200. The Holevo cost is the infimum of

    tr ρ(A²+B²) + 2 |Im tr ρ AB|.

Indeed a real symmetric majorant of the scaled complex Gram must add a real positive correction with determinant at least the squared imaginary entry, minimized in trace by the absolute imaginary entry times identity. Thus Gram decrease cannot raise the cost. Charge pinching preserves constraints and decreases Gram by Schwarz. In sector coordinates the signed-hole block is conjugated, so its imaginary trace enters with a minus sign. The endpoint scalars have zero imaginary contribution.

## JH2654C · PROVED · Strict incompatibility
Set U*=Q⁻¹L, feasible by definition, and denote its scaled pair by A*,B*. Write S=tr WQ⁻¹ and b=|Im tr ρ A*B*|. For every feasible pair, differences from this pair are orthogonal to both scores under Re tr ρ H K. With e² the sum of their squared ρ norms, the real cost is S+e². Complex Cauchy–Schwarz bounds the change in imaginary entry by √S e+e²/2. Consequently

    S + inf_{e≥0} [e²+2 max(0,b−√S e−e²/2)] ≤ C_H ≤ S+2b.

The infimum correction is (√(S+2b)−√S)² by the crossing of the decreasing linear and increasing quadratic branches. This is a lower bound, without assuming simultaneous equality.

## JH2654D · NUMERICAL · Packet certificate
[Replay](checks/) and [output](experiments/control.txt). JS2650 interval synthesis, positive sector floors and scalar endpoints, with S computed by the two-axis inverse and √200 b by absolute signed sector imaginary score product divided by det Q (alternating bilinearity). The enclosures give 5.602865<S<5.602994, 0.074529<√200 b<0.074552 and S+2b<5.613537. Thus b>0.00526 and √S<2.368, so e=0.002 is below the crossing. The selected four-word inverse Fisher trace lies between 5.633136 and 5.633155.

## JH2654E · PROVED · Record loss
Hence S+0.000004 ≤ C_H < 5.613537. On the fixed classical record the dual scores commute and attain the inverse Fisher trace by the same orthogonal decomposition. Its excess exceeds 0.019599. This excludes equality for the selected receiver only. It does not optimize over all classical settings.

## JH2654F · PROVED · Aperture bracket
For the same incident packet let C_I use all bounded effects on the aperture before capture, defining the functional by the same finite Gram infimum over bounded Hermitian estimators. Injection over a fixed sea is an isometry on the empty two-orbital code by CAR, restriction is unital in Heisenberg picture, and fixed attenuation and capture are channels. Pullback preserves local constraints and decreases Gram by complete positivity (apply Schwarz to each complex linear combination). At the incident maximally mixed qubit the two Pauli scores are orthonormal with zero mean commutator, so its cost is 1.005. Therefore

    1.005 ≤ C_I ≤ C_H,    0 ≤ C_H−C_I < 4.608537.

The total incident-to-triple loss exceeds 4.597869. The aperture bracket does not identify which stage causes it. Strict aperture-to-triple loss and calibration with drifting controls remain OPEN. No Type III attainability assumption enters.

### Post-inspection refinement of F · NUMERICAL
The initial bracket above left strictness open. Keep the graph and modes fixed. Divide each pure-endpoint one-body covariance by η before forming sector determinants (never divide the mixed many-body state). This removes vacuum attenuation. The inherited auxiliary squared-score cap 4 failed on the ideal arm. We checked 100 there instead, retaining 4 for the original arm. Neither cap enters the joint inequality. The ideal SLD cost exceeds 3.994154 and its feasible joint cost is below 4.008916.

### Corollary · PROVED
By the same channel ordering, 1.005 ≤ C_I ≤ C_ideal < 4.008916. Thus 1.593953 < C_H−C_ideal < 1.619383, and in particular C_H−C_I > 1.593953. This resolves strictness for the lossy receiver. Strictness of C_ideal−C_I remains open. All costs concern fixed modes, without recalibration or optimization at unit efficiency.
