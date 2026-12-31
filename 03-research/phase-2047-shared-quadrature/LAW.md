# An exposed score direction for arbitrary parallel paths
## Record check
[Design](DESIGN.md), [screen](bibliography/), [coordinates](../phase-2039-parallel-relaxation/LAW.md), [dual](../phase-2040-coupled-support/LAW.md), [witnesses](../phase-2046-joint-obstruction/LAW.md). The slope, clock split and certified neighborhood were selected after exploration. Priority open.

## SQ2047A · PROVED · Sharp support
Keep PA2039A, PR2035A and the endpoint coordinates of JO2046E. At each θ in [0,.025] let H represent −v−.017t for fixed-setting path derivative v and excess t. Write its diagonal x,y and cross entry −z+i h (choose conjugate coordinates as necessary), z,h positive. Over all shared passive networks and clocks,
    max Σ_j (−v_j−.017t_j) = λ = (x+y)/2 + √(((x−y)/2)²+h²).
For negative phases reflect the derivative sign. This is a pointwise support theorem. The maximizing setting may depend on phase.

## SQ2047B · PROVED · Attainment
Let X swap coordinates and let u be the unit top eigenvector of H+zX. Its entries are in quadrature, hence u and Xu are orthogonal. Split equally on delays zero and one and take those two vectors as recombiner columns in the adjoint convention, with clocks zero and one respectively. The late clock interchanges endpoint coordinates, so each effective column is u/√2. Since u*Xu=0 the total is λ.

## SQ2047C · PROVED · Clocks away from the ends
At a single delay let a be distance to a clock, q=a², D=q(1−q), and write A=α(a), B=β(a). PA2039B gives nonnegative A≤1−q, B≤q+.2D, AB≥.75D and 1−D/24≤A+B≤1+.066D. Thus A²+B²≤1−1.6D by expansion. For k=1,1.1 section H checks H is dominated by the rank-one form with diagonal M,Mk² and cross entry Mk times the phase of H's cross entry, using M=.00710,.00645 respectively. Its response is bounded by M(A²+k²B²) since the cross real part is negative. For k=1.1 and a≤.92 this is ≤M: the upper polynomial (1−q)²+1.21(q(6−q)/5)² is convex (second derivative ≥2+1.21(2·.8²−.4)) and both endpoint values are ≤1. If either clock lies in [.08,.92], sum the two individual bounds .01355<λ. Individual bounds apply by the splitter probability average and row contraction.

## SQ2047D · PROVED · Two geometric bounds
Otherwise clocks are either close (gap ≤.16) or distant (gap ≥.84). Write D=D₁+D₂, W=A₁A₂+B₁B₂, L=A₁B₂+B₁A₂ for the two distances to one delay. Then
    W+L≥1−D/24,   L≤2.7D (close),   W≤2.7D (distant).
The first follows by multiplication. For the other two see H. Also
    |Σ(A_j²−B_j²)|≤2W+.22D.
Indeed replacing each factor A_j+B_j by the opposite sum gives 2(A₁A₂−B₁B₂), with total error ≤2·1.017·.066D.

## SQ2047E · PROVED · Close clocks
Use the k=1 factor in both blocks of CS2040B and correlation .1. After removing √M its two responses have real overlap ≥W−.2L by H. The dual numerator divided by M is at most
    2−1.6D−.2(1−D/24−1.2·2.7D)≤1.8.
Divide by .99 to get 2M/1.1<λ. The bound holds before integrating over delays.

## SQ2047F · PROVED · Distant clocks
Set r=z/λ, Y=I−rX, f=Yu. Then ff* dominates H/λ: the difference kills u since u*Yu=1, and has positive trace since x+y<0. The squared entry magnitudes of f are b±δ with b=(1+r²)/2 and |δ|≤.021 by H and the eigenvector formula δ=(1−r²)(x−y)/(4√(((x−y)/2)²+h²)). The real cross product is −r.
Use f in both blocks with correlation −r. For outputs g_j=f*(A_j,B_j) the numerator of the dual is
    Σ|g_j|²+2r Re(conj(g₁)g₂)
    ≤ b(2−1.6D)+.021(2W+.22D)−1.5rD+2r((b+.021)W−rL).
Substitute L≥1−D/24−W. The constant is 1−r². The remaining coefficient of D is negative by H using .230≤r≤.234. Division by 1−r² proves A. Crucially the two factors are evaluated at the same delay before averaging, as required by the shared Gram dual.

## SQ2047G · PROVED · Strict separation of statistics
Each of the nine duplicated JO2046 rows with w=.47,.48,.49 and phase parameter ζ=.12,.14,.16 gives a support ratio
    2m(xw²+y(1−w)²+2w(1−w)(zζ+h√(1−ζ²)))/λ > 1.00007
throughout this neighborhood by H. Here m is JO2046B with z replaced by ζ. These include all nine candidates on its first slab. Even different amplitudes yielding the same excess and derivative pairs are excluded. This removes a concrete obstruction to the information bound. The integrated risk comparison remains open.

## SQ2047H · NUMERICAL · Integer certificate
[Code](checks/control.py), [output](experiments/control.txt). Use JO2046 endpoint padding and 25 closed slabs of width .001. Check the rank-one differences by diagonal and determinant, and the ratios with outward integer arithmetic. A trial extension with unchanged caps failed a determinant check at slab 28. For D order the distances and subdivide into 400 intervals each. Close implies index difference ≤65, distant implies index sum from 334 through 464 by .84≤a₁+a₂≤1.16. Use left bounds for 1−q, right bounds for β and endpoint minima for D. In omitted close corners both distances are ≤.1 or ≥.9 and L is bounded by 1.2Σq or Σ(1−q) respectively. In the omitted distant corner W≤1−q₂+1.2q₁ with q₁≤.01 and q₂≥.81. Each implies the claimed 2.7 bound directly.
