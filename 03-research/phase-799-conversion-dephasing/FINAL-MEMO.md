# CLOSED · The time at which phase is erased matters

## Record check

[798](../phase-798-phase-randomized-memory/FINAL-MEMO.md) PRM3 sorts phase before storage. Here add noise before access and in the exposed conversion interval. Use [787](../phase-787-harmonic-information/FINAL-MEMO.md) HIN1–2, [781](../phase-781-loss-during-control/FINAL-MEMO.md) LDC1 and [794](../phase-794-finite-survivor-risk/FINAL-MEMO.md) FSR3. [Search limits](bibliography/README.md), [check](checks/dephase.py), [receipt](experiments/dephase.txt). The high-noise timing comparison and survival-dependent variance improvement were added during analysis. No priority or experimental claim.

## CDP1 · PROVED · Exact price of phase loss before access

In the four-slot pair code average the unknown common offset as in SVF2, actively for the attainable protocol and by an independent uniform prior for the converse. Suppose before access the relative off-diagonal between 0011 and 1100 acquires a stationary random phase with characteristic value v exp(iχ), independent across trials and of settings and controls. For example, independent complete rail dephasings at Poisson rate ν₀ on each of the four slots over duration τ give v=exp(−4ν₀τ), χ=0, because any hit distinguishes the words. A shared logical phase on the two packets cancels identically. This illustrates why a marginal phase lifetime alone does not determine relative visibility.

Every subsequent phase-independent channel acts linearly. The midpoint stays fixed and the two signal functionals rotate by χ and scale by v. Thus the HIN1 matrix transforms by orthogonal conjugation and multiplication by v². The best HIN2 score B becomes exactly v²B, even optimizing all allowed programs, provided no phase record or bypass precedes the noise and the HIN2 shift and model assumptions hold. This is also true at rank changes. At v=0 the averaged output is independent of the field for every strategy. The three-field argument of BAT3 then gives minimax expected squared quotient loss at least 2−2/√3. No subsequent unitary can restore that erased dependence. At v>0 the information order of HIN2 uses Nv²B, not a deterministic reduction of the number of physical attempts.

## CDP2 · PROVED · Stopped rotations with exposed dephasing

Use the LDC1 program. During the two exposed gates, each occupied slot undergoes independent rail dephasing at rate ν, in addition to the removal clocks of rate γ. A dephasing event projects onto the two rail occupations with the result discarded, equivalently a random diagonal phase. It does not remove a particle. No additional exposed dephasing acts during the subsequent storage transfer in this model.

Define C(F,t;λ) for a nondecreasing angle F starting at zero, stopped at t and bounded by π/2. Draw Poisson cuts at rate λ up to t. Split [0,t] at these cuts, writing α₁,...,α_m for the successive angle increments including the final piece. Set

    C(F,t;λ)=E[sin α₁ times product_{j=2}^m cos α_j].

The no-cut case gives sin F(t). The factors are nonnegative. If F is flat after the end of a pulse, later cuts do not change this expression. Let D,E be the flip and exchange durations, F,G their angles, and τ an independent exponential removal time. Define

    Bν = E C(F,min(τ,D);ν),
    Jν = E C(2G,min((τ−D)_+,E);2ν).

For the signed sum of the two read slots, ignoring the discarded partners, the mean after the gates is

    exp(−γ(D+E)) v exp(−2νD) Bν² Jν cos(Δ+φ+χ)

in the phase convention of LDC1. Uniform thinning afterwards replaces the first exponential by the total per-slot survival. In particular B₀,J₀ agree with LDC1.

To see this, take the cross operator between the two complementary words. During decoding a read-slot dephasing kills this term immediately, since the controls are diagonal on the read bits. Both must stay coherent until exchange, giving exp(−2νD). In a discarded partner the zero branch remains zero. The other rotates from one towards zero, with fixed phase −i. At the first rail projection only its zero component survives in the cross operator. Each further projection or final trace contributes the cosine of the next increment. A loss is a final trace. The two partner phases cancel and independent histories give Bν². During exchange, in the 01,10 plane the population difference and the transferring quadrature rotate by twice the exchange angle. A projection on either read slot deletes the quadrature and keeps the population difference. Thus the same formula holds with rate 2ν. Loss of the other read slot freezes the measured difference, with zero transferred contribution if it was lost before exchange. The measured slot must survive. The diagonal input gives zero net vote by equal populations, and the common twirl removes other coherences. This proves the formula without conditioning the reported trials on a no-error event.

