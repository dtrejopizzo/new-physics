# CLOSED · Sharp transfer with a mean-preserving expectation

## Record check

[824](../phase-824-bayes-restriction/FINAL-MEMO.md) defines the scores and costs. [825](../phase-825-uniform-bayes-stability/FINAL-MEMO.md) allows arbitrary inclusions at the expense of the rate. Here a map implementing exact recovery of the mean supplies a comparison record. [Search limits](bibliography/). Independent priority OPEN.

## EXT1 · PROVED · Transfer inequality

Keep BRS1 with any finite number of bounded real targets. Denote full scores by A_i, restricted ones by a_i and separate restriction cost by L. Suppose there exists a normal unital completely positive N-bimodule projection E from M onto N with w E ≤ K w on positive elements. Then

    J(N) ≤ K (sqrt(J(M)) + sqrt(L))².

For a full cube POVM T write D_i(S)=∫(x_i−S) T(dx) (x_i−S), using scalar multiples of I for x_i. This is positive by finite partition approximation. Its mean sums to the excess over separate optima for S equal to the respective scores by BRS1. The pushed POVM E T is normalized and countably additive by normality. Its restricted excess equals sum_i w E(D_i(a_i)) by bimodularity, bounded by K times sum_i w(D_i(a_i)). The square root of the latter sum before multiplication by K obeys the triangle inequality under x_i−a_i=(x_i−A_i)+(A_i−a_i): on a finite partition this is the direct sum seminorm from the positive forms w(U* T(cell) V), with the constant term squared summing to L. Uniform mesh refinement gives the same inequality because only first and second scalar moments occur. Minimize over T.

In particular if the full scores commute and E preserves w then J(N)≤L. Indeed E(A_i)=a_i by testing the score equation against N and using preservation and bimodularity. The pushed joint spectral measure has first moments a_i and summed mean noise exactly L. Equality holds precisely when this particular record is optimal. This does not require recovery of the individual labelled states. The predual map sends the restricted mean back to w, while restricting any recovered state returns its input.

## EXT2 · PROVED · Lower benchmark with a smooth identifiable circle

Take two qubits with accessible algebra the first factor, mean density W=I/2 tensor τ, and

    τ=(I + s(X+Z)/sqrt(2))/2,     0<s<1,

where X,Z denote Pauli matrices. Slicing by τ is a preserving expectation. Write U=X tensor X and V=Z tensor Z. They commute by two sign reversals. For uniform angle θ use targets cos θ and sin θ and density

    W + δ {W, U cos θ + V sin θ},     δ=(1−s)/16,

where braces denote the anticommutator. Both perturbing directions have zero trace since the first factor is traceless there. The perturbation norm is at most 2δ sqrt(2) ||W|| ≤ δ sqrt(2), strictly below the minimum eigenvalue (1−s)/4. Thus every state is faithful. Integration against each target gives δ times half the corresponding anticommutator, so the full scores are δU and δV. Their restrictions as estimates are cX,cZ with c=δs/sqrt(2). The reduced density is I/2+c(X cos θ + Z sin θ), so even the restricted family distinguishes all angles as probability laws under tomography.

Full separate explained square is 2δ² and restricted separate explained square is 2c². For any restricted POVM its density against normalized trace probability has Bloch vector of length at most one as in BRS3. Posterior means are c times its X,Z components. Hence jointly explained square is at most c², attained by the X measurement with posterior estimates. Consequently

    J(M)=0,    L=δ²(2−s²),    J(N)=δ²s²/2,
    J(N)/L=s²/(4−2s²).

This calculation gives only one half in the limit. The independent product of Pauli factors is therefore insufficient to prove sharpness.

## EXT3 · PROVED · A second failed saturation attempt

Replace U,V by the following commuting reflections on a four-dimensional dilation. On a qubit define four effects

    F_uv=(I+(uX+vZ)/sqrt(2))/4,    u,v=±1.

They sum to I, each has rank one and trace 1/2. Choose rows l_uv with l_uv* l_uv=F_uv. Stacking them yields an isometry from the qubit into four coordinates. Extend its two columns to a unitary R with first input sector the qubit tensor |0>. Pull the diagonal sign matrices back by R to define U,V. Their 00 compressions are X/sqrt(2), Z/sqrt(2), respectively. Each 11 compression has trace zero by total trace zero. With diagonal ancilla weights tending to (1,0), these compressions again only give ratio one half. To sharpen, optimize the reported values of the pushed record: at the limit it reports δ signs while posterior means are δ signs divided by two. Thus the preceding coefficient one cannot be sharp by this construction.

