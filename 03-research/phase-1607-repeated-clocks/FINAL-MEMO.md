# CLOSED · Repetition changes the order of dephasing loss
## Record check
[Screen](bibliography/). Reopen [1606 B,D](../phase-1606-binary-dephasing/FINAL-MEMO.md). [534](../phase-534-paired-circle-median/FINAL-MEMO.md) uses circular aggregation with a different harmonic hypothesis. Here derive tails from the physical bit channels. Five words, control grid and finite thresholds are post-design. Priority OPEN.

## RC1607A · PROVED · Multiplicity converse
Each completed dyadic interrogation of weight w=2^i is a qubit phase rotation by wφ followed by dephasing of visibility exp(−γw). There is no access inside that channel. Allow at most K copies per weight and at most B elementary phase uses, independent noise, arbitrary ancillas and adaptive processing between channels. For a fixed list the worst squared chord risk is bounded below by a positive absolute constant times

    1 / min(B, 2K/γ)²

when the denominator base is at least one. Indeed each channel mixes a clean rotation with complete dephasing, clean probability exp(−γw). For two phases δ apart the output trace distance (half norm) changes by at most wδ exp(−γw) even with an ancilla, by the unitary operator norm difference and the phase independence of complete dephasing. Telescope using contractivity. Equivalently, for classical adaptive schedules track the distance between the direct sums over histories, charging each new channel bound weighted by its history probability under the first phase. Every path has total debit at most δ min(B,2K/γ), since w exp(−γw) ≤ 2∫_{w/2}^w exp(−γx)dx. At δ equal to half the reciprocal of the base the equal-prior testing error is at least 1/4 by total variation. Nearest-phase decoding errs only at chord distance at least sin(δ/2)≥δ/π. This proves the claim. Heralded, phase-independent failed restarts giving no information do not improve this lower bound on successful channels.

## RC1607B · PROVED · Five words suffice with one live qubit
Let D=2^m. Use the uniform word D^(−1/2) Σ |j⟩, a product of plus bits. Apply the shifted Fourier readout of 1606 C with uniform grid offset. Each bit can be prepared, interrogated, measured and discarded before the next. Only one dual-rail qubit is live in the reference and there is no persistent quantum memory between bits. The electron signal receiver remains separate. Let X be the wrapped error. Fourier integration gives, for 1≤h<D,

    E cos(hX) = D^−1 Σ_{j=0}^{D−1−h} exp(−γ (j XOR (j+h))).

For bit i a change crosses a multiple of 2^i, so at most min(D,Dh/2^i) starts change it. Thus the harmonic deficit is at most h/D+γ Σ_i min(2^i,h), also valid for h=D by the boundary term. This upper envelope increases with h.

For l=1,…,m use t_l=π2^l/D and H=2D/2^l. At |X|≥t_l the absolute average of exp(ihX) for h=1,…,H is at most 1/(H sin(t_l/2))≤1/2. Consequently

    q_l=Pr(|X|≥t_l) ≤ 2[H/D+γ H l] ≤ 4(1+l)/2^l

when γD≤1, using Σ min(2^i,H)≤Hl. Take five independent reports. Choose the midpoint of a shortest circular arc covering three, ties fixed. If three reports are within t of truth, that arc has length at most 2t and includes at least one such report. Its midpoint is within 2t. Hence the output tail at 2t_l is at most 10 q_l³ by union bound. Squared chord loss is bounded by squared angular error, whose expectation is at most

    (2t_1)² + Σ_{l=1}^{m−1} (2t_{l+1})² 10 q_l³ = O(D^−2),

since Σ(1+l)³/2^l converges. This is uniform in phase. The digital version below can use O(log D) random offset bits to keep discretization of order D^−2.

Choose the largest power D≤min(1/γ,1+B/5). Five words cost 5(D−1) traversals and O(log D) additional control layers. For fixed K≥5, large B and weak noise, A and B therefore give the optimal order Θ(max(B^−2,γ²)) under a traversal cap, conditional on completed interrogations. Even with B proportional to 1/γ, a single binary word of any length costs order at least γ log₂(1/γ) by 1606 B. This does not assert five is minimal. With fixed loss per step the completion cost can grow exponentially in D. The order statement is not for that wall-clock budget.

