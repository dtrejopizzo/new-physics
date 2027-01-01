# A conditional storage frontier
## Record check
Specialization of [SR2284C–E](LAW.md) after the algebraic analysis. Time τ is in seconds and Γ in inverse seconds. No empirical material parameters.
## SR2284I · CONDITIONAL · Common storage
Suppose one of the two measured spin components, possibly either one, is attenuated by a factor exp(−Γτ) during a common delay τ. This holds for independent Poisson sign flips of rate Γ/2 since the parity expectation is exp(−Γτ). A fixed baseline response floor a₀≤1/4 gives a=a₀ exp(−Γτ). For exact sharing, risk is bounded above by order min(1,(M a₀² exp(−2Γτ))^(−2/5)). The budget lower example of D with a timed spin baseline gain a₀ and these flips attains the order in this class. This does not assert that attenuation confined only to the unresolved spin has the same lower bound.
## SR2284J · PROVED · Scaling in that class
For fixed Γ>0 and a₀>0, with M growing, uniform consistency requires and suffices that log M−2Γτ tends to positive infinity. If τ=κ log M/Γ, the squared risk has order M^(−2(1−2κ)/5) for 0≤κ<1/2 and order one for κ≥1/2. For the broader mismatch class of A with this floor, consistency additionally requires ε/a→0. The full N^(−2/5) rate in that broader class requires and suffices that M=Ω(N), Γτ=O(1) and ε/a=O(N^(−1/5)), by C. These are ensemble rates, not a per-device coherence time estimate.
