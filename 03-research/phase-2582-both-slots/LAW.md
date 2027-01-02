# Recovering the second slot without inverting the bath
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SR2581](../phase-2581-signed-risk/LAW.md), [PH2580E](../phase-2580-public-history/LAW.md), [PI2569](../phase-2569-pair-information/LAW.md). Reopen the first-slot bound by pairing equally encoded signals. The earlier signed lower bound applies even when all second slots are available.

## BS2582A · CONDITIONAL · Interface
Use SR2581 with an unknown fixed δ, cos δ≥19/20. The lower bound for the composite family follows by restriction to equality. Use 6250 independent blocks for each combination of signal versus standard and cosine versus sine analyzer. Both slots of each block have the same input angle γ=β+θ or θ and same analyzer angle α=0 or −π/2. No control requires δ. Use no frequency disclosure or path masks. Retain 128 bands, fixed delay, independent losses and the finite time gate. The comparator may use any fixed allocation covered by SR2581.

## BS2582B · PROVED · Block law
Before the delay and loss, let Π_b denote first-slot rail parity b and let N be the second A rail-one projection. The input product ρ₁⊗ρ₂ commutes with Π_b. Tracing the stored bit gives exactly

    Σ_b Π_b ρ₁ Π_b ⊗ exp(i bδN) ρ₂ exp(−i bδN).

Thus the state is separable between time slots. The negative partial transpose in PH2580E concerns the two source banks A and B, each containing both times. Entanglement across that cut does not imply temporal entanglement.

Before gating let s=.98², p=s/2 and r the one-slot detected contrast with .4s·.975≤r≤.4s by SR2581D. Write u=γ+α. Conditional on b the two signed scores are independent, with means 2b r cos u and r cos(u+bδ). Indeed the first score vanishes on even parity, and the two odd histories interfere as in HE2574B. The parity has probability one half regardless of the input angle. Thus the average score W=(Y₁+Y₂)/2 has mean Re(exp(iu) r H), H=(3+exp(iδ))/4, and

    Cov(Y₁,Y₂) = r² cos u [cos(u+δ)−cos u]/2.

Each second moment is p. The cross moment is E(Y₁Y₂)=r² cos u cos(u+δ). For the variance use instead Var W≤p/2 + r² |exp(iδ)−1|/4 from the covariance. The initial absolute covariance check gave 2180 ppm rounded up and failed the proposed 2160 ppm margin. Post-check tightening: twice the cosine product difference is cos δ−1+cos(2u+δ)−cos(2u), at most |exp(iδ)−1| since the first term is nonpositive. Thus a uniform upper bound is V=p/2+(.4s)²·.317/8. The transfer modulus satisfies |H|²=(10+6cos δ)/16≥.98125. Both unknown phases θ and arg H cancel upon differencing the two sample angles.

## BS2582C · PROVED · Ideal information and nuisance
In the absence of gate, delay and loss, the one-slot source is an orthogonal sum over (i,j) of odd equatorial qubits of radius a and total mass 1/2, plus phase-independent even data. Its angular quantum information is a²/2 by the tangent calculation of PI2569C for γ. For fixed δ the map in B on these inputs is conjugation by Σ_b Π_b tensor exp(i bδN). Its inverse exists on the joint bank. Hence unrestricted information cannot increase, and with known δ the entire statistical experiments are equivalent before detection. With unknown δ the original input still simulates the output at each fixed nuisance value, yielding the same upper bound.

This bound for β after paying θ is T a²/8 for T slots, by the direction (β speed 1, θ speed −1/2, δ speed 0). It is locally attainable at equal input weights. Resolve first parity and sign by the four-port count, then set the second quadrature using b. At the nominal angles the two conditional phase scores have information a²/2 each for their own angle (first sign informative only when odd). They are orthogonal by conditional centering. The δ score is b times the second angle score. The β score minus half the θ score is orthogonal to both θ and δ scores because signal and standard blocks have identical conditional score covariances and equal counts. Therefore the directional bound is attained. For local operation away from a known point, vanishing pilot fractions with growing counts in both quadratures identify γ from the first slots and γ+δ from second slots following odd parity. Continuity at quadrature yields the same asymptotic design information. Individual pilot estimates need no choice of a global angle lift. Using only the first slots would halve this ideal optimum. This calculation assumes lossless parity readout and adaptive access between slots, unlike the finite estimator.

## BS2582D · NUMERICAL · Fixed nonadaptive budget
Use W from B with no parity conditioning at readout. The two coordinates for each angle use disjoint independent blocks, hence transverse variance at most V/n with n=6250. Each score lies in [−1,1]. Apply PE2572C's radial bound with tolerance h=.25 and R²=(.4s·.975)²·.98125. Include all T=50000 slots in the gate union bound. The resulting joint squared chord risk for β is at most

    4V/[n(1−h)²R²] + 8 exp(−n h² R²/2) + 8Tπ²/(BH−.003)².

The [certificate](experiments/control.txt) gives less than .00216 versus greater than .01 for the PPT minimax risk. This improves the certified upper bound, without establishing the finite optimality of W. Both schedules use 100000 incident electrons in the ideal bank model.

## BS2582E · NO-GO · Misattribution and drift
At δ=0 there is no bath-induced entanglement and the same upper certificate holds. The improvement cannot establish a metrological resource from the interaction itself. If the phase is δ on signals and −δ on standards, the pooled estimator converges to β+2 arg H instead of β for sin δ nonzero in the ungated model. Resolving slots avoids this specific pooling ambiguity. The first-slot estimates remain consistent.

## BS2582F · NUMERICAL · Replay
[Control](checks/control.py) verifies the covariance polynomial coefficients and loss and risk inequalities. No physical analyzer or priority certification.
