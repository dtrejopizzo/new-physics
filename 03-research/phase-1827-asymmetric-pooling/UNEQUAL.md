# A two-parameter exclusion without a lift budget

## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [BM1826K](../phase-1826-balanced-compressions/FINAL-MEMO.md) by removing index exchange symmetry. Compare [paired weights](PAIR-TRACES.md), [joint substitutions](INTERFERENCE.md) and [lift costs](GRAPH.md). The square boundaries and failure rectangle were selected after exploration. The initial axis restriction routine applied the lower cut on the wrong axis. After correction the corner audit also required indexing the transposed output in the proper order. The [final replay](checks/unequal.py) verifies all four corners, off-grid interpolation and balanced controls in [unequal.txt](experiments/unequal.txt).

## AP1827AF · PROVED · Unequal compression reduction
Use the two-axis mean at the disk center, η=4/5, and the arbitrary-batch half-budget passive experiment of 1825. On each active site let the diagonal block of the missed projection be

    Q = x |u₁⟩⟨u₁| + y |u₂⟩⟨u₂|,     u_j=(e_j+f_j)/√2,

where e₁,e₂ and f₁,f₂ are bases of the two branch planes. Other sites may be wholly omitted. No assumptions on intersite blocks beyond projection are needed. The eigenvalues and bases may vary by site. As in BM1826B branch basis changes rotate the two real scores and preserve their mean optimized value by quadraticity.

For each site put q₁=x, q₂=y and define F as the mean of two maxima below. Then J≤Σ F/N with zero contribution for wholly omitted sites. The first objective is

    2b − b² − c₁² − c₂² − (e'₁²+e'₂²)/4 − a² − (d₁²+d₂²)/4 − f²/16
    − Σ_i q_i/[2(1−q_i)] [(l_i,z_i) M⁻¹ (l_i,z_i)ᵀ + h_i²/α],

where j=3−i and

    l_i=d_j−a−c_i,    z_i=(f−d_i−e'_i)/2,    h_i=e'_j−b−c_j,
    M=[[68/25,2/5],[2/5,113/75]],    α=43/25.

The second sets a,d₁,d₂,f to zero. At q_i=1 impose l_i=z_i=h_i=0.

Indeed use the arbitrary-contraction majorant of BM1826K, completing the squares as there. The remaining diagonal rotations with opposite phases on indices 1 and 2 in both branches eliminate unequal-index single entries and equal-index mixed pair outputs. Branch exchange and complex conjugation preserve the real score and negate the imaginary score. Averaging with the corresponding signs is allowed by concavity. Write A=e₁∧e₂ and B=f₁∧f₂. The real A column is

    a A + b B + c₁ f₁∧e₂ + c₂ e₁∧f₂.

The B column is its exchange. Singles have matched diagonal d_i and cross e'_i and the vacuum entry is f. For the imaginary direction use i times the A column and minus its exchange on B, with imaginary antisymmetric single cross terms sending e_i to i e'_i f_i. Hermiticity sets the stated diagonals to zero. Contracting u_i on A leaves the complementary index j with sign (−1)^(i−1) and scale 1/√2. The same-branch output uses c_i while the opposite output uses c_j. The single-to-vacuum commutator uses index i itself. This gives the three forms above with the common half from the normalized orbital. Supported words have the same weights as BM1826B. No index permutation averaging was used. This derivation uses the original four-mode model independently of the retracted flagged bounds.

## AP1827AG · PROVED · Two closed squares
If every active site belongs to either square

    [0,47/50]²    or    [1/2,1]²,

then J≤5/9. Sites can belong to different squares. In particular both fractional eigenvalues may be strictly between zero and one, so no exactly missed local orbital is needed.

### Certificate
Write G=(5/18)(4−x−y)−F. In each normal matrix the update in one variable is a sum of at most three rank-one forms times q/(1−q), with a positive definite constant part. Its determinant and the principal minor deleting b each have degree at most three in that ratio by multilinearity. Completing the square gives the optimal value as the minor divided by the determinant. Consequently

    G · det(real) · det(imaginary) · [(1−x)(1−y)]⁶

is polynomial of separate degrees at most seven. Its sign is the gap sign in the open square and along zero edges away from unit endpoints. The rational replay interpolates in tensor Bernstein form from the eight nodes i/8 per coordinate, i=0,…,7. Distinct nodes give uniqueness. De Casteljau subdivision certifies nonnegative coefficients on seven leaves in the first square and four in the second. All comparisons are rational. At unit endpoints the constrained optimum is the limit from below: the positive base cost bounds maximizing vectors uniformly, the divergent terms force the constraints, and feasible vectors give the reverse inequality. Hence the gap comparison extends even if the cleared polynomial vanishes. Summing uses Σ(4−x−y)=2N over active sites. The result bounds a mean, not individual directions or finite shared attainability.

### Seven-copy stress test
Use five active copies with Fourier missed ranks four and two on the respective plus groups, and two wholly omitted copies. Flat Fourier entries give x=4/5, y=2/5 and the retained rank is fourteen. AP1827O gives a per-active upper bound above 7/9, so the weaker paired and scalar bounds also fail, and W(14/5)>1. With this partition AP1827AD requires p=1 and D≥5/4 since every local flag compression has top eigenvalue at most 4/5. Its error allowance is insufficient. The new estimate gives

    J ≤ 9484781822424311400549830405 / 17431967059859492949679861592 < 49/90.

The fraction is an upper bound, not an observed score.

## AP1827AH · NO-GO for universal use of this relaxation
The gap G is strictly negative throughout [0.98,0.99] × [0.25,0.35] by strictly negative restricted Bernstein coefficients, also with axes swapped. Even (19/20,2/5) fails. Every rational interior example is realizable by taking an even common denominator n of x,y, missing ranks nx,ny on the two Fourier groups and setting N=n(4−x−y)/2 integral by doubling n if necessary. This refutes sufficiency of the majorant only. It does not demonstrate a physical gain. Next test explicit recipient corrections on the unequal two-index variational rows, targeting this negative rectangle. General non-aligned contractions also remain open.
