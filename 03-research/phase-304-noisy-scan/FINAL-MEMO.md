# CLOSED · A common resolution rate for two finite-aperture inverse problems

## Record check

[303-2](../phase-303-merging-windows/FINAL-MEMO.md) reopens under regularity. [Search](bibliography/). Priority OPEN throughout. The derivative experiment and the count experiment have different unknowns. Neither is asserted to implement the other.

## RES1 · PROVED · Finite extrapolation lemma

Use dimensionless angular frequencies u in [−1,1] and unit time aperture. Write F_g(t)=∫ g(u) exp(iut) du. Suppose g has uniformly bounded magnitude and Lipschitz constant on this interval, with no smoothness across the band edges required. Given complex errors at most ε on J=32m equispaced samples in any fixed positive-length interval inside [−1,1], one can reconstruct g in L²(du) within

    C/m + C√m [ (C m)^J ε + 3^(−J) ].

Constants do not depend on g,m,ε. Indeed interpolate at frequencies t=±πk/2, 0≤k≤m. The sum of absolute Lagrange weights is at most (Cm)^J: each numerator is bounded by (πm/2+1)^(J−1), and the reciprocal denominators sum to (2(J−1)/interval length)^(J−1)/(J−1)!. The exact interpolation remainder applied separately to real and imaginary parts is bounded by C(πm/2+1)^J/J!, since every real-axis derivative is bounded by the L¹ norm. Use J!≥(J/e)^J by integrating log. These values yield coefficients against cos(kπ(u+1)/2), with the constant normalized by 1/√2. The omitted squared tail is O(m⁻²) by integration by parts against the sine basis and Bessel applied to the weak derivative. Orthogonality gives the claim. The same pointwise bound holds on the whole extrapolation interval for F_g.

For S=log(1/ε) large take m=floor(S/(128 log S)). The amplification times ε is at most exp(−S/2) eventually, giving order log S/S. These constants are conservative and the rule is asymptotic.

## RES2 · PROVED · Noisy critical derivatives

Restrict CGP4 to even 0≤m(u)≤1, Lipschitz constant ≤1 within the band, zero outside, with top eigenvalue 1/9 on I=[−1/2,1/2]. The data are the critical-span slopes ρ(x) with deterministic absolute error ≤ε. The minimax L² error is Θ(log log(1/ε)/log(1/ε)), even allowing arbitrary additional slope queries for the lower bound.

For the upper bound the compression kernel is (2π)⁻¹ F_m(x−y), between cos(1) and one times its diagonal. Thus it has a positive simple normalized top mode by the absolute-value argument of NCL2. Put f equal to that real even mode divided by its right endpoint value. The eigenintegral bounds f between cos(1) and 1/cos(1). The observed slope is f². Clip and take square roots at the RES1 nodes inside [−1/4,1/4]. With P(u)=∫_I f(x) exp(−iux) dx, g=mP has uniform Lipschitz and magnitude bounds and P≥cos(1)cos(1/2). The eigenintegral gives F_g=2π f/9 on I. RES1 reconstructs g and supplies uniform interpolation of f on I. Integrate that polynomial to estimate P, clipping its real part below at the known floor. Division then has the same L² order. This assumes a derivative oracle, with no claim that ε is a per-shot uncertainty.

## RES3 · PROVED · Moment adversaries

Partition [0,1] into 2n cells of length w=1/(2n). On each use a triangular tent of slopes ±1 vanishing at both ends, reflected evenly to negative frequencies. Choose coefficients in [−1,1] so the sum v kills moments of degrees 0 through n−1 and at least n coefficients have modulus one. Indeed start at zero and move in a nonzero null direction fixing saturated coordinates until another saturates, possible whenever more than n coordinates remain free. Then

    ||v||∞ ≤ 1/(4n),     ||v||₂² ≥ 2n w³/12 = 1/(48n²).

The resulting function is 1-Lipschitz. The compressed covariance difference with multiplier v has kernel and trace norm each bounded by e ||v||∞/(π n!). Expand exp(iu(x−y)) in powers. At order j the kernel monomial (x−y)^j has trace norm at most one as an integral operator: binomial expansion gives rank-one terms whose norm products are bounded by (1/2)^j before binomial weights. The same pointwise bound holds. Sum the factorial tail absolutely.

For RES2 take the constant critical mask c of CGP4 and perturb by ±v/2. Normalize each multiplier by its own scalar to return the top to 1/9. The factors differ from one by O(1/n!) by the operator estimate, so both masks are admissible for large n (0<c<2/3), separated by order 1/n. The normalized positive eigenvectors differ from the baseline by O(1/n!) in L²: project the eigenvalue equation onto the orthogonal complement of the baseline top line and invert there using its fixed gap, then use normalization. The kernel bound in the eigenintegral gives the same uniform error, including endpoints. Consequently both derivative profiles lie within O(1/n!) of the baseline everywhere. For n=ceil(2S/log S), factorial growth hides both in the ε tube, proving the lower bound by identical replies and the triangle inequality.

