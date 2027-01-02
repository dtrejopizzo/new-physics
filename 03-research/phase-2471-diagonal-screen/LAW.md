# Occupation-stratified exchange
## Record check
[Design](DESIGN.md), [screen](bibliography/). Replace [spectral training](../phase-2470-spectral-capture/LAW.md) by coordinate selection and adaptive exchange. All constants may depend on fixed smoothness and the visibility floor.

## DS2471A · CONDITIONAL · Experiment
Use SC2470A including its N,D,m,L,ε,T,x, known visibility and unit efficiency, with the [ordered shell](../phase-2420-pair-alignment/LAW.md). Put K=ceil(D^(3/4)), t_e=T_ee and r_i=R_ii for one-body occupations. Define B as the sum of |x_e|² on clique coordinates with t_e≤8/K. We target expected squared orbit risk O(ε+B) with two batches. No diagonalization or unknown population enters the settings.

## DS2471B · PROVED · Screening
Spend a fixed first fraction equally on L pair settings, reading both single occupations and coincidence on one rail. For each vertex use one designated incident setting. For every such mean u the empirical mean v satisfies u/2−1/K≤v≤2u+1/K simultaneously except with probability O(D exp(−cN/(DK))). Indeed for n trials the exponential moments at ±1 are bounded by exp(nu(exp(±1)−1)), giving both tails by Markov. Since N≥cD² this failure costs O(ε) after clipping.
Select v_e>3/K for coincidences. On success selected edges have t_e>1/K and all omitted edges have t_e≤8/K. Abort the clique fit if more than K survive. Set a_i=v_i+2/K for singles. Thus r_i≤2a_i and Σa_i≤4+3m/K. Orient each selected edge high endpoint first by a_i, correcting the known wedge sign. Group by dyadic bins of that high value, giving G=O(log(2K)) nonempty groups. Weights w_e=1/K+v_e+a_i a_j sum to O(1) on selected edges by the two trace bounds and Σa_i a_j≤(Σa_i)²/2.

## DS2471C · PROVED · Noise within a group
For group g of size n_g and mass W_g=Σw_e sample two edges e=(i,j), f=(k,l) independently with probabilities p_e=w_e/W_g. Apply PA2420C on distinct rails with these oriented wedges, replacing L² by 1/(p_e p_f) and correcting both signs. After division by visibility the mean is x_g x_g*. The averaged coincidence probability is bounded by a constant times
    t_e+t_f+r_i r_l+r_j r_k ≤ C(w_e+w_f).
Indeed a_i and a_k differ by at most two and t_e≤2(v_e+1/K). This also covers repeated edges. For any unit h the quadratic score second moment is at most
    C Σ_{e,f}|h_e h_f|²(w_e+w_f)/(p_e p_f) ≤ C' K W_g².
The grouping removes the cost of mixing widely different high occupations.

## DS2471D · PROVED · Expected projection loss
In batch two allocate floor(cN n_g/K) trials per group for a small constant c. For each unit vector of a complex 1/4-net of size ≤9^(2n_g) take real quadratic medians over 32n_g equal blocks. At threshold u W_g K/√N each block fails with probability ≤C/u² by C and Chebyshev. A union over half-block subsets and net points bounds the maximum tail by min(1,(C'/u)^(32n_g)), integrable uniformly. Fit a positive rank-at-most-one contraction minimizing maximum net discrepancy. The truth is feasible, so operator error is at most four times the maximum median error by net approximation. Its fitted line misses squared mass at most this operator error by compression to the perpendicular complement. A zero fit permits any line. Summing conditional expectations gives O(K/√N)≤O(ε), using N≥cD^(3/2)/ε². This expectation argument includes singleton groups.

## DS2471E · PROVED · Common phase and automatic class
On independent preassigned PA2420C data in batch two estimate the product on these G lines. Polarization gives entry variance O(D/N), hence expected Frobenius error O(G√(D/N))=O(ε). Hermitize and keep one leading line by Rayleigh comparison (empty span gives zero). Its expected missed mass is O(ε+B). Run RL2464 concurrently and use fresh preassigned validation as in [RR2465E](../phase-2465-random-rows/LAW.md) on the final clique line and star span. All data splits use fixed fractions and validation projections are computed afterwards. The common fit and ordered tail give A's bound.
If T≤C diag(T) in this basis, compression to the omitted-by-threshold coordinates gives B≤8C/K since xx*≤T by the vacuum minor. Thus for 0<s≤3/8 this class attains O(ε), including arbitrary blocks of uniformly bounded size by entrywise positivity and Cauchy–Schwarz. The star-only lower family remains included. For example a population D^(−2/3) on the first clique pair with squared coherence one quarter that population and remaining mass vacuum has spectral certificate of order D^(−2/3) at s=3/8 since τ≥1/m. Screening reaches ε there. This compares certificates only.

## DS2471F · NO-GO · Diagonal tails need control
For large D let h be uniform on the first K clique coordinates. Take pair block hh*/2, vacuum mass 1/2 and vacuum coherence x=(2K)^(−s)h/2. The two-dimensional determinant is nonnegative and support through slot 2K gives the shell bound. Every occupied diagonal is 1/(2K). Thus B=(2K)^(−2s)/4 exceeds ε by an unbounded factor. The coherent eigenvalue 1/2 makes this example accessible to spectral training. Neither certificate alone settles the unrestricted class.

## DS2471G · NUMERICAL · Controls
[Exact grids](checks/control.py) check orientation, weight division and exponent arithmetic. They do not certify physical efficiency or priority.
