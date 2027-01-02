# Removing the count of occupation scales
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [OB2466](../phase-2466-orbital-bands/LAW.md) with explicit dependence on the number and width of estimated bands.

## SB2467A · CONDITIONAL · Class
Keep [RR2465A](../phase-2465-random-rows/LAW.md) with only the pair condition h*Th≤C(1/L+|h*x|²) on unit decomposable clique wedges. There is no additional spectral assumption on the marginal R. Keep the particle cap, star and clique coordinates together, known visibility, unit efficiency and two batches. Recall m comparable to √D, ε=D^(−2s), and
    D²/N ≤ C min(ε,m ε²).
All comparisons are for fixed 0<s<1/2.

## SB2467B · PROVED · Adjustable width
Fit R independently as in OB2466B within 1/m. Use a positive fit of trace at most two. Group fitted eigenvalues below 4/m together, then geometric bins of ratio b≥2 up to two. There are at most K=2+ceil(log_b(2m)) nonempty bins. With descending projectors P_i, ranks k_i and upper edges plus 1/m denoted by b_i, one has k_i b_i≤C b by the fitted trace, also for the bottom bin by rank ≤m. On the good event occupation on the sum of any two bands i≤j is bounded by b_i. No true spectral edges are supplied.

## SB2467C · PROVED · Cancellation with explicit constants
Fix a block i≤j with squared Frobenius mass ≥r/K² as in OB2466C. Use its u,v,H notation for independent Haar centers a. For r>0 the Hermitian form H has trace ≥r/K² and trace norm ≤2r. Then
    Pr(m |⟨P_j u,P_j v⟩| < t r/K²) ≤ C t^(1/4),  0<t≤1
with absolute C. To avoid a K-dependent variance constant, normalize H by its actual trace and use F, its Frobenius norm after normalization. For a Gaussian numerator with eigenvalues λ_i of this normalized matrix the characteristic function modulus is Π(1+λ_i² ξ²)^(−1/2)≤(1+F²ξ²)^(−1/2), by integration of independent exponential densities. For interval radius h≤1, the probability of falling within h of zero is ≤C √(h/F): majorize the indicator by exp(1/2) exp(−x²/(2h²)), integrate its Gaussian Fourier representation and use (1+v²)^(−1/2)≤|v|^(−1/2). The integral of |ξ|^(−1/2) against a Gaussian is finite. If F≥√h this gives C h^(1/4). If F<√h use variance F² and mean one to obtain C h for h≤1/2. To pass to Haar without losing the exponent, the Gaussian radius squared is independent of the direction and ≤2m with probability at least half by Markov. Thus take h=2t and enlarge constants for t≥1/4. This replaces the fixed-trace-ratio argument of OB2466C.

Use OB2466D's W and define Z there with the inner product term multiplied by K². Since E W is uniformly bounded, the best z among 64 centers has uniformly bounded inverse moments through order ten, by independence conditional on the fitted bands. The good block may depend on the fitted bands, which are independent of the centers.

## SB2467D · PROVED · All candidate costs
Fit the same 64 rows with first-batch fractions independent of K. Except for exponentially rare failure, OB2466D gives squared row error ≤C ε/(m√z) after phase choice. The error in the projected inner product is then ≤C√(ε r)/(m z^(3/4)). It is at most half z r/(m K²) provided
    r≥C' ε K⁴ z^(−4).
On this event the normalized good wedge has A=|h*x|²≥c z⁴ r/(K⁴ k_i) by the same norm estimate as OB2466D. Otherwise charge r, costing O(ε K⁴) in expectation. At r=0 no clique direction is required.

Allocate equal second-batch fractions among at most 64 K² wedges, ignoring zero wedges. Each nonzero estimate uses at least c N/K² trials for sufficiently large N. The raw coincidence probability is O(A+1/L+b_i/m), by the pair condition and the split term in RR2465D. Therefore the good column misses conditional expected mass at most
    C K² D²/N [1+b K⁴/(m z⁴ r)]
since k_i≤m and k_i b_i≤C b. On the displayed success event this is at most C K² D²/N [1+b/(m ε)]. This charges all candidates, including those never selected for the proof.

## SB2467E · PROVED · Two regimes
If s<1/4 choose b=max(2,m^(1−4s)). Then K is bounded in terms of s alone and b=O(m ε). The missed mass is O_s(ε). If s≥1/4 use b=2, K=O(log m). Here m ε is bounded and D²/N≤C m ε². The successful term costs O(K² ε) and the failure term costs O(K⁴ ε).

For validation first select one clique line by maximizing its independent empirical quadratic exchange score from PA2420C. The expected maximum absolute deviation conditional on the lines is at most C K √(D/N) by summing variances of at most 64 K² projected scores, with zero lines ignored. Selection adds at most twice that deviation. It is O(ε) because √(D/N)≤C ε D^(−1/4). Use independent concurrent records for the final joint fit of that line with the two star columns as in RR2465E. Measurements are preassigned within this batch, since projection and selection are classical processing. This costs another O(ε), with no K factor in the cross term. Exponential failures are absorbed by clipping.

## SB2467F · PROVED · Scope
FD2460 sign alternatives obey the pair condition with zero clique population. Thus minimax risk is bounded below by c ε throughout. Below 1/4 the matching upper order holds with arbitrary marginal spectrum, even against the sequential converse. At and above 1/4 the upper bound is O(ε log⁴(2+D)). No necessity of this logarithm has been established. At the endpoint the converse still allows full feedback. The remaining pair envelope concerns actual joint occupation and does not follow from particle number alone. For example a fixed occupied clique determinant with zero vacuum coherence violates it as L increases.

## SB2467G · NUMERICAL · Controls
[Exact checks](checks/control.py) test scale balances, group accounting and finite product inequalities. No numerical Fourier integration enters the proof.
