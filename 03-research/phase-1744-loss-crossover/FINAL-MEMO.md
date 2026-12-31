# CLOSED · Quadrature control after attenuation
## Record check
[Screen](bibliography/). Reopen [1743 A–C](../phase-1743-drive-energy/FINAL-MEMO.md) for one lossy delivery before use. The nonvanishing floor and varying-port stress test were added during analysis. Priority OPEN.

## LC1744A · PROVED · Sharp crossover
Use Q,P and domains, energy form and balanced-state infidelity of 1743 A. Write E=2n+1 with n the upper bound on input mean excitation. A passive attenuator of known power transmission η in (0,1] mixes Q with an independent port Qₑ. After absorbing √η into a freely chosen real strength g the angle is
    g(Q+√b W),   b=(1−η)·2 Var(Qₑ)/η,
where W is the centered port coordinate scaled to variance 1/2. Assume zero port mean, fixed law of W with a density, and no access to the discarded port. A vacuum port has b=(1−η)/η. The two quadratures commute on separate factors so this distributional model follows directly by the spectral theorem. For fixed 0<θ≤π/2 minimize l=E_state sin²(g(Q+√b W)−θ) over g and arbitrary input states independent of the port.

For every sequence b=o(E), as n tends to infinity,
    inf l ∼ θ²/(4s²),    s=E/(1+√(1+2bE)).
In particular bE→0 recovers θ²/(4n²). At bE→λ finite the ratio to that benchmark tends to (1+√(1+2λ))²/4. For bE→∞ with b=o(E) the law is θ²b/(2E), hence θ²(1−η)/(4ηn) at fixed vacuum loss. Retaining order n^(−2) requires b=O(1/n) and suffices under the stated fixed-law assumption.

For the upper bound choose a real Gaussian amplitude with momentum second moment s, position variance 1/(4s) and squared position mean E−s−1/(4s)>0 for large n. Use g equal to θ divided by this positive mean. By sin² u≤u² the risk is at most θ²(1/(4s)+b/2)/(E−s−1/(4s)). The function (1/(4p)+b/2)/(E−p) on 0<p<E has derivative with sign 2p+2bp²−E. Its minimum at s equals 1/(4s²). Since s→∞ and E−s≥E/2 the correction is relatively vanishing.

## LC1744B · PROVED · Wrapped-state converse
Consider any near-optimal sequence with l→0. Let χ=⟨exp(2igQ)⟩ and ψ(t)=E_state exp(2itW). Then
    1−2l=Re[exp(−2iθ)χψ(g√b)].
Both moduli tend to one, forcing g√b→0. Indeed a fixed density gives strict modulus below one at each nonzero argument by the equality condition in triangle inequality, continuity by domination, and decay at infinity by approximating in L¹ with finite sums of bounded interval indicators and integrating exponentials. Finite second moment gives ψ(t)=1−t²+o(t²) by differentiation twice under the integral. In particular the unperturbed input phase loss tends to zero. The modular distance argument in 1743 A implies |g|√(E−p)≥θ−o(1) for p=⟨P²⟩. Its weak commutator inequality gives 1−|χ|≥g²|χ|²/(2p). Thus
    2l ≥ (1−|χ|)+|χ|(1−|ψ|) ≥ (1−o(1))g²[1/(2p)+b].
At b=0 the second contribution is exactly zero. Minimizing as in A proves the matching lower asymptotic even for multimodal, mixed and phase-wrapped inputs. If inf l→0 then necessarily b=o(E) by the same g√b and modular bounds. This also proves necessity in the order statement of A by subsequences.

For Gaussian W, ψ(t)=exp(−t²). For l<1/2 the input-only loss is at most l, and |χ| exp(−bg²)≥1−2l. Using 1−exp(−v)≥v exp(−v) gives the finite lower bound
    l ≥ (θ−π√l/2)_+² (1−2l)² (1/(4p)+b/2)/(E−p).
This suffices even after dropping 1/(4p) for the numerical lower check.

