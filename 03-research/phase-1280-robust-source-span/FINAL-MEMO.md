# CLOSED · A common source span obstruction stable under vanishing infidelity

## Record check

[Design](DESIGN.md), [screen](bibliography/), [CF1279](../phase-1279-common-finite-standard/FINAL-MEMO.md), [MS1277](../phase-1277-matched-reference-separation/FINAL-MEMO.md). Keep deterministic charge-conserving preparation with sharp ancillas and disposal. The same source must work for either target selected after source preparation. Fidelity here is the expectation of the pure target projector. Only the prepared register is delivered. We construct a variant of the matched pair, not a root claim about the previous finite polynomials.

## RS1280A · PROVED · Finite conversion error

For a pure source with charge probabilities s on [0,L] and target probabilities p on [0,W], maximum fidelity is

    max_r (Σ_{j=0}^L √(s_j (p*r)_j))²,

where r ranges over probability laws on integer residual charges [−W,L], allowing a common sharp translation. This is also an upper bound for any mixed source with the same s. Indeed purify with a neutral spectator. For a pure global output, projection onto the desired target gives the maximum squared overlap with a product of that target and a residual unit vector. The product has sector law p*r. Sector Cauchy-Schwarz gives the bound. Residual mass outside the stated window cannot help and may be moved inside. Conversely choose the output direction in each sector parallel to that product component, completing zero components arbitrarily with unused ancillary directions. This is a charge-preserving isometry on the source span, extendible with sharp ancillas. The product overlap attains the bound. Compactness gives a maximum.

Thus the best common worst-choice root fidelity is the maximum over s and separate residual laws of the smaller of the two affinities. This is a concave maximization on simplices by joint concavity of geometric means. In particular if both infidelities vanish, the two convolutions approach the same source law in TV, by Cauchy-Schwarz on sums and differences of roots giving TV ≤ √(1−affinity²). This implication requires no assumption of independent residual outputs.

## RS1280B · PROVED · A matched pair with separated high-frequency zeros

Use the centered grid, interval (−16,16), η=10^−12 and MS1277 mixtures. Make two changes before sampling.

1. Replace each interior cosine amplitude by its convolution with an even smooth nonnegative probability bump supported on [−h,h], then normalize in L². Use a common sufficiently small fixed h>0, not shrinking with n. For instance rescale the normalized bump proportional to exp(−1/(1−x²)) inside (−1,1), zero elsewhere. Retain reflection symmetry.
2. Keep the original background density for A. For B use normalized cos³(πq/32) on the interval and zero outside. Sample each component probability and normalize separately.

Here are details ensuring that the original strict margins survive. Write G_A,G_B for the background variances and V_x for the interior component variances, all in scaled units on the current grid. Replace the numerator defining u in MS1277A by

    (1−t)V_0+t V_14−V_6 + η(G_B−G_A)/(1−η).

This enforces exact equality of variances. The correction is bounded by 256η/(1−η), far below the strict endpoint margins (the rational check below allows 10^−8). At h=0 the B background amplitude g has supremum ≤1 and squared derivative integral ≤1: its normalizing squared integral is 128/(3π), and differentiating cos^(3/2) bounds its pre-normalization derivative by 3π/64. The completed-square estimate in MS1277A now costs at most 432√η from the six ends. The energy sign change survives at both endpoints. As h decreases to zero the convolved bumps converge uniformly and in derivative L², by translation continuity, with uniformly bounded derivatives. The full mixture amplitudes have derivatives bounded by the norm of the component derivatives, converging pointwise off the finitely many joins. Thus both strict signs persist for sufficiently small fixed h. Sampling converges in energy by the difference-quotient argument of MS1277A, also for the background vanishing as distance to the power 3/2. The finite intermediate value argument therefore supplies t_n in [0.248,0.252] exactly matching the collective baseline for every sufficiently large n. Both profiles remain positive throughout the lattice and have identical means and spans.

On [−4,4] the B background has a strictly positive minimum. Hence the strict pointwise margin above 0.747 times the original central sine density at h=0 survives small uniform perturbation, including grid normalization for large n (compare masses multiplied by √n). Outside this interval the comparison density vanishes. Thus the MS1277B lower bound above 0.0057 still applies to B. The explicit tilted sign decoder for A retains error below 0.00052 by continuity at h=0, since the Gaussian signal smooths the sign test and the labels are bounded. More precisely its h=0 upper bound is below 0.000512 and the B lower bound exceeds 0.0058 by the same rational margins, so h can be chosen to keep A below 0.00052 and B above 0.0058. This preserves greater than elevenfold asymptotic separation for the ideal targets. Subsequence limits of t_n suffice throughout.

