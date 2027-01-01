# Design
Train one orientation per physical lane, validate the frozen mapping on 5000 independent uniform lane draws, then assign distinct lanes by a fresh permutation per window. Test a single batch with pooled .79/.03 envelopes against the matched visible ceiling. Optimize integer batch size and signed margin under 100000 cycles, including control cycles. Compare to fixed wiring and attack with time drift. Count every lane and pointer.
## Record check
Project and context searches for persistent differential, channel permutation and random lane found DV2205. [GS screen](bibliography/). Sampling without replacement must not assume independent assignments.