## CDP3 · PROVED · Strong noise in the sequential architecture

Consider the normalized conversion factor W=exp(−2νD) Bν² Jν at ν>0, with nonnegative rate pulses starting at zero, individual peak Ω and slope bound S. Impose the preceding angle caps. Set a=min(1,Ω/ν,S/ν²). Then W≤2a³. Indeed the first increment is bounded by peak times the first waiting time and by half the slope times its square. Taking exponential moments and using sin x≤min(1,x) gives Bν≤a and Jν≤a (the exchange angle doubles while the cut rate doubles). In fact W≤a³.

For ν≥γ with at least 2/ν time available, use two consecutive triangles of length 1/ν and peak aν/4. Each area is a/8. Both satisfy the limits. For each partner, the event of no loss or cut throughout decoding has probability ≥exp(−2), and for the exchange contribution survival of the other slot through both pulses with no exchange cut has probability ≥exp(−4). Hence

    W ≥ exp(−10) sin²(a/8) sin(a/4) ≥ c a³

for a universal c>0 by the sine chord bound. This is an order match for the normalized signed response of this specific architecture. At fixed positive D its response is at most exp(−2νD). Retiming permits polynomial decay without a universal claim for other receivers or for Fisher information in all records. If complete conversion angles are required these shorter pulses need not qualify.

## CDP4 · CONDITIONAL · Finite risk with three phase-noise stages

Keep the PRM4 box, including μ in [0,.01], γ in [1,1.01], memory kicks κ≤.02, T=8, terminal dephasing and its electronics assumptions. Add χ=0, v≥.98 and ν in [0,1.1] during the trapezoid gates. The passive receiver gets the same input and may even be granted the random phase realizations after the choice of program. Each realization is passive, so the pathwise uniform survival bound p≤.045331 remains valid. Independently uniform common offsets are not revealed. Thus the passive risk still exceeds .666594.

The no-cut terms alone give Bν≥exp(−νD)B₀ and Jν≥exp(−2νE)J₀. The total new contrast multiplier is at least .98 exp(−ν(4D+2E)). Both candidate programs have the same survival s averaged over memory kicks, since the disjoint swaps and the two exposure durations coincide. PRM4 gives s≥.025247 and each path's individual survival ≤p. Conditional on kick times and phases, simultaneous survival is at most p times the mean of the first slot's conditional survival: the stored channels factor given the paths on diagonal words, and the pathwise bound applies to either bit value. Averaging removes any bit dependence in a single-slot marginal by symmetry of the independent mode phases. Thus the second moment bound improves from PRM4's worst-case replacement of both marginals by p to

    V(s)=2(s+d)+2(ps+2sd+d),   d=.002.

This sharpening matters when comparing certificates between phases. It does not imply that extra noise helps. With guaranteed good pilot amplitude G(s)=cν s, every Bernstein term in FSR3 is worst at the lower s: keep the worse gain as a fixed fraction of G(s) in the 100-interval bound. Variances divided by squared gains decrease, and each exponent proportional to s² divided by a positive affine function of s increases. Rounding cν down using the certificate's floor at the lower endpoint preserves this implication.

The deterministic check uses 20000 pilot attempts and 80000 reconstruction attempts. At ν≤.5 it gives selected risk below .483357. At ν≤1.1 the bound is .655596, still strictly below the passive lower bound. At 1.2 the sufficient bound becomes inconclusive. The same eight-bin estimator is used throughout. No physical calibration of any rate is implied. Source visibility and the common overhead of state preparation are assumed, and no uncontrolled phase diffusion during hopping between the two spaces is covered.

Next compare the timing obstruction with a concurrent conversion that might transfer the two complementary words into an informative population before the sequential decoder finishes.
