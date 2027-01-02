# A finite accessible algebra above an occupied sea
## Record check
[Design](DESIGN.md), [screen](bibliography/), [CB](../phase-2338-causal-band/LAW.md), [PB](../phase-2337-positive-band/LAW.md), [SS](../phase-2336-single-stream/LAW.md). Project, context and routes searched for occupied auxiliaries, finite rank sea, prolate and guard intervals. [1827](../phase-1827-asymmetric-pooling/WARM-PORTS.md) concerns equilibrium invariance. Here change the measured algebra, bypassing the mixer. Thresholds, guard and thermal constants are post-design.

## OA2339A · CONDITIONAL · Resource accounting
Use PB's six-group projected source on [W,3W] with W≥10^6. On each of twelve rails the complementary frequencies have independent gauge-invariant quasifree occupation n(ξ)=1/(1+exp(ξ/τ)), τ=k_B Θ T/ℏ in [0,1], with the sharp step at zero temperature. Optionally set occupation below −L to zero for finite L≥0. This cuts occupation only, not the CAR. The band is reserved for the source, not jointly thermalized. Any auxiliary lines remain disconnected. Allow a trusted joint measurement within each station at the end of a unit aperture. This prices algebra dimension in one-particle modes, not a physical implementation of mode sorting.

## OA2339B · NO-GO · Total counts
With infinite depth, even one aperture rail has arbitrarily many almost surely occupied modes in the following sense. Take any M orthonormal window functions, translate their spectra together toward minus infinity. Each occupation tends to one by dominated convergence on the thermal complement and positivity on the independent source band. The commuting occupation tests are therefore all positive with probability tending to one by a union bound. Any total count dominating every finite subcount must exceed every finite threshold almost surely. The same holds after stationary passive mixing when every port tends to full occupation at negative infinity (finite port count, common independent thermal tail). For an increasing complete basis exhaustion, any fixed translated finite family can be approximated by orthonormal vectors in the exhaustion via projection and Gram normalization, with norm convergence of CAR tests. Thus the probability of exactly one tends to zero. At finite depth the background expected number per rail is at most (L+τ)/(2π) by Fourier integration; the argument fails there.

## OA2339C · PROVED · Guarded subspace
Use CB2338B's H with scale W/8 instead of W/4 and D=16m/W, retaining ε=4·4^(−m). It is ≥1−ε on the signal band and ∫_{ξ<W/4} H²≤3Wε by the same tail estimate. Write H also for the self-adjoint Fourier multiplier. Let J restrict to [D,1−D] by zero extension and A=H J H. Its range is supported in [0,1] by the compact impulse support. It is a positive contraction of trace ≤3W/(2π) since JH is Hilbert–Schmidt with squared norm (1−2D)∫H²/(2π). Take P the spectral projection of A on [1/2,1]. Then P≤2A and rank P≤3W/π<W per rail. This construction uses no live noncausal filter: P defines window functions measured after collection.

The background mean on all retained modes is
    μ=12 Tr(P n_out) ≤ 12·2·3W/(2π) (ε+exp(−W/4)) ≤24W(ε+exp(−W/4)),
where n_out vanishes in the source band. Indeed take the squared Hilbert–Schmidt norm of JH√n_out and split at W/4. This bound is uniform in depth.

## OA2339D · PROVED · Signal retention
Let F be any ideal modulated CP orbital and p its normalized PB projection. Then ||p−F||≤9/W by PB2337B's single-orbital overlap. The discarded ideal edge norm ||(1−J)F||≤4D^(3/2) by integrating 2π² times squared endpoint distance at each edge. Hence
    ||(1−A)p|| ≤ 2ε + 9/W + 4D^(3/2)
by expanding p−HJHp=(p−Hp)+H(p−Jp)+HJ(p−Hp). Spectral calculus gives ||(1−P)p||≤2||(1−A)p||. For W≥10^6, m≤81(W/10^6)^(1/3): the upper envelope 4 log₂W+1 starts below 81 and its derivative in log W is <8 versus ≥27 for the right side. Thus D^(3/2)≤47/W, and ||(1−P)p||≤400/W.

## OA2339E · PROVED · One record
Rotate X/Y on identical P spaces. At station one test exactly one particle on the two retained rails and use the compressed time and sign PVM on that sector (a POVM integrating to identity there), zero otherwise. At each other station measure the difference on the normalized projection of the ideal matched F; this is nonzero by D. All are finite CAR effects. SS's Gaussian proof still holds: after ignoring time the first sign is diagonal in a rotated occupation basis. For a time weight diagonalize the compressed weighted sign instead. Keep SS local settings and losses. For comparison with PB use the same classical channel on complete time and sign records and replace all incomplete records by zero.

First remove the background. The variation cost of adding it back is ≤4μ by CB2338D with Q the twelve retained spaces. For fractional occupations compress n_out to the finite span of the out-of-band parts of all measured modes, diagonalize and mix independent occupation patterns there. These suffice because the measured fields use only that span and the source band. Average the insertion bound, obtaining exactly the trace weight above.

Compare the background-free source with normalized P projections of all its orbitals. Each orbital changes by ≤√2·400/W. The two sign branches occupy orthogonal rail sectors, so telescoping six normalized tensor factors within each branch bounds the purification distance by 6√2·400/W. For this projected state the first time POVM has exactly the full-window time law on its wavefunctions, and the last five stations have perfect matches. Compare with the ideal CP law by using full time measurement at station one and abstract rail signs at the other five (their common temporal factors cancel). Only the first orbital matters, changing by ≤(400√2+9)/W. Consequently the root probability distance to CP is at most
    √(8μ)+(7·400√2+9)/W ≤ 4000/W.
Here exp(−W/4)≤8! (4/W)^8 by the exponential series, giving √(8μ)≤1/W. All bounds are per shot and do not assume that one can identify a background click.

## OA2339F · PROVED · Transfer and cost
PB2337D gives the same optimal risk order N^(−2/3) for W=max(10^6,N^(1/3)), with its perturbation replaced by 4000/W. PB's collective lower bounds survive since the independent complement is parameter free. At W≥10^6 the nearest directional score mean is at least
    (3/8)(.7(1−(22/112)²/2)−5/24)−4·4000/W > 1/8+.038.
Thus the same 40000 shots have false rejection ≤16 exp(−12.5) and miss ≤exp(−40000·.038²/8) by SS. These are witness probabilities, not a small finite estimation error guarantee. At the sufficient width 10^6 the first station alone has a bound of two million retained modes. This can dominate implementation cost. The last five need only their matched modes. No necessity of linear rank is claimed.

## OA2339G · NUMERICAL · Limits
[Checks](checks/control.py) bound the constants rationally. The ideal band preparation, trusted aperture POVM and coarse rank budget remain physical gaps. Priority and independent proof review open.
