# CLOSED · Latency and imperfect charge tags
## Record check
[Coverage](bibliography/). Reopen [1695 E](../phase-1695-capacitive-score/FINAL-MEMO.md) with an additional measured pair and classical control. The weak Ramsey interpretation and timing examples were added after deriving the optimum. Priority OPEN.

## PF1696A · PROVED · Exact record with a paid meter
Use the ideal half-power Bell load and symbols of 1695 A. Add one freshly loaded dual-rail electron D, distinct from the phase memory m. Prepare +X from rail zero by a π/4 Y rotation. Apply two repulsive π contacts, D1 with S0 and D1 with S1. Undo the preparation and count D. The conditional amplitude of tag j on charge N is (1+(−1)^(N+j))/2, hence its instrument projects onto parity and preserves all within-sector coherences. The accessible input is already charge block diagonal. The projection can therefore precede the controlled score without changing its final joint record, as the true charge will be read anyway.

For odd charge apply C_S(4θ/5) and C_E(−θ/5) of 1695 C. For even charge apply only C_E(−θ). Measure Y on the occupied qubits as in 1695 and use the true final charge. This implements exactly the same operation conditional on every original record after the redundant tag is ignored. It spends one additional electron and one binary meter reading per tagged arrival, plus feedforward. It does not reduce total readings if that meter is priced like the scarce memory output.

## PF1696B · PROVED · Sharp noisy linear score
Assume perfect parity projection followed by an independent classical flip of known probability ε∈[0,1/2]. The same model follows from phase damping of D during the diagonal contacts with visibility 1−2ε, since the input is sector diagonal. Exclude orbital leakage or disturbance within a sector. Let j be the reported tag. Set u=P(j|odd), v=P(j|even), so the two pairs are (1−ε,ε) and (ε,1−ε). Consider a memory generator G_j=a_j X_S−b_j X_E, with one common scale chosen after both coefficients are fixed. Optimize the squared central x slope of the unconditional mean divided by central variance, using the tag for control. This does not optimize over arbitrary joint decoders.

Each tag contributes to the slope and variance respectively
    S_j = u a_j/2 + (v−u)b_j/4,
    V_j = u(3a_j²−4a_j b_j+3b_j²)/4 + v b_j²/4.
Indeed the odd-sector center has weight 3/4, X_S X_E moment 1/2 by the Bell weights, and both squared Pauli moments 3/4. The flags weigh 1/4 and X_S vanishes there. Contracting with the exact 1695 score gives the slopes. Means at center vanish separately. Thus the optimal coefficients are the orthogonal projection of the exact score in this second-moment metric: solve
    u(3a−2b)=2u,   −2ua+(3u+v)b=v−u.
This gives b=(u+3v)/(5u+3v), a=2(1+b)/3 when u>0 and a=0 otherwise. For this choice S_j=V_j. By Cauchy in the summed metric all maximizing vectors are common nonzero multiples modulo null components. Substitution yields
    H_tag = max (Σ S_j)²/(Σ V_j)
          = 3/5 − (4/5) ε(1−ε)[1/(5−2ε)+1/(3+2ε)].
At ε=1/2 both tags give the same generator and H_tag=1/2, so the meter can be omitted at that endpoint. Any ε>0 loses sensitivity relative to an ideal tag.

## PF1696C · CONDITIONAL · Operational meaning
Take k iid ideal loaded copies at the Bloch center with no memory noise or hidden spin gap, equal path preparation and controlled rotations ±zG_j/2. Ignore all departing data for the memory statistic and read its sine quadrature. With S=Σ S_j and V=Σ V_j>0 the one-copy coherence at center is real by simultaneous Z conjugation, c=1−Vz²/2+O(z⁴), with imaginary x derivative Sz+O(z³) up to sign. Remainders are bounded by the exponential series for fixed bounded generators. Therefore at z=b₀/√k the binary memory Fisher information per copy tends to b₀²S² exp(−Vb₀²), since its centered sign mean is zero and its slope is k c^(k−1) times the imaginary derivative. Maximizing gives b₀²=1/V and H_tag/exp(1) under B. The coefficient scale is compensated by the angle.

Concurrently the true-charge departing Y score retains asymptotic directional information 3/5 per copy in its sample mean. Conditional on either memory path its mean at center vanishes: the one-body rotations act separately on S and E, whose center marginals within each charge are unpolarized when occupied as qubits. The path mixture thus has no inter-copy covariance at center. Its variance and y slope approach 3/5 by continuity as z→0. The classical score inequality gives the lower bound for this statistic. Together the two diagonal Fisher contributions give an attainable trace lower bound 3/5+H_tag/exp(1) per copy by marginalization. No claim about finite-sample risk or the noisy lifetime law is inferred. In particular fixed dephasing per wait cannot be ignored in the k→∞ limit.

## PF1696D · CONDITIONAL · Clock comparison
Use the serial envelope d and overhead τ₀ of 1695. Let λ≥0 include all additional meter loading, sensing, feedback, settling and any required waiting outside the explicit pulses. Assume exact, isolated, addressable pulses and two repulsive contacts per controlled term. With r=d_r(π/4), |θ|≤a₀, pad to the slower tag:
    τ_tag = τ₀+λ+3d_c(π)+2r
            + max_j [ (3+3·1_{a_j≠0})r + 2d_c(2a₀ a_j)+2d_c(2a₀ b_j) ].
The three π phases include the original bath clock reservation and two meter contacts. The two r terms prepare and analyze D. Each controlled target uses two rotations and one departing basis rotation. If a=0 at the ideal even tag the S output has no single electron, so only its charge must be counted. For noisy tags a is positive on both branches, so Y analysis is always provided. The coefficients use B's normalization. Timing uses the same nominal angle range, not an optimization of scale at fixed Fisher information. The external bath reservation is retained for comparison with the 1695 circuit, while C separately studies coherent statistical performance.

## PF1696E · NUMERICAL · Synthetic design
With the identical 1695 E limits the ideal clock excluding λ lies in [251.084410,251.084422] ps. It beats the earlier serial clock if λ<87.148322 ps and loses if λ>87.148348 ps. At ε=.01, the retuned clock excluding λ lies in [273.784950,273.784962] ps with guaranteed saving below 64.447782 ps of extra latency. Here H_tag=7467/12533 versus 1369/2350 from blindly using A's tag choices with true final Y analysis. [Exact checks](experiments/local.txt) use rational moments and integer square-root bounds. These budgets do not establish that such a sensor exists. Next test whether late charge information can remove the feedback latency without spending an extra electron per use. Priority and all gates OPEN.
