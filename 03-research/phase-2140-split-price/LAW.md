# The price of an unresolved bath split
## Record check
[Design](DESIGN.md), [screen](bibliography/), [central nonidentification](../phase-2119-blind-tangent/LAW.md), [collective coordinates](../phase-2139-commuting-symbols/LAW.md). Extension from the planned fourth-root scale to all intermediate radii was made during analysis. Priority open.

## SP2140A · CONDITIONAL · Local decision problem
Keep the 24 proper rotations equally repeated, n a multiple of 24, independent triples, and the two filter and capture settings of OR2138. Replace the minimum-product corner by the interior bath γ₀=3/4, β₀=3/20. Write z=γβ (unscaled here), z₀=9/80 and l=log(γ/γ₀), β=z/γ. Assume known capture and controls, arbitrary collective access to those outputs, no additional pilot. For a specified unit vector u and known t=t_n tending to zero with √n t tending to infinity, put

    s=t u + h/√n,    z=z₀ + k/√n,    l=b/(√n t).

All five local coordinates (h,k,b) range independently over [−R,R] for fixed R, eventually physical. The instrument knows the nominal sequence and box, never the local coordinates. Let V(n,R) be the infimum over records and estimates of worst n times squared Euclidean risk for s. We compute both iterated limits with liminf or limsup in n first and R→∞ last. This localization excludes the singular center, the boundary corner and global adaptation.

## SP2140B · PROVED · Limiting tangent geometry
Write a local density as σ(z)+D(z,l;Os) using the [block formula](checks/control.py), linear in Os. At the nominal bath write M_j=D(e_j), T_j=∂_l D(e_j) at fixed z, Z=σ′(z₀). T_z=0 (subscript z here means the longitudinal axis). The transverse entries proportional to γ retain sign and those proportional to β reverse sign. The central density depends only on z and Z≠0 by the 4,5 entry. Faithfulness follows from G. Let S(X)=(σX+Xσ)/2 and use the real inner product tr U S⁻¹(V) for tangents. Define

    a=Σ⟨M_j,M_j⟩/3,   c=Σ⟨M_j,T_j⟩/3,   d=Σ⟨T_j,T_j⟩/3.

Uniformly on each box the site derivatives in local coordinates multiplied by √n converge respectively to M(O e_j), Z, T(Ou). Indeed the split derivative divides by t and s/t→u. All coefficients are smooth on a compact interior neighborhood. The same convergence integrated along segments gives the uniform linear expansion around the nominal sequence. Inverse Jordan maps converge by faithfulness. Product symmetric information adds because the scores are centered. Rotation averaging kills the cross terms with Z and replaces rotated three-by-three forms by trace thirds. Hence the limiting quantum information has product block ⟨Z,Z⟩ and signal/split block

    [ a I    c u ]
    [ c uᵀ    d  ].

The effective signal matrix is J=aI−(c²/d)uuᵀ. Even exact knowledge of z leaves this same Schur complement. With l fixed the matrix is aI even when z is unknown.

## SP2140C · PROVED · All-record converse
Put independent scaled densities cos²(πx/(2R))/R on the five coordinates. Their information is π²/R² each. For any POVM dominate its law by the trace measure and clip estimates of h to the box. Integration by parts against the joint prior and outcome density gives cross moment of estimate minus h with the joint score equal to [I₃ 0]. Boundary terms vanish. The score second moment is expected classical information plus prior information by conditional centering. Matrix Cauchy (subtract the linear regression on the score) lower bounds the error second moment by the signal block of its inverse. Classical information is dominated in every direction by symmetric information by score projection. Replacing by this larger matrix weakens the bound. Taking n then R limits by B gives

    lim_R liminf_n V(n,R) ≥ tr J⁻¹ = 2/a + 1/(a−c²/d).

No unbiasedness or regularity of the decision is required. With known split omit its coordinate for the lower bound 3/a.

## SP2140D · PROVED · Efficient collective observables
For each O let H_j be S⁻¹ applied to M(O e_j)−(c/d)u_j T(Ou), and take the three real linear combinations G=J⁻¹H. For known split instead use S⁻¹ M(O e_j)/a. The sums divided by √n, centered at their known nominal expectations, have mean h+o(1) uniformly by B: the averaged derivative on h is identity, those on k,b vanish in the unknown case. Their real covariance tends to J⁻¹ by the same Gram calculation.

The average central commutator expectation of each pair is zero. For the M,M terms average an alternating form. The T,T form is evaluated on identical vectors. For a mixed term, rotation averaging gives a scalar times u_j from the pairing of M(O e_j) and T(Ou). Multiplication by u_i makes it symmetric, so antisymmetrization kills it. This last cancellation is needed even if the mixed form has nonzero trace.

## SP2140E · PROVED · One joint measurement
Use three independent position pointers with momentum wave functions as in OR2138E, of width w=L/√n where L=min(n^(1/8),t^(−1/2)). Couple sequentially to the three unnormalized totals of G, then read positions, subtract nominal means and divide by √n. Pointer noise has normalized root mean square π/(2L). Earlier couplings conjugate a later total by products of site rotations at momenta bounded by w. At fixed momenta each site difference is a linear combination of earlier commutators times momenta and a remainder of norm O(w²) by two differentiations of bounded site rotations. Centered sums of differences have normalized root mean square O(w) by independence. The normalized mean difference is O(√n(w t+w²)): D cancels the central linear term, and the site state differs from center by O(t) uniformly for each fixed box. These bounds integrate over the initial pointer support as in CS2139E. They vanish because Lt→0 and L²/√n→0. Thus the three commuting readouts have the same limiting squared risk by Cauchy. This proves the matching limsup for s estimated by t u plus the normalized record divided by √n.

## SP2140F · PROVED · Scope of the loss
Only the radial eigenvalue changes. At a nominal nonzero signal the original s information after projecting out the unknown bath loses n c²/d + o(n) in trace relative to known-bath symmetric information, by B and invariance of the nuisance span under nonzero rescaling. This is a nuisance penalty before any shared-record restriction. It rules out an O(1+n t²) total comparison to a known-bath oracle for efficient information here. It does not contradict CS2139, concern the same bath corner, or imply an extensive incompatibility penalty relative to the nuisance-adjusted matrix. At t=0 the split derivative vanishes and this argument cannot be continued by direct substitution.

## SP2140G · NUMERICAL · Certificates
[Script](checks/control.py), [output](experiments/control.txt). Exact rational elimination with root mesh 10⁻¹¹⁰. Only transverse entries contain rounded roots. Central pivots after subtracting 10⁻⁸ I certify the inverse Jordan norm ≤10⁸. M and T root errors have Hilbert–Schmidt norm below 10⁻¹⁰⁷ by the entry formulas (coefficients bounded by two). Both norms are below 32 by the same entries. Hence bilinear errors are less than 10⁻⁶⁵ by telescoping. Imaginary tangents use real multipliers and Frobenius contraction. Outward endpoints certify

| Capture | Known split | Unknown split | Relative excess |
|---|---|---|---|
| .90 | [14.477870,14.477871] | [15.011642,15.011643] | [3.6868%,3.6869%] |
| 1 | [12.598761,12.598762] | [12.914105,12.914106] | [2.5029%,2.5030%] |

These are limiting normalized risk constants for the same design and nominal interior bath. They are not percentages of detector efficiency.

## SP2140H · OPEN · Next decision
Remove the nominal direction and bath using a priced pilot. Test uniformity over interior shells, then confront √n t bounded where estimating the split consistently may fail. Independent priority and hardware costs remain unresolved.
