# CLOSED · Finite aperture transfer

## Record check

See [coverage](bibliography/). Reopen LC1283D by replacing its assumed distribution error with a channel and two control experiments. All claims DERIVED under the stated model.

## AT1284A · PROVED · Causal capture

Use m=4L independent chiral lines with angular frequency measured from the Fermi level and unitary Fourier convention exp(+iωt). In each line choose the normalized capture mode
g(t)=√(8/(3T)) sin²(πt/T) exp(−iω₀t) on [0,T], zero elsewhere.
Let B=[ω₀−b,ω₀+b] with ω₀>b>0. Inject arbitrary joint signal density on the m copies of f=P_B g/√p where p=‖P_B g‖²>0. Only capture has compact time support. Assume independent even gauge-invariant quasifree backgrounds on the complements with covariance the compression of Fermi occupation at temperature Θ. This replaces the signal modes, an explicit preparation assumption even at positive temperature.

In the linear Markov input model the empty capture level obeys
d' = −|h|²d/2 + h* Ψ, with h=√η g/√D and D(t)=1−η+η∫₀ᵗ |g|², 0<η<1.
Since |h|²=D'/D, integration gives d(T)=√(1−η)d(0)+√η a(g), preserving CAR. This is an assumed chiral input law, without a microscopic bandwidth derivation. For G=√(8/(3T)), q=1−η, peak coupling ≤G/√q and slew ≤G(π/T+ω₀)/√q+G³/(2q^(3/2)) by differentiation. Both endpoints have zero value and slope. These bounds can be costly near perfect transfer. Subsequent stored-mode rotations use LC1283D.

## AT1284B · PROVED · Exact record transfer

Each output is √s times its signal annihilator plus √(1−s) times an independent normalized residual, s=ηp. Residual covariance is scalar by independent identical lines. The added occupation
a=η⟨(1−P_B)g,F_Θ (1−P_B)g⟩
lies in [0,η(1−p)] at every temperature, since F_Θ is a positive contraction. Any common passive output mixer can be applied instead to the inputs and residuals, whose joint quasifree bath law is invariant under channel rotations. Consequently the full measured string equals the ideal rotated count law followed by independent bit errors
0→1 with probability a, 1→0 with probability c=1−s−a.
Indeed after tracing each even residual the local occupation effect is a+s n, its complement gives the other outcome, and products factor because every odd residual term vanishes. This argument includes non-Gaussian and paired signal inputs.

In particular the cycled contrast mean is exactly s^(2L) v/2 on the ideal source. Each pair score is the count difference, so the common offset cancels and conditional independence multiplies the factors. For any ideal string of weight w the probability of any error is 1−(1−a)^(m−w)(1−c)^w. Thus the sharp worst-input TV for each setting is max{1−(1−a)^m,1−(1−c)^m}, attained by the vacuum or full signal. These two states are invariant as densities under every passive mixer.

## AT1284C · PROVED · Positive-band certificate

The zero-extended envelope and first derivative are continuous. Parseval applied to its weak second derivative gives fourth central frequency moment 16π⁴/(3T⁴) by integrating squared cosine. Hence 1−p≤16π⁴/(3(bT)⁴). Choose ω₀T=64π, bT=32π, η=49999/50000, L=3. Both control failure probabilities are below 1/3000 by m(1−s). For example T=100 ps puts the signal in 160–480 GHz relative to the edge in cycles per second. The mathematical point does not establish attainable coupling or source purity.

## AT1284D · PROVED · Calibration and failure mode

Run 3000 independent trials per extreme control, accept only if each has at most eight wrong strings. At either failure probability ≥.01, false acceptance is below 1/400 by the exact binomial lower tail at .01 (couple Bernoulli trials with common uniforms). At the certified point rejection probability is below 1/400 by twice the ninth factorial-moment bound C(3000,9)/3000^9. See [checks](checks/local.py). With unchanged independent settings and source controls, LC1283D then uses 9200 further copy pairs. Total 15200 runs, or 30400 copy slots. For each test the probability of accepting calibration and falsely rejecting its null is ≤2/400 by splitting on whether the actual TV bound holds. At v=1 the chance calibration or either benchmark test fails is ≤3/400. These are repeated-experiment bounds, without conditioning on a rare pass.

Extreme controls alone cannot certify the channel model. An untracked input permutation swapping two lines fixes both control states while changing a localized occupation string to an orthogonal one in the direct setting, with TV one. Such coherent mismatch invalidates the transfer certificate.

## OPEN

Calibrate coherent mode mismatch and setting drift under finite coupling caps. The matched band source carries the encoded resource. No claim about generating it from interacting transport, arbitrary unknown packets, or beating matched signal-plane receivers follows.
