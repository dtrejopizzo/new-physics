# Reference preservation is not label preservation
## Record check
[Design](DESIGN.md), [screen](bibliography/), [RP1918A–C](../phase-1918-recovery-profile/LAW.md), [EC1828E](../phase-1828-entropy-curvature/CLASSICAL-RECOVERY.md). Use their rotating projection, normalized Fisher and sign rewards, disk radius 0<r≤1 and worst half-predual-norm error. Require the decoder to return s at the center. This is a constraint on the mixture of outputs. Input flags need not be returned unchanged.

## PA1919A · PROVED · Standard-form response
On N⊂M take the accessible SLD spectral record rotated onto the four logged bisectors as in RP1918B. Write C_i for the two accessible SLDs and j_s(A)(X)=⟨Ω,X J A J Ω⟩ for self-adjoint A in M in standard form. For this record the reference Petz output is

    s + (1/2) Σ θ_i j_s(C_i).

Indeed for a bounded real function g of outcomes the posterior mixture weighted by g is j_s(E(g)), where E integrates against the POVM. The identity follows for simple functions by EC1828E and extends by uniform approximation. The posterior defines a normal decoder: for positive bounded X the measure j_s(E(·))(X) is dominated by ‖X‖ times the center law. Its densities define a positive unital map into the classical L∞ space, normal by integration against positive L¹ weights (truncate and use norm convergence in the predual). For each axis n the vector score is the spectral value times n, so the ith first score moment operator averages n_i Σ n_j C_j to C_i/2. The posterior integrates to s when g=1. Thus the worst error is

    (r/2) ‖ℓ₁−j_s(C₁)/2‖.

The norm is direction independent because rotations preserve s and intertwine j_s. Indeed the implementing unitary XΩ↦α(X)Ω commutes with the Tomita operator on its invariant core and hence with J. This formula evaluates the specified decoder without assuming optimality.

## PA1919B · PROVED · Exact center-preserving frontier for flagged disks
Use a finite direct sum of qubits with fixed weights w_i>0 summing to one and Bloch vectors (c_i θ₁,c_i θ₂,z_i), with c_i>0 and c_i²+z_i²≤1. Measure the full algebra. Set h_i=√(1−z_i²). Then C₁ has blocks c_i X and C₂ has blocks c_i Y. Thus W=Σw_i c_i² and V₀=T=Σw_i c_i. The canonical record reads the flag and measures an equatorial bisector with its axis logged. It attains both maxima. Petz prepares the corresponding signed pure equatorial-direction state with vertical coordinate z_i and transverse length h_i by sandwiching each projection with the square root reference and normalizing. Its loss is

    E_P=(r/2) Σ_j w_j c_j(1−h_j/2).

The smallest possible error with this same record and fixed reference is exactly

    (r/2) min Σ_j |w_j c_j − (1/2) Σ_i c_i x_ij|,

where q_ij≥0 has row and column sums w_i and w_j respectively, Σ_i y_ij=w_j z_j and x_ij²+y_ij²≤q_ij². The minimum exists by compactness.

For necessity use the inverse-rotation average of RP1918A at the boundary. For each incoming flag i average the aligned seeds over directions with their center probabilities. In outgoing block j let q_ij be the resulting mass including w_i, y_ij its weighted vertical coordinate and x_ij its weighted radial coordinate. Positivity gives the disk constraint. Center preservation fixes the column sums and vertical means. Dropping any tangential discrepancy only reduces the averaged norm. The radial response in block j is r Σ_i c_i x_ij/2, giving the bound. Conversely for each input i choose output j with probability q_ij/w_i and prepare the indicated Bloch vector divided by q_ij with zero tangential component, rotated to the signed outcome direction. Zero masses are skipped. The four directions have zero mean and second moment I/2, proving the center condition and the claimed error. For any other Fisher-saturating record the length law is the same by RP1918B, so grouping aligned seeds by length gives the same lower bound (split equal lengths proportionally). For one block this proves Petz optimal with fixed center. Without this constraint the optimum in RP1918C is strictly lower for z≠0 since the derivative of its squared objective at y=z is nonzero.

## PA1919C · PROVED · Ordering criterion and strict example
Define λ_j=c_j z_j/h_j. The canonical Petz decoder minimizes B exactly when

    (c_i−c_j)(|λ_i|−|λ_j|) ≤ 0 for all i,j.

Indeed minimize error locally around the diagonal allocation by maximizing R=Σ c_i x_ij (sum over both indices). At the diagonal Petz point all radial residuals are strictly positive. Thus any larger R improves the absolute-value objective by a sufficiently small convex mixture. Conversely a maximal R there proves optimality by dropping absolute values.

For each cell c_i x_ij+λ_j y_ij≤q_ij √(c_i²+λ_j²). The diagonal Petz point saturates these inequalities. The function √(c²+l²) has strictly decreasing c-derivative as l≥0 increases for c>0. Hence its sum over couplings is maximized by pairing ascending c and descending l. To see this, order rows and columns accordingly. Fill the first corner to the smaller marginal by exchanging equal masses from the first row and column into the corner and the opposite cell. Integrating the derivative shows no decrease. Remove the exhausted marginal and repeat. Under the displayed condition diagonal matching is such a coupling after tie ordering.

If a pair violates the condition, exchange a small mass t between those diagonal cells. In each incoming off-diagonal cell choose the unit Bloch direction proportional to (c_i,λ_j). Restore the required vertical mean in the remaining diagonal cell and take its maximal positive transverse component. This is feasible for small t since |z_j|<1. The diagonal cell loses exactly t√(c_j²+λ_j²)+O(t²) in augmented reward c_j x+λ_j y because its unit direction changes by O(t) at a smooth maximum on the circle. The linear exchange gain is strictly positive by the derivative comparison. Vertical totals are unchanged, proving necessity.

Take equal weights, (c₁,z₁)=(3/5,4/5), (c₂,z₂)=(2/5,0). Swap output flags completely, keeping their respective output vertical coordinates. This is globally optimal: choose supporting prices λ′₁=c₂ z₁/h₁ and λ′₂=0. The swapped allocation saturates every occupied cell and pairs larger c with smaller absolute price. Residuals stay positive. Consequently

    E_P=31r/200,    E_min=29r/200.

All measurements and scores are unchanged. The improvement comes solely from decoding. Product extension by a fixed faithful type III spectator preserves the comparison by lifting the decoder with that state and restricting any competing output back to the qubits. This is a full-reference statement, not a requirement of conditional recovery for each original flag.

## PA1919D · NUMERICAL · Controls
[Exact script](checks/control.py), [output](experiments/control.txt). Rational checks include the supporting-price exchange, positive residuals and equality in a one-block control. No experimental data.
