# A finite third-port separation with quantum memory
## Record check
[Design](DESIGN.md), [screen](bibliography/), [two-port model](../phase-2151-memory-match/LAW.md), [pointer transfer](../phase-2128-finite-risk/LAW.md). Radius and shrinkage were tuned after exploration. The initial generic curvature cap 3/(1−r)² failed to certify both designs at H=.3. Independent review open.

## ST2152A · CONDITIONAL · Comparison
Use MM2151A with the same unknown stationary bath rectangle and classical adaptive loader and filter choices, but N=99600 independent inputs and the continuous ball |h|≤H=.3, h=√N s. Compare worst squared error for s. Grant the two-port strategy perfect controls and arbitrary finite quantum memory growing without a bit budget. It must trace port three before access. The triple side uses FR2128A with 30 persistent logical pointer qubits. This tests a finite weak ball, not the intermediate annuli or AE2150's larger ball.

## ST2152B · PROVED · Likelihood curvature
Fix the minimum bath. Write r=H/315≥H/√N. For a two-port site at center let σ be its state and T_j the derivatives in unscaled incident coordinates. Then

    Σ_j (σ^(−1/2) T_j σ^(−1/2))² ≤ C₀ I,
    C₀=1+4k²/(p_10 p_01),   k=η·.99/16,

using the matched central populations of MM2151B. The longitudinal term costs at most one by positivity. Each transverse term is a two-entry off-diagonal with amplitude at most k√(2l), l the total filter overlap power. The 10 population is unchanged with l (first occupancy requires source one), and the 01 population is at least l times matched by the mixture formula. This proves the bound also at l=0. Rotation preserves the sum of squares. At a displaced state σ_s≥(1−r)σ, summing T_j σ_s⁻¹ T_j and whitening again costs at most C=C₀/(1−r)².

Every event probability p(h) of an adaptive transcript obeys Δ_h p≥−C p. Indeed for each fixed classical branch its unnormalized probability is a positive linear functional of the tensor product of the successive two-port states with branch settings frozen. This follows by composing the conditional instruments on memory and fresh inputs, without normalizing intermediate states. For continuous branches take densities of the instrument maps against their Choi trace measures (positive matrix densities in finite dimension), then integrate. Random choices are independent kernels at fixed history. Conditional products are polynomials in h of bounded degree N. Integration commutes with derivatives by finite-dimensional polynomial interpolation using finitely many interior points with integrable probabilities. For each product whiten its Laplacian by the product state. With B_ij the displaced whitened site derivatives, extended by identities, this gives

    N⁻¹ Σ_j [(Σ_i B_ij)² − Σ_i B_ij²] ≥ −C I

by affinity. Applying the positive functional proves the assertion. This proof does not assume independent classical outcomes.

## ST2152C · PROVED · Transfer from ball to sphere
Let m(t) be the spherical average of any event probability at radius t. Then m''+2m'/t+C m≥0 by angular integration. For f(t)=sin(√C t)/(√C t), f(0)=1, the derivative of t²(f m'−m f') is nonnegative and the initial value is zero. Thus m/f increases while f is positive. With z=C H²<1 the uniform ball law of the transcript is dominated by the sphere law times

    F=(1−z/10+z²/280)/(1−z/6).

Indeed integrate m(t)≤m(H) f(t)/f(H) against 3t²/H³ and use the alternating Taylor bounds through degree four above and degree two below.

## ST2152D · PROVED · Finite converse
Under the uniform sphere prior the first-moment measure of h and the record is H²/3 times the ball average of the record likelihood gradient by the divergence theorem. Equivalently the gradient measure averaged on the ball has density equal to the conditional expectation of the h-score given the record in that ball experiment. By conditional Jensen its squared norm integrated against the ball record law is at most the ball average Fisher trace. Changing its reference measure to the sphere law costs at most F in the squared integral by C. Hence the sphere posterior mean has expected squared length at most H⁴ F (J+P)/(9(1−r)), by MM2151B–C's memory recursion applied to the ordinary three coordinate derivatives at fixed bath, divided by N for h. Here P=P(1/2). Subtract from H² and divide by N for the two-port minimax lower bound. This covers arbitrary biased decisions and uses neither a split path nor a scaling limit.

## ST2152E · CONDITIONAL · Three-port receiver
Keep the 83 batches of 1200, 1024 signed frequencies per axis, midpoint offsets, diffusion allowance and common gain interval [.997,1.003] of FR2128A and UB2127A. Use raw report .0279 times the mean of the per-site pointer averages in the original frame, then project onto the ball. Set both tag coefficients to zero. Use no paired faults beyond diffusion in the base risk. For the stress test allow total variation 1/200000 on the entire final record uniformly, costing at most 4H²/(200000 N) after projection, with invalid reports mapped to zero. This is a required model tolerance, not a measured hardware precision.

## ST2152F · NUMERICAL · Replay
[Code](checks/control.py), [output](experiments/control.txt). Reuse FR2128's rational fixed-point contractions, Bernstein upper procedure and homogeneous transfer allowance 201·10⁻¹⁴ times squared augmented coefficient length. The replacement endpoint X=H²/N is exact and smaller than the original radius squared, so the previous uniform error bounds still apply. The printed carry diagnostics are inherited and not used for a paired-fault claim. All lower formulas use rational arithmetic. Risk entries below are in units 10⁻¹⁶ for s. Relative savings are rounded down from unrounded bounds.

| Capture | Two-port lower | Triple upper | Stressed upper | Base savings ppm | Stressed ppm |
|---|---:|---:|---:|---:|---:|
| .90 | 8996986304 | 8996585052 | 8996765775 | 44 | 24 |
| 1 | 8991498041 | 8990436641 | 8990617364 | 118 | 97 |

The positive margins concern minimax risk within the specified interface. They do not imply statistical resolution of the difference in a single acquisition or certify inherently nonclassical correlations.

## ST2152G · OPEN · Next decision
Seek a finite comparison at larger radii or a general obstruction to the needed scale under matched memory. The annular constants and the earlier individual benchmark have not been transferred. The macroscopic gate, physical reliability and independent priority remain open.
