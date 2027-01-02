# Attempted-block Fisher and Holevo costs
## Record check
[Design](DESIGN.md), [screen](bibliography/), [shared tangents](../phase-2763-shared-tangents/LAW.md), [sector rank](../phase-2764-sector-frame/LAW.md), [attempted chart](../phase-2957-attempted-records/LAW.md). Reopen 2957-7. Use four corners for strict conditional rank, not the three-standard affine design.

## HT2959A · CONDITIONAL · Accessible experiment
A block has independent attempted cells j (one target and four standards for the application), repeated independently. Each exposes a classical flag with success probability d_j strictly between zero and one, a fixed blank on failure, and normalized finite-mode density R_j on success. The cell algebra is a direct sum and the block algebra their tensor product. No coherent access between flags. Parameters comprise two disk coordinates and shared nuisance. Use the finite-dimensional image of the joint differentiable tangent space, including all nuisance directions. Assume faithful successes, positive observed probabilities on fixed support and estimable target. All costs below are local trace-weight variational bounds per block, not finite-sample attainability claims. One block budgets ten addition calls in the five-cell protocol.

## HT2959B · PROVED · Joint Fisher projection
Let L_j be the matrix of conditional classical probability derivatives divided rowwise by square root probability, including the randomized axes. Stack L with rows √d_j L_j and F with rows ∂d_j/√(d_j(1−d_j)). The full Gram is LᵀL+FᵀF: the conditional score has mean zero given success, and the centered flag divided by √(d_j(1−d_j)) has variance one. For target direction h the efficient information quadratic form is

    min_b ‖L(h,b)‖² + ‖F(h,b)‖²

with a single nuisance adjustment b, by orthogonal projection. Thus the gain over keeping the conditional derivatives at frozen success frequencies is zero exactly when a minimizer for L also kills F. Adding separately minimized terms is correct exactly when both least-squares solution sets intersect. All minima exist by finite-dimensional projection. The frozen experiment retains random flags at fixed probabilities but deletes their derivatives. It is not a fixed number of accepted copies.

## HT2959C · PROVED · Holevo reduction
Let T=[I₂ 0] be the derivative requirement. For centered Hermitian pairs X_j on successful cells set

    M(X)_ia = Σ_j √d_j tr[(∂_a R_j) X_ji],
    Z(X)_il = Σ_j tr[R_j X_ji X_jl],
    h(Z)=tr Re Z+2|Im Z₁₂|.

The exact attempted Holevo functional minimized over block influences equals

    min_X h(Z(X)) + ‖(T−M(X)) F⁺‖_F²
    subject to (T−M(X))(I−F⁺F)=0.

Here F⁺ is the Moore–Penrose inverse and the norm is Frobenius. To prove it, center each block observable and retain the sum of its one-cell conditional expectations obtained by tracing the other cells in their product state. They are centered Hermitian and preserve all derivative pairings by the product rule. Different cells are orthogonal, and the discarded remainder is orthogonal to all one-cell operators in the complex state inner product. Its Gram is positive semidefinite. Removing it cannot increase h because each of tr Re Z ± 2 Im Z₁₂ is a positive quadratic form on positive Grams and h is their maximum.

Every centered one-cell observable is a multiple of the standardized flag plus the success-only centered X_ji/√d_j. The flag coefficients form a real matrix U. Their Gram contribution is UUᵀ, cross terms vanish, and unbiasedness is M(X)+UF=T. Eliminating U by least norm gives the formula. In particular there is **one** imaginary penalty after summing all cells. Feasible minima exist by faithfulness and coercivity. The frozen benchmark enforces M(X)=T. When finite, it ties the attempted bound exactly if a frozen optimizer admits a supporting derivative multiplier Λ with ΛFᵀ=0. Indeed the objective is continuous convex (maximum of two convex squared norms plus the flag norm). The affine constrained optimum has a multiplier by finite-dimensional convex separation on the image of the constraint map, where its value function is finite everywhere and convex. Stationarity in U at U=0 requires ΛFᵀ=0. Conversely this condition extends the frozen stationarity to the full problem. This criterion uses existence of a common supporting multiplier even at a nonsmooth optimum.

## HT2959D · PROVED · Strict aperture comparison
Take the faithful [SF2764](../phase-2764-sector-frame/LAW.md) continuum aperture and the same common nuisance and four corners with ideal randomized X/Y counts. Reveal the joint injection flag before choosing axes. In each trial the unnormalized addition is a contraction, with a complementary failure effect I−K* K and a blank failure output, mixing over the injected spinor ensemble as in SS2734. The correlated finite-mode mixture in ST2763F has nonzero vacancy and nonzero blocking, hence interior success probabilities. The accepted law is unchanged.

If a nonzero target direction after nuisance adjustment had a score depending only on flags and arm totals, fix all other cells to see that each cell's score would have this property. Conditioning on success and one per arm then gives zero conditional score by subtracting the conditional mean, irrespective of the flag derivative. SF2764C–D force the target direction to vanish via the four projective corner rays. Hence the projected scores have rank two and no nonzero combination is flag-and-totals only.

For completeness, average the two efficient classical influences as diagonal count operators over random axes at each flag string. This preserves derivatives. At fixed axes the operators commute. Writing them as mean plus centered deviations, the trace variance lost on averaging is at least twice the absolute imaginary Gram entry of the means, since the deviation Gram cancels that imaginary part and is positive. Equality requires one complex combination of deviations D₁±iD₂ to vanish in state norm, hence identically by faithfulness. Hermiticity forces both deviations zero. The intersection of X and Y count diagonals on each single-occupation qubit is scalar, with all other arm sectors one dimensional. Thus equality would force dependence only on flags and totals, excluded above. The attempted Holevo bound is strictly below the efficient trace cost of this randomized menu. No comparison with every passive receiver follows.

## HT2959E · NO-GO · Separate calibration projections
At the origin use a target qubit with Bloch coordinates (x+b,y,0) and a standard (b,0,0), each heralded with probability 1/2+b/4. Restrict to a small open neighborhood for positivity. Flags have no disk derivative. In fair X/Y counting the conditional weighted Gram gives t[(dx+db)²+dy²+db²] with t=1/4. The flags add db²/2. Hence efficient x information rises from t/2 to t−t²/(2t+1/2) although separately projected flags yield zero. For the Holevo program the same calculation uses t=1/2: at the maximally mixed states all imaginary traces vanish, and Pauli coefficients have Euclidean norm with derivative rows scaled by √(1/2). Thus C reduces to real least squares. The same strict improvement occurs. This two-cell diagnostic tests the projection identity only.

## HT2959F · NUMERICAL · Exact check
[Replay](checks/control.py), [output](experiments/control.txt) enumerate 25 joint elementary outcomes and verify the full score Gram. Frozen to attempted trace costs are 12 to 28/3 for the randomized menu and 6 to 5 for Holevo in E. These numbers are not the continuum margin of D.

## HT2959G · OPEN · Remaining gate
The strictness proof uses faithful successes and all ideal count sectors. The [2958 witness](../phase-2958-matched-witness/LAW.md) tolerates classical confusion, but does not imply that the same errors preserve estimation rank. Next determine when the attempted four-corner menu survives noninvertible correlated readout. Independent proof, physical implementation and priority remain open.
