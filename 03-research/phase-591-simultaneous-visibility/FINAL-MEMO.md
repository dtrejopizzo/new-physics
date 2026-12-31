# CLOSED · A loop obstruction to simultaneous fringe recovery

## Record check

[590-1](../phase-590-coexposed-reference/FINAL-MEMO.md) reopens for a single controlled operation on many branches. [Prior leads](bibliography/README.md) include multivariate SDP fidelities and Uhlmann holonomy. Treat the pair formula and parallel transport as background. The absolute-fringe objective, unrestricted algebra setting and quantitative example still require comparison against full sources. No priority claim. Example chosen after design.

## SVI1 · PROVED · Pair value from retained measurements

Let N act unitally on H, M=N', and ξ,η be unit vectors. Inner products are linear in the second argument. Allow fresh blank memory with N acting trivially on it. Write F for the maximum of Re⟨ξ,Cη⟩ over contractions C in M. A scalar phase turns this into the absolute maximum. The unit ball is weak-operator compact by compactness of bounded matrix coefficients and closedness of the contraction and commutation conditions. Such C are precisely compressions of permitted unitaries with blank memory: complete the isometric column (C,√(I−C* C)) by the second column (√(I−CC*),−C*) using polynomial approximation for the intertwining identity. Then

    F = inf over finite POVMs in N of Σ_l √(⟨ξ,E_l ξ⟩⟨η,E_l η⟩).

The upper bound follows by commuting C through each square root and applying Cauchy–Schwarz. Here is the converse without a trace assumption. The possible y=Cη are exactly those satisfying ⟨y,Ay⟩≤⟨η,Aη⟩ for every positive A in N. Indeed aη↦ay for a in N defines a contraction on the cyclic subspace by using A=a*a. Extend by zero on its reducing complement to obtain C in M.

For any r>F finitely many constraints, including I, already force Re⟨ξ,y⟩<r by weak compactness of the unit ball and weak lower semicontinuity of positive forms. Drop zero-right-side degeneracy by increasing each finite right side by a sufficiently small ε>0: the strict conclusion persists by the same compactness on the radius-two ball. Write these enlarged bounds as b_j. Separate the convex set of tuples (s,t) with s_j≥⟨y,A_j y⟩ and t≤Re⟨ξ,y⟩ for some y from the open set s_j<b_j, t>r. Monotonicity forces a separator of the form λ·s−μt with λ,μ nonnegative, larger on the first set. Taking y=0 and b_j>0 forces μ>0. Normalize μ=1. Thus with B=Σ λ_j A_j,

    sup_y (Re⟨ξ,y⟩−⟨y,By⟩) + ⟨η,Bη⟩ ≤ r.

Replace B by B+δI at cost at most δ. Completing the square with D=2(B+δI) gives (⟨ξ,D⁻¹ξ⟩+⟨η,Dη⟩)/2≤r+δ. Approximate D and its inverse in norm by a positive finite spectral step function and its reciprocal. For its spectral projections the displayed POVM sum is at most the corresponding half sum by scalar AM-GM. Send approximation error, δ and r−F to zero. Even finite projective measurements suffice in the infimum.

## SVI2 · PROVED · One repair for all pairs

For n paths with normalized environment vectors ξ_i, a controlled unitary preserving the record acts branchwise by columns V_i from H into a common amplification. Its Gram blocks C_ij=V_i*V_j belong to M. Conversely every positive block matrix over M with identity diagonal arises this way: take the columns of its positive square root and on H ⊕ H^n swap the first summand with the range of each V_i, fixing the orthogonal complement. These swaps commute with the amplified record. Thus the exact stabilized joint region consists of entries ⟨ξ_i,C_ij ξ_j⟩ of such matrices. It is compact by the contraction bound on each block. The same repair is kept when reading the different pairwise fringes. Absolute values permit individual phase scans and need not correspond to a common constructive phase at one output port.

Assume now each ξ_i is cyclic for both N and M. For each ordered pair the real maximizing contraction T_ij is a unique unitary. To see this, let C maximize and D=√(I−CC*). For any contraction Y in M the row (C,D) applied to the column (cos t I,sin t Y) gives a contraction. Differentiating at zero and replacing Y by iY gives ⟨Dξ_i,Yξ_j⟩=0. Cyclicity of ξ_j for M gives Dξ_i=0. Cyclicity of ξ_i for N implies separation for M since D annihilates the dense set Nξ_i, hence D=0. Apply the same argument to C* to obtain C*C=I. If two maximizers existed their average would be unitary, forcing equality by the parallelogram identity. In particular F_ij>0, as cyclicity for M excludes an identically zero functional.

Under both cyclicity hypotheses all absolute maxima are jointly attainable if and only if every triangle product T_ij T_jk T_ki is a scalar multiple of identity. Indeed equality forces C_ij to be T_ij up to phase. A unitary cross block forces V_j=V_i C_ij by projecting onto ran V_i. Thus the blocks multiply consistently. Conversely choose V_i=T_1i on H itself, using T_ii=I and T_ji=T_ij*. The triangles based at 1 give the required phases. No auxiliary memory helps in the obstructed case. Compactness makes the loss strict for any sum with positive weights. This applies also to cyclic separating vectors in standard representations of type III algebras.

## SVI3 · PROVED · Three faithful branches with certified loss

Take H the Hilbert-Schmidt two-by-two matrices, N left multiplication, M right multiplication. Use vectors

    S_0=I/√2,    S_1=diag(3,1)/√10,    S_2=[[2,1],[1,2]]/√10.

All are invertible and normalized. Right multiplication by U gives overlap Tr(S_i S_j U). For A=S_i S_j=W|A| the real optimum uses U=W*, with value Tr|A|. For a contraction U the loss after optimal rephasing is at least

    (λ_min(|A|)/2) min_{|z|=1} ‖U−z W*‖²_HS.

Indeed choose phase to make the trace real nonnegative and use I−Re(UW)≥(I−UW)*(I−UW)/2. All minimum singular values are ≥1/10 by the product bound. The two edges incident on 0 have identity polar factors. On edge 12 the polar factor is [[4,1],[−1,4]]/√17 by positivity of W* A. Hence pair maxima are 4/√20, 4/√20 and √17/5.

For an amplified repair use instead the column distance d_ij=min_z ‖V_j−z V_i T_ij‖_HS on the **right two-dimensional factor** (identify right multiplication with transpose acting on that factor). Its square equals twice the trace of I minus the rephased Hermitian part of the relative contraction, minimized over phases. More explicitly the squared distance at the trace-aligning phase is 2 Tr(I−Re(UW)), by cyclicity and invariance of trace under transpose. Thus loss ≥d_ij²/20 also for columns. Telescoping the three aligned column differences around the loop gives Σ d_ij ≥ min_z ‖I−zW‖_HS = √(4−16/√17), since right composition by a unitary and left composition by an isometry preserve this norm. Consequently

    Σ_{i<j} (F_ij−visibility_ij) ≥ (4−16/√17)/60 > 0.0019.

The [exact check](checks/triangle.py) verifies the polar matrix and [rational bound](experiments/triangle.txt). Tensoring with any spectator algebra in a common unit vector preserves the gap: slicing the enlarged Gram blocks against that vector preserves positivity, identity diagonal and commutation with the original N, and reproduces the overlaps. Conversely the old choices extend by identity. Thus even arbitrary spectator entangling repairs cannot close this example's gap. This does not establish an interacting electron realization.

## OPEN

Can the joint deficit be expressed directly through loop data for continuous families without a smallest singular value? Seek an intrinsic estimate using normal functionals and test near-singular record states.
