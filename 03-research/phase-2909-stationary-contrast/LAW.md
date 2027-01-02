# Stationary quasifree backgrounds and finite translation contrasts
## Record check
[Design](DESIGN.md), [screen](bibliography/), [window tomography](../phase-2634-packet-windows/LAW.md), [RMS synthesis](../phase-2907-thermal-gates/LAW.md), [exterior holes](../phase-2908-exterior-holes/LAW.md). Reopen 2908-7. No assumption of small thermal tails.

## SC2909A · CONDITIONAL · Scope
Use the attempted-pair disk model of TG2907A with δ>0, but replace the hole bound by a stationary gauge-invariant quasifree state on the chiral line. Its hole covariance L is multiplication in frequency by an arbitrary measurable function in [0,1]. The four compact positive-band columns have joint vacancy ≥a. Write U for the two A columns, r for the fixed unit B reference, V=[U,r]. Allow either a fixed unknown L or a predictable sequence of such symbols with U*Lr=0 on each trial (disjoint frequency supports of U and r suffice). Efficiency can drift predictably in [η₀,1]. A common thermal equilibrium at any fixed positive temperature fits the static model when the floor holds. Count all attempts, no failed-branch data except the flag.

## SC2909B · PROVED · Local testing without observing the background
Write K for a bounded frequency interval containing all columns. Fix a nonzero shift τ and open subinterval J with J and J+τ inside the aperture. For a smooth unit gate g supported in J, difference its occupation and that of its translate. Every stationary one-body contribution cancels exactly. On K the corresponding difference of rank-one kernels is the projected gate kernel times 1−exp(−2πiτ(f−f′)). Real finite sums of these differences are dense in the Hermitian Hilbert–Schmidt operators on K. Indeed the projected gates span densely by compact-band analytic uniqueness. Polarization gives density of their real projector span among Hermitian kernels. Multiplication by the displayed bounded factor preserves Hermitian symmetry and has dense range since it is nonzero almost everywhere on the square (truncate away small absolute values before dividing). This is a continuum result. Diagonal multipliers themselves are not Hilbert–Schmidt here.

## SC2909C · PROVED · Only the addition update remains
Set G=V*LV with blocks A=U*LU, t=U*Lr and scalar b=r*Lr. Each eigenvalue is ≥a since the four-column compression is a contraction with determinant ≥a and G is a principal compression. For density ρ=(I+x₁X+x₂Y)/2 the unnormalized successful one-body operator is

    d(I−L) + R,   R=LV M(ρ) V*L,
    M(ρ) = [[bρ, −ρt], [−t*ρ, tr(Aρ)]].

For pure spinor f let F=[Uf,r]. Success d=det(F*LF). The joint probability of success and an empty gate g is the determinant of the hole Gram on [F,g] by the quasifree rule for the norm of three creations. Subtracting from d for unit g and expanding by the Schur complement gives update LF adj(F*LF) F*L. Expanding the two-by-two adjugate proves the formula, which extends by linearity without normalizing. The update is positive, supported on K and has trace ≤2 since L²≤L and the adjugate is positive. Term d(I−L) cancels in B for each label, even if d depends on it.

## SC2909D · PROVED · Two uniform slope tests
Use the nine real coordinates of V*RV=G M(ρ) G in a Hilbert–Schmidt orthonormal Hermitian basis. For static G the derivative in a unit disk direction inserts H=(z₁X+z₂Y)/2. Its upper block in M is bH. Thus the derivative norm is ≥a² b/√2 ≥a³/√2 by applying the smallest eigenvalue twice. Predictable efficiency only rescales this fixed map.

When t=0 the A block derivative is b A H A. Its inner product with H is at least b a² ||H||² by diagonalizing A. This common test direction survives averaging even across changing symbols. Dividing by ||H|| gives the same lower bound on averaged norm, multiplied by average efficiency. The argument also covers classical mixtures of these disjoint-band branches if the floor holds componentwise.

## SC2909E · PROVED · Finite implementation and risk
Choose nine finite combinations in B approximating the nine Hermitian basis tests embedded by V, each to Hilbert–Schmidt error a³/128. Their expectation errors on R before efficiency are at most a³/64 by C. Affine half-differences along each coordinate give slope error in operator norm at most √18 a³/64. Hence the realized aggregate slope has least singular value ≥(a³/2)Ση_t.

Realize each unit gate and its translate in the combinations by the three-setting polarization of TG2907D, with the same time interval and positive slack. Let W be the maximum total absolute coefficient sum of the resulting nine finite lists. It depends on fixed frame, a, interval and RMS cap, not the unknown symbol. Select one coordinate uniformly, then a gate proportional to absolute coefficient, returning signed click times nine times that list's absolute sum on the selected coordinate. Its conditional squared norm moment is ≤81 W² η_t. Opposite terms need not be collected on the same shot. The trine residual proof of VR2901C applies to rectangular matrices with nine rows. With predictable normalization VR2901B the risk is bounded by

    min(4, 500000 W²/(N η₀ a⁶)).

Indeed the constant is 64·81·65/6. This establishes consistency even for static symbols lacking any spectral decay. It provides no small bound on W. For any one fixed finite list the polarization coefficients give W=O(1+1/δ).

## SC2909F · NUMERICAL · Checks
[Control](checks/control.py) checks a real two-dimensional Gram identity, slope margins and risk arithmetic. [Output](experiments/control.txt) does not evaluate W or simulate a device. The proofs above cover complex symbols' compressed matrices.

## SC2909G · OPEN · Meaning
The unrestricted nonstationary obstruction in 2908 cannot decide the stationary quasifree problem. Stationarity of the one-body density alone does not justify the three-creation determinant. The result leaves unrestricted interacting stationary backgrounds, overlapping drifting references and practical finite-setting costs open. Next test the Wick dependency by replacing it with a common spectral support condition on connected correlations or constructing a stationary alias.