## RES4 · PROVED · A calibrated electron-count experiment

Consider independent preparations of a stationary gauge-invariant quasifree field with unknown occupation m on [−1,1] in the same Lipschitz box, now without the evenness or critical normalization restrictions. Its covariance on I is the compressed multiplier above, a positive contraction. It has finite trace by factoring through the square-integrable restricted Fourier kernel times √m. Diagonal occupation probabilities define a normal Fock state since their sum is finite. This models a band of stationary occupations, not an arbitrary isolated electron wavefunction.

For N copies the minimax expected L² error is Θ(log log N/log N). The upper bound uses one count per shot with unknown stationary affine response b+a p for ideal probability p, a≥a₀>0 known lower bound and 0≤b≤b+a≤1. Include trusted empty and filled mode controls at the same response, charged within N. The lower bound even allows noiseless arbitrary joint measurements on the N aperture states.

**Upper bound.** Choose a fixed real nonnegative unit pulse v supported on [−1/16,1/16], for instance a normalized squared cosine cos²(8πx) there and zero elsewhere. At a delay t in [1/4,3/4] place disjoint translates at ±t/2. Measure the occupation of their normalized sum with relative phase 0, π, π/2 or −π/2 on separate copies. All modes have bounded first derivative uniformly in N. Opposite phase differences recover twice the real and imaginary parts (with sign set by ordering) of the covariance cross entry. By Fourier translation this entry in left-right order is F_g(−t)/(2π) with g=m|∫v(x) exp(−iux)dx|². The weight is smooth and bounded below by (cos(1/16)∫v)². Apply RES1 to the negative delay interval.

Use ε=N^(−1/4) in the node schedule. Split N equally up to rounding among 4J signal settings and two controls. Each empirical frequency differs by at most ε except with total probability ≤2(4J+2) exp(−2 floor(N/(4J+2)) ε²) by the bounded range exponential argument of SHC3. Subtract the control frequencies to estimate a, clipping below at a₀. Signal differences cancel b. The transformed errors are O(ε) with constants depending on a₀. Divide by the pulse weight and clip the reconstructed real profile to [0,1]. Uniform bounded loss on the exceptional event gives the expected rate. The phase choices require controlled internal interference and fresh copies. This is not joint readout of four incompatible settings on one copy.

**Lower bound.** For two gauge-invariant quasifree states of trace-class covariances A,B, their trace distance (half trace norm) is at most ||A−B||₁. Here is a finite-mode proof and passage to the aperture. Differentiate the density along the covariance segment. The entries are polynomials by the normal-ordered Wick determinants, which span the observable space via the CAR. In a basis starting with a chosen unit vector, the derivative in the direction of its rank-one projection is the occupied minus empty projector on that mode tensored with the quasifree state compressed to the rest. Indeed normal words without both first-mode factors have zero derivative. With both present the determinant cofactor removes that row and column, giving exactly the remaining moment after moving the pair together with the CAR sign. This also holds at a boundary by polynomial differentiation. The derivative has trace norm two. Diagonalize the difference, use linearity, triangle inequality and integrate. In the continuum, retaining increasing finite mode spans and replacing the complement by vacuum converges in trace norm: these channels fix operators supported in any earlier finite Fock subspace and those operators are trace-norm dense. Compressed covariance differences have no larger trace norm. This proves the distance bound without assuming commuting covariances.

Choose m±=1/2±v on the band. Tensor telescoping gives trace distance at most 2Ne ||v||∞/(π n!) for N copies. The total variation of any measured laws is no larger by the effect bound. Independent controls carrying no profile information cannot increase it. Integrating the triangle inequality over their common probability mass gives worst expected error at least ||v||₂ times one minus this distance bound. Taking n=ceil(2 log N/log log N) proves the asserted matching order.

## RES5 · PROVED · A finite obstruction

At N=100000, n=10 the joint trace distance is below .0014, and the worst expected L² error exceeds .0144 in dimensionless units. [Exact inequalities](checks/resolution.py), [receipt](experiments/resolution.txt). This is an absolute norm, not a percentage. The bound applies even to a known ideal receiver. The upper rate gives no matching numerical guarantee at this N.

## OPEN

Determine a finite upper guarantee under the same shot cap and quantify delay precision, mode synthesis, memory and drift. Stationarity, known band support, independent copies and the affine calibration law are substantive restrictions. The pure-packet Pauli problem and interacting backgrounds remain open.
