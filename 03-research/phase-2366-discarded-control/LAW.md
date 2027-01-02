# Forward energy after a controller is discarded
## Record check
[Design](DESIGN.md), [screen](bibliography/), [LE](../phase-2365-local-emission/LAW.md), [FI](../phase-2363-field-isolation/LAW.md), [PL](../phase-2362-pilot-leakage/LAW.md). Routes, context and project searched for discarded controller, adjoint spectral mass and controller purity. Constants chosen after design.

## DC2366A · CONDITIONAL · Boundary
Use LE's positive H, unique vacuum Ω and form energies. Independently prepare a d-level controller with eigenvalues p_j. A joint unitary has field blocks U_ij in this basis, each in the same chiral interval algebra of length T, so [U_ij*,α_t(U_ij)]=0 outside |t|≤T. Trace the controller out with no accessible purification or other bypass. Per flag the output has Kraus operators K_ij=√p_j U_ij acting on Ω. Write m for its nonvacuum probability, E for its mean field energy and e=TE/ℏ. No cost assigned here to preparing the controller.

## DC2366B · PROVED · Zero-frequency cancellation
Sum LE's positive-frequency measures for K_ij Ω and K_ij* Ω, respectively, omitting vacuum. Their masses are m and n. Vacuum atoms cancel pairwise even though the masses need not agree. The summed vacuum commutator c is supported on [−T,T], with modulus ≤m+n. As in LE2365B the forward measure minus reflected adjoint measure has continuous density h(x)=∫exp(−itx)c(t)dt/(2π). Its sign on each open half-line forces h(0)=0. Differentiation under this finite integral gives
    |h′| ≤ T²(m+n)/(2π) = L.
Thus the forward mass below x>0 is at most Lx²/2. For m>0 integrate the tail m−Lx²/2 up to √(2m/L) to obtain
    e ≥ (4√π/3) m^(3/2)/√(m+n).
The inequality is strict for m>0 since equality requires a density Lx up to a positive cutoff and zero above it, violating continuity. For m=0 the lower bound is interpreted as zero. This step works for any finite Kraus family with the indicated scalar commutator condition.

## DC2366C · PROVED · Preparation dependence
Let R_ij=⟨Ω,U_ij Ω⟩. It is the compression of a unitary. Put A=1−R*R and B=1−RR*. Column and row unitarity give
    m=Σ p_j A_jj,    n=Σ p_j B_jj.
Indeed each column's forward vector norms squared sum to one, and each row's adjoint norms squared sum to one before weighting. The two positive contractions have identical trace. For full rank, n≤κm with κ=max p_j/min p_j. For all preparations n≤(max p_j) tr A≤d max p_j. Hence
    m ≤ 3√(1+κ) e/(4√π)                      (full rank),
    m³ ≤ 9 e² (m+d max p_j)/(16π)             (all).
The second inequality gives uniform decay at fixed d, including pure controllers. For maximal mixing the linear coefficient is 3√2/(4√π), also improving LE for d=1. These are upper bounds, not optimal exponents or a necessary cost of purity.

## DC2366D · PROVED · Operational thresholds
For d=2 either e≤10⁻⁸ at arbitrary preparation or e≤5.9·10⁻⁶ at maximal mixing suffices for m<3.57·10⁻⁶. For the former use monotonicity of m³/(m+2) on positive m, for the latter use C directly. Apply separately at each flag and history. FI's vacuum purification estimate yields PL defect below 10⁻⁵. With all remaining PL conditions including availability this preserves forced risk below .0011. No claim that engineering a mixed controller reduces actual emitted energy.

## DC2366E · PROVED · Unmatched continuum example
In LE's chiral Fock model take two local displacements V=W(f_g), W=W(f_h) with real smooth profiles supported in the same interval. Start the controller in its first basis state. Apply a Hadamard, controlled V on the second branch, another Hadamard, then controlled W on the second branch. The resulting blocks are
    [ X    Y  ]
    [ WY   WX ],    X=(1+V)/2, Y=(1−V)/2.
All Kraus vectors have finite form energy by Weyl multiplication. Here n−m=⟨Ω,WYY*W* Ω⟩−‖YΩ‖² since X is normal. Using YY*=(2−V−V*)/4 gives
    n−m=exp(−‖f_g‖²/2)(1−cos θ)/2
where WVW*=exp(iθ)V. Choose nonzero g and h proportional to its derivative. The imaginary pairing is then a nonzero multiple of the integral of ω²|ĝ|² on positive frequencies, so scaling h gives θ=π. This breaks matched masses for a genuine local field. For these choices XΩ and WYΩ are independent: they combine four distinct coherent amplitudes 0,f_g,f_h,f_h+f_g, independent by testing against exponential vectors along a line separating their projections and applying the Vandermonde determinant to derivatives at zero. Thus tracing out the controller really produces a mixed state.

## DC2366F · NO-GO · Access
If the controller output is available, choose identity or bit flip on a pure controller according to the flag and identity on the field. At zero field energy the flags are perfectly distinguishable. This falsifies any field-energy-only isolation bound with unrestricted controller access. E also invalidates simply substituting n=m for arbitrary preparations.

## DC2366G · NUMERICAL · Controls
[Checks](checks/control.py) verify sufficient rational margins using π>3.14. Infinite controller limits, nonchiral propagation, actual hardware and independent priority remain open.
