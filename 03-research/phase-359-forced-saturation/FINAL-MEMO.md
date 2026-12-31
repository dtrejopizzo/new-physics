# CLOSED · Every indexed command must be extreme

## Record check

[358-1](../phase-358-signal-splitting/FINAL-MEMO.md) reopens with the lower likelihood tail. [Search](bibliography/). Priority OPEN. Use GCO1's classical open-loop Gaussian channel, nondegenerate white noise and finite local action set. The uniform constants below were chosen after deriving the deletion condition. Only the physical command class of CDR1 is considered. No finite knot restriction.

## FSA1 · PROVED · Deletion and the value of an extra direction

In the [DRL2](../phase-351-decision-leakage/FINAL-MEMO.md) integer units let c_t be the twelve-component payoff row for table t, including setting weights. Write h(w)=max_t c_t·w. The [check](checks/deletion.py) tests every table for every deleted index i. The maximum row sum is 174. Each index has individual maximum M_i equal to 18 or 36. Deleting i leaves maximum 174, but restricting to tables attaining M_i gives only 174−M_i after deletion. Thus no universally best choice survives both complete removal and overwhelming emphasis of that coordinate at equal weights.

Fix the old signal code. Project the centered means into their difference span, centering first by the common command midpoint response of CWN1. Their projected norms are at most R=P√D since the two positive kernels have unit mass on the half-line and the command half-width is at most P=.09. The discarded common translation carries no information. At reference observation y let w_j(y)=exp(⟨m_j,y⟩−||m_j||²/2) for these projected means. Suppose the i-th mean alone is displaced by length s>0 orthogonally to all old differences. Relative to the old observation this multiplies only w_i by L=exp(sZ−s²/2), Z independent standard normal under the reference. The common old component in that direction is subtracted first.

For any fixed y choose an old maximizing table. The conditional gain in integer units is the expectation of the nonnegative gap between h at the modified weights and the score of that fixed table there, since E L=1. For D satisfying

    174 exp(−P²D/2) > 156,

at y=0 and L=0 the unrestricted score is at least the left side while all individually maximizing tables have score ≤156. This persists for a neighborhood and sufficiently small L>0. For sufficiently large L all maximizing tables instead must attain M_i, uniformly on a smaller ball by finiteness and positivity of w_i. Both regimes have positive conditional probability. An old decision cannot optimize both. Thus every such displacement strictly increases the full decision reward, even if i was always hit. No nonsingularity of the old Gram matrix is needed.

**Uniform version.** For 0<D≤16 take ||y||≤.02. Each likelihood lies between l=1−.36·.02−.36²/2 and u=1/(1−.36·.02). At L≤1/8 the advantage over a table hitting i is at least 174l−156u−18u/8>1 (the worst case is M_i=18). At L≥32 the advantage over any missing table is at least 7l·32−174u>1, since the least individual gap is seven. The ball has probability at least 400^(−11) by placing each of at most eleven independent coordinates in [−.005,.005] where the density exceeds .3. Thus the reward gain is at least

    min{Pr(L≤1/8), Pr(L≥32)} / (16000 · 400¹¹).

The [receipt](experiments/deletion.txt) checks the rational margins. This bound certifies strictness even at small s, without suggesting experimental detectability.

## FSA2 · PROVED · All twelve commands saturate at every local maximum

Use the duration condition in FSA1, which contains the full GCO2 crossing bracket. Locality here means a neighborhood in the Lipschitz norm with the common initial value fixed. A violation of saturation means a positive-measure set off the rails with |u′|<S. By the [SPL1 construction](../phase-358-signal-splitting/FINAL-MEMO.md), integrate a bounded perturbation supported on a subset of uniform derivative slack inside an interval of uniform amplitude slack. Impose zero integral and the finitely many orthogonality constraints to the filtered old differences. An arbitrarily small nonzero such change is feasible, and injectivity gives a nonzero orthogonal output displacement. FSA1 contradicts local maximality. This proves the claim for every index, including repeated signals.

In fact every optimal decoder must miss every setting with positive probability. Otherwise keep the decoder fixed on the ambient observation. All finite-energy Gaussian shifts are equivalent, so its individual hit remains certain under any change to that command alone. All other conditional scores are unchanged. If the command were already nonsaturated this contradicts the first part. For a saturated command, mix it slightly with a strictly interior drive from the same initial value, for example u₀ exp(−t) with derivative at most .09<S and strict rail slack at positive time. The mixture is nonsaturated and arbitrarily close in Lipschitz norm. Its optimized value cannot fall by the fixed-decoder argument and cannot rise by local optimality. A sufficiently close equal-valued code is itself a local maximum, contradicting the first part. The fixed decoder can be extended from the old difference span by ignoring its complement.

## FSA3 · PROVED · Exposed code geometry and limits

A command is extreme in the convex envelope with fixed start exactly when it is saturated. The two-sided perturbation above proves one direction. Conversely, in a midpoint representation the two commands coincide on the rails, and their derivatives must agree almost everywhere off the rails because the averaged derivative is an endpoint of [−S,S]. On the rails the derivative of the difference vanishes almost everywhere by differentiability at accumulation points of its zero set. The common start and absolute continuity force equality everywhere.

By linear injectivity each distinct optimal response is therefore a vertex of the finite hull of realized responses. Every such vertex is exposed by strict separation from the convex hull of the others (use the direction from the nearest point). Hence any setting with a unique waveform is individually hit with positive probability by every optimal decoder, since along the exposing ray its likelihood dominates all others and the strict advantage persists on an open region. Combined with FSA2 its hit probability is strictly between zero and one. Repeated waveforms need not be individually exposed.

This argument supplies no bound on the number of switches. It does not exclude repeated extreme commands or imply eleven independent contrasts at an optimizer. Saturation means |u′|=.16 almost everywhere where |u|<.09, with rail plateaus allowed. It is a property of the classical leakage simulator, not of the electron wave packet.

## OPEN

Can the analytic decision gradients of the finite Gaussian model rule out accumulation of switches, or can a singular control survive despite pointwise saturation?
