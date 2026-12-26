# CLOSED · Which positive forms survive enlargement?

## Record check

Read [design](DESIGN.md), [screen](bibliography/) and [CG1](../phase-042-conditional-gram/FINAL-MEMO.md). This is a dual check for the same accessible experiments. It assumes no trace, cyclic density or optimality of the proposed detector. No novelty claim for optimality conditions.

## PW1 — PROVED · One test for a fixed finite decision

Fix a unital C*-algebra N, bounded hermitian payoff functionals $f_j$ and a finite POVM E. The score is $\sum_j f_j(E_j)$. In the delayed problem take j to be a sign string and $f_j=\sum_i w_i j_i d_i$ in CG1 notation. Define
$$
 Y(x)=\tfrac12\sum_j f_j(E_jx+xE_j),\qquad R_j=Y-f_j .
$$
E is optimal among all measurements with these decisions exactly when for every finite list in N all matrices
$$
 [R_j(x_k^*x_l)]_{kl}\succeq0
$$
are positive. Indeed this is positivity on squares, equivalent to positivity on the cone by square roots. For any competitor F its deficit is exactly $\sum_j R_j(F_j)$ since $Y(1)$ is the candidate score. Conversely for any positive contraction h, sandwich each effect by $(1-th)^{1/2}$ and add $th$ to outcome j. These effects sum to unity. The norm expansion $1-th/2+O(t^2)$ holds uniformly for $0\le t\le1/2$ by scalar Taylor bounds and continuous functional calculus. The score derivative is $-R_j(h)$, which must be nonpositive at a maximum. A negative Gram direction gives the improving h by normalizing its square. Equality for a competing POVM means every residual vanishes on the corresponding effect. Transport by star isomorphism preserves the matrices. Enlarging N while keeping E fixed adds tests. An optimum need not exist for this criterion to check a specified E.

When optimal, $R_j(E_j)=0$ for every j. Hence $R_j(E_j x)=0$ for all x by $E_j^2\le E_j$ and Cauchy–Schwarz. This zero-row condition supplies a sensitive falsifier even when all diagonal count comparisons within the original algebra pass.

## PW2 — PROVED · Preparation and compatible measurement

Every nonzero residual at an optimum, normalized by its mass, is a state. The Schur complement on the list $1,X,Z$ gives its centered Gram matrix and hence the Robertson–Schrödinger determinant as in CG2. Every preparation occurs as a residual by choosing payoffs state and zero and always taking the first decision. This embedding alone only restates positivity. The stronger use is that the same test gives a sharp optimum when the payoffs compete.

For example use two pure Pauli contrasts with positive weights a,b. On the qubit take $f_{st}(x)=\mathrm{tr}[(saX+tbZ)x]/2$. Let $r=\sqrt{a^2+b^2}$ and $E_{st}=(I+(saX+tbZ)/r)/4$. Then $Y$ has density $rI/2$ by squaring the signed sums and summing. Each residual has eigenvalues zero and r. Thus every supporting value is r, and the achieved advantages are a/r and b/r. Endpoints follow by allowing a zero weight. Classical sign degradation fills the quarter disk. These are the same attainable advantages and sharp unbiased compatibility boundary proved by primal splitting in SG2. Here any boundary-optimal decoder must have effects supported on the respective one-dimensional residual kernels. This follows from vanishing trace of a product of positive matrices.

## PW3 — PROVED · The rank-two obstruction from a zero row

Use the CAR hypotheses of [Paper 01](../../04-papers/01-two-mode-discrimination/main.tex), writing $D=\omega_+-\omega_-$ after loss, and use payoffs D and zero. The score is TV after maximizing. Let $E=n_e(1-n_v)$ be the positive decision with $a\ge b_0$. In the order 11,10,01,00 the signed differences divided by $\eta d$ are
$$
 (-\eta\beta,1+\eta\beta,-1+\eta\beta,-\eta\beta),\qquad \beta=a-b_0 .
$$
Indeed the first is the determinant difference, the next two follow from the marginal differences and the last equals the first by zero trace of the covariance difference. The sum is zero. Gauge symmetry and identical off-diagonal pairings make the density difference diagonal. The two residuals on S are its negative and positive parts, so E is optimal with score $\eta d(1+\eta\beta)$, including ties.

On any extension optimality requires $D(E x(1-E))=0$ for all x. In fact $R_{-}(1-E)=0$ for the zero-payoff decision, so its entire complementary row and column vanish, whereas $R_{-}(E x(1-E))=D(E x(1-E))/2$.

For a unit spectator w, use the two partial transfers
$$
 J_v=n_e a_w^* a_v,\qquad J_e=(1-n_v)a_e^*a_w .
$$
Each equals $EJ_y(1-E)$ by the CAR. With the paper convention let $z_v$ be the unattenuated common pairing for $a_w^*a_v$, and $z_e$ that for $a_e^*a_w$. Wick expansion gives
$$
 D(J_v)=\eta^2 d z_v,\qquad D(J_e)=\eta^2 d z_e.
$$
For the first product only the e occupation changes in the direct term. Both exchange factors are common. For the second, the bare pairing has zero difference and subtracting the v occupation reverses its negative contrast. Thus the zero-row test forces both columns of $(1-P)CP$ to vanish. Conversely if they vanish, block diagonal covariance and the determinant rule factor the states into their signal restrictions and the same even spectator state. Slicing against it preserves positivity of both residuals on finite extensions since E is in S. Norm density gives positivity throughout the CAR algebra.

The improving direction is feasible even with two counters. Phase w to make the relevant pairing positive real. Replace v by $v\cos t-w\sin t$ or e by $e\cos t+w\sin t$ according to the nonzero column. The derivative of the new 10 projection is $J_y+J_y^*$, so the score derivative is $2\eta^2 d|z_y|$. No unrestricted sandwich implementation or earlier rotation theorem was used. For the midpoint sea of M4 the endpoint logarithm in Paper 01 section 5 rules out invariant S and hence forces at least one such transfer. The quantitative [PA1 and PA2](../phase-040-publication-audit/RECOVERY.md) bounds use the same transfers at finite angle.

## PW4 — PROVED · Directional prediction

For each of the two choices take w aligned with its own residual column and use signed, fixed-decoder TV scores $V_y(t)=D(E_y(t))$. Then
$$
 \sum_{y=e,v} [V_y(t)-V_y(-t)]^2
 =4\eta^4 d^2\sin^2(2t)\,\|(1-P)CP\|_{HS}^2 .
$$
Indeed only the mixed product in each rotated occupation changes sign. Its difference is $\sin(2t)(J_y+J_y^*)$. For a zero column any spectator works when one exists. Orthogonal spectator directions are not required across different trials. Independent copies, fixed phases and known column directions are required. Arbitrary unit spectators give a lower estimate of the squared norm. Optimizing the decoder separately at opposite angles would change the identity. This supplies a paired angular null check distinct from a single optimized gain. It does not estimate the full norm without alignment.

## Decision

Route 045-1 gives an independent local obstruction and a matched-mode directional law. The general duality and the preparation specialization have standard antecedents. The value beyond a formal embedding must be judged by comparing genuinely coupled bounds, including the delayed cost, to known optimality theory. No universal replacement of quantum mechanics follows.