## LC1744C · PROVED · Gaussian port floor
If b/E→c with 0<c<∞ for a Gaussian port, the limiting optimum is
    [1−max_{0≤a≤θ} exp(−ca²) cos(2(θ−a))]/2.
To prove the lower bound put a=|g|√E. For a≤θ majorize the input cosine by F(Q²/E) with F(v)=cos(2(θ−min(a√v,θ))). Indeed below the target the positive sign is at least as good as the negative since sin(2θ)sin(2a√v)≥0. Beyond the target use one. F is increasing and concave: below saturation its derivative is proportional to sin(2(θ−u))/u for u=a√v. This ratio decreases because sin(2(θ−u))+2u cos(2(θ−u)) starts nonnegative and has derivative 4u sin(2(θ−u))≥0. Extend by continuity and the zero slope at saturation, with a=0 constant. Jensen gives F(1). For a>θ the contrast is at most exp(−bθ²/E). Take the maximum and use uniform convergence on the compact interval. Conversely coherent Gaussian inputs of position mean √(E−1), variance 1/2 and g=a/√E attain every limiting contrast in the display. For b/E→∞ the limiting maximum contrast is max(0,cos(2θ)): split at any small positive a, use exponential decay above it and continuity near zero, then take either g=0 or a=θ. At any finite positive c the floor is strictly positive, since unit contrast would require a=0 and θ=0 simultaneously.

## LC1744D · NO-GO · Variance alone across changing ports
Take fixed b>0 but let the port vary with n. Choose a centered equal-width Gaussian mixture with variance n^(−4) inside each component, mass 1−n^(−3) at center zero and the rest equally split at centers ±√((1/2−n^(−4))n³), n≥2. This has variance 1/2 exactly and is a valid oscillator preparation by mixing displaced Gaussian amplitudes of finite energy at each n. For the lossless Gaussian controller of 1743 A, g²=O(1/n). The central component gives O(n^(−2)) loss by the angle second moment, and the other components together cost at most n^(−3). Thus there is no uniform fixed-variance n^(−1) converse without port regularity. The changing port consumes growing momentum energy; it is not a vacuum-loss counterexample.

## LC1744E · CONDITIONAL · Reusable meter and finite budgets
Use the full 1743 B–C assumptions after one vacuum attenuation before each block at η=.99. There is no loss between pulses. At n=26000000 choose p=50000, q²=E−p−1/(4p), positive q. Normalize the delivered quadrature by √η q. Its fractional variance is
    (1/(4p)+b/2)/q² < 10^(−10).
This is a Gaussian law, despite the delivered state generally being mixed. The cubic gain estimate uses only this law, so with the unchanged deterministic gain cap .000016, differential bath action .0005 per matched pair and residual .000001, the [exact replay](experiments/local.txt) gives the same upper risk .000025722 below 1/38875 at 100000 electronic preparations. Specifically the gain second and fourth moments are bounded by t²+v and t⁴+6t²v+3v² for t=.000016 and v=(1+t)² times the relative variance. Their geometric mean bounds the third absolute moment by 9450·10^(−18). The 1743 C derivative estimate applies on a purification including the lost port, with denominator √η q>7100 and initial delivered momentum norm √(ηp+(1−η)/2)<224. Its momentum increment bound gives less than two added mean quanta during control. The interaction-picture phase reference and pulse generation remain external.

## LC1744F · NUMERICAL · Cost and scope
[Checks](checks/local.py) reuse the thermal risk majorant, check rational minimizer identities, and certify 1950000000 initial mean drive quanta over 75 blocks. This sufficient allocation is 520 times the lossless example, not an optimal block energy ratio. At the original n=50000 a fresh one-radian gate with η=.99 has infidelity above 5·10^(−8) by B using π/2<2. That single-gate bound does not disprove block reuse at lower energy. OPEN — price leakage during the pulse train, where incoming vacuum fluctuations need not share one gain, and phase-reference stability. No universal measurement ceiling or gate closure.
