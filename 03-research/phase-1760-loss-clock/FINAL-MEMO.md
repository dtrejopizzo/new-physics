# CLOSED · Loss, latency and the incident resource
## Record check
[Screen](bibliography/). Reopen [1759 E](../phase-1759-axis-storage/FINAL-MEMO.md) by paying for delayed charge readout and empty slots. The 64-site angles were chosen during analysis. All traces are classical Fisher traces at the center per incident slot for the two continuous rail coordinates.

## LC1760A · CONDITIONAL · Clock pipeline
Use [1753 A–B](../phase-1753-aperture-clock/FINAL-MEMO.md) with ΩT=Kπ, K=32 and efficiency η. The negative mass a is at most
    4/[3π²K³(1−K^−2)²] =: a₀.
Indeed in unit aperture coordinates the unnormalized Fourier integral of sin(πt) is π(1+exp(−iω))/(π²−ω²). Square with factor 2/(2π) and integrate from Kπ to infinity using |1+exp(−iω)|≤2. Thus a<10^−5. The probability of one electron is q=η+(1−2η)ηa and conditional disk contraction u=η(1−a)/q. For η≥1/2, η−a≤q≤η and u≥1−a. The other sectors are parameter independent and no inter-sector coherences survive gauge invariance.

Use independent prepared rail pairs, ideal phase preservation on stored inputs, and the number-conserving generator (a₁†a₂+a₂†a₁)⊗Z_meter/2 with integrated strength h. It vanishes on vacuum and double occupancy. Hence no pre-gate charge measurement or adaptive abort is required. Read total charge and the one-charge Y basis jointly after the gate. Since no later drive acts on that input, deferring its ideal measurement commutes with all later meter operations.

In each slot of duration τ allocate [0,.40] to capture with T=.40τ, [.40,.42] to the gate, [.42,.82] to isolated sign and charge readout and the remainder to input reset. Peak and slew for the loading kernel follow 1753 B with ε=1−η. Between successive gates run [1759 E](../phase-1759-axis-storage/FINAL-MEMO.md) on the separate meter concurrently with input operations: two .05 turns and .88 coast. Start each fresh meter at the first gate. After the last gate use .40 of a slot for terminal Y measurement in parallel with the input read, conservatively modeling it as Z dephasing until projection at .82, then reset. No extra storage turn after the final gate. Assume exact projective reports, no cross-talk and reset within budget. These are finite timing allowances, not a detector engineering validation.

## LC1760B · PROVED · All charge masks
Let z=sin²h, 0<h<π/2, and w_i be the product of the x-component meter survival factors before the ith angle injection and y-component factors afterward, including its gate dephasing once. These are nonnegative, deterministic and independent of charge flags under the diagonal average in 1759 E. Conditional on m occupied one-charge positions S, the direct trace is m u²(1−z). The terminal contribution is u² z(1−z)^(m−1)(Σ_{i in S} w_i)², zero for m=0. Indeed the 1759 recursion inserts identity on misses, transports one imaginary derivative per hit, and contracts its other m−1 hit factors by cos h. Terminal y derivative is zero and its center sign fair conditional on the full history. The sector flags have zero score.

With H=1−qz and D=Σ w_i² the exact trace per slot for n≥2 is
    u²[q(1−z) + z/n {q D H^(n−1) + q²(1−z)((Σw_i)²−D) H^(n−2)}].
Expand the square and condition on one or two specified hits. Each remaining position contributes H independently. In contrast to rejecting whole blocks, this retains every partial history.

## LC1760C · PROVED · Sharp unrestricted-lifetime ceiling
For these fixed-quadrature clocks with diagonal survival factors bounded by one, even unequal predetermined angles give trace per incident slot at most
    q u²(1+1/e).
For each realized hit set drop damping after taking absolute values of contributions. Use [1758 B](../phase-1758-lifetime-threshold/FINAL-MEMO.md) on just the m hits to reduce to equal angles. For m≥2 the excess per hit in units u² is at most
    mz(1−z)^(m−1)−z ≤ (m−1)z exp(−(m−1)z) ≤ 1/e.
