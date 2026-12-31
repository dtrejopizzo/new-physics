# The threshold is never attained
## Record check
[Design](DESIGN.md), [screen](bibliography/), [allocation](../phase-1856-star-allocation/ALLOCATION.md), [budget](../phase-1857-fixed-budget/BUDGET.md), [modular shift](../phase-1863-modular-defect/DEFECT.md), [binary endpoint](../phase-1865-binary-envelope/LAW.md).

## MT1866A · PROVED · Rigidity of the classifier
Use SA1856B unrestricted squared reports and faithful normal diagonal stars on any von Neumann input. Fix d=n+1≥2, M>0, 0<L<nM/d, T>M. Write m=M−L, r=√(L/(nm)), s=1+nr, H=ms²−M, k=T/(T+H), z=ks. Suppose C=kH. We first work at arbitrary T.

Choose any optimal bottom classifier (p_j), existing by ultraweak compactness and normality. Set B_j=rI+(1−r)p_j and E_j=B_j/s. In the graph notation MD1863A the trial k a_j with allocation E has cost at most kH by FB1857A. Thus the inverse chord inequality is exact on each a_j. Indeed each slack is nonnegative with strictly positive multiplier. Strict convexity of t ↦ 1/(r+(1−r)t) gives spectral support only at 0 and 1 for each corresponding vector a_j.

The allocation lies uniformly inside the positive cone. Opposite bounded self-adjoint variations on each pair show that the functionals B_j⁻¹ ω_j B_j⁻¹ coincide, where ω_j is the bottom vector functional. Indeed differentiating the inverse gives their difference times −k²s². Write Y for this positive common density in Haagerup L¹ and f for its support. Each B_j⁻¹ a_j still has only endpoint spectral support for p_j, hence p_j agrees on f with e_j=1_{\{1\}}(p_j). These projections are mutually orthogonal since every other classifier effect annihilates the unit eigenspace. Their sum dominates f since Σ p_j f=f. Complete them by assigning the unused complement to one label. Replacing p_j by these projections leaves B_j⁻¹ a_j unchanged (the added complement annihilates f and all e_j f). In particular ω_j=B_j Y B_j for the replaced B_j and the same trial remains optimal.

## MT1866B · PROVED · Common support for every saturating budget
Graph variation on each edge gives Δ_j a_j=(z B_j⁻¹−I)a_j/(1−k) by BE1865C. Define ν_j as the vector functional of Δ_j^(1/2)a_j. For norm-entire x under the common modular group α, MD1863A gives

    R_j(x)=(1−k)ν_j(α_{i/2} x),     R_j=(zI−B_j)Y B_j.

Put D(Y)=Σ e_j Y e_j, β=zs−(1+nr²), g=β+(1−r)². Expanding Σ B_j Y B_j gives (2r+(d−2)r²)Y+(1−r)²D(Y). Consequently

    R=Σ R_j=gY−(1−r)²D(Y).

This density is Hermitian. Thus for ν=Σν_j the two imaginary shifts ±i/2 agree on entire x. Applying to translates makes ν(α_w x) entire and i-periodic, bounded on a period strip by real isometry. Liouville and ultraweak Gaussian approximation give R=(1−k)ν≥0. Here β>0 since T>M and z increases strictly from (1+nr²)/s. Hence D(Y)≤gY/(1−r)². Each e_j Y e_j has support under f. Equivalently (1−f)e_j Y^(1/2)=0, so (1−f)e_j f=0. Therefore f reduces every e_j. Invertibility on f now yields supp ω_j=f for every j. This conclusion did not require a projective classifier in the original algebra on the unused sector.

## MT1866C · PROVED · Endpoint
At T=T*=m[2+(n−1)r] one has z=1. Let P,Q_j be the faithful common and bottom densities. In the core write A_j for a_j and C_j for Δ_j a_j. Then P A_j=C_j Q_j by the relative Tomita adjoint identities of BE1865E, applied separately to each edge. The graph equation gives e_j C_j=0. Thus (e_j P) A_j=0 and by the truncated polar inverse argument there (e_j P)f=0. Summing gives P f=0, impossible since P is faithful and Y is nonzero.

By FB1857B the exact supremum at this threshold is TH/(T+H), approached by faithful scalar models at fixed budgets. Above threshold it is a maximum. At maximal error r=1 the putative threshold is M, outside T>M. Zero error has zero loss. The proof concerns attainment across models, not existence of a best record for a fixed model. Below threshold the projected graph coefficient is negative rather than zero, so the annihilation step does not apply.
