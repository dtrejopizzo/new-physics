# Quantitative loss through discrimination of score vectors
## Record check
[Design](DESIGN.md), [screen](bibliography/), [1853](../phase-1853-modular-support/SUPPORT.md) and [1854](../phase-1854-synchronized-support/SYNC.md). Reopen 1854-2 for approximate saturation. All information is local on the supplied star experiment, in the normalization of MS1853A.

## SO1855A · PROVED · A normal discrimination bound
Use any of the uniform label couplings, including synchronization. Let B be the input algebra with the classical label adjoined, without the port matrix. In the representation and notation of MS1853C put

    a_j = √t_j η_{r_j}(t_j)/u_j,     ω_j(x)=⟨a_j,x a_j⟩ on B,
    L = min_{E_j≥0, ΣE_j=1 in B} Σ ω_j(1−E_j).

These are subnormalized in the sense of arbitrary finite positive weights, without any unit upper bound. Each mass is at most D_Aj by the bottom-column score norm. The minimum exists by ultraweak compactness and normality. Then

    C ≥ L.

Indeed take an attaining posterior record by TD1851B and its dilation V, with real reports T_i. Write V₀ for V on the common port. Let z_{ij} denote the ideal score for parameter i on reference column h_j. For j>0 this is zero unless i=j, when it equals f₀ a_j. This identification uses separate square completion in MS1853C, independent of joint saturation. The sum over i and all columns including zero of

    ||T_i Vh_j − V z_{ij}||²

equals C. To see it, the score tuple has squared norm ΣD_Ai. The observed tuple has squared norm F_A. The real cross term before doubling equals F_A by truncating the reports, compressing to the input and using the Riesz score identity followed by posterior conditioning, exactly as in MS1853C.

For each outcome with report vector t take the rank-one real projection onto t, choosing the first axis when t=0. In the direct sum over parameters the observed tuple for each fixed column is in the range of this matrix of bounded multiplication operators, by joint spectral calculus. Hence the squared distance on column j>0 is at least the squared norm of the complementary projection on the ideal tuple. This equals ω_j(1−E_j) for E_j=V₀* w_j(T) V₀ with w_j the j-th diagonal of the projection. These effects belong to B by compression of the original record and sum to one. Summation proves the bound without any uniform report cutoff.

For two ports L=(ω₁(1)+ω₂(1)−||ω₁−ω₂||)/2 by the Jordan decomposition. In all dimensions L=0 exactly when the supports of the ω_j are pairwise orthogonal. Indeed an optimal E_j acts as identity on its own support and annihilates the others, and disjoint supports can be completed to a POVM. For synchronized labels or pairwise full support this is equivalent to pairwise orthogonality of the input modular supports. To see necessity, disjoint vector supports give zero pairings with any commutant coefficient and bounded scalar label multiplier. As in MS1853C, continuity gives the resolvent tests on the label support, then DS1854A–C or MS1853C gives modular orthogonality. Conversely the constant modular projections separate the vectors. Thus the lower bound has the exact zero set in both designs.

## SO1855B · PROVED · Constructive upper bound
Use any B-valued POVM E_j. Write h₀=f₀ c and h_j=f_j b_j. Write z_{j0}=f_j d_j for the other ideal column. For arbitrary bounded x_j in B,

    C ≤ Σ_j [ ω_j(1−E_j)
             + ||√E_j (x_j b_j−a_j)||²
             + ||x_j* E_j c−d_j||² ].

Split the common port isometrically by the column (√E_j)_j into d branches, leaving the bottom ports alone. Measure commuting Hermitian reports on disjoint pairs with upper blocks √E_j x_j and zero elsewhere. Their spectral measurement compressed by the isometry belongs to the original algebra by matrix multiplication. On the common column the error is the last term. On bottom j the other branches miss their ideal common components and branch j has the indicated difference. Expanding the quadratic loss as in A gives the bound since posterior reports can only improve it. Thus even without a bounded limiting score the certificate uses only bounded trials. Independently C≤ΣD_Aj−max D_Aj by measuring one optimal direction.

