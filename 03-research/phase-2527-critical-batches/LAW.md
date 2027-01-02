# A collision bound at critical coherent depth
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SB2526](../phase-2526-sparse-batches/LAW.md), [UH2525](../phase-2525-universal-herald/LAW.md), [BD2523](../phase-2523-batch-depth/LAW.md), [HP2524](../phase-2524-heralded-pair/LAW.md). Replace truncation by an exact sum over lowered number vectors. The output is one retained four-mode state.

## CB2527A · CONDITIONAL · Inputs and result
Allow independent nominal bundles with deterministic known survival 0<η_j≤.01, constant within each bundle. Use SB2526A's joint passive receiver, witness threshold 0<δ≤.30, and unrestricted finite Slater inputs. Put S_k=Σ_j η_j^k. For the optimal herald probability P* we obtain constants independent of the list length and efficiencies such that
    c min(1,S₈) ≤ P* ≤ C_δ min(1,S₈+S₆²).
For equal efficiency this closes the critical b=O(η⁻⁴) case. It does not assert equal optimal constants.

## CB2527B · PROVED · Exact scalar accounting
Write f_j(t) for captured count probabilities, p_j=Pr(N_j≥6), q_j=Pr(N_j≥4), r_j=η_j/(1−η_j). Use L,D of SB2526B. Resolve the product mixture by count, without disclosing counts to the receiver. No active location (count at least six) gives nonpositive witness by BD2523B. At least two cost at most B=Σ_{i<j}p_i p_j by the union bound. For exactly one active j, denote the original count vector by n and the lowered vector by m=n−2e_j. Write π(n)=Π_i f_i(n_i). For each m let E_m be all such preimages with positive probability.

Let V_m be the joint probability of success, output vacuum and input counts m, and V=Σ_m V_m over all counts. For each preimage the witness contribution is at most
    √(L D) r_j √(V_m π(n)).
Indeed freeze the normalized Slater decomposition of every other bundle at the specified counts and apply UH2525B on j to each refined branch. Cauchy over spectator labels, components, branches and pairs bounds the squared creation sum by D π(n) via completeness. The vacuum sum is at most L r_j² V_m by the local removal inequality UH2525C. Restoring the spectator mixtures gives the same physical vacuum probability at m for every preimage. The active bundle's lowered state need not be free. Crucially, Cauchy here precedes summation over j.

Sum first over preimages sharing the same V_m and then use Cauchy over m. Thus
    δP ≤ B + √(L D V T),   T=Σ_m (Σ_{(n,j) in E_m} r_j √π(n))².
Since W is zero on vacuum and bounded above by identity elsewhere, V≤(1−δ)P. Absorbing half the left side gives
    P ≤ 2B/δ + L D (1−δ) T/δ².
For a purely scalar relaxation using only V and the individual displayed square root bounds the aggregation is exact: choose V_m proportional to the squared inner sums. This need not be physically realizable. In particular it ignores the constraints linking amplitudes of different preimages on a single branch.

## CB2527C · PROVED · Evaluation without a cutoff
Define h_j=√(f_j(4)f_j(6))+√(f_j(5)f_j(7)). Expanding the square gives
    T=Σ_j r_j² p_j Π_{l≠j}(1−p_l)
      +2 Σ_{i<j} r_i r_j h_i h_j Π_{l≠i,j}(1−p_l).
Indeed a collision at i,j requires both lowered counts to be four or five, with every other count below six. Summing their independent weights gives the two square-root overlaps. Single preimages have no such restriction on their lowered active count. Empty products equal one. This also yields the optimal reciprocal weighting in the scalar Cauchy step, proportional within each fibre to r_j√π(n).

Now h_j≤√(p_j q_j) by Cauchy, p_j≤binom(32,6)η_j⁶, q_j≤binom(32,4)η_j⁴, r_j≤(100/99)η_j. Thus the diagonal sum is O(S₈), the cross sum and B are O(S₆²). For the lower bound, use HP2524D with t_j=.01η_j on disjoint bundles and route the first success. Each success has witness above .30 and probability at least c₀η_j⁸ with c₀=2·10⁻⁴/36. Hence total probability is at least 1−exp(−c₀S₈)≥c₀S₈/(1+c₀S₈). The classical routing does not change the conditional witness guarantee. This proves A.

## CB2527D · NO-GO · Critical exponent and proof boundary
If S₆²≤K S₈ for fixed K, collective processing cannot improve the order over independent repetition. In particular S₄ bounded suffices by Cauchy. At b comparable to η⁻⁴ this gives Θ(η⁴) with no logarithmic loss. It is a result about the probability of preparing a state with the specified witness, not direct phase estimation.

For identical inputs the ratio of the off-diagonal to diagonal terms of T is exactly (b−1)h²/[p(1−p)]. For each fixed t=4,...,7, f(t)=η^t(E binom(N_inc,t)+O(η)) by finite binomial expansion with positive leading coefficient. Thus the ratio has order (b−1)η⁴. Beyond the critical scale the cross term is intrinsic to this scalar relaxation even when bη⁶ tends to zero. This does not prove a collective advantage. Removing the loss requires additional constraints or a matching protocol. The two-active union bound is independently of the same order in that sparse range.

## CB2527E · NUMERICAL · Exact controls
[Checks](checks/control.py) compare direct grouped sums against the factorization on heterogeneous integer-square weight tables, including ambiguous and uniquely lowered labels. They verify the scalar optimum algebraically and an explicit collision ratio on a sparse family. [Output](experiments/control.txt). The artificial tables test the identity only. Priority open.
