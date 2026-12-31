# CLOSED · Random mask transfer under coherent mixing

## Record check

[Coverage](bibliography/). AT1284D failed on permutations. Change the ordering by putting trusted passive analyzers and independent random signs on the source channels before the suspect apparatus. This explicitly increases the trusted hardware. All results DERIVED. Numerical design choices below selected during analysis.

## RM1285A · PROVED · Uniform certificate

Let m finite orthogonal positive-band signal modes enter a fixed passive linear CAR apparatus with independent gauge-invariant quasifree environment, followed by ideal counts on m outputs. Allow arbitrary coherent crosstalk and nonuniform loss. The annihilation map is K on signal plus environmental terms with covariance B, hence KK*≤I and 0≤B≤I−KK*. Use the same bath for all settings. For each shot apply the desired trusted passive analyzer on the signal followed by fresh independent fair channel signs, hidden from the apparatus. They multiply every occupation coherence between distinct strings by a random character of mean zero. Consequently the unconditional output is a classical channel on the ideal count law for any input, including interacting sources. Only the signal must be randomized. In the matched continuum model identical complementary baths are invariant under frequency-independent channel rotations and signs.

Feed uniform independent occupation bits x in calibration. Write μ for the probability of any output mismatch. Then worst total variation from ideal over all inputs and analyzers obeys

δ ≤ min(1, 2μ/(1−2μ)) for μ<1/2.

Indeed for definite x the output is quasifree with covariance C=K diag(x) K*+B by Wick expansion. The mean Hamming error h(x) sums over i the following nonnegative terms

(1−x_i) B_ii + x_i (1−B_ii−Σ_j |K_ij|²) + Σ_j |K_ij|² 1[x_i≠x_j].

Each nonzero indicator averages to half, so h(x)≤2H with H the uniform mean. Conditional variance of the error count is at most 2h(x). Each diagonal variance C_ii(1−C_ii) is bounded by the bit error probability. Off-diagonal covariances of counts are −|C_ij|² by Wick, with possible sign reversal for errors. In absolute row sum these contribute at most C_ii−C_ii² since C²≤C. Cauchy–Schwarz against the indicator of positive error therefore gives mismatch probability ≥h(x)/(2+h(x)) when h(x)>0. Averaging gives μ≥H/(2+2H), yielding δ≤2μ/(1−2μ) for μ<1/2 by coupling and the union bound. In particular a transposition gives μ=1/2. No dimension factor enters.

## RM1285B · PROVED · Limits

Without linearity a classical decoder can alter exactly one specified string, giving μ=2^(−m) and worst error one. Without sign averaging a two-mode rotation by angle θ has μ=sin²θ/2 while an equal real superposition changes one output probability by |sin(2θ)|/2. Thus linear scaling fails. A setting-dependent apparatus can behave perfectly on calibration alone. Cross-party crosstalk after setting choice also prevents a locality inference unless isolation is independently established.

## RM1285C · PROVED · Hard cap frontier

Use AT1284A with dimensionless time u=t/T and coupling h(t)=T^(−1/2) w(u) exp(−iω₀t). Impose absolutely continuous real envelope, zero endpoints, |w|≤A and |w'|≤D almost everywhere, both caps positive. Transfer from the full continuum into an empty dot has squared norm η=1−exp(−∫w²), by the integrating factor. The exact maximum uses w=min(A,Du,D(1−u)) by pointwise domination. Its area integral of w² is D²/12 for A≥D/2 and A²(1−4A/(3D)) otherwise by integrating ramps. Equality forces the same absolute envelope everywhere by continuity. Full complex slew is bounded by (D+Aω₀T)/T^(3/2), distinct from baseband slew.

For fixed positive band as in AT1284A, the best source is the normalized band projection of the capture kernel by Cauchy–Schwarz. The dimensionless demodulated kernel k=w exp(−∫_u^1 w²/2) has norm squared η. Its zero extension has weak derivative of norm ≤‖w'‖₂+A²√η/2 by differentiation. Thus the optimal squared transfer s over sources and admissible envelopes is between η_max−(‖w'‖₂+A²/2)²/(bT)² and η_max using the maximizing envelope in the lower bound and Parseval. This controls convergence with increasing bT and ω₀>b. It does not hold at fixed full complex slew as carrier grows.

Choose A=4,D=24, bT=16384, ω₀T=32768. Then ∫w²=112/9 and ‖w'‖₂²=192. For the trapezoid 1−s≤exp(−112/9)+22²/16384²<1/150000. Identical channels have added occupation between zero and 1−s at any bath temperature under the replacement assumption. Hence m=12 gives μ≤12/150000 and contrast retention s^6>0.99995 by AT1284B. This high carrier example establishes existence only.

## RM1285D · PROVED · Finite calibration

Using the bound in A, δ≥.01 implies μ≥1/202. Accept at most eight wrong strings among 6000 iid uniform masks. The binomial lower tail at 1/202 is below 1/400 by [exact arithmetic](checks/local.py), and increases as μ decreases by uniform coupling. Rejection at the matched design has probability ≤C(6000,9)(12/150000)^9<1/400 by counting failed subsets. Replace both extreme controls in AT1284D with this single batch. Its 30400 slot budget and union bounds carry over for stationary independent trials, with separate locality assumptions for Bell. For the Gaussian test the input null must hold before the trusted analyzer. The resulting calibration certifies a distribution error budget, not the much smaller nominal retention loss.

## OPEN

Price the trusted upstream analyzer, reduce carrier demand at fixed laboratory slew and test correlated backgrounds. No unconditional advantage over all matched receivers follows.
