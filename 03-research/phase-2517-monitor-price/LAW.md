# How much phase monitoring buys adaptation?
## Record check
[Design](DESIGN.md), [screen](bibliography/), [WA2516](../phase-2516-width-adaptation/LAW.md), [DR2514](../phase-2514-drifting-reference/LAW.md). Modify the resource by supplying synchronized probes. The benchmark remains the known-width risk without probes.

## MP2517A · CONDITIONAL · Side channel
Keep WA2516's n eight-rail trials, known η and causal rotations chosen before private settings. Write A=1/(nη⁶), B=1/(nη⁸), L=1+log(1/η). On at most M privately scheduled trials also receive two path qubits. Given τ they are independent of the signal and each other with density
    (1/2) [[1, v exp(−ikτ)], [v exp(ikτ),1]],  k=1,2,  v=1/2.
For example this is a conditional one-electron interferometer model with a calibrated path phase kτ and visibility v. Each monitored slot costs two additional probe electrons with their own collection assumed in this channel. Coupling to the same instantaneous angle, known contrast, orientation and lack of disturbance are substantive assumptions. The schedule is fixed or privately randomized independently of records before the run, hidden from the drift until each angle has been selected. The drift can react to earlier settings and outcomes. The lower comparison grants joint readout of all received quantum systems for such schedules. No second measurement on a past angle is allowed.

## MP2517B · PROVED · Estimating the same empirical harmonics
If B≥1 use the synchronized estimate X alone: WA2516B gives order min(1,A+h⁶) for h≤π, using bounded loss for h>.01. If η≥1/2 use the internal estimator, since B≤4A. Otherwise take B<1 and η<1/2. Use the first m=floor(n/2) trials for X and monitoring, reserving the rest for the internal estimate Y. Select each of the m with private independent probability ρ=M/(2m) and cap at M, treating overflow as a decision to use Y. Here M=ceil(L/B)≤m since η⁸L≤(1+log 2)/256 and n>256. The uncapped probability of overflow is ≤exp(−cM) by exponential Markov at log 2.

Estimate the empirical moments u_k=m⁻¹Σ exp(ikτ_i) on this same segment. On selected slots record twice the signed X or Y Pauli coordinate (fair independent quadrature) divided by vρ on each probe, recording zero elsewhere, then average over m. Write W for the maximum absolute complex error. Before the cap, each centered coordinate has conditional mean zero, absolute bound C/ρ and conditional variance ≤C/ρ by conditioning on the current angle and history. The exponential expansion of WA2516B for tilts of size cρt yields
    Pr(W>t) ≤ C exp(−c M t²),   0<t≤4.
Here and below c,C are positive numerical constants that can change. The uncapped argument may use a virtual extension past overflow, since on nonoverflow runs it agrees with the actual data. The bound never conditions on the entire realized path. The signal vector errors V of DR2514B still satisfy E V≤C A for the synchronized measurements. V denotes a sum of squared errors.

## MP2517C · PROVED · Width-free selection
Set T=√B. The rule does not know h. Choose a sufficiently large absolute K. If K T<1/4, use X only without overflow, with both estimated moment lengths ≥1/2 and with estimated offset dist(arg û₁−arg û₂/2,0)≤K T modulo π. Use Y otherwise. When K T≥1/4 simply use X. In this latter case B is bounded below by a fixed positive constant, so WA2516B and bounded loss already give the target order for every h. In the former case, for h⁶≤c₀ B with a sufficiently small absolute c₀, h≤.01, true lengths exceed .99 and AS2515B bounds the offset by T/2. Thus a fallback requires overflow or W≥c₁ K T for an absolute c₁>0 by normalization on lengths ≥1/2. Thus its probability is ≤C exp(−c₂ K² L)≤Cη² by choosing K once. Conditional on the previous records Y costs at most C B by DR2514C. The X contribution is at most C(A+h⁶). For h⁶>c₀ B it suffices to prove O(B). On selecting X with W≤1/4 both true lengths exceed or equal 1/4 and the true offset is at most K T+C W by the chord inequality. Thus the output squared error on this branch is ≤C(B+V+W²). The W>1/4 event costs O(1/M) by B's tail and bounded loss. Integrating the tail up to 1/4 also costs O(1/M)≤O(B). The fallback always costs O(B).

Consequently a cap of ceil(nη⁸ L) monitored slots suffices to achieve
    O(min(1,A+min(h⁶,B)))
simultaneously at all widths. This is a rate theorem with absolute constants, not a finite-shot confidence claim.

## MP2517D · PROVED · Information in a monitored trial
Use the equal-variance construction of WA2516D with η=ε→0, p=ε², l=K₀ ε³, K₀≥1 fixed. Narrow and wide shift separation is asymptotic to K₀³ ε¹¹/2. For an unmonitored trial WA2516E gives
    tr ρ σ⁻¹ ρ ≤ 1+C[ε⁴(pl⁴)²+ε⁸(pl³)²],
where σ denotes narrow and ρ wide. For a monitored trial we claim the bound 1+C(pl³)². In each normalized number sector let D be the signal diagonal. Before integrating the relative rotation the signal dominates .01⁸ D by the mixed input jitter. The two probes dominate (1−v)² Id/4 jointly. Thus either integrated state dominates a fixed multiple of D tensor Id/4. Every joint matrix entry before integration has a single rotation harmonic of order at most 8+1+2. The difference after integration is bounded by C pl³ times the geometric mean of its diagonal weights by WA2516D's centered Taylor argument for these finitely many harmonics. This includes signal-control correlations and the compensated signal phase shift. Summing squared entries divided by column diagonal as in WA2516E proves the claim. Multiplying independently averaged marginal likelihoods instead would be unjustified.

## MP2517E · PROVED · Necessary order along an informative sequence
Set n=floor(ε⁻³⁰). Suppose a strategy has ratio at most R to the supplied-width benchmark at every h, with R independent of ε. For the two product mixtures in D, conditional on any preselected schedule, the second moment comparison factor is bounded by
    exp(C[K₀⁸ ε² + K₀⁶ + M K₀⁶ ε²²]).
The same event comparison holds for a randomized schedule by averaging the conditional Cauchy bounds. For the event of estimating at least half the separation away from the narrow target, narrow probability is O_R(ε²) since its width is ≤K₀ ε⁴ and A is of order ε²⁴. If M≤c(K₀) ε⁻²² log(1/ε) with sufficiently small fixed c(K₀), the factor is at most a fixed constant times ε⁻¹. The wide probability then tends to zero by WA2516E. Wide risk is at least (1−o(1))K₀⁶ ε²²/16. But the wide benchmark is asymptotic to B∼ε²². Choosing K₀ sufficiently large for the proposed R contradicts the guarantee.

Thus the necessary budget on this sequence is Ω_R(nη⁸ L). C matches the order. The argument permits collective signal and monitor measurements, but does not treat outcome-dependent scheduling, repeated probes at a chosen angle, or noiseless phase reports.

## MP2517F · NO-GO · An unmatched monitor
If probes instead see an independent angle with the same fixed distribution under both testing priors, the full monitor factor is identical and cancels in D. WA2516's impossibility remains even with arbitrarily many such probes. Independent apparatus helps here only through its correlation with the actual reference path. This does not exclude monitoring a separate realization of the same unknown law when that law changes between hypotheses.

## MP2517G · NUMERICAL · Controls
[Checks](checks/control.py) test rational scale identities and the finite harmonic range. The proof supplies asymptotic constants only. No experimental timing or priority claim.