## SO1855C · PROVED · Exact classical calibration
Suppose the input is a finite classical alphabet with positive probabilities. Reveal atom and labels. At each point denote common and bottom masses by P,Q_j and twice the upper velocity entries by D_j (real). These include the atom probability but no label measure. The local joint optimum is

    max_{w≥0, Σw=1} Σ D_j² w_j/(P w_j+Q_j).

Indeed refining by the central variables improves the Fisher objective by Schwarz. Refine finite effects into rays with common intensity x and bottom intensities y_j. Their reward is bounded by Σ D_j² x y_j/(Px+ΣQ_k y_k) by taking real parts. Split x into x_j=x Q_j y_j/ΣQ_k y_k when the bottom is nonzero. This gives exactly the sum of D_j² x_j y_j/(P x_j+Q_j y_j), with zero terms omitted. Pure common rays can be split arbitrarily. Each fraction is homogeneous concave since without D_j² it equals the infimum over real t of t² y_j/P+(1−t)² x_j/Q_j. Summing rays gives the display with w_j the total allocated intensity. Conversely use signed pairs (√w_j f₀ ± f_j)/√2. Countably dense simplex choices with first measurable near-maximizer give the integrated supremum. Arbitrary records cannot improve on the finite POVM supremum by TD1851B.

Set I_j=D_j²/(P+Q_j), B_j=I_j Q_j/(P+Q_j). The former is the separate gain and the latter the bottom score mass by the local Hermitian score D_j/(P+Q_j). At a given allocation the loss is exactly

    Σ B_j (1−w_j)(P+Q_j)/(P w_j+Q_j).

Thus the local lower bound Σ B_j−max B_j is generally strict. For d≥2 identical alternatives and synchronized labels symmetry gives w_j=1/d. The local ratio of loss to lower bound wherever positive is (P+Q)/(P/d+Q).

## SO1855D · PROVED · Optimal constant and support instability
For identical alternatives the coefficient one in A cannot be increased even for fixed d≥2. On a binary alphabet take r=(1/2,1/2), s=(ε,1−ε), 0<ε<1/4. On each atom with v=1−u the masses are P=u s/Z and Q=v r/Z with Z=u+dv. Hence I=u(r−s)²/(us+vr). The integrated excess C−L is bounded independently of ε, since locally it is at most

    (d−1) I (1−1/d) P/(P/d+Q).

On the first atom this is bounded by a constant depending only on d times ε/(ε+v)² because us+vr≥(ε+v)/4. Its integral is bounded. On the other atom I is uniformly bounded. For divergence use the exact local loss (d−1)I Q/(P/d+Q). Restrict to the first atom and v≥2ε where Q≥P and I≥1/(64v) for v≤1/2. There C has a logarithmically divergent lower bound. Thus L diverges as well and C/L→1.

Separately, even at fixed individual relative entropies and full support of each change, C need not stay positive uniformly. Take uniform s on four atoms and perturb by

    r₁−s=(a,−a,b,−b),   r₂−s=(b,−b,a,−a).

Choose 0<a₀<1/8 and b positive tending to zero. Put g(z)=Σ_{±}(1/4±z)log(1±4z). Solve g(a)+g(b)=g(a₀) by strict increase for positive z below 1/4. Both entropies equal g(a₀) and both modular supports are identity. Revealing the atom and measuring only the larger perturbation loses at most 2g(b) by the atomwise integral of I (the two linear centering terms cancel within each signed pair). Thus C→0. With both alternatives identical to r₁ the same supports and entropies instead give a loss bounded away from zero by the symmetric formula on a compact interior label interval. Consequently bare projections and the individual gains cannot supply a positive universal lower bound even in this fixed alphabet example.

The estimates are analytic. No statement identifies the tagged cost with intrinsic uncertainty of untagged states.