For any limiting pair the interior densities are smooth with compact support strictly inside the interval. Their Fourier transforms decrease faster than every inverse power by integration by parts. For the even backgrounds, the first nonzero one-sided endpoint derivatives have orders two and three respectively. Integrating the cosine transform by parts gives, for real x→+∞,

    P_A(x)=a sin(16x)/x³ + O(x^−4),
    P_B(x)=b cos(16x)/x⁴ + O(x^−5),

with a,b nonzero since η>0. Here P denotes the characteristic function of the scaled charge law. The expansion follows by using the two endpoint terms at the first nonzero derivative and integrating once more to bound the remainder. For each sufficiently large positive sine zero and cosine zero, take the interval of radius π/128 about it. The respective transform changes sign across that interval. These intervals are pairwise disjoint. Including the negative zeros gives at least 64R/π−O(1) distinct real zeros in [−R,R] across the two transforms.

## RS1280C · PROVED · No fractional span saving at vanishing error

Let W_n=2(ceil(16√n)−1). If common sources of spans L_n yield both targets with infidelities tending to zero, then

    liminf L_n/W_n ≥ 2.

Suppose instead that a subsequence has L_n/√n→L<64. Pass to convergent mixture parameters. Translate the source support to start at zero and divide all charges by √n. RS1280A supplies residual laws with uniformly bounded scaled supports after adjusting for the known target offset. By compactness pass to weak limits. Convolution is continuous for these compactly supported laws, so the source limit is a convolution of each target limit with its own residual law. Its characteristic function must vanish at every zero just counted.

Center the source interval to [−L/2,L/2]. Its entire characteristic function F satisfies F(0)=1 and |F(z)|≤exp(L |Im z|/2). For a disk radius R avoiding zeros on its circle, with N(t) the number of disk zeros inside radius t including multiplicity,

    ∫₀ᴿ N(t) dt/t = average_θ log|F(R exp(iθ))| ≤ LR/π.

For completeness, divide F by the factors z−z_j for its interior zeros. The log modulus of the remaining nonzero analytic function has the mean-value property. Each removed factor has circle average log R by the convergent logarithm series for |z_j|/R<1. Subtracting the value at zero gives Σ log(R/|z_j|), the integral on the left. The growth bound integrates using the mean of |sin θ|. The lower zero count forces 64R/π−O(log R) on the left, impossible as R grows. The upper span 2W_n is attained exactly by CF1279A. Equivalently each fixed fractional saving forces a positive asymptotic worst-choice infidelity floor by subsequence contradiction. This is not a finite numerical floor.

## RS1280D · PROVED · Small savings remain possible

As a control, project the exact convolution source onto its central interval, removing r_n integer sites at each end, then normalize and use the original two conversion maps. The fidelity for either choice is at least the retained mass by global overlap and projection. For r_n=o(√n), both outer regions see only backgrounds. At distance j grid sites from an outermost site the respective masses are bounded by constants times (j+1)²/n^(3/2) and (j+1)³/n² from the cosine endpoint behavior and Riemann normalization. A removed convolution endpoint requires both offsets below r_n. Hence the lost probability is O((r_n/√n)^7) for r_n≥1. Taking r_n=floor(n^1/3) gives o(1/n) infidelity and span 2W_n−2r_n.

The output vectors including residual systems are within o(1/√n) of the ideal products, so the root-risk and clipped calibration comparison of LP1278C applies after disposal (purify for the root-risk bound and use trace-distance contraction for calibration probabilities). The preparation maps keep delivered charges in the unary ladder. Thus these subleading savings retain the strict sensing separation. The general lower bound concerns fidelity to those pure states. A different preparation adequate only for the two sensing tasks could evade it.

## OPEN

Bound the floor at experimentally relevant n or replace fidelity with a direct performance constraint. The [exact check](checks/span.py) covers auxiliary inequalities and a discrete convolution tail control. Priority and physical addressability remain open.
