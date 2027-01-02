# How much of the environment must be observed?
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [SM2440F](../phase-2440-singular-mixtures/LAW.md) for post-trial classical information. The extremal entropy inequality was added after formulating the conditional variance test.

## PF2441A · CONDITIONAL · Resources
Use SM2440A with known branch prior, phase parameters and flag channel, unknown electronic source and replica visibility. After each trial receive a classical flag Y drawn independently conditional on its branch σ, with no dependence on ξ, signal, visibility, settings or count given σ. Assume a regular conditional law. Trials are iid and signal settings preassigned as before. There is no flag before the pulse. This does not model a coherent environment measurement or a channel learned for free. All trials including unused records count. Use X=Nb², U from FM2424E and 0<s<1/2.

## PF2441B · PROVED · Rate functional
Put p_y=Pr(σ=−1 given Y=y), δ_y=p_y(1−p_y) sin² a and define
    H(D)=E[1/(1+√D δ_Y)].
For X≥1 let d solve d^(4s+1)=X H(d) on positive reals. Existence and uniqueness follow from continuity, monotonicity and H(0)=1. For X<1 use constant risk order. The minimax squared pairing orbit risk has order
    min(1,U+d^(−2s)).
Constants are uniform over these channels and branch weights. In particular H concerns the distribution of conditional uncertainty, not its mean alone. A stochastic coarsening of the flags cannot increase H because the integrand is convex in the posterior probability (a decreasing convex reciprocal applied to a positive concave denominator), and the coarsened posterior is its conditional mean in the sense of averaging p_y.

## PF2441C · PROVED · Achievability without feedforward
For each independent final cross record choose one of the two SM2440B frames by a fair coin, using either sign as the presumed majority. After observing Y keep the score only if this guess matches the posterior majority (break ties deterministically), multiplying by two on agreement and returning zero otherwise. Given y the agreeing frame has L≤2δ_y/3 and transfer modulus >0.13. Divide its five-phase score by the known conditional transfer coefficient. The target mean is the same visible product for every y since visibility is independent of Y. The projected second moment conditional on y is at most C D(1+√D δ_y) by PC2435D and the factor two in variance from the independent coin.

Further multiply by 1/[(1+√D δ_y)H(D)]. The mean is unchanged and the projected second moment is ≤C D/H(D). The squared projection loss, diagonal estimates and pilot division use AP2423E and FM2424E unchanged. The final alignment contribution is O(√(D/(X H(D)))). Choose D the floored minimum of d and the two HS2422F cutoffs N^(1/(4s+2)), X^(1/(6s+1)). Since D≤d the alignment cost is O(D^(−2s)). For small budgets return zero. This proves the upper bound. No trial is drawn again to compensate for a rejected guess.

## PF2441D · PROVED · A single lower family for all posterior scales
Use SN2425C's diffuse sign alternatives, with t²=(6D)^(−2s)/64. They preserve AP2423A's sign perturbation and split-single baseline. Conditional on y, SM2440C–E and PC2435C therefore bound the expected per-trial KL to the conditional sign mixture by C b² t⁴/(δ_y D^(3/2)) when δ_y>0. All constants are uniform: the polynomial parametrization of SM2440D stays nondegenerate even as the posterior tends to either endpoint.

There is also a bound C b²t⁴/D for the same states. For an exact two-click output restrict the effect to the incident two-particle space, obtaining a positive contraction E of trace ≤1 (compression and averaging of a rank-one projector). For one transfer write A,B for its two orthogonal incident pair subspaces, dimensions D and L_c≥D. Set u=tr(E Π_A), v=tr(E Π_B). The baseline is ≥c(u+v)/D by the diffuse masses and L_c≤3D. The sign-averaged squared change from this transfer is ≤4b²t⁴ uv/(D L_c) by independent isotropy and the squared Hilbert–Schmidt bound on the cross block, obtained by summing positive two-vector minor inequalities. Since u,v≤1 this gives the claimed chi-square order. Apply the same calculation to the reverse transfer. Empty and single cells obey the stronger passive bound of AP2423C since the pulse is trivial in those retained sectors. Higher cells are unchanged.

