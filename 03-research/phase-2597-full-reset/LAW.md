# A classical simulation bound for collective electron readout
## Record check
[Design](DESIGN.md), [screen](bibliography/), [CP2596](../phase-2596-coherence-price/LAW.md), [BE2594](../phase-2594-bank-exchange/LAW.md), [degree argument](../phase-2593-rotated-control/LAW.md). Reopen 2596-2 by allowing all captured sectors. Unlike [BPR1](../phase-136-block-phase-rate/FINAL-MEMO.md) the target is a unit phasor with tunable signal contrast and six-electron loss.

## FR2597A · CONDITIONAL · Interface
Use CP2596 blocks and exogenous arcs. In each fresh matched BE2594 shot the selected data angle is γ=φ_i+x_i β at the source. Other angles are fixed known constants. No other output carries the drift independently. The unknown shift affects the entire selected slot phase before the path controls. Allow any BE2594A binary protocol satisfying RC2593B, then retain the complete captured state. Classical type and path choices may depend on earlier instruments. Quantum memory and joint measurements after capture are unrestricted, but no memory couples back coherently before capture. Assume 0<a≤a_*<1 and 2p−1≥g>0. These are classes of devices, not inferred bath parameters.

## FR2597B · PROVED · Positive simulation
Condition on fresh band labels. In the ordered source basis the input is

    ρ(γ)=D+a²[R₀+R₁(γ)].

D is the diagonal population state. Each slot has only one odd coherence and its adjoint after private twirling. The common origin removes terms except opposite changes in two slots, so R₁ is purely first harmonic from pairs involving the selected slot. R₀ comes from the other pair. D±R₀ are states: dephase the selected slot completely at visibility one and choose the other pair's relative angle unchanged or shifted by π. Consequently with t=(1+a²)/2,

    σ(y)=t[D+R₀+R₁(y)]+(1−t)[D−R₀]

is physical. Put r=a²/t. The circular density relative to uniform measure

    f(y−γ)=(1−r²)/(1−2r cos(y−γ)+r²)

has mass one and first moment r exp(iγ) by multiplying the two absolutely convergent geometric series in r exp(±i(y−γ)). Thus averaging σ(y) reproduces ρ(γ), including the spectator term.

As in BE2594B condition on labels and factor out uniform survival λ=min(1,6η) before the residual contraction after control. This works on the path times packet span for the actual source. The simulator states have the same support there: D is the average dephased input and ρ≥(1−a²)D. Uniform survival is a parameter-independent binomial flag. For fewer than three survivors the actual conditional state is angle independent by RC2593B, so prepare it directly. Otherwise draw y from f and prepare the corresponding normalized surviving reduction of the controlled σ(y), then apply residual loss. Flag probability for drawing y is h≤20λ³. This is a classical observation more informative than the entire captured output. It does not require physical access to lost modes. Given the full simulator history each prepared quantum register and any subsequent instrument has a parameter-independent conditional rule. Induction over instruments therefore covers adaptive classical choices and final collective readout.

## FR2597C · PROVED · Reset lower bound and matching order
Write W=η³a⁴. Uniformly for r≤r_* =2a_*²/(1+a_*²)<1, f is bounded below by (1−r_*)/(1+r_*), while |f−1| and |f′| are ≤C r by the displayed denominator bounded below by (1−r_*)². Thus per-shot simulator Fisher information with known origin is ≤C h r²≤C' W. Constants may change and depend on a_*.

Use independent uniform constant origins in each block. Conditional on past simulator history let π denote the origin posterior, U,V the origin and β log derivatives of the within-block history at fixed origin. After s shots Eπ(U²+V²)≤2s C' W by conditional score orthogonality. At the next non-erased draw put F=f(y−φ−xβ). The predictive density derivative is

    ∂β πF = −x π[(F−1)U] + Covπ(F−1,V).

Indeed the direct derivative equals x times the origin derivative inside the integral. Periodic integration by parts transfers it to the posterior, whose spatial derivative is U times the posterior. The centered constant integrates to zero against U. The second term differentiates the posterior in β. Hence the expected squared derivative is ≤C r² s W pointwise. Divide by the predictive density lower bound, integrate and multiply by h. Information is ≤C s W². Flags and labels themselves have zero conditional score. Smooth positive densities and bounded derivatives for finite histories justify differentiation also under randomized parameter-independent instrument kernels.

Summing and also granting origins bounds total information by C T W min(1,(B−1)W). The two-angle test in CP2596B and the randomized score upper bound CP2596C therefore give full-output minimax squared chord risk

    Θ(min{1, 1/[T W min(1,(B−1)W)]}).

Indeed matched J=W(2p−1)²/[16(2−η)] is comparable to W. Constants depend only on a_*, g and arc width. B=1 gives constant risk. For two target angles with separate additive offsets and simultaneous signal/standard selection the same coordinate argument applies if the other offset is fixed and revealed for the lower bound. Splitting independent blocks for the upper bound works for M≥2 with balanced allocation. No sharp coefficient is claimed.

## FR2597D · NUMERICAL · Scalar checks
At a=4/5 the simulated radius is 32/41 and the minimum density is 9/73 relative to uniform. See [receipt](experiments/control.txt).

## FR2597E · NO-GO · Scope
For B=1 the uniform mixture erases the selected phase exactly even with joint readout. Conversely drift only in a terminal analyzer cannot justify this theorem: a receiver with access before that analyzer may use the fixed BE2594 quadratures on an undrifted source, with vanishing risk at fixed positive contrast. The proof does not cover coherent feedback into the source or a separate unshifted copy of the same signal.

## FR2597F · NUMERICAL · Replay
[Control](checks/control.py) verifies convex weights, spectator coefficients and the binomial triple bound on rational examples. Priority open.
