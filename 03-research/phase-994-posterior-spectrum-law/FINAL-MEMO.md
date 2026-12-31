# CLOSED · The weakest posterior contrast sets the exponent

## Record check

[993](../phase-993-asymmetric-record-geometry/) left a gap between a singular value and the weakest pair difference. [991](../phase-991-noisy-pole-record/) explains why the sea residual must be common. Here a projective interpolation lemma reaches every real contrast, not just pair differences. [Design](DESIGN.md), [sources](bibliography/), [exact controls](checks/contrast.py), [receipt](experiments/contrast.txt). Priority open.

## PSL1 · PROVED · Full independent finite-report law for the fixed triple

Use exactly ARG1. The actual pole J is independently uniform on r=(1,3/2,2), the incoming band is [1,3] above the quasifree sea of occupation exp(−c x^p), and the known pole transfer is T_j(s)=(r_j−s)/(r_j+s). The finite classical report Y has an unknown fixed channel per experiment independent of the physical trial given J. Keep arbitrary allowed initial memory, real simultaneous row pairs, fixed control caps, stable known gains and paid trusted band pilots. There is no bound on the number of added particles. Define

    π_y=Pr(J=· | Y=y),    G=E[π_Y π_Y^T],    μ=λ_min(G).

For expected absolute minimax error R_N at each channel sequence, in the adaptive sense of ARG1,

    −log R_N / log N = α log(1+N μ)/log N + o(1).

Here α=1/2 for occupation in a nonnegative interior bump and α=min(1,1/p)/2 for imaginary coherence between two ordered disjoint nonnegative bumps. All bumps are smooth and nonzero. The same estimator works without knowing the channel. Even disclosing it cannot improve the exponent. In particular, for a fixed channel the aligned exponent is attained precisely at full column rank of the weighted posterior matrix. Below full rank the exponent is zero, which does not imply inconsistency. The multiplier 3 converting μ to the fraction relative to perfect labels is immaterial in the logarithmic law.

## PSL2 · PROVED · Uniform realization of a contrast

Take any nonzero real vector perpendicular to (1,1,1). Orient and normalize it to v with one coordinate −1 and two nonnegative coordinates summing to one. Zeros and ties are allowed. We seek real z,w and a nonzero τ such that

    T_j(z) T_j(w) = τ v_j   for all j.

Write y(x)=(1+x)/(1−x), Y_j=y(τ v_j) and H(τ)=−7Y_1+18Y_2−10Y_3. The coefficient vector annihilates both r and 1/r. Thus H=0 gives Y_j=A r_j+B/r_j, with A=(2Y_3−Y_1)/3 and B=Y_1−A. We require A bounded away from zero.

Start at H(0)=1. The following endpoints have H<0, with all coordinates strictly inside the Cayley transform domain. Indices are one-based.

* For v_2=−1 take τ=1/10. Then H≤18·9/11−17<0.
* For v_3=−1 take τ=−7/50. The maximum occurs at v_1=1,v_2=0 since y is increasing. There H=−1315/2451.
* For v_1=−1 write v_2=t. If t≤1/5 take τ=1/2. H increases with t and at 1/5 equals −11/3. If t≥1/5 take τ=−7/50. H decreases with t and at 1/5 equals −376689/1536089.

On the intervals with |τ|≤7/50, A≥449/7353>1/20 by substitution. On the longer positive interval v_1=−1 gives A≥1/3. Continuity supplies a root with |τ|≤1/2 and |τ|≥1/280 since |H'|≤8(7+18+10). In particular 1/3≤Y_j≤3 and A≤2.

Let z,w be the two roots of X²−X/A+B/A. Then

    (r_j+z)(r_j+w)=r_j(Y_j+1)/A,
    (r_j−z)(r_j−w)=r_j(Y_j−1)/A.

The first product is uniformly positive. The second is negative at some coordinate since τv has a negative entry. Thus the roots are real and distinct, and division gives the desired products. The coefficients are uniformly bounded, hence so are both roots. No root approaches −r_j because the first products are bounded below. The roots also stay separated: at some coordinate τv_j≤−1/560, giving a uniformly negative second product and a positive discriminant bounded below. Negative evaluation points cause no problem; these are analytic evaluation functionals, not extra incident energies.

## PSL3 · PROVED · Uniform adaptive converse

The upper risk exponent is attainable by ARG2–3 since F^T F=G. For the converse, G has constant eigenvector with eigenvalue 1/3 and no larger eigenvalue by conditional Jensen. Choose a minimum eigenvector perpendicular to constants, including at degeneracy. Apply PSL2 to its normalized v. For the resulting response t_j=τv_j,

    E[(Σ_j π_Yj t_j)²]=τ² μ ||v||² ≤ 2μ.

