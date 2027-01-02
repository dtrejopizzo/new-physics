# When a monitor sees a different field
## Record check
[Design](DESIGN.md), [screen](bibliography/), [EM2518](../phase-2518-electronic-monitor/LAW.md), [DR2514](../phase-2514-drifting-reference/LAW.md), [WA2516](../phase-2516-width-adaptation/LAW.md).

## MM2519A · CONDITIONAL · Model
Keep EM2518's resources, visibility floor and independence assumptions. All four probes see the same doubled angle τ'_i=τ_i+δ+e_i modulo 2π, with arbitrary fixed δ and |e_i|≤r chosen before current private coins. For voltage profiles this holds if twice the integrated difference of angular frequencies differs from a constant by at most r. This is a bound on phase in radians, not a bandwidth. Use squared arc loss for μ modulo π, unknown signal arc half-width h, A=1/(nη⁶), B=1/(nη⁸), b=B^(1/6). Compare to R=min(1,A+min(h⁶,B)), the no-monitor supplied-width rate. No assumption of independent errors across trials.

## MM2519B · PROVED · Transfer
On the synchronized segment write u_k=mean exp(ikτ), d=1−|u₁| and β=arg u₁−arg u₂/2 modulo π. Primes refer to probe angles. For d,r sufficiently small,
    dist(β,β') ≤ C r(d+r²).
Remove δ by translation invariance. Along τ+t e for 0≤t≤1 let x be the angles centered at their instantaneous first argument and D their dispersion. Since D minimizes mean squared chord distance to a unit constant divided by two, comparison with the initial center gives D≤2d+r². Then mean exp(ix)=1−D and w=mean exp(2ix) satisfies |w−1|≤4D by expanding around exp(ix)=1. Both arguments lift continuously. Differentiating the original uncentered moments gives
    β̇=mean e Re[exp(ix)/(1−D) − exp(2ix)/w].
Replacing denominators by one costs O(rD). The remaining real difference has absolute value ≤5(1−cos x). Integration proves the claim, including paths with rare angular outliers.

## MM2519C · PROVED · Selection
Fix any finite H and assume r≤Hb. Constants may depend on H and the visibility floor. For η≥1/2 use the internal estimator. For B bounded below by a fixed small constant use the cross estimator by WA2516B. Otherwise use DR2514B's three segments and its estimate d_hat with E(d_hat−d)²≤CA. On segment two use EM2518B–C's capped monitor with M=ceil((1+log(1/η))/B), selection probability M/(2m) for segment length m. This is feasible since m≥n/4 and η⁸(1+log(1/η))≤.007. Use its length and angle gates with threshold K√B and additionally require d_hat≤2b². On any rejection or overflow use the fresh final internal estimate.

If h≤b then d≤h²/2. Failure of the extra gate costs probability O(A/b⁴)=O(η² b²). Probe support lies in a translated arc of half-width ≤(1+H)b. By AS2515B its bias is O_H(b³), and lengths exceed .99 for sufficiently small B. Choose K large enough to dominate twice that bias coefficient and enforce EM2518C's O(η²) failure probability. Conditional fallback risk is O(B), hence its contribution is O(A). Unselected cross risk before gating is O(A+h⁶) by WA2516B, which bounds its contribution on selection as well.

For h>b the fallback costs O(B). On acceptance E[d² 1_accept]≤8b⁴+O(A). Thus d above any fixed small threshold costs O(A) in probability by the estimation error bound and the gate for sufficiently small B. Otherwise cross directions have lengths bounded below, so squared error relative to μ+β is bounded by C times DR2514B's squared complex errors with expectation O(A). Transfer costs O_H(b²(b⁴+A)+b⁶)=O_H(B) in squared loss on acceptance. The accepted probe bias costs O(B+1/M) by EM2518C's angle concentration around the probe moments, including bad tails. Adding via the squared triangle inequality gives risk O(R) uniformly. At most 4M additional electrons are required. No simultaneous access to past voltages is used.

## MM2519D · PROVED · Necessity on a low-survival sequence
Let η→0, n=floor(η⁻³⁰), r/b→∞. Put K=min(r/(3b),η^(−1/3)), l=Kb, J=√(c log K), p=J/K³ for fixed sufficiently small c>0. Eventually K diverges and p<1/4. Use WA2516D's two laws and signal compensation. Since the aligning rotation is O(pl³), both supports lie inside [−2l,2l]. Choose τ'=0 always, possible even with δ=0. All probe states are then fixed and independent of the signal. Even arbitrary collective readout gains no information from them since adjoining a fixed state induces a POVM on the original input.

The separation |β| is asymptotic to pl³/2=J√B/2: AS2515B's O(l⁵) remainder is negligible since l²/p=K⁵b²/J→0. By WA2516D–E the n-copy comparison factor is at most
    exp(C n [η⁴(pl⁴)²+η⁸(pl³)²]) = exp(C J²[1+l²/η⁴]) ≤ K
for c sufficiently small since l=O(η^(10/3)). Narrow benchmark divided by B is at most η²+J³/K³ by its support radius l√(p(1−p)). Wide benchmark is at most 2B. If worst ratio is below J², probability under the narrow law of error ≥|β|/2 is O(η²+J³/K³). Under the wide law the same event (distance from zero at least |β|/2) has probability bounded by the square root of K times that bound, tending to zero. Wide risk is therefore Ω(J²B), giving ratio Ω(log K) in either case. This is a uniform adaptation obstruction, not impossibility for every individual waveform.

## MM2519E · NO-GO · Scope
A phase tolerance tending to zero alone does not suffice. Along this sequence the constant-factor threshold is order b. This does not identify a physical transfer function, price independent offsets varying separately on four paths, or yield a finite-device specification.

## MM2519F · NUMERICAL · Controls
[Exact controls](checks/control.py) check chord estimates and scale identities on a rational grid. No numerical optimization or empirical data. Priority open.
