# Causal prefix bounds and sharp growth orders
## Record check
[Design](DESIGN.md), [screen](bibliography/), [concentration](../phase-2965-aperture-cost/LAW.md), [action](../phase-2966-aperture-action/LAW.md), [joint caps](../phase-2967-joint-control/LAW.md). Reopen 2967-7 by bounding information lost irreversibly before an arbitrary cut. The numerical cut was selected analytically before data.

## TD2968A · CONDITIONAL · Contract
Use JC2967A, one incident band with W=BT, dimensionless coupling peak P, slew S and zero endpoints. No return of scattered waves. Allow arbitrary integrable internal Hermitian control for the converse. Write λ(W)=λ₄(W), u₀ for the AC2965 target and W₀ for its unique crossing. Vary the band-duration product near that fixed crossing, keeping four freely designed modes. Action is integrated coupling rate, not heat or energy in joules.

## TD2968B · PROVED · Prefix contraction
At time τ in (0,1) the map from the incident prefix to the bank has squared norm ≤p=1−exp(−A), A=∫₀^τ ‖H‖². Indeed the AA2966B identity on the prefix gives product of the complementary squared singular values exp(−A), and each factor is at most one. Passive energy balance from τ onward bounds final bank norm squared by bank energy at τ plus incident suffix energy. This inequality allows coherent interference: the concatenated state and future input map is a contraction by the flux identity. It presupposes no upstream feeding of the scattered output back into the device.

In any candidate four-plane choose a unit vector orthogonal to the first three suffix concentration eigenfunctions. Its suffix energy is at most λ_s=λ(W(1−τ)). Prefix energy is at most one minus suffix energy and also at most Wτ by the band evaluation bound. Consequently any common intensity u satisfies both

    u ≤ 1−(1−λ_s) exp(−A),
    u ≤ λ_s + Wτ (1−exp(−A)).

Thus when λ_s<u, A is at least log((1−λ_s)/(1−u)) and at least (u−λ_s)/(Wτ). But A≤min(P²τ,S²τ³/3). These bounds apply to arbitrarily many initially empty levels. The second inequality matters when the relevant prefix is very short.

## TD2968C · PROVED · Strict spectral slope
Here is a self-contained justification of the nonzero slope used below. On [−1,1] with measure dx/2 use the AC2965 kernel K and c=πW/2. Let F have kernel exp(icxy). Then K=W F*F. The differential expression Df=−((1−x²)f')'+c²x² f commutes with F and F* on analytic functions: applying D to the kernel in either variable gives the same factor 2icxy+c²(x²+y²−x²y²) for F, conjugated for F*. Boundary terms vanish. Only symmetry on analytic functions is needed, not a self-adjoint differential realization.

Every positive K eigenspace consists of analytic functions by its kernel and is finite dimensional. It is invariant under D and has an orthonormal D eigenbasis by symmetry. Analytic solutions of Df=μf are determined by f(1): a nonzero solution vanishing to order m≥1 at one would have a nonzero term of order m−1 from the differential part (coefficient of magnitude 2m² times its leading coefficient). Thus D eigenvalues in this basis are distinct. For each basis vector f, Ff is analytic with the same D eigenvalue and nonzero since W‖Ff‖²>0. Hence (Ff)(1)≠0, and similarly at −1.

Differentiate DK=KD on fixed analytic functions. Between two basis vectors of the same K eigenspace the D' terms cancel, so the compression of K' is diagonal in this basis. On the other hand K has kernel ∫_{−W/2}^{W/2} exp(iπr(x−y)) dr. Shifting the interval to [0,W] is a W-dependent unitary modulation. Its derivative contributes a commutator which vanishes upon compression to the corresponding eigenspace. The shifted derivative has rank one, evaluation at the moving upper endpoint. Undoing the modulation gives diagonal entries |(Ff)(−1)|²>0. A diagonal matrix of rank at most one with positive diagonal has dimension one. This proves simplicity and positive slope. More explicitly, kernel differentiation is in operator norm, and the isolated simple normalized eigenvector at W+h can be phased to converge to f: its orthogonal component is O(|h|) by the spectral gap and the norm perturbation bound. Pairing the two eigen-equations with f gives λ'(W)=⟨f,K'f⟩>0.

## TD2968D · PROVED · Matched exponents
Put ε=W−W₀>0, and m=λ'(W₀)>0. Choose τ=2ε/W so that the suffix product is W₀−ε. Then u₀−λ_s=mε+o(ε), hence B requires A≥m/2+o(1). In particular

    liminf ε P² ≥ mW₀/4,
    liminf ε³ S² ≥ 3mW₀³/16.

Conversely reserve a central interval of band-duration product W₀+ε/2 with linear ramps of width ε/(4W) on both sides. Its fourth concentration eigenvalue exceeds L=u₀+mε/4 for sufficiently small ε. Use the AA2966D tapered inverse with u=u₀ and smooth incident approximants preserving this strict slack. Its actual coupling squared is bounded by M=u₀W/[L(L−u₀)], and slew by √M(4W/ε+πW+M/2). Therefore a single four-level control with zero internal Hamiltonian achieves both P²=O(ε⁻¹) and S=O(ε⁻³⁄²). Together these are sharp orders for the required dimensionless peak rate and coupling slew, not asymptotic equivalences with optimized constants. In contrast the minimum action grows only as log(1/ε)+O(1) by AA2966B, simplicity and the nonzero slope. At fixed B the physical bounds divide by T and T^(3/2), respectively, with T tending to a positive constant.

## TD2968E · NUMERICAL · Exclusion beyond action
[Rational replay](checks/control.py), [output](experiments/control.txt) reuse AC2965D's kernel enclosure and exact rational inertia. At W=6, P=5, S=26 the joint action capacity is 725/39>17.5, exceeding the AA2966 threshold action. At τ=.15, A≤1521/2000, and exactly three polynomial eigenvalues exceed .965 minus the enclosure radius at W_s=5.1. Thus λ_s≤.965. B gives u<.983640, below u₀>.984501. The exponential upper bound uses a positive series and geometric remainder. This test does not solve a large mesh optimization.

## TD2968F · NO-GO · Late compensation
No increase in internal rotation, number of bank levels or late rate confined to the suffix can rescue the E design while retaining the prefix cap and passive no-return dynamics. In particular, keeping action merely logarithmic and distributing it with peak rate of the same order cannot approach the ideal endpoint. Access to the scattered wave or a delay loop would change B's hypothesis.

## TD2968G · OPEN · Beyond order
The interval between necessary and constructive coefficients remains open. The slope calculation and control rates concern a single coherent line with vacuum loss and unpriced downstream access. Next test whether the same obstruction survives a physically charged delay or access to the scattered field, distinguishing stored incoming modes from a free additional aperture. Independent priority and laboratory validation remain open.
