# CLOSED · An alphabet-dependent noise singularity
## Record check
[Screen](bibliography/). Reopen [1770 E](../phase-1770-orbital-parity/FINAL-MEMO.md) with optimized encoding and unrestricted real outputs. The level-dependent extension and finite dyadic bounds were added during analysis. No priority claim.

## NO1771A · PROVED · Noise law
Use the number-correlated preparation, normalized canonical targets and sequential classical-label restriction of 1770 A. Let p_n>0 with −log p_n/n→a in (0,∞) as n→∞. Define E₀=Σ p_n b_n with b_n=n+1/2−√(n(n+1)). A binary channel flips the intended symbol with probability e_n(ε) on level n independently of the decoder, with
    0≤e_n≤min(1,C ε (1+n)^d),   e_n/ε→w_n for each fixed n
for fixed finite C,d≥0. Let μ=Σp_n w_n>0. Then optimizing all transverse stochastic bit encoders and arbitrary conditional first-coordinate POVMs gives
    E_bit(ε)−E₀ ~ (2μ/a) ε log(1/ε).
Natural logs. No bound on output radius per detector is needed for the converse. The noise kernel is fixed before choosing the code. The transverse symbol may only depend on n, with no further access to the transverse orbital. Public randomization cannot lower the infimum: condition on the seed and for fixed decoders choose the cheaper intended bit separately at each n. Thus deterministic encoding suffices. The entire argument uses dilation errors on the states, not classical guesses of phase-space points.

Set L=log(1/ε)/a. For any fixed η>0 use parity and the 1770 B circle of squared radius 2K+1 with K=ceil((1+η)L). Correct-bit excess vanishes through K and its tail is bounded by Σ_{n>K}p_n(2n+1)=o(εL), since p_n≤exp(−a' n) eventually for any a'<a chosen with a'(1+η)>a. Wrong-bit loss is at most 2n+1+2K+1 by the nonnegative adjacent amplitudes. Dominated convergence on the polynomial envelope gives limsup of excess divided by εL at most 2(1+η)μ. Send η to zero.

## NO1771B · PROVED · Why large wrong reports are unavoidable
Take any sequence within o(εL) of optimality. For fixed 0<η<1 let N=floor((1−η)L). On levels 0 through N correct reports have probability at least 1/2 conditional on each level. Each of the required vector equations of 1770 A has norm error at most
    D = √(6 (E−E₀) / min_{0≤n≤N} p_n).
Indeed the present weights are at least 1/3, including the sole equation at zero. D decays exponentially in L by the upper bound and p_n≥exp(−a'' n) eventually for a''>a with a''(1−η)<a. If two neighbors share the same intended symbol the common matrix element must approximate both r_n and r_{n+1} within D, impossible since r_{n+1}−r_n≥1/(2√(N+2)). Here r_n=(√n+√(n+1))/√2. Thus the encoder must alternate on the entire prefix.

Fix a level j≤N−2 and use the decoder for its wrong symbol. In a multiplication dilation let f_i denote the image of |i〉 and g_i its pointwise norm (a unit vector in scalar L²). Equivalently take the square roots of the scalar outcome densities against a common dominating measure, using the norm inequality on spectral subsets. For a correctly assigned level i≥1 of this decoder,
    ‖ |Z| g_i − r_i g_{i±1} ‖₂ ≤ D.
This follows by taking fiber norms of the two approximate equations. The intervening levels j+1,j+3,… link the wrong-parity densities: ‖g_j−g_{m−1}‖₂≤2ND/r₀ for the largest m≤N assigned to this decoder (m≥N−1). Consequently
    ‖Z f_j‖ ≥ 〈|Z|g_j,g_m〉 ≥ r_m [1−(2N+1)D/r₀].
The first inequality uses Cauchy and the second moves the multiplier onto g_m and uses its downward equation. Infinite wrong cost is harmless if the flip probability is positive. By 1770 A the wrong excess is at least (‖Z f_j‖−r_j)². For each fixed j with w_j>0 its liminf divided by L is therefore at least 2(1−η). Sum the nonnegative weighted losses first over any finite set, then exhaust the ladder and send η to zero. This proves A. The logarithm comes from the length of the forced alternating prefix, even if rare large outputs are allowed.

## NO1771C · PROVED · Larger alphabet and coherent timing fault
For the thermal law p_n=2^(−n−1), independent symmetric bit error ε gives excess asymptotic to 2ε log₂(1/ε). For the controlled oscillator parity sorter of 1770 D with deterministic phase-area offset δ, the induced flip rate is sin²(nδ/2). Set ε=δ²/4. Then w_n=n² and μ=3 by twice differentiating the geometric series. Thus the optimized decoder for this physical parity channel has excess asymptotic to
    (3/2) δ² log₂(4/δ²).
The arbitrary-encoder lower bound applies to the parity subclass and the upper construction already uses parity. This result assumes the channel is given and uncompensated; a known stable drive error could instead be removed before measurement.

For a ternary symmetric channel with total error ε (ε/2 to each other symbol), the optimal excess is Θ(ε) on the same thermal state. Use the three residue classes of 1770 C. Each correct level n has a private triplet truncated at zero with circular radius r_n and unit amplitudes, which realizes b_n. On a wrong symbol the input j lies either outside the active triplets or in one centered at a neighbor. Its loss is at most 2j+1+2(j+1)+1 by the nonnegative overlaps, an integrable bound. Conversely each received symbol has conditional probability at least ε/2 for ε≤2/3. Hence the excess is at least (3ε/2)(3/4−E₀), by applying the unflagged thermal optimum to each decoder and using nonnegativity level by level. The contrast compares equal total error probabilities, not equal communication capacities or device costs.

## NO1771D · NUMERICAL · Nonasymptotic checks
For the thermal binary case ε=2^(−k), choose K=k in A. The correct excess is at most 24ε/(2k+1) since (r_{k+l}−√(2k+1))_+²≤4l²/(2k+1) and Σ_{l≥1} l² 2^(−l−1)=3 (the displayed bound allows a factor two). Thus total excess ≤ε[2k+4+24/(2k+1)]<4kε on the tested grid. For the lower bound take N=k−6 log₂ k for dyadic k, use D≤√(48k 2^(N−k)) for any candidate below 4kε, and check the adjacent gap. Use r_m≥√(2(N−1)), 1/r₀≤3/2 and r_j≤√(2j+1) in B, retaining up to 40 levels. Candidates above 4kε trivially exceed the resulting lower bound. [Rational replay](experiments/local.txt) lists k,N and lower floor and upper ceiling of 1000 times excess divided by kε. These tiny-error tests check scaling, not experimental feasibility. OPEN — optimal noisy instruments at moderate errors, realistic analyzer bandwidth and independent priority. All gates open.
