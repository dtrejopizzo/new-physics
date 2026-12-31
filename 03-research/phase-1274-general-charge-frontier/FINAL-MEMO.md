# CLOSED · The entire leading frontier as a fixed-deadline convex experiment

## Record check

[Design](DESIGN.md), [screen](bibliography/), [SC1271](../phase-1271-stopped-charge-frontier/FINAL-MEMO.md), [SP1272](../phase-1272-stopped-phase-cost/FINAL-MEMO.md), [NC1273](../phase-1273-nonlinear-charge-response/FINAL-MEMO.md). Keep the SP1272 experiment, n fixed equatorial survivors, d/√n→D in (0,∞), sine reference, deadline M=floor(αn), 0<α<1, unrestricted coherent storage and invariant instruments. One early classical normalized charge estimate h at i≤M targets (l+k_i−i/2)/√n under stopped calibration. Later phase loss is worst-case squared chord. Budgets apply to limsup of n times excess over the finite collective optimum. This concerns leading coefficients, not equality at finite n.

## Statement

Write c=1−α, v=αc/4 and φ_b for the centered normal density of variance b. Use the limiting density π(q)=(2/D)sin²(πq/D) on [0,D]. Draw

    Q ~ π,     T | Q=q ~ N(q,1/4),     S | Q=q,T=t ~ N(αt,v).

For an arbitrary probability kernel K(dh|q,s), draw H from K given Q,S independently of T. Let F(dh|q,t)=∫φ_v(s−αt)K(dh|q,s)ds and w(q,t)=π(q)φ_{1/4}(t−q). Define

    C(K)=E[(H−S−cQ)²],
    I(F)=sup_g {−2 E[∂_q g + g ∂_q log w] − E[g²]}.

Tests g(q,t,h) are continuous with continuous q derivative, compactly supported in interior (q,t) coordinates, bounded together with the derivative. The derivative holds t,h fixed. Use the same definition for other report spaces such as (time,estimate). For positive smooth finite probabilities I is ∫w Σ_h (∂_q F_h)²/F_h by integration by parts and completing the square. In general finite I means the linear functional −E[∂_q g+g ∂_q log w] has a representing score in L²(wF) of squared norm I, by scaling the tests and Hilbert space representation. Tests are dense by continuous compact approximation and smoothing.

For every ε≥0 the sharp asymptotic normalized charge error is

    V(ε) = min { C(K) : I(F) ≤ 4ε }.

Every adaptive sequence within budget has liminf charge error at least this value. A sequence reporting at M attains it with limsup scaled phase excess at most ε. Thus adaptive scheduling cannot lower the asymptotic error even in the interior. This is an exact variational characterization with no smoothness assumption on the minimizing report. It does not evaluate its interior optimizer in closed form.

## GF1274A · PROVED · Weak score lower bound

Use SP1272A and its auxiliary classical stopping representation in SP1272D. Let δ=1/√n, q=lδ, t=q+(J−n/2)δ and R_n=(τ_n,H_n)=(i/n,h). Conditional on l,J the report law is F_{l,J}. Write w_l=r_l² P_n(J) along fixed total lines with J decreasing by one when l increases by one. Pass to a weak limit of (q,t,R_n) on a finite charge-error subsequence. Tightness follows below. The marginal of (q,t) tends to w.

For a test g sum w_l ∫g(q,t,R)(dF_{l+1}−dF_l)/δ over all lines. Discrete integration by parts gives limit −E[∂_q g+g ∂_q log w]. Indeed on compact interior sets the backward weight ratio is 1−δ ∂_q log w+o(δ), uniformly by the sine ratio and P_n(J+1)/P_n(J)=(n−J)/(J+1). Test differences converge uniformly on compact report sets and tight tails cost arbitrarily little by bounded derivatives. On the other hand, factor the difference into root sum and root difference. Cauchy-Schwarz bounds the squared sum by n E_n times

    Σ w_l²/√(w_l w_{l+1}) ∫ g² (√F_{l+1}+√F_l)²,

where E_n is the excess functional in SP1272A. The second factor has limsup at most 4 E[g²] by the two-square bound, index shift and local weight ratios. Taking a subsequence realizing the lower limit of scaled excess therefore gives I(F_R)≤4 liminf n E_n for the conditional limiting stopped law F_R given q,t. The argument uses no densities for the reports.

## GF1274B · PROVED · Waiting dominates stopping

In the auxiliary experiment of SP1272D use a uniform J-subset with stopping hazards on cumulative counts. Under its binomial prior the bits are independent fair bits, independent of the initial label. Put Z_n=q+(k_i−i/2)δ and Z'_n=q+(k_M−M/2)δ. The stopped centered sum has bounded second moment by the independent-increment martingale isometry, giving tightness of Z_n and hence of H_n at bounded risk. Continue the unused fair bits after stopping. In a joint limit, writing R=(τ,H), we have

    Z'=Z+A,     T=Z'+B,
    A | Q,Z,R ~ N(0,(α−τ)/4),     B ~ N(0,c/4).

Here B is independent of all preceding variables including A. This follows by conditioning at the stopping time and multiplying the two centered binomial characteristic functions, uniformly in i≤M. Zero variance means a point mass. Also Z' given Q is N(Q,α/4). These are calibration variables from a classical representation, not simultaneous measurements of quantum histories.