## RC1607C · NUMERICAL · Finite detector comparison
Use r=exp(−γ)=.999, D=512. Under continuous shift the exact one-word tail at t=kπ/4096 is

    1−k/4096−(2/π) Σ_{h=1}^{511} E cos(hX) sin(ht)/h

by integrating the finite Fourier density. For the five-report midpoint use the binomial probability of at least three outliers. Sum the increments of min(4,4t²) on the grid using the preceding grid point's upper tail (one at zero). This bounds the expected squared chord because chord squared is at most min(4,angle²).

[Arithmetic](checks/local.py) uses Machin's identity π/4=4 atan(1/5)−atan(1/239) (double the tangent twice to obtain 120/119, subtract the last angle to get tangent one in the first quadrant), alternating remainders, and units 10^−15. Reduce sines by exact symmetries. The argument error is below three units. At the rounded argument, recursively flooring odd powers after multiplying by its square loses at most (3^j−1)/2 units in power 2j+1 since the square is below three. Divide by factorials, add thirteen rounding units and one for the degree-25 Taylor remainder (degree 26 has zero coefficient). The script bounds the factorial sum. Each harmonic loses at most two units from powers and averaging. Thus 100 units per summand more than covers the signed sum including division floors. Choose the denominator endpoint according to sign.

Use 32 independent offset bits per word, i.e. Q=D·2^32 grid points total. With continuous output density f equal to a mixture of squared normalized Fourier amplitudes, ∫|f′|≤2D by Cauchy–Schwarz and Parseval. The digitally shifted law samples f with weights 2π/Q. Its total variation from left-cell rounding of the continuous law is ≤2πD/Q by integrating variation on each cell. The five-word discrepancy must be charged five times. On successful coupling, all angles move at most 2π/Q. Apply the same three-good argument at radius t+2π/Q rather than assuming continuity of the selected midpoint. Equivalently use twice the third-smallest absolute error as the angular envelope. The function min(4,u²) is 4-Lipschitz on nonnegative u, giving an added 16π/Q. The certificate below charges both terms.

## RC1607D · PROVED · Any single-word obstruction
For any binary length in 1606 A cut the path at multiples of 4096. Every deleted edge has weight ≤r^8191 and deleted edges are disjoint. In 2I−2W their joint perturbation norm is therefore ≤r^8191. Every remaining block is a copy or principal section of the initial 4096 path by binary alignment. [Directed pivots](checks/local.py) upper round each power by iterated multiplication in units of 10^−18 then lower round each Schur pivot as in 1606 E. Positivity after subtraction certifies a uniform chord floor .012277 including the cut debit. This applies even with ideal storage, unlimited length and arbitrary final measurement on one binary register with independent phase noise. The constant-source orbit in 1606 D transfers the same lower bound to total disk risk with one such independent reference. It excludes additional phase standards.

## RC1607E · NUMERICAL · Filled signal and failure modes
Maintain [1605](../phase-1605-phase-clock/FINAL-MEMO.md) signal parameters and symmetric one-percent label faults. Charge 550 slots per attempt as in 1606 D with independent aggregate survival .999 per slot and no information on failure. Stop at five successes or 32 attempts, so at most 17600 slots are spent. Fewer than five successes give zero disk estimate. For phase alone use an arbitrary estimate on failure. With s=.999^550, attempt i is the fifth success with probability binom(i−1,4)s^5(1−s)^(i−5). Use those weights in the reciprocal remaining signal count of 1605 C, and the binomial failure tail. The successful error law is symmetric after randomizing by independent reflection of the phase readout protocol if desired. The rotation bias formula needs only chord loss.

[Results](experiments/local.txt) give unconditional clock loss below .000458 and total disk risk below .011234 in 100000 slots, against the one-word .012277 floor. This is a reference comparison. It does not beat the .01006 oracle separable lower certificate of 1604. Under a common unobserved random offset uniform on the circle across all five probes, their joint law is independent of the target phase by translation, so repetition cannot substitute for independent phase exposure. Next resolve the cost of lost long interrogations by retrying individual bits under the same survival model. All gates and priority OPEN.
