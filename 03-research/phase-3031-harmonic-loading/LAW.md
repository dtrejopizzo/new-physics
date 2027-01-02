# A geometric loading inequality for segmented electrostatic gates

## Record check
[Design](DESIGN.md), [sources](bibliography/), [network](../phase-3030-floating-network/LAW.md), [disk risk](../phase-3028-screened-field/LAW.md). Reopen 3030-7 by deriving the load from a grounded boundary. Pitch examples and the density test were selected after design.

## HL3031A · CONDITIONAL · Boundary problem
Use micrometers and fF. Consider a rectangular grounded enclosure filled with a uniform linear dielectric of permittivity ε≥.1 fF per micrometer. Inside it place any finite collection of disjoint smooth perfect conductors at positive distances from each other and the walls. All lie strictly above z=2h, with h>0. The lower slab is free of metal. The six ideal parallel one-dimensional bath segments lie at z=h, transverse positions y_j. Count each segment once, with no repeated folds. Any periodic kinetic seam is an idealization. Retain 3030A including the source participation budget, length and reset conventions. Only the floating-node contribution to the rail-dependent potential is considered. No parallel direct interaction or driven voltage source.

Let b_i be the harmonic potential with electrode i at unit potential and all other boundaries grounded. These Dirichlet solutions minimize the field energy with the prescribed traces. Existence follows by minimizing over a smooth lift plus the zero-trace Sobolev space using Poincaré coercivity and weak lower semicontinuity. Strict convexity gives uniqueness. The weak equation is Laplace's equation, with smooth interior representatives. The flat grounded faces admit odd reflection locally, including at right-angle edges. The maximum principle gives b_i≥0 and Σ b_i≤1. These weighting potentials give the local participation in 3030 by superposition: the energy of a test charge in unit electrode voltage is its charge times b_i. Equivalently Green reciprocity gives induced grounded electrode charge −q b_i for a point charge q, by integrating the second Green identity with its Dirichlet potential. Use the quasi-static circuit reduction of 3030 for the common bath energy.

## HL3031B · PROVED · The shunt is a flux budget
With n outward from dielectric, the Maxwell matrix has entries C_ji=ε∫_{electrode j} ∂ₙ b_i. Green's identity gives symmetry and positive definiteness by field energy. Off-diagonal entries are nonpositive by the boundary minimum. For a connected dielectric the row sum c_i is positive and equals minus the total flux times ε through the outer walls, by divergence and symmetry. Thus the decomposition of 3030B applies.

Let F(z) be the horizontal integral of b_i at height z. Integrating the harmonic equation over the slab below z gives F'(z) equal to the negative integrated normal derivative on the bottom and side portions below z. These contributions have one sign and are bounded by c_i/ε. Since F(0)=0,

    F(2h) ≤ 2h c_i/ε.

## HL3031C · PROVED · Line sampling
Integrate b_i over longitudinal x across the entire box to obtain g(y,z). In the lower strip Δ_{y,z} g is minus the sum of outward x derivatives integrated as endpoint terms, hence nonnegative. The bottom and transverse sides have zero trace. Extend the top data G(y)=g(y,2h) by zero outside the box. By comparison, g is bounded above by the harmonic extension from G in the infinite strip with grounded bottom, since the extension is nonnegative at the finite side boundaries.

At mid-height the upper-bound kernel is

    K(y−v) = sech(π(y−v)/(2h))/(4h).

Indeed map y+iz to exp(π(y+iz)/(2h)) in the upper half plane. The midline maps to i exp(πy/(2h)), the top to −exp(πv/(2h)). Substitution in the half-plane kernel Y/[π(X²+Y²)] with its boundary Jacobian gives K. The half-plane formula follows directly by harmonicity, unit integral and convergence to a point mass as Y decreases to zero. Restricting to the actual segments only decreases integrals. Put M=sup_v Σ_j sech(π(y_j−v)/(2h)). Combining with B gives

    Σ_j ∫ b_i(x,y_j,h) dx ≤ M c_i/(2ε).

Thus κ=2ε/M in 3030B is valid for every electrode simultaneously. If pitch is at least p, at most one point is strictly within p/2 of v. On each side all remaining distances are at least p/2,3p/2,… . Therefore M≤min(6,1+4q/(1−q²)) for q=exp(−πp/(4h)), using sech t≤2 exp(−|t|). Without spacing use M≤6. This is a sufficient bound, without a sharpness claim.

## HL3031D · PROVED · From area to coherence with feedback
Write u=e²/(1 fF) in eV. At each instant the nonnegative conditional potential V obeys Σ_j ∫ V_j≤u/κ by 3030B. Let ρ_rj(x,t) be the actual one-body number density under branch r=0,1 of the first pulse, including the reciprocal bath term. Define R as the essential supremum of √(ρ_0j ρ_1j) divided by .541/153 per micrometer, across lines, positions and pulse times. A sharper test replaces the supremum by the V-weighted average normalized by the same reference density, setting that average to zero if the field vanishes.

Remove the deterministic rail scalar. Differentiating the purified branch overlap cancels all common dynamics. Its absolute derivative is at most Σ_j ∫ V_j √(ρ_0j ρ_1j)/ℏ by Cauchy on the annihilated vectors in the position representation. Equivalently integrate the product of the two many-particle wave functions over all coordinates but one, sum sectors and apply Cauchy including purification labels. Bounded fields and finite number second moments justify the integrated identity by sector truncation. Initial overlap is one. Consequently at duration Δ≤10 ps,

    s ≥ 1−R L,    L=(10 ps/ℏ)(.541/153)u/κ.

This uses actual densities. No assumption of equilibrium during the pulse follows from the electrostatic calculation. For 27500 target pairs, 22500 reference pairs and a known-channel oracle with 100000 targets the 3028D ratio is at most (24·64+55000·64/63)/(100000 s²). Thus advantage requires s<.758 and R>.242/L.

## HL3031E · NUMERICAL · Enclosures
The [rational replay](checks/control.py) uses a positive Taylor sum for the pitch exponential, rounding q upward. [Output](experiments/control.txt) gives these conservative bounds.

| Minimum pitch | Load floor in fF per micrometer | Peak area shortfall factor | Necessary R for advantage | Ratio upper bound if R≤2 |
|---|---|---|---|---|
| None | .033333 | >90 | >.936 | Undecided |
| 2h | .106961 | >291 | >3.006 | .815562 |
| 4h | .170436 | >464 | >4.790 | .710395 |

## HL3031F · NO-GO · Subdivision and scope
The six prescribed 3027 plateaux are impossible for this passive mechanism even without pitch separation. The uniform unit-participation bus of 3030D would require more than 60 fF even using M=6, already incompatible with .30 fF. These exclusions survive arbitrary finite segmentation. The information exclusion for spaced wires additionally needs the density control. It neither assumes a node voltage ceiling nor proves the density control. Electrodes entering the slab, dielectric interfaces and time-dependent electromagnetic propagation change the boundary problem.

## HL3031G · OPEN · Next dependency
Bound the weighted density enhancement directly under the reciprocal interaction, or replace it by a bound on the integrated overlap derivative using the initial thermal state. Test concentration at field peaks, including short high-voltage segments.
