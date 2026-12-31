# CLOSED · Pricing missing arrivals and clock errors

## Record check

[865](../phase-865-arrival-phase-record/FINAL-MEMO.md) ARPR2–3 assume a full-line time POVM. [480](../phase-480-bounded-clock-drift/FINAL-MEMO.md) considers selection with uncertain times. Here keep all outcomes and bound the loss of a finite gate, including the information it can reveal. [Search limits](bibliography/), [exact check](checks/gate.py), [receipt](experiments/gate.txt). The pulse parameters and jitter tolerance are illustrative post-design choices. The independent erasure test was added after inspecting the threshold.

## FTNJ1 · PROVED · Uniform aperture and jitter bounds

Keep the single-electron model of ARPR1, one copy, D rails, independent normalized input energy envelope f on a band narrower than ℏΩ and squared complex loss for the unit phasor. An arrival u is accepted in a fixed interval I. A miss produces only a null record, losing the rail. On success only the wrapped clock Y=(Ωu+Z) mod 2π may be encoded into K time labels before an arbitrary label-dependent rail measurement. No unwrapped side channel. The jitter Z is independent of arrival, phase and state with unknown distribution supported in [−d,d], 0≤d≤π/2. It need not be centered. Include any classical randomization independent of the input. Let R be minimax risk over phase and jitter laws, q the probability of missing I and C=cos(π/(D+1)). Write

    R₀ = 1 − [C cos(d) sinc(π/K)]².

Then R₀−3q ≤ R ≤ R₀+q, also R≥q. These bounds apply before independent loss.

First remove the gate. X=Ωu mod 2π is uniform by spectral disjointness, so Y is uniform and independent of Z. For equiprobable endpoint jitter the conditional first moment of exp(iX) given any time label is cos(d) times the corresponding Y harmonic. ARPR2–3 give the lower bound R₀ under the uniform phase prior. For the upper bound take equal arcs with centers t, the sine input and Fourier rail output angle φ̂. Report C cos(d) sinc(π/K) exp(i(t+φ̂)). Conditional on X the rail phasor has mean C exp(i(θ−X)). Averaging over the arc and the independent jitter gives real alignment before shrinkage C sinc(π/K) E cos Z, at least the chosen shrinkage. This proves worst-case equality on the full line. For d≥π/2 the full-line value is one by the admissible ±π/2 pair.

Now extend any gated click rule unchanged to all arrivals, projecting reports into the unit disk. On the missing set its loss is at most four while a null report under the uniform prior costs at least one since its probability is phase independent. This gives the lower bound even though acceptance itself can sharpen the timing distribution. Conversely gating the full-line rule and reporting zero on misses adds at most q. No division by click probability enters.

## FTNJ2 · PROVED · Finite positive-band certificate

Choose E₀>0, W=ℏΩ/2 and f proportional to sin^10(π(E−E₀)/W) on the band and zero elsewhere. Use I=[−320/Ω,320/Ω] relative to packet center. The first nine derivatives and the function vanish at the endpoints. The tenth weak derivative is square integrable with no boundary deltas. The finite exponential expansion has even harmonics through ten, orthogonal over this band. Thus its derivative norm is bounded by (10π/W)^10 times the function norm. Fourier isometry and the twentieth moment give

    q ≤ (10πℏ/(W·320/Ω))^20 < 8·10^−15.

The measurement has finite duration. The incident packet does not have compact temporal support. In fact a compact-band Fourier amplitude extends to an entire function by differentiation under the integral and cannot vanish on an open tail unless identically zero.

At D=6144 and d=0.001 the check encloses 100000 R between 3.958229 and 3.958231 for K=293 and between 3.932206 and 3.932207 for K=294. It uses the alternating rational enclosures of ARPR3 and 1−d²/2 ≤ cos d ≤ 1−d²/2+d⁴/24. By nesting, 294 is the exact minimum for the isolated target 100000 R<3.94 with this fixed packet, gate and jitter class. The null symbol is additional. Nine fixed-length bits still suffice for the timing record including null. The factor 100000 is a scale for comparing one-copy error, not a repetition gain.

## FTNJ3 · PROVED · Independent erasure frontier

Add independent erasure probability e losing all records. Minimax risk becomes e+(1−e)R. To see this, randomize the decoder by a uniform rail phase shift before rail measurement, undoing it on reports. The rail phase group rotates the parameter without affecting the jitter law or null event, hence this averaging never increases worst risk. Replace the randomized null output by zero by convexity and rotation invariance. The same reduction applies with or without erasure, including indistinguishable null causes. For these rules the affine relation holds pointwise, hence also after minimax optimization.

With 294 labels and the above assumptions e=7·10^−8 suffices and e=8·10^−8 precludes the target. Even with unlimited timing precision and rails, e≥3.94·10^−5 precludes the strict isolated target by itself. This is a one-electron full-erasure obstruction. It does not bound a repeated-source estimator or a receiver retaining a backup.

## FTNJ4 · NO-GO · Bounded local taper versus positivity

In the auxiliary full-line chiral model of ARPR1 multiply the potential by a real cutoff in retarded time u, one on I and zero outside |u|≤321/Ω, with a linear transition. Take θ in [−π,π]. The spatially compact drive now has finite lab duration and absolute potential bounded by ℏv(D−1)‖χ‖∞(321+π). Characteristics still give the exact required multiplier on I. The full-line time measurement with a miss flag therefore reproduces the gated law exactly since the multiplier has unit modulus and no rail survives a miss.

But this compact taper cannot preserve exact positive-energy support for a populated shifted rail. The outgoing temporal amplitude minus the input is compactly supported, nonzero on a set of positive measure on I for j>0, and integrable. Its Fourier transform is entire. If both input and output had only positive energy, this entire difference would vanish on the negative half-line, a contradiction. Relative to the ideal shifted state the norm error is at most 2√q by pointwise comparison outside I, bounding negative-energy probability by 4q. A small tail is not zero. The positive-band swap of ARPR1 does meet the gate law but lacks this spatial locality. Neither result proves impossibility for all local electronic scatterers.

## OPEN

Test a local semibounded scatterer with reflected channels or explicit occupied states. Determine how repeated use and a surviving signal record alter the single-erasure floor. All gates and priority remain open.
