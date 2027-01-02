# Independent standards and the information supplied by coherence
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SR2598](../phase-2598-shared-reset/LAW.md), [FR2597](../phase-2597-full-reset/LAW.md), [CP2596](../phase-2596-coherence-price/LAW.md). Reopen 2598-5 with a hard budget and unequal reset intervals. Unlike PBCV1 the converse includes feedback-selected pilot positions.

## SS2599A · CONDITIONAL · Interface
Use SR2598A with two classical selectors x,y, angles (0,φ+xβ₁,φ+yβ₂), and at most K shots with x≠y on every history, 0≤K≤T. One such shot replaces one unknown input with a shifted standard. Both equal-selector choices remain available and all shots, including ordinary standards, count toward T. This prices uses, not changes of switch position. Known block lengths b_j sum to T. Allow arbitrary fresh exogenous paths in the stated arcs, independent of private choices. For planning take W=η³a⁴ known within a fixed multiplicative factor (needed for weighting unequal blocks). Define

    D_j = b_j min(1,(b_j−1)W),   D = Σ D_j,   P = W(K+D).

For every integer m,n the squared chord minimax risk for exp(i(mβ₁+nβ₂)) has order

    min(1, m²/(TW) + (m+n)²/P).                                (1)

Zero frequencies cost zero, positive numerators over zero cost infinity. Constants depend only on the visibility cap, sea gap, arc bound and planning factor. The same upper schedule serves all frequencies.

## SS2599B · PROVED · A common classical experiment
The one-angle simulator of FR2597 cannot simply be given the spectator angle on unequal shots because it may carry the unknown parameter. Instead condition on the fresh packet labels. For each shot with angle vector θ use unit-visibility inputs with three angles Y. Draw their joint density relative to normalized Haar volume by

    Fθ(Y) = ∫ ∏_{l=0}² f_a(Y_l−θ_l−u) du/(2π),
    f_a(v) = (1−a²)/(1−2a cos v+a²).

Each factor has first moment a before translation. Opposite phase differences therefore acquire exactly a²; the extra common shift cancels. By the three-slot expansion FR2597B this reproduces the input density. The simulator states stay on the diagonal population support, on which binary control was assumed. As in FR2597B one needs the draw only for the uniform-loss flag of three or more survivors, of probability h≤4320η³. All lower reductions are independent of the entire angle vector by RC2593B. The controlled quantum output, including any joint delayed instrument, is consequently a parameter-independent processing of these sequential draws and labels given the chosen actions.

Uniformly F≥[(1−a_*)/(1+a_*)]³. Write f_a=1+g. Both |g| and |g′| are at most C a by direct differentiation at a≤a_*<1. All single g terms integrate to zero including their derivatives. Hence |F−1| and all first angle derivatives are ≤C a². Each complete one-shot information for φ, d=β₁−β₂ or z=β₂ is at most C h a⁴≤C' W. In particular even with known origins the d information is at most C TW.

## SS2599C · PROVED · Adaptive budget converse
Fix d. Average over independent uniform block origins constant within blocks. Given prior history and fixed action kernels, let π be the origin posterior after s shots of the current block. Let U,V be complete block-history log derivatives in origin and z. By the bound in B and conditional score orthogonality, Eπ(U²+V²)≤C s W. Past blocks affect actions but contribute no derivative to the current posterior at fixed history. The predictive non-erased density has derivative

    ∂z πF = π(∂z F) + Covπ(F−1,V).

For x=y the first term is −x π[(F−1)U] by periodic integration by parts, since ∂z F=x ∂φ F. For x≠y it is bounded directly by C a². Thus after dividing by the density lower bound and including the draw probability, expected predictive information is bounded by

    C W [Pr(x≠y) + s W].

This estimate averages over histories before taking any budget bound, so choosing an exceptional shot precisely on an informative history is allowed. Sum within each block. Alternatively reveal its origin and use C b_j W, valid conditionally on earlier blocks since the new origin is independent. Taking the better bound per block gives total information ≤C W(K+D). In fact the proof needs only the expected budget under each tested parameter. Parameter-independent selection kernels and simulated quantum instruments add zero conditional score. Testing the d and z paths as in SR2598C proves the lower half of (1).

## SS2599D · PROVED · Allocation and scale check
If K dominates D, dedicate min(K,floor(T/2)) shots to (0,1), reading the data-data difference −z, and all others to (1,1) reading d. Each coordinate costs O(1/(shots times W)) by SR2598B, without knowing the origins. If K=D=0 just read d. For T=1 the bounded loss suffices for every nonconstant harmonic.

If D dominates and is positive, use only equal selectors. Independently per shot choose the d protocol or the z protocol fairly. For d average its complex score with zero on the other branch and double the selected values. This retains its mean and doubles the second moment. For z use CP2596C in every block of size ≥2 with both variables A,D there multiplied by twice the indicator of choosing z. Their means are unchanged and second moments at most 16q. Independence across distinct slots conditional on the path still holds. The ordered-pair block average divided by c² has mean exp(iz) times a real number in [cos Δ,1] and variance at most

    C [1/(b_j W)+1/(b_j(b_j−1)W²)] ≤ C'/(W D_j)

by the centered expansion of CP2596C and matched J comparable to W. Pool using weights D_j/D. Independence gives variance ≤C'/(WD) and the mean modulus stays ≥cos Δ. Projection needs no division by the unknown common c². Constant-factor planning estimates give comparable weights and the branch comparison loses at most a constant. Apply the integer power bound of SR2598B to finish (1).

NUMERICAL scale check: at W=1/64 and lengths 1,9,65, D=529/8. This is an equivalent number of independent uses at the level of orders only. No sharp hardware threshold follows.

## SS2599E · NO-GO · Sparse switching limit
If TW tends to infinity and K+D=o(T), absolute phase cannot achieve the known-origin order 1/(TW), even with adaptive full capture. For all singleton blocks consistency requires and suffices that KW tends to infinity. For long blocks with D comparable to T no unequal shot is necessary for that order. These conclusions exclude a separate reference record, input-dependent drift and coherent control across the pre-capture boundary.

## SS2599F · NUMERICAL · Replay
[Checks](checks/control.py) verify the pair attenuation via a discrete first-moment surrogate and exact block accounting. The surrogate does not verify the continuous density lower bound, proved in B. Priority open.
