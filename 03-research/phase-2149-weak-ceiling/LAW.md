# A finite decision ceiling before control pricing
## Record check
[Design](DESIGN.md), [screen](bibliography/), [product bound](../phase-2143-weak-envelope/LAW.md), [charge synthesis](../phase-2148-priced-kick/LAW.md), [pilot observable](../phase-2141-paid-pilot/LAW.md). The six-point prior and odd-degree refinement were chosen during analysis. Priority open.

## WC2149A · CONDITIONAL · Scope
Take either fixed WE2143 design with n a positive multiple of 24, h=√n s, 0<H≤1/2 and |h|≤H. Independent retained triples, balanced loaders, stationary unknown rectangular bath, known capture. Compare worst expected squared Euclidean errors estimating h. Let V be optimal over all joint records, C optimal given only first occupations at each site, and U the worst risk of the explicit rule in B. Then V≤C≤U. We bound 1−V/U, hence also 1−V/C. All comparisons use the same preparations and fixed loader assignments. No size limit is needed. A common known outer rotation leaves the argument unchanged.

## WC2149B · PROVED · Direct reference
Write p=.99η/4 and u_i=O_iᵀ e₃. The Bernoulli reading D_i has mean p(1+u_i·h/√n), independently of the bath by PP2141C. The vector

    Z=3 Σ_i u_i(D_i−p)/(p√n)

is unbiased since Σ u_i u_iᵀ=n I/3. The sum of variances is 9(1−p)/p−3|h|²/n by independence and Σu_i=0. Set q=p/[9(1−p)] and x=H². Shrink Z by qx/(1+qx). Bias squared plus variance gives U≤x/(1+qx), including at the boundary. The reference needs the ball radius, also available to the joint strategy.

## WC2149C · PROVED · Finite lower bound
Fix the minimum bath and use the six-point prior of WE2143D. Let ρ be the center, B the prior mixture and M_j=H(ρ_{+j}−ρ_{−j})/6, the signed first moment at h=±H e_j. The all-record Bayes risk is at least x minus Σ_j tr M_j S_B⁻¹(M_j) by the same operator square completion. Whiten each opposite pair as there. Its half sum dominates (1−x/n)^(n/2) I by the scalar geometric mean on the joint eigenbasis. Since n is even, Bernoulli's inequality gives B≥(1−x/2)ρ. Inverse Jordan ordering therefore costs at most 1/(1−x/2).

For a fixed axis j let T_i be the one-site derivative in that direction, and b_i=tr T_i σ⁻¹ T_i, σ the common center. Balance gives Σ b_i=n b with b of SS2136A. Expand the half difference as a sum over odd subsets, inserting H T_i/√n at selected sites and σ elsewhere. These subsets are orthogonal for the inverse symmetric norm: their Jordan preimages act only on the selected sites, because S_ρ(A⊗I)=S_selected(A)⊗ρ_rest. For distinct subsets take the trace pairing in the order with a traceless derivative outside the preimage support, possible by symmetry. Thus the degree-one squared inverse norm is exactly x a, with a the averaged symmetric information. For a subset of size k≥3 the inverse norm squared is at most (x/n)^k times the product of its b_i by WE2143D's weighted inequality. Summing costs at most (xb)^k/k! by nonnegativity. Since M_j is H/3 times that half difference,

    V ≥ x [1 − (x a + sinh(x b) − x b)/(3(1−x/2))].

This is a finite-sample inequality for biased, randomized and collective strategies. The discrete prior only lower bounds the continuous ball. No binary promise is made.

## WC2149D · PROVED · Relative ceiling
Put X=1/4 and

    c=[a + b³ X²/(6(1−(bX)²/20))]/[3(1−X/2)].

The odd tail starting at degree three has successive ratios at most (bX)²/20. Thus V≥x(1−cx). The certified c>q makes 1−(1−cx)(1+qx) increasing on [0,X]. Evaluate at X to bound the fractional gain over B. The conclusion survives any added imperfections confined to the joint receiver that can be represented as a channel after the same retained inputs. It need not survive a degraded reference or a change of source or loader.

## WC2149E · PROVED · One sweep instead of six
For comparison, keep PK2148C's fixed 48 harmonics. Replace its 576 involution exponentials by one ordered sweep through the 96 weighted involutions. Let h₀=H², J their sum, and |+⟩ the prepared bit. The sweep and exp(−i h₀ J) agree to first order in operator norm uniformly in n since the sum of absolute weights is bounded independently of n. The off-diagonal bit amplitude is O(h₀²), since J is flip times the desired generator F. Its leakage contribution to bounded loss is O(H² h₀⁴), but a coherent second-order phase remains, so an operator-norm estimate alone does not suffice.

Here is a direct risk check. In the large-size word limit of CR2146F keep the bit in the algebra, use g(X)⊗I as final estimate, and conjugate it by the sweep. Its first change is H⁴ i[J,X_i]/3. Acting on |+⟩ this is exactly H⁴ Q_i tensored with |+⟩, Q_i of CR2146F. The next changes of orders H⁶ and H⁸ are finite polynomial-word combinations with bit matrices by the product Taylor expansion. At the corner their linear pairing with the Bayes residual is O(H⁴) before these prefactors, since taking the |+⟩ matrix element leaves the same word tests of CR2146D–F. Cross terms beyond the first change in the quadratic cost start at H¹⁰. The factorial expansion, smooth bath bounds and frame averaging of CR2146F apply to the finite sweep with bounded bit coefficients, so the worst case stays at the base sphere for sufficiently small H. Consequently the one-sweep circuit has the same eighth-order coefficient. This is not a fourth-order simulation of the unitary, nor a claim of equal finite-shot risk.

## WC2149F · NUMERICAL · Certificates
[Replay](checks/control.py), [output](experiments/control.txt). The copied central solve uses SS2136G's root mesh and inverse test. Tangent errors below 10⁻¹⁰⁷ and inverse norm below 10⁸ give trace errors below 10⁻⁶⁵ in a,b. All subsequent inequalities use rationals. The two gain columns are relative reductions in worst squared error, not absolute success probabilities.

| Capture | Over always returning zero | Over the direct rule at most |
|---|---:|---:|
| .90 | 1.5011% | 0.7170% |
| 1 | 1.7315% | 0.8337% |

With n=99600, the PK2148E count 53n+96(58n+1)+2 is 559851698 versus 3332716178 before. Both are upper budgets for the added serial stage. Storage and ideal pointers are unchanged.

## WC2149G · NO-GO · Decision and boundary
A ten-percent minimax squared-error improvement over first occupancy is impossible throughout this weak ball under A, even with unlimited downstream coherent control. This also excludes that improvement over any optimized comparison class containing the reference. It does not preclude detecting a smaller effect with a different test, nor does it bound Fisher ratios, larger signals, other electronic channels or the full causal frontier. Further circuit savings here cannot reverse the ceiling.

## WC2149H · OPEN · Next decision
Leave the weak ball for the macroscopic search. Test the same inexpensive reference against a certified finite reconstruction protocol on larger continuous signal sets and against the strongest allowed marginal benchmark. Preserve the distinction between shot count, loss and hardware cost. Independent proof and priority audits remain open.
