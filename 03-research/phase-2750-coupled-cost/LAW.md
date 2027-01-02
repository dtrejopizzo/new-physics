# Paired Schur costs and signal volume
## Record check
[Screen](bibliography/). Reopen [2749-7](../phase-2749-sea-response/LAW.md) with a common cost for transposed rows. Use [2748](../phase-2748-charge-test/LAW.md) for the response equation and [Paper 02](../../04-papers/02-optimal-capture-modes/main.tex), signal lines and invariant data, for the basis. Priority open.

## CC2750A · CONDITIONAL · Ordering
Keep the Paper 02 window, 80 percent efficiency and unrestricted quadratic readout. At a hypothetical strict improvement choose a global maximizing plane by TF2747. Write a>b for the two positive skew magnitudes (equality excluded by SR2749F), p=b/(2f−b), q=a/(2f−a), f≥f₀=1.11598. Thus p≤q≤.816. The signed columns with magnitude a have transfer modulus p and conversely. All exclusions concern global maximizers only.

## CC2750B · PROVED · Paired costs
For the positive column of magnitude b the three active rows have signed magnitudes a,−a,−b. Let x,y,z bound their respective diagonal ratios 2(A_j)ii/k_ij. For y,z use SR2749C. For x use (1+q)U(p,−q,a) with the following convention: reverse the sign of the spectral q only in G of SR2749B, keeping the loss denominator 1−q. Indeed 1/k=p²(1+q) and the two transfer denominators now have the same sign. Write x',y',z' for the swapped column.

In the weighted energy the entry cost is w_j k_ij |Y_ij|². Its transpose has identical cost by Y*d=dY and k_ji/k_ij=d_j h_i/(d_i h_j). Conjugating both signed indices also preserves cost because the original frame and charge are real, the two signed eigenbases can be chosen conjugate and h reverses sign. Consequently the square roots of the three costs in the b column can be written U,V,W and in the a column U,V,W' respectively. Negative columns duplicate these costs. The same-sign cost U is nonzero by SR2749F.

## CC2750C · PROVED · Coupled exclusion
Positivity bounds the response in the first column by (√x U+√y V+√z W)². Subtracting W² and maximizing in W gives (√x U+√y V)²/(1−z). Apply the same step in the other column. By CT2748C, strict gain requires

    2(U²+V²) ≤ (√x U+√y V)²/(1−z) + (√x' U+√y' V)²/(1−z').

Thus a two by two matrix with diagonal entries A=x/(1−z)+x'/(1−z'), B=y/(1−z)+y'/(1−z') and off diagonal C=√(xy)/(1−z)+√(x'y')/(1−z') must have top eigenvalue at least two. This retains the common V even after eliminating the private entries. It is an upper bound on the response, so failure to exclude gives no lower bound on achievable gain.

## CC2750D · PROVED · Sector determinant
Let T_s=R*(I−sB)⁻²R on one charge sector in SR2749 notation. The sector signal matrix is ± the imaginary Pauli Y in the real orthonormal profile basis by Paper 02. All moments of T_s are real there by conjugate reflection, so G_s=I+s²T_s is real symmetric. The generalized eigenvalues against G_s are ±1/√det G_s by expansion of the two by two determinant. The opposite sector reverses s. Since the full column norm is the sum of the two sector G norms, a²≤1/L(p) with L(p)=1+min_{s=±p} tr(s²T_s). Similarly b²≤1/L(q). These L bounds increase with the argument by scalar monotonicity of the squared transfer for each spectral point.

## CC2750E · PROVED · Volume
Write Z and X for the signal and tail matrices. From Z*DZ=d in signed Hermitian coordinates, a²b²=det(Z*Z)=det(I−X*X)≥1−tr(X*X). Each signed column of transfer modulus p has tail norm squared at most min(1−a,v/(1+v)) with v=G(p,0)/2 by normalization. The other pair swaps parameters.

Independently, tr(X*X)≤2 tr[R* q²(I−q|B|)⁻² R] with trace on one sector. Indeed every signed transfer squared is dominated pointwise by this kernel, ZZ*≤I and the two sectors have equal dominating trace. Even absolute moments are the SR2749 moments and each odd one is at most the geometric mean of its adjacent even moments by Cauchy–Schwarz. For either resulting volume lower bound V₀, necessarily

    [p(1+q)/(q(1+p))]² = (b/a)² ≥ V₀ L(p)²

when V₀≥0. Negative lower bounds impose no restriction.

## CC2750F · NUMERICAL · Ordered cover
[Control](checks/control.py) uses the 76 moments and outward arithmetic of SR2749. L uses the lower endpoint and the same series tail majorant as the triple denominator. For the absolute series use degrees through 73 then bound by .241 times r^74·75/(1−76r/75), r=.816. Each cell has endpoints (i−1,i)/125 for p and (j−1,j)/125 for q, including boundaries and restricting to p≤q. The lower bounds on a,b use f₀ and the lower ratio endpoints. The volume test uses the upper p and lower q, capped by ordering when i=j. Signed evaluations g(−i,j) reverse the first denominator sign. The two endpoint rule is unchanged by simultaneous reversal of both sector signs. Square roots in C round upward on a 10⁻¹⁰ grid. Exclude if A<2 and (2−A)(2−B)>C².

[Output](experiments/control.txt) records the counts in order: 324 sector determinant exclusions, 3775 volume exclusions, 319 coupled exclusions, 835 unresolved out of 5253. The last lines list j then every remaining i. In particular p lies in [41/125,93/125] and q in [69/125,100/125]. Cell counts are not invariant volumes.

## CC2750G · OPEN · Remaining obstacle
Independent diagonal bounds allow saturation on different signal directions and the triangle bound ignores complex phase. Retain the two sector Gram matrices in the response, including the constraint that the four normalized columns are mutually orthogonal. The cell list is an outer cover only.
