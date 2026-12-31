# CLOSED · Seven at the endpoint on a coordinate triangle
## Record check
[Screen](bibliography/). Reopen [1593 A,C](../phase-1593-plane-erasure/FINAL-MEMO.md) and [1592 A](../phase-1592-six-controls/FINAL-MEMO.md). Use the same exogenous pair model, private labels, fixed deterministic alphabet, and strict absence of setting errors. The multiplicity classification is post-design. Priority OPEN.

## ST1594A · PROVED · Endpoint rigidity
Let E_i be the projector on real coordinate i, P_ij=E_i+E_j, D_ij=E_i−E_j and F_ij the symmetric edge with entries one. The allowed source planes here are 12,13,23 in real exterior-square coordinates. Eight times each prepared traceless tensor is

    L_ij+2(d D_ij+f F_ij),    L_ij=P_ij−I/3,

where (d,f) is an orthogonal transform of (x,y)=z. Both orientations are allowed. The observable symmetrized Gram uses H, a convex average of gain products times sym R(O) on traceless symmetric tensors with O the relative rotation, as in 1592 C. At the cap π/4 each summand is positive semidefinite.

If H kills a nonzero traceless symmetric tensor X supported on 12, every constituent does. Then R(O²)X=−X by the endpoint inequality of 1593 C. Thus O² preserves the support plane and swaps the two eigenlines of X. Its symmetric part is positive semidefinite, since its angles are at most π/2. On the support it must be a quarter turn (a signed swap with equal signs would have a negative eigenvalue). Hence O preserves 12 and acts by ±π/4 there. Indeed O is the principal square root of O², obtained by applying the single-valued half-angle function to its spectral projections. Consequently H kills both D₁₂ and F₁₂. The subspace of matrices connecting 12 to its complement is invariant under all these conjugations. In particular

    ⟨D_ij,H F_ij⟩=0 for ij=13,23.

Also ⟨D_ij,H D_ij⟩>0 on these edges: for each constituent it is cos²(π/4)+O₃₃² before the strictly positive gain. This is the rigidity used below.

## ST1594B · PROVED · Seven suffice
Use three in-plane rotations on 12 at frame angles 0,π/3,2π/3. On 13 take responses (x,y) and (−x,−y); on 23 take (y,−x) and (−y,x). Half differences divided by two give the respective signal matrices and averaging gives all three pilots. Their differences supply every D_ij, in particular D₁₂=L₁₃−L₂₃. The trine gives U=xD₁₂+yF₁₂ and V=−yD₁₂+xF₁₂ by cosine and sine averages.

Compare two laws with the same symmetrized Gram, allowing different H. If the measured squared norm of D₁₂ is positive, A implies that the form on span(D₁₂,F₁₂) is positive definite for both laws. At z=0 both U and V vanish, uniquely. Otherwise the known coefficients expressing D₁₂ in terms of U,V are (x,−y)/||z||² by linear inversion. They are determined by the measured Gram and recover z. If the D₁₂ norm vanishes, A applies. The inner product of the 13 signal with D₁₃ divided by the squared norm of D₁₃ gives x, and the corresponding 23 ratio gives y. The compact separation and bounded ordered-entry estimator of 1591 A therefore give uniform consistency even at the endpoint. No raw division by a noisy near-zero norm is required.

## ST1594C · PROVED · Six on this triangle cannot suffice
One or two planes fail by 1593 A. Remove duplicate maps, with lists of at most five covered by 1592 B. Use the constant-kernel obstruction of 1592 A for positive drift. For linear relations the common trace subtraction in A can be undone: test first outside the three coordinates, and conversely use the trace. Thus work with P_ij+2(d D_ij+f F_ij). Distinct orthogonal response maps have distinct outputs on generic directions. All permutations of the coordinate labels are allowed.

**4+1+1.** Vary radius on a generic ray. The singleton edges each have a unique nonzero off-diagonal coordinate. Relations reduce to the four on one plane, where the trace and the two signal coordinates separate and the kernel is constant with positive radius.

**3+2+1.** Take radius 1/2 and generic angle. The three distinct line projectors on 12 span its symmetric matrices by the circle argument of 1591 B. The two on 13 are independent modulo that span: the coordinates (33,13) of their projectors are proportional to their distinct line vectors with nonzero third components. The last 23 entry adds a unique off-diagonal. Full rank precludes recovery.

**2+2+2.** Call an edge matched if the two f linear forms are identical. Then its d forms are opposite by orthogonality and distinctness. If none match, at small positive radius on a generic ray divide each pair difference by radius. In the zero-radius limit the three base columns span the diagonal and the three differences have distinct nonzero edge components, giving full rank nearby. If exactly two match, their differences span the trace-free diagonal on three coordinates. On the third edge cancel f by a combination of nonzero trace since the two f values differ generically. This completes the diagonal, and each edge contributes its own off-diagonal. If all three match, generic relations require opposite coefficients within each pair and reduce to dependencies of scaled diagonal differences. Their kernel is constant along a generic positive ray.

Suppose only 12 matches. Choose the ray where its d vanishes. The two 12 columns coincide with nonzero f. If on each remaining edge at least one f is nonzero, each pair contributes its off-diagonal and a nonzero diagonal combination. For sufficiently small positive radius that combination has nonzero entry at the nonshared vertex (1 on 13 and 2 on 23): if the f values differ, cancel them with fixed weights along the ray leaving nonzero trace and a multiple of P at radius zero. If equal and nonzero the distinct outputs have different d, so subtract. These diagonals are independent. If just one remaining edge has both f zero, it spans both of its diagonal entries because the two d values are opposite and nonzero. The other edge supplies the missing diagonal and its off-diagonal. Thus in either case the only relation is the 12 duplicate throughout a radial interval.

Finally if both remaining edges have both f zero on that ray, each of their f forms is ± the unit d form of the first 12 map and their d forms are perpendicular to it. Take opposite unit points along the first d axis. The 12 signals are then pure D₁₂, the others pure F₁₃ or F₂₃ up to signs. Use the equally weighted rotations ±π/4 in plane 12 and identity elsewhere. Their averaged action kills D₁₂ and preserves the connecting subspace, so every pilot-signal cross term vanishes. The ordered Grams agree for opposite points. The Haar first-mixer argument of 1591 A gives identical output laws. This exhausts all triangle cases, without classifying arbitrary noncoordinate triples of planes.

## ST1594D · NUMERICAL · Controls and scope
[Checks](checks/local.py) verify the signed trine inverse, pilot differences and the endpoint reflection on the coordinate blocks. [Output](experiments/local.txt). At π/4 the unrestricted minimum is now six or seven. Next test six preparations in noncoordinate geometries. No finite risk or positive extension above π/4 follows for the seven from endpoint compactness alone. All gates OPEN.