Define ρ=c/(1−τ), S=Z'−cQ and H'=Z'+ρ(H−Z). The charge loss shrinks pointwise by ρ². Because the final innovation B is independent, H' given Q,S is independent of T. Gaussian conditioning gives S given Q,T exactly the law in the statement. Thus H' is a feasible fixed-time kernel.

Crucially the induced conditional law given Q,T is also a postprocessing of R using t alone as side information. Given Q,Z,R,T, Gaussian regression gives

    H' ~ N(ρH+(1−ρ)T, c(1−ρ)/4).

The right side contains neither Q nor Z. This identity compares costs and does not grant the physical receiver knowledge of T at the deadline. Applying this transition to a test of H' commutes with the q derivative, retains continuity even at ρ=1, and decreases the squared test norm by Jensen. Consequently I(F_{H'})≤I(F_R). Together with lower semicontinuity of squared error and GF1274A this proves the converse. The transformation relies on pricing error in the total at the actual reporting time as in SC1271.

## GF1274C · PROVED · Existence and approximation without a regularity gap

View K as a joint law of (Q,S,H) with fixed (Q,S) marginal. A minimizing sequence has bounded second moments of H, hence a weakly convergent subsequence. Appending T=S+cQ+B with independent B as above preserves weak convergence. Each test in I is bounded continuous after multiplication by its compact support, giving lower semicontinuity, as for C. Disintegration gives a minimizer. The feasible set is nonempty even for ε=0 by taking H constant. Mixtures and convexity of the test supremum make V convex and nonincreasing.

First quantize and clip H to a finite alphabet, approximating it in L². This cannot increase I: the score for the joint law projects by conditional expectation. Explicitly, the test identity for a finite score extends to measurable report indicators times smooth compact tests in (q,t) by approximating indicators in L² of the report marginal. Add arbitrarily little independent uniform replacement on this finite alphabet, preserving cost convergence and bounding all probabilities away from zero. Denote the resulting kernel probabilities by K_j and their conditional probabilities by F_j. Integration by parts in the weak score identity yields ∂_q F_j=F_j times its score locally in distributions, and I=∫w Σ_j (∂_q F_j)²/F_j.

For 0<a<1 average over a smooth density of b compactly supported inside (0,(1−a)D), and an independent standard normal G. Use

    K^a_j(q,s)=E K_j(aq+b, as+αb+√((1−a²)v) G).

This is smooth with bounded derivatives for each fixed a, including near the closed q interval, by the nonsingular two-variable convolution. As a tends to one the kernel converges in local L¹ by approximate identity and dilation continuity (first approximate bounded functions on compact sets by continuous functions, with Gaussian tails truncated). Boundedness and Gaussian tails then give convergence of C. The induced law is exactly F^a_j(q,t)=E_b F_j(aq+b,at+b). Hence the weak q derivative at fixed t averages the old derivative times a, as also follows by changing variables in test integrals. Weighted Cauchy-Schwarz gives

    I(F^a) ≤ a² E_b ∫ w(q,t) Σ_j ((∂_q F_j)²/F_j)(aq+b,at+b) dq dt ≤ a^(−2) I(F).

For the last inequality the Jacobian cancels a², the Gaussian weight cannot decrease on contracting t−q, and π(aq+b)≥a²π(q) by concavity of sine on [0,π] in angular coordinates. This inward smoothing avoids extending a score through a vanishing prior density. Lower semicontinuity gives convergence of the cost for each finite alphabet as a tends to one.

## GF1274D · PROVED · Finite realization and endpoint checks

Fix one smoothed positive finite kernel, using its smooth extension for the slightly varying scaled reference endpoints. At M set q=lδ, s=(k−M/2)δ+(M/n)q and use K_j(q,s) as the report probabilities in SP1272A. Calibration convergence follows by the fair binomial CLT and uniform integrability. Conditional on the full layer, the hypergeometric limit of SP1272B gives the stated Gaussian S on every convergent scaled central sequence. Under deletion of one uniformly chosen occupied bit the adjacent change in s is δ(M/n−I_bit), with conditional mean multiplier M/n−k/J tending to zero in L¹ on these sequences. Taylor expansion with bounded derivatives therefore gives

    (F_{l+1,J−1,j}−F_{l,J,j})/δ → ∂_q F_j(q,t).

The denominator in the root difference is bounded away from zero and the difference quotient globally bounded by the deletion coupling. Integrating over edge weights by central convergence and binomial tails gives n E_n→I(F)/4. The square-root instrument and terminal phase POVM of SP1272A realize this risk uniformly in phase. Diagonalizing over quantization, replacement, smoothing and n proves recovery for every finite-cost kernel with no excess above its budget in the limit.

By SC1271 and SP1272D, V(0) is the posterior error of the ideal endpoint, and V(ε)=0 exactly for ε≥c/α. Convexity and positivity before that threshold imply strict decrease up to it: interpolate any earlier point with the zero endpoint. NC1273 gives strict upper improvements over the optimized affine mixtures throughout the interior. The [finite checks](checks/frontier.py) test bridge regression, smoothing variances and the conditional deletion identity. They do not evaluate a minimizing kernel.

## OPEN

Find usable dual certificates or an analytic optimizer for interior budgets. Test constraints from finite coherent storage and bandwidth separately. No hardware or priority conclusion is implied.
