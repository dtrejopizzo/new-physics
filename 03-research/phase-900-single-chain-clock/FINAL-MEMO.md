# CLOSED · One persistent chain and an address-speed obstruction

## Record check

[899](../phase-899-feedback-clock-loading/FINAL-MEMO.md) SFCL1–4 retain two occupations despite a measured spin history. [898](../phase-898-collective-clock-coupling/FINAL-MEMO.md) CCLC1 gives the field matrix. [897](../phase-897-slew-limited-clock-gates/FINAL-MEMO.md) supplies the diffusion model. [Search](bibliography/), [check](checks/chain.py), [receipt](experiments/chain.txt). Distances and margins chosen after design.

## SCCL1 · PROVED · Eliminate the transfer by conditional encoding

Keep the independent synchronized positive-band source, 3000 loading attempts, 1800 tokens and 97000 reading attempts of SFCL4. Use a single chain indexed by integers x from −5620 to 7420, charge (x+5620)/4. During loading store x=A and retain N=A+B as a classical variable. This is a choice of encoding from the start. Tracing B out of an existing coherent two-mode state would instead erase the off-diagonal terms.

For each N=0,...,1799 apply the following column map on 0≤x≤N with orthogonal flags + and − of charges 0 and 1/4. Incoming up and down have charges 1/4 and 0. Divide both lines by √(N+1).

    |x,up〉   → √(x+1)|x+1,+〉 − √(N−x)|x,−〉
    |x,down〉 → √(N−x+1)|x,+〉 + √x |x−1,−〉.

Omit zero terms. Each column has unit norm. The only distinct columns sharing targets are up at x and down at x+1 and their products cancel. The map preserves charge and equals CCLC1 under B=N−x. Measuring the flag updates N by ±1, preserving all magnetic coherences within that history. An unexpected failed transfer aborts to uniform reports. This is an invariant dilation of the same ideal spin experiment. Noise diagonal in x also respects the conditional representation.

Use the flagged generator of SLCG1 extended by zero outside these inputs. Its range in sites is one and the coupling graph between flagged basis states has degree at most two. All settings have norm one. Only one pulse shape of duration T is needed. The price is 1800 selectable spatial profiles, not a single translation-invariant interaction. A direct table needs at most sum_N 4(N+1)=6483600 real weight slots before exploiting square roots or omitting zeros. The profile address needs 11 classical bits, apart from counters. Require the profile change while the envelope is zero, with switching and feedback charged to idle time. This assumes access to the specified profiles. It does not synthesize their selection from end electrodes.

## SCCL2 · PROVED · Read in place

After loading, keep N classical. For each history the average fourth coherence is exactly the quantity of MTCL3 in [896](../phase-896-mixed-token-clock/FINAL-MEMO.md), since A is the spin index up to a shift. Use SFCL3's four-pointer reader directly on x, with shifts 4(j−d), j=0,...,3 and alternating d=1,2 on available shots. The guard is [−5612,7412]. The read generator has range eight and degree at most four per flagged basis state. A coherent pointer is needed: for a fixed output position several input paths must reach the same pointer basis. Measuring the input coordinate would invalidate the protocol. Guard measurement is assumed to distinguish only inside from outside.

The averaged edge walk has centered increment uniform on ±1/2 and ±3/2 in coarse units, a sum of independent fair signs weighted by 1 and 1/2. Its moment generating function is cosh(t)cosh(t/2)≤exp(5t²/8) by the power series. Stopping the compensated exponential at first crossing as in [893](../phase-893-causal-clock-harvest/FINAL-MEMO.md) CCH3 gives two-sided failure at most

    2 exp(−1400²/(2·1.25·97000)) < 0.001.

The deterministic drift is at most 1/2. Initial edge endpoints lie in [0,1800], and 4·1400.5<5612. Thus the guard margin suffices. The same L of CCLC2 holds. The persistent register has 13041 levels, with no separate quantum loading register or quotient gate. Transient flags, rail inputs, source, sinks and the classical profile table are additional resources.

## SCCL3 · CONDITIONAL · Latency and lifetime

Use the memory-only diffusion of SLCG2, lifetime T₂, gates of duration T and idle time at most bT per attempt including source, classical feedback and guard latency. Fixed loading time removes the stretch. As in SFCL4 the fourth-root moment of centered conserved charge is at most (3·1800²/4096)^(1/4)<7, and the difference to memory charge is at most 1/4 during addition. The double commutator bound is therefore below 211 per loading gate and below 196 per loading wait in units of their respective durations divided by T₂. The reading estimate of SLCG3 is unchanged since the physical energy difference of four sites is one. Thus

    score ≥ L − [1800·211+3000·196 b+(16+b)·97001/2] T/T₂.

At b=1 and T₂≥8·10^7 T the lower bound exceeds 0.482. More generally this gives a linear sufficient timing budget. All waits must fit the slot cap. In particular an on-demand packet source with slow profile switching cannot use the stated guarantee without repricing it.

## SCCL4 · NO-GO · End control cannot rapidly replace the profiles

Test only exact implementation of the above loading instrument, or uniform approximation of its upper-flag probabilities. Take N=1799 and up inputs at x=450 and 1350. The required probabilities differ by 1/2. Consider instead any unitary implementation on a site chain with internal flags, range one, and the same translated local input and final on-site flag test summed over sites. In the interaction picture suppose the generator is translation invariant throughout sites 1 through 1798, with arbitrary controls outside, and integrated norm u. No intermediate nonlocal measurement or site-dependent classical initialization is allowed.

Dyson terms through order 448 on these two inputs are exact translates, since all visited sites stay inside the common homogeneous region. Each vector remainder is bounded by sum_{k≥449} u^k/k! by ordered integration. Embed in an infinite chain for comparison by translation, extending the flag test uniformly. If u≤70, then k!≥(k/e)^k by integrating log, so each term is ≤(210/449)^k<2^−k. The two final vectors after translation differ in norm by at most twice that tail. Their flag probabilities differ by at most four times the tail, below 0.01. Thus even uniform probability error 0.24 is impossible in this regime. The addressed gate uses area π/2. This is an obstruction for a specific homogeneous replacement and a worst-case sector, not a lower bound for the ensemble score or for all local devices.

## OPEN

Locality here is distance in charge index. Physical spatial embedding, fast profile selection, shared-pointer routing, temperature, drift and priority remain unverified. No pillar closes.