## EXT4 · PROVED · Sharp uniform coefficient for three targets

Take the symmetric subspace H of n qubits, dimension d=n+1 (one normalized uniform string sum per Hamming weight). Let B_i be the sum of Pauli matrices along axis i divided by n+2, restricted to H, for the three Cartesian axes. Put h=n/(n+2). For each unit vector u the operator u·B has maximum eigenvalue h, achieved on the product of n positive spinors along u, whose rank-one projection is P(u). This follows by diagonalizing each identical one-site matrix, whose square is I and trace zero. Also sum B_i²=h I because on two sites the sum of identical Pauli tensor products equals twice the swap minus identity by direct multiplication, and swaps fix H.

With uniform sphere probability μ the POVM d P(u) μ(du) has first moments B_i. Indeed in the weight basis the spinor has components sqrt(1−t), exp(iφ)sqrt(t) with t uniform on [0,1] and φ uniform independently. Azimuth averaging kills off-diagonals. Weight k has integrated diagonal binomial(n,k) times the integral of t^k(1−t)^(n−k), equal to 1/d by integration by parts. Multiplying by 1−2t gives ratio (n−2k)/(n+2). The other axes follow by a common spinor basis change: conjugation rotates the traceless Pauli span orthogonally by trace inner product, preserves uniform measure and can take Z to either axis by diagonalization.

Choose a finite weighted sample matching these four matrix integrals exactly. Indeed in the real space of four Hermitian matrices of dimension 4d² any convex combination reduces to at most 4d²+1 points by eliminating an affine dependence until a coefficient vanishes, iteratively. This bounded-length hull is compact by continuity and contains the integral by Riemann approximation. Symmetrize by antipodal reflection (the reflected samples also match by spin reversal, implemented by tensoring the one-site antiunitary iY times conjugation, which negates all Pauli axes). Use equal weights within pairs. Pad with zero-weight antipodal pairs until the count is a multiple of d.

Stack the rank-one effect rows as in EXT3, including zero rows, and extend to a unitary on H tensor an ancilla of dimension count/d with first sector H tensor |0>. Pull back the three diagonal coordinate matrices to commuting A_i. Their first-sector compressions are B_i, their total traces vanish by pairing and sum A_i²=I. Take W=I/d tensor τ where τ=(1−ε)|0><0|+ε I/ancilla_dimension, 0<ε<1. Then tr(W A_i)=0. The slice E preserves W and C_i=E(A_i) converge in norm to B_i for fixed n.

Use uniform unit sphere labels u with targets u_i and densities

    W + (3δ/2) {W, u·A},     δ=λ_min(W)/6.

They have trace one and perturbation norm at most 3δ since ||u·A||≤1. Spherical second moments are identity divided by three by symmetry and unit radius. Hence full scores are δA_i and restricted scores δC_i. At fixed n the latter are linearly independent for sufficiently small ε by independence of B_i (test along arbitrary unit directions), giving an identifiable smooth family. Full compatibility holds exactly.

Divide explained squares by δ². Full separate value is one and restricted separate value tends to h. The restricted joint value tends to h²: against normalized trace outcome probability the posterior vector divided by δ has entries tr(ρ_out C_i), with ρ_out the trace-one normalized effect density. Entrywise Radon–Nikodym gives this representation, with positivity tested on a countable dense vector set. Replacing C by B changes every such vector by at most the Euclidean sum in quadrature of operator norm differences, uniformly in the POVM. For B every vector has length at most h by the directional eigenvalue bound and the coherent POVM achieves h on every outcome. Thus

    lim_{ε→0} J(N)/L = (h−h²)/(1−h) = h.

First choose n large and then ε small. This proves optimality of one uniformly over finite target counts, already for three. No singular state is required. Tensoring with an unchanged sigma-finite type III factor in a faithful state preserves the expectation, scores and risks by slicing as in BRS3. This extension adds no electronic dynamics.

## OPEN

Sharpness for exactly two targets remains between one half and one under preservation. Arbitrary inclusions need not have a preserving expectation. Test linear stability there separately. These analytic examples do not close the continuum hardware or priority obligations.
