# CLOSED · How many timing choices remove clock locking?

## Record check

[715-1](../phase-715-clock-alias-risk/FINAL-MEMO.md) fixes a single interpolation grid. Searches for clock menu, multiple clocks, clock spacing and multirate in context, research and routes gave no prior matched law. [Search limits](bibliography/README.md). The master tick and finite-band recurrence refinements were selected during analysis. No priority claim.

## MTC1 · PROVED · Fixed menus cannot remove the penalty uniformly

Keep the entire CLK1 experiment with fixed T, m positive poles, p=m+2, known carrier L and the same private choice and predictable drift model. Allow selection between shots of any of K spacings Δ_i in a fixed compact positive interval. Each grid has the same J steps from zero, JΔ_i≤T, with command and all stages reset by the last knot and idle thereafter. The full aperture is observed. No arbitrary extra knot at T. Keep the fixed real positive-band-modulated templates of CLK2. The lower bound also works for any fixed templates as in CLK1.

Define H(L)=1/L+max_i |sin(LΔ_i)|. For sufficiently large L,

    R_N(L) ≥ c min(1,L^(4p)/(N H(L)²)).

Indeed the relative jump expansion in CLK1 is uniform here. To verify the only delicate constant, parametrize the command by its J−1 internal nodal values. On the full nodal unit sphere, even before imposing reset, the output L² norm up to JΔ is continuous in values and spacing by rescaling each cell and solving the fixed linear ODE. It is positive since zero output forces zero input by the cascade equation. Compactness gives a positive minimum. One-sided derivatives up to any fixed order on each cell are likewise uniformly bounded on that sphere by the cell ODE and positive minimum spacing. Restrict to reset and apply CLK1. Every conditional score difference for opposite imaginary phases uses at most H, even under feedback. The KL proof and its constants therefore apply independently of K.

For K=1 there are exact locks. For fixed K≥2 put the fractional parts of n(Δ₂,…,Δ_K)/Δ₁ for n=0,…,Q^(K−1) in Q^(K−1) equal cubes of side 1/Q. Subtract two in one cube. The positive difference q≤Q^(K−1) gives at L=πq/Δ₁ all sine magnitudes ≤π/Q. If q stays bounded on a subsequence, one q is an exact common recurrence and so are all multiples. Otherwise along an unbounded subsequence H(L)=O(L^(−1/(K−1))). For any sufficiently small fixed target risk the required shot count along this sequence is at least a constant times L^(4p+2/(K−1)). In particular two fixed clocks still encounter the full two-power penalty. This is a subsequence obstruction, not a band average.

## MTC2 · PROVED · Sharp order of menu size on a growing band

Fix a sufficiently large lower carrier L₀ and let X grow. Demand risk ≤ε<c at every known L in [L₀,X] with at most C L^(4p) shots, where ε and finite C are fixed independently of X. Menus may depend on X but are installed before L is specified. The policy may use L to select a setting. MTC1 requires H(L)≥b=√(c/(Cε)). Constants can be weakened by decreasing b.

Choose fixed B≥L₀ and integer Q with 1/B+π/Q<b. Partition the unit K-cube into Q^K boxes and apply the same subtraction to n B(Δ₁,…,Δ_K)/π. Some carrier in [B,B Q^K] has H<b. Thus X<B Q^K is necessary and K grows at least logarithmically. This argument allows even menus redesigned for every X.

### Construction with the original envelopes

Let Δ₀ denote the original CLK2 spacing. Rebuild the same truncated exponential convolutions at nearby smaller spacings, translating the three pulses to the same integer indices. One scale fits the amplitude and slew bounds on a small closed neighborhood by the explicit finite shift formula and positive minimum spacing. A common reduction in scale is allowed. No source change is made.

For the first and third pulses consider the exact two scaled response rows of CLK2. Their leading terms are finite sums of exp(inθ) times template values and real jump amplitudes, with θ=LΔ treated as an independent angle. Coefficients are continuous in Δ by the pulse formula and integrated attenuation. At Δ₀ the leading determinant is a nonzero constant times sin θ. Consequently for some δ>0 and every Δ in [Δ₀−δ,Δ₀], the determinant is uniformly separated from zero whenever |sin θ|≥1/4. This follows by compactness in the independent angle, without differentiating LΔ in Δ. The uniform O(1/L) remainder from MTC1 preserves the bound for large L. Norms of the rows are bounded. The nonzero blank reference has uniformly positive loading by continuity. The randomized estimator of CLK2 thus gives risk ≤C' L^(4p)/N with uniform constants using only the selected grid. All signal and reference shots are included.

Choose an integer M so s=Δ₀/M≤δ. Increase the fixed L₀ if needed so L₀s≥π/4 and the preceding bounds hold. Install Δ₀ and

    Δ₀−s/2^j,    j=0,…,D,    D=ceiling(log₂(4Xs/π)).

For every L in the band some j gives π/4≤Ls/2^j≤π/2 by successive halving. Since |sin(a−b)|≤|sin a|+|sin b|, one of the two spacings Δ₀ and Δ₀−s/2^j has sine magnitude ≥√2/4. Use the better grid for all shots of that known carrier. This proves sufficiency with O(log X) choices for sufficiently large C. Together with the necessity this gives the optimal order for fixed sufficiently small ε and a sufficiently generous constant shot multiplier. In contrast, a continuously adjustable single spacing can choose Δ₀−π/(2L) or Δ₀ using the same test.

## MTC3 · PROVED · Master timing resolution

If every spacing is an integer multiple of a common tick t, all grids lock at integer multiples of π/t. Choose fixed B≥L₀ with 1/B<b. The first such carrier at or above B is less than B+π/t, so uniform success requires t<π/(X−B) for X>B. Conversely the dyadic menu uses tick s/2^D because Δ₀=Ms. This lies between π/(8X) and π/(4X), inclusive. Thus order 1/X tick resolution suffices and coarser asymptotic order fails. The update interval itself stays bounded away from zero.

The grid selection has a calibration margin. If the realized spacings are known before decoding and stay inside the neighborhood, errors bounded by (√2/4−1/4)/X from nominal preserve the determinant test by the Lipschitz bound for sine. Unknown response errors cannot be discarded by this argument.

## Next dependency

This removes the extra locking powers for a growing menu. It leaves the base L^(4p) cost, exact reset and potentially poor source constants intact. Compare against matched alternatives under imperfect timing knowledge and count the cost of learning the response before making a finite-device claim.
