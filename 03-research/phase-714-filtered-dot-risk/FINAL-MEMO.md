# CLOSED · Filtered phase capture under predictable drift

## Record check

[713-1](../phase-713-slew-noise-transition/FINAL-MEMO.md) assumes direct slew and known slope. GOQ1 bounds reachable axes, a different response problem. [Search limits](bibliography/README.md). The unequal poles, predictable drift and direct weak command were selected during analysis. No novelty or device validation claim.

## FDR1 · PROVED · Uniform crossover theorem

Keep the filled chiral line, positive-energy phase disk, units and single resonant dot of [SNT1](../phase-713-slew-noise-transition/FINAL-MEMO.md). Use L≥1 in fixed time units. In particular for a real terminal kernel w the blank occupation is q/2 with q=||w||². The on excess is

    s(z)=(|b_f|²+|b_g|²)/2+Re(z b_f conjugate(b_g)),   b_j=〈w,exp(iLt)j〉.

The templates are known and smooth with the compact spectral supports of [PLM2](../phase-712-priced-local-moments/FINAL-MEMO.md). Charge a signed command u supported in [0,T] with global Lipschitz bound S and amplitude bound A, both positive. Starting from rest, cascade m fixed first-order stages

    y₀=u,    τ_i y_i' + y_i = y_{i−1},    c=y_m≥0,

with known 0≤τ_i≤τ_* and zero meaning bypass. Require exact return to rest at T for every stage. Thus c and all intermediates have compact support. Intermediate voltages can be signed. Only c couples to the dot. All stages inherit A,S by convolution with probability kernels. No independent gating edge is allowed.

Before each fresh private setting draw, possibly using the past, an adversary chooses a slope η_i in [η₋,η₊] strictly inside (0,1) and intercept d_i in [0,d_*], d_*≤1−η₊. Conditional click probability is d_i+η_i p for occupation p. Assume fresh preparations and no setting-dependent gain within a round. Count every shot, including calibration. Write

    F=L ∏_{i=1}^m max(1,L τ_i).

The minimax squared complex error for |z|≤1 over such nuisance sequences and all causal single-dot policies satisfies

    R_N ≍ min(1,(F² + d_* F⁴)/N).

Constants and the large-L threshold are independent of τ_i, d_* and N at fixed m,T,A,S,τ_*, templates and slope bounds. Thus comparable estimates also use inverse transfer magnitude times L since each sqrt(1+x²)/max(1,x) lies between one and √2.

### Lower bound, including nonlinear attenuation

For estimates only, sort time constants decreasingly and put P_j equal to the product of the first j, P₀=1. For every j up to the number of positive poles,

    P_j ||c^(j+1)||∞ ≤ 2^j S.

Indeed convolution commutes on the full line. Assign one derivative to u and one to each of the j selected exponential kernels. Each weighted derivative is a point mass minus the kernel with total variation at most two. Remaining kernels have unit mass. These weak derivatives include both aperture edges by exact reset.

The same weighted bounds up to fixed constants hold for w=c exp(−∫_t^T c²/2) and for w times either template. To see this, differentiating the exponential once multiplies it by c²/2. Repetition and Leibniz give bounded factors and products of derivatives of c of orders l with sum at most j+1. Each positive l uses denominator P_(l−1). The total number h of charged factors is at most j. The product of denominators is at least P_h because repeating initial segments of a decreasing list can only increase the product relative to its first h distinct indices. Finally P_j/P_h≤max(1,τ_*)^m. This also handles terms with h=0. The functions multiplied by w are compactly supported, so integrating j+1 times against the carrier gives

    |b_f|, |b_g| ≤ C/(L^(j+1) P_j).

Take j equal to the number with Lτ_i>1. This gives C/F, uniformly through each crossover. Cauchy–Schwarz also gives √q. Fix a constant admissible slope and d_i=d_*. As in SNT2, conditional Bernoulli divergence between parameters z,z' is at most

    η exp(TA²) |z−z'|² x²/(d_*+ηx/2),   x=C²/F²,

by maximizing min(q,x)²/(d_*+ηq/2). Blank shots carry zero divergence. The KL chain rule and the two imaginary points of SNT2 with L replaced in x by F give the claimed lower rate, including adaptive policies. This restriction to a constant nuisance is allowed inside the worst case.

### Attaining filtered controls

Take the two smooth compact h with overlap pairs (1,1),(1,i) and envelopes M≥2|h| from SNT2. For either setting set

    c=a [M+2 Re(exp(iLt)h)]/F,    u=∏(1+τ_i ∂_t)c.

The intermediate after stage i is the product of all subsequent differential factors on c. These compact functions solve the initial value problems, proving exact reset without a tail approximation. The r-th derivative of the bracket is bounded by C_r L^r through m+1 by Leibniz. In u and u' each subset J costs at most a constant times

    a L ∏_{i in J}(Lτ_i)/F ≤ a.

Hence a fixed sufficiently small a>0 gives admissibility independently of the poles. For the actual dot, |w−c|≤||c||∞ T||c||∞²/2 uniformly. Thus q≤C₁/F² and F b_j/a equals the target overlap plus O(1/L+1/F²), using the two oscillatory integrals of SNT2. Consequently

    s_l(z)=a²/F² [D_l + (B z_real)_l],   l=1,2,

where z_real=(Re z,Im z), D is the exact scaled diagonal and the real cross matrix B tends uniformly to identity. Use the exact known controls and attenuation to compute these coefficients. For large L, ||B⁻¹||≤2 and D is bounded.

### Calibration with no drift oracle

Independently at each round draw uniformly among six arms. Four are source on and off for each weak setting. Two are blanks with c=0 and with a fixed nonzero smooth nonnegative compact c_ref. Multiply c_ref by a sufficiently small constant once so the same differential inverse fits all allowed poles by the finite derivative bounds and τ_i≤τ_*. Then q_ref>0 is fixed independently of L and the poles.

For each weak pair form the per-shot score six times the click times the difference of the two arm indicators (on minus off). Conditional on the past and current nuisance its mean is η_i s_l and its second moment is at most 12(d_*+C₁/F²), since occupation ≤q. For the reference pair form the corresponding difference (loaded minus zero) times 2/q_ref, including the factor six. Its conditional mean is η_i and second moment is bounded by a fixed constant. Let Y be the weak score averages, G the reference average clipped to the slope interval, and H the realized average of η_i. Summing martingale differences and using contraction of clipping gives

    E||Y−H s||² ≤ 24(d_*+C₁/F²)/N,    E|G−H|² ≤ C₂/N.

This argument permits H to be random. Divide Y by G≥η₋. The identity Y/G−s=(Y−Hs)/G+(H−G)s/G and ||s||=O(F⁻²) bound the additional squared error by a constant times F⁻⁴/N after absorbing the first term. Apply B⁻¹ to F² Y/(a²G)−D and project onto the disk. This proves the upper rate with every calibration shot charged. No independence between the estimates is needed.

## FDR2 · NO-GO · Unipolar reset

If there is any positive pole and u must also be nonnegative, the first positive stage at T is a strictly positive exponential integral for every nonzero continuous command. Exact reset then permits only zero capture. Bipolar pre-emphasis or a different reset model is essential.

## Consequence and next dependency

For one fixed positive pole the shot scale at fixed accuracy is L⁴ with no false positives and L⁸ with a fixed positive false-click allowance. The rates concern a specified continuum experiment. Arbitrarily fine timing of the small control oscillations is still allowed. An actual sampled drive with a finite update clock, uncertain pole locations or within-setting drift requires an independent analysis. No finite 100000-shot verdict follows from these asymptotics.