Taking the smaller conditional bound, with the second alone at zero dispersion, and averaging over flags gives KL at most C b²t⁴ H(D)/D since min(1,1/x)≤2/(1+x). The flag marginal contributes no divergence. Conditional on pilot histories the directions still have their original prior. Sum over trials against the product of conditional mixtures. At D=ceil(C' d) with sufficiently large C', total mean KL is small by B and monotonicity. The AP2423C test gives lower order d^(−2s) for large X. The U lower bound is unaffected since the flag and its conditional instrument form a POVM on the original selected modes and pilot information is still independent of visibility except through delivered states. This proves B.

## PF2441E · NO-GO · Erasure is not the exact finite optimum
Assume a fair prior. Let I be mutual information in bits between σ and Y, and z=√D sin²(a)/4. The conjectured inequality below is withdrawn on 2027-01-01.
    H(D) ≤ I + (1−I)/(1+z).
The attempted proof writes r=|1−2p_y|. The conditional information contribution 1−h₂(p_y) equals
    Σ_{n≥1} r^(2n) / [ln(2)·2n(2n−1)]
by integrating the power series for the log odds on [0,1), extending by monotone convergence. The coefficients sum to one at r=1. This gives 1−h₂(p_y) ≤ r², which by itself is in the wrong direction for the displayed upper bound.

For a symmetric binary channel with crossover ε, the information is 1−h₂(ε) and H=1/(1+4zε(1−ε)). For any finite z>0 choose 0<ε<1/2 with log₂(1/ε)>4(1+z). Then 1−H≤4zε<z h₂(ε)/(1+z). This violates the proposed bound. For example z=1 and ε=1/1024 suffice. The right side is exactly the erasure value obtained by revealing the branch with probability I. Mixing this better channel with a fully uninformative flag and recording the channel choice gives strict improvement over erasure for any prescribed 0<I<1 by choosing ε sufficiently small.

## PF2441F · PROVED · Correct envelope and minimum information order
At fixed D the exact maximum H for a balanced prior is the upper concave envelope of
    (1−h₂(t), 1/(1+4zt(1−t))),  0≤t≤1/2,
evaluated at I. Every channel averages these coordinates by setting t=min(p_y,1−p_y). Conversely, draw a crossover t independently and report it with a symmetric binary output. This realizes every mixture. The compact planar curve has compact convex hull (reduce a finite convex combination to at most three points by eliminating affine dependencies, then use compactness). The upper boundary at interior I has a supporting line by concavity. Only maximizing points on this line are needed, and at most two suffice by bracketing I. Endpoints are immediate. This optimizes the functional, not finite-sample risk constants.

Uniformly in D a simpler order comparison suffices:
    H_erasure ≤ sup H ≤ 2 ln(2) I + 1/(1+z) ≤ (1+2 ln(2)) H_erasure.
Indeed convexity of 1/(1+z−zx) in x=r² bounds it by the endpoint chord, and the first term of the series in E gives E r²≤2 ln(2) I. Since H_erasure dominates both I and 1/(1+z), the bounds follow. Hence one erasure channel attains the best risk order simultaneously across dimensions: constant factors in H change the root in B by at most a constant power using monotonicity.

For s=1/8, b=N^(−1/4), M=N, fixed a>0, ideal risk order is N^(−1/14). B requires d at least a constant times D₀=N^(2/7). Equivalently H(D₀) must be at least order N^(−1/14): evaluate the root equation at D₀, noting H(cD₀)/H(D₀) lies between min(1,c^(−1/2)) and max(1,c^(−1/2)) for fixed c>0. The uninformative term is order N^(−1/7). Thus the minimum achievable per-trial mutual information budget has order N^(−1/14) bits, sufficient by erasure and necessary by the upper bound. This counts mutual information, not physical transmission or memory cost.

At any fixed 0<I<1 erasure attains ideal order while a fixed symmetric binary channel with that same I has H(D) of order D^(−1/2), yielding passive order N^(−1/16). This comparison uses identical priors, phase laws, mode budgets and expected branch information. The distribution of posterior quality matters.

## PF2441G · NUMERICAL · Checks
[Exact controls](checks/control.py) test inverse weighting, the chord and the finite counterexample using an entropy lower bound. No experimental or priority assertion.