To justify uniformity when the channel changes with N, use the rational band representatives of NPR3 at z,w, with Q(s)=∏(r_j+s) and degree m+3, m=ceil(6 log N/log log N). The desired functional integrates a band amplitude against P(iω)/Q(iω) to give √(2π) P(z)/Q(z), or its w counterpart. The Legendre evaluation bounds are uniform on the bounded root set and Q stays away from zero. Their norms are exp(O(m)). On I their transformed waves equal T_j(z)exp(zt) and T_j(w)exp(wt) up to O(N^(−5)) in aperture norm by the exponential remainder. The identity setting works too. Unlike derivative interpolation through a pole, this requires only two evaluations with a uniform separation.

Take the symmetric cross sum for occupation or i times the cross difference divided by w−z for imaginary coherence. The source pairing is uniformly nonzero in magnitude by positivity of the exponentials on the compact window and the ordered bump supports. For the imaginary pairing the divided difference is proportional to the time difference times an average of positive exponentials. At each pole the local variation is t_j times the same kernel up to trace error O(N^(−5)). The Gram determinant bounds of CGL5 apply uniformly since the two complex-frequency evaluations lie in a fixed compact set. In particular both the real-row single tests and the crossed wedge estimates needed for occupation cost at most N^o(1) times the appropriate blank square root plus factorial remainders. The imaginary leading singles vanish.

Here are the remaining scales to make the reduction to NPR5 explicit. On any subsequence extract t₀=lim log(1+Nμ)/(2 log N). For occupation, p≤1 or t₀=0, apply the signed one-body block above with vacuum correction scaled by N^(−t₀−ε), ε>0. Both alternatives have at least half vacuum weight after splitting and padding. Conditional on the report, the leading variation in every probability is multiplied by the posterior response, not by its absolute-value average. Consequently the per-shot squared Hellinger bound is N^(−2t₀−2ε+o(1)) μ + O(N^(−4)), even when the current report selects the rows.

For imaginary coherence with p>1 and t₀>0 use NPR4's signed matrix S of degree l=ceil(t₀ log N/log log N), W=(6 log N/c)^(1/p), B=(2+W)^l. Its compression on every setting is a common matrix up to O(N^(−4)) and differs from the sea by at most B N^o(1)/l! + O(N^(−3)). Correct the signed pair block by −L_S(C) for the cross covariance C, subtract its one-body reduction and correct the trace as in FSR4. Scale by N^(−ε)/B before splitting. As in NPR5 the remaining coincidence term is the same polarized exterior product times t_j up to O(N^(−3)). Using the blank determinant bound on the antisymmetric entry and averaging the squared posterior response gives per-shot squared Hellinger cost at most N^(−2ε+o(1)) μ/(l!)² + O(N^(−3)).

In both cases multiplying by N gives a vanishing bound. Conditional affinity tensorization includes randomized readout and pilot trials. The source gaps are bounded below by constants times the two respective scales. Let ε decrease to zero. This proves the converse and removes the restriction to pair contrasts.

## PSL4 · PROVED · Operational reading and an explicit non-pair obstruction

For any real score v of the pole with zero mean and variance one,

    3μ = min_v Var(E[v(J) | Y]).

Indeed the constraints are perpendicularity to constants and squared norm three. A further classical postprocessing of Y cannot increase this minimum by conditional Jensen. This is an invariant of the report experiment for this prior. It is not asserted to characterize other source or instrument classes.

For example let Y be binary with Pr(Y=1 | J)=(1/4,1/2,3/4). All three labels have different laws. Nevertheless (1,−2,1) is lost: its posterior mean vanishes on both outcomes. Thus the rate exponent is zero. If instead an independent flag reveals the exact pole with probability f and otherwise gives this binary report, then G=f I/3+(1−f)G_binary and μ=f/3. This gives the sharp exponent α log(1+N f)/log N + o(1), including arbitrarily sparse flagged disclosures. No scalar label accuracy inference is used.

## Limits

Equal spacing at the particular normalized poles is used in PSL2. A change of poles, priors, counter number or state-dependent report requires a separate argument. ARG6 already excludes a naive extension to source-dependent recording. The exact checks concern algebraic constants only. Independent proof and priority audits remain open.

## PSL5 · NUMERICAL · Controls and overlap

The exact script checks the rational endpoint signs, orthogonality and uniform lower bound used in PSL2. The underlying information quantity is classical: the normalized joint matrix with entries Pr(Y=y,J=j)/√(p_y/3) equals √3 F, so the squared minimum input singular value, counting null directions, is 3μ. See [prior overlap](bibliography/). The research question concerns the matching electronic minimax law, not priority for a matrix statistic.