One hit has zero excess. Average m to obtain the bound. It is a supremum: at unit survival and fixed q>0 take z=1/(nq) for n sufficiently large. In B the diagonal contribution vanishes and the cross term tends to q/e inside the brackets by the exponential limit. Thus ideal 4/3 can be beaten in this family for some finite length and sufficiently long lifetime exactly when q u²>4/[3(1+1/e)]. Strict margins persist by continuity. At η=.8 even perfect storage cannot suffice against ideal pairs. This is a model ceiling, not universal for all measurements on a signal subspace.

For matched loaded ports even a competitor given all flags before grouping gets at most 4qu²/3: condition on flags, remove independent spectators, apply [1751 B](../phase-1751-triple-frontier/FINAL-MEMO.md) to arbitrary disjoint pairs of hits with classical adaptation, then average. The chain rule contributes u². This comparison excludes access to the discarded continuum.

## LC1760D · NUMERICAL · Finite crossing
Choose n=64, R=T₂/τ=1000, balanced storage as in 1759. For zero-based i=0,…,63 set
    w_i ≥ 1−(64/8 + 7|i−32|/8 + 1)/R.
Indeed 1759 E bounds the full schedule by the corresponding exponential without +1, and replacing the final storage by the read delay costs at most one more slot of unprotected decay. Apply exp(−x)≥1−x. The [rational replay](experiments/local.txt) uses lower bounds for q,u,w and H≥1−ηz, evaluating the off-diagonal sum as a positive polynomial.

* η=.8, z=.0185 gives trace >1.067963 against matched pairs ≤1.066667.
* η=.999, z=.0148 gives trace >1.337224 against ideal pairs at 4/3.

These apply for 1562 independent blocks in 99968 slots with a common parameter. No gain claim for finite reconstruction risk or noisy report conversion. OPEN — characterize what survives a physical measurement channel and whether another architecture breaks C. Priority and all gates remain open.

## LC1760E · PROVED · Arbitrary local report channels
Post-design extension. At zero let I indicate a hit, b its fair sign (assign zero on misses), O any noisy report of the local charge and sign, and P=E[I|O], J=E[(E[Ib|O])²]. Use the same parameter-independent channel independently at each site. Allow a separate channel for the terminal fair sign m giving output T and retention K=E[(E[m|T])²]. The sign m is independent of all ideal site reports at zero, by the equatorial recursion. All conditional expectations are at zero. Thus J≤q and K≤1 by contraction.

Differentiate the output law by summing latent scores against the conditional distribution (the latent alphabet is finite). The y score becomes uc Σ E[Ib|O_i]. The x score becomes
    u sin(h) E[m|T] Σ_i w_i P_i Π_{j≠i}(1−(1−c)P_j)
for equal angles with c=cos h≥0. By independence the exact trace per incident slot is
    u²[J c² + K z/n {D E[P²] H₂^(n−1) + ((Σw_i)²−D) E[P(1−(1−c)P)]² H₂^(n−2)}],
where H₂=E[(1−(1−c)P)²] and the second expectation in braces is squared after averaging. This permits unflagged misses and asymmetric confusion.

For fixed q>0 the sharp long-block trace supremum in the limit of perfect storage is
    u²(J+K q/e).
Indeed with z=1/(nq), n(1−c) tends to 1/(2q), hence H₂=1−1/n+O(n^−2) since P≤1. The diagonal term vanishes and the cross term reaches Kq/e. Conversely even for unequal predetermined angles the direct term is at most u²J. Conditioning on the full local data only improves the terminal term, with terminal noise still contributing factor K. For m hits the squared terminal derivative divided by u² is at most m(1−1/m)^(m−1) by [1752 B](../phase-1752-qubit-clock/FINAL-MEMO.md) (zero for no hits, one for a single hit). Dividing by n and averaging gives q/e in the limit by bounded convergence under a common iid mask sequence. This asymptotic converse does not exclude better short blocks for damaged direct reports. For example discarding all site reports gives J=0, and at q=1 one full swap of the measured X sign into terminal Y reaches K u² with n=1 and perfect storage.

## LC1760F · CONDITIONAL · Finite error allowance
For independent symmetric sign flips of probability ≤1/10000 on each hit and terminal sign, with charge flags exact, the two score components in B each retain at least (4999/5000)² of their information by E. Both D crossings persist since 1067963·4999²·3 > 3200000·5000² and 1337224·4999²·3 > 4000000·5000². This is a required performance scenario, not a measured detector error rate. OPEN — evaluate analog observations from an independently calibrated dynamical readout with backaction.
