# Source-assisted calibration without channel inversion
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [CA2449](../phase-2449-channel-calibration/LAW.md) with no independently prepared control test states. Keep [WT2447](../phase-2447-weighted-transfer/LAW.md) notation.

## SC2450A · CONDITIONAL · One preliminary decision
Keep CA2449A except that each preliminary trial uses just orbital zero of one source copy, vacuum ports, the usual fresh plus control and gate, passive rotations, counts and trusted output Pauli readout. Charge a full pair. Allow the subsequent fixed schedule to depend on this block and the separate M matched visibility pilots only. This is restricted feedback. Assume stationary independent copies and channel, known angle, lossless counts and trusted passive optics. Set H=N^(1/(4s+2)), τ=H^(−2s), p=occupation probability of orbital zero.

## SC2450B · PROVED · Conditional probe
Split the orbital equally into one right and one left port. Count after a passive rotation in these two ports. The total is Bernoulli p by number conservation. Conditional on one count, before the channel the path-control vector is
    (|R⟩q₀+|L⟩q₁)/√2,    q_l=(|0⟩+exp(i lθ)|1⟩)/√2.
Indeed tracing all other modes gives a diagonal single-mode state by parity and the occupied sector is one-dimensional. Output path X,Y,Z are accessible by two-mode rotations. Joint Pauli tomography on the path and output qubit therefore determines all four blocks Λ(q_i q_j*)/2 for i,j=0,1. Vacuum outcomes contribute to the budget.

## SC2450C · PROVED · Uniform transport to the experiment
Write z=exp(iθ). Two left slots permit only l=0,1,2 and
    q₂=(1+z)q₁−zq₀.
For two channels whose conditional probe density matrices differ in trace norm by r, every block Λ(q_l q_k*) differs in trace norm by at most 18r, since taking a block contracts trace norm and each coefficient sum is at most three. For any electronic pure input decompose it into orthogonal left-number components ψ_l after loading. Its joint output difference is the sum of |ψ_l⟩⟨ψ_k| tensor those block differences. Its trace norm is ≤54r since (Σ‖ψ_l‖)²≤3. Hence all pulled electronic effects differ in operator norm by ≤54r, simultaneously. No division by sin(θ/2) occurs. At θ=0 even distinct channels agreeing only on the plus state suffice.

## SC2450D · PROVED · Charged sampling
Take nine path and output axis pairs with n₀=ceil(C H^(2+2s) log(2H)) trials each. Use zero if 9n₀>N/2, a bounded initial range for fixed s. Use the calibrated branch only if every group has at least n₀τ/2 occupied trials. For p≥τ the probability of rejection is ≤36/(n₀τ) by count variance and a union bound, hence O(τ). For p<τ either decision is safe as shown below.

Conditional on all hit indicators, each accepted group supplies independent bounded signs for joint and marginal Pauli means. Use one available group per coordinate. Fit the closest physical conditional probe state in Euclidean Pauli coordinates, varying the channel as in CA2449B. If the maximum error of the 15 raw means is t, the fitted coordinate error norm is ≤2√15 t. Pauli orthogonality and trace norm ≤2 times Frobenius norm give r≤2√15 t. For k hits the two-sided mean tail is ≤2 exp(−kt²/2): the log moment generating function of a centered sign has second derivative equal to tilted variance ≤1, then optimize the exponential bound. Thus t≤1/(10800√15 H) except with probability O(τ) for sufficiently large absolute C, by summing 15 tails. The induced effect error Δ is then ≤1/(100H).

## SC2450E · PROVED · Weak-source and bias controls
On rejection discard all star coefficients. Their squared mass is ≤p since each vacuum-to-pair minor gives |x_0j|²≤Pr(vacuum) Pr(pair 0,j) and the pair events are disjoint under the cap. The clique alone attains O(U) by the B-block neutral and exchange fits of AP2423E with FM2424E cutoffs: retain the same leading R lines, fit its single projected diagonal by fresh within-block exchange, and use the pilot division of RD2417C. No interblock phase is needed. Thus rejection costs O(U+τ) in expectation including mistaken rejection.

On acceptance apply CA2449C–E using the fitted channel. The only required calibration input is the electronic effect bound in C. To handle bias even for s>1/4, retain the star norm factor. The projected cross entry before visibility division has bias at most v√p √H Δ by the star mass bound and unit clique norm. Conditional on hit indicators with minimum group count k, expected Δ is ≤C'/√k by the 15 variance bounds and C. If p≥τ, except with probability ≤36/(n₀p), every group has ≥n₀p/2 hits. If p<τ acceptance already supplies k≥n₀τ/2. Therefore outside events costing O(τ) by unit-ball clipping, the expected bias contribution after division is at most
    C' √(H/n₀) ≤ C' H^(−1/2−s) ≤ C' τ.
Here the visibility pilot failure and rescaling costs remain O(1/(Mb²)) as in CA2449E. The argument bounds the expectation with success indicators, without conditioning on small tomography errors.

## SC2450F · PROVED · Matching order
The risk order is min(1,U+d^(−2s)) with the same true-channel root as WT2447A. The upper bound follows from E and CA2449D since τ is in U. The preliminary cost O(N^((1+s)/(1+2s)) log(2N)) is sublinear for fixed s>0. For the converse grant the channel. The preliminary block depends on the source only through p. In RF2421B and HS2422A this is 1/2 independently of hidden signs and support. In SN2425C it is 1/8+1/4 from the distinguished single and star block regardless of both directions and relative sign. RD2417E has identical delivered signal laws across alternatives. Thus in each lower experiment the preliminary block can be simulated by independent randomness common to its alternatives before choosing the schedule. WT2447C and its U lower bounds survive. The conclusion does not remove matched visibility pilots, certify untrusted qubit readout or establish a minimal calibration cost.

## SC2450G · NUMERICAL · Controls
[Grid](checks/control.py) checks the recurrence on rational unit phases, hard-family occupations and powers. No device measurements.
