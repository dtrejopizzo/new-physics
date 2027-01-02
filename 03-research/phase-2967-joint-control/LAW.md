# Joint control bounds independent of bank dimension
## Record check
[Design](DESIGN.md), [screen](bibliography/), [action](../phase-2966-aperture-action/LAW.md), [rotation](../phase-117-rotating-capture/). Reopen 2966-7. Price internal rotation separately. Numerical examples are analytic design checks.

## JC2967A · CONDITIONAL · Frontier
Use AA2966A in normalized time. Peak coupling norm P (peak rate P²), coupling Lipschitz cap S, zero coupling at both ends, and internal Hermitian generator norm cap Ω almost everywhere. No generator slew cap. Optimize over all finite bank sizes. Let W=BT and U* denote the supremum of common intensity attainable on four freely chosen band modes. The band, incident line and final bank access are unchanged. The following hierarchy concerns this envelope model only.

## JC2967B · PROVED · A joint exclusion and exact objective
For any prescribed bank let M map the incident band into the terminal bank. The best common intensity is σ₄(M)². Necessity follows by restricting to any feasible four-plane and using min-max. For sufficiency take the first four right singular vectors, scaling each by σ₄/σ_j and completing its norm with a different orthonormal vector in ker M. The kernel has infinite dimension, orthogonal to the nonzero right singular space. Zero rank-deficient value is immediate. Smooth interior band spectra have the same supremum: approximate the four-plane by smooth vectors, orthonormalize, take the restricted singular vectors and pad using smooth vectors satisfying the finitely many orthogonality and kernel equations. No numerical basis truncation is assumed.

All couplings satisfy ‖H(s)‖≤min(P,Ss,S(1−s)). Integrating its square gives the sharp scalar action ceiling S²/12 if 2P≥S, and P²(1−4P/(3S)) otherwise. Equality for the scalar envelope uses a fixed direction, with no claim of mode optimality. At W=6 and the AA2966 threshold the pair P=5,S=20 passes both separate necessary tests but has joint ceiling 50/3<17. This excludes every finite bank and every Ω.

## JC2967C · PROVED · Finite skeleton
Move to the interaction frame: if Q'=−iD Q with Q(0)=I, the effective coupling x=Q*H has no internal generator and final rotation does not change singular values. Use h=1/m, Ωh≤1, P²h≤2. In dimension m+1 optimize over vectors x_i for i=0,…,m with endpoints zero, norms ≤P, and per-edge unitaries R_i satisfying

    ‖R_i−I‖≤Ωh,    ‖R_i x_{i+1}−x_i‖≤Sh.

Every physical bank gives feasible samples. Initially take R_i=Q_i*Q_{i+1}. To reduce dimension embed the span of all samples isometrically into the stated space. On each edge one needs only the image of x_{i+1} under R_i. Equivalently choose a vector y of the same length within Ωh‖x_{i+1}‖ of x_{i+1} minimizing distance to x_i. On the real unit sphere this is the point towards x_i on a shortest great circle, stopping at the chord cap or at its direction. This follows from the spherical triangle inequality. Antipodal, zero and parallel cases may use a perpendicular direction or the identity. It lies in the available complex space. For unit vectors a,b, there is a unitary sending a to b with ‖R−I‖=‖a−b‖: write b=αa+βe with β real nonnegative and use columns (α,β), (−β,conjugate α) on that plane. Its Hermitian part is Re α times identity there. Extend by identity. This proves feasibility after dimension reduction.

Conversely chain Q_{i+1}=Q_i R_i using shortest unitary logarithms on each interval. Interpolate the lab coupling linearly between Q_i x_i and Q_{i+1} x_{i+1}. This respects P,S exactly. The required generator norm is ≤2 asin(Ωh/2)/h≤Ω+Ω³h² by integrating (1−u²)^(−1/2)≤1+2u² on [0,1/2]. Clipping that generator back to Ω changes the terminal map in operator norm by ≤Ω³h². Indeed for unit L² input, bank norm is ≤1 at every time by passive energy balance, and the difference evolves with a contractive propagator forced by the generator difference on that trajectory. Squared singular values thus change by ≤2Ω³h². This realization uses at most m+1 levels.

## JC2967D · PROVED · Computable error
Write A=P²/2, L=S+(Ω+Ω³h²)P. In either direction x is L-Lipschitz. For each cell put B_i=x_i x_i*/2. Approximate the exact terminal kernel k(s)=V(s)x(s) by k_i equal to the product of I−hB_j for j>i (latest on the left) applied to x_i. Each factor is contractive. On one cell the exact transition differs from I−hB_i by at most h²(PL+A²/2): variation of the coefficient costs ≤PLh², and integrating the transition's displacement from identity costs ≤A²h²/2. Telescoping products, omitting the current partial cell and sampling x give

    ‖k(s)−k_i‖≤δ=h[L+P(A+PL+A²/2)].

Compute the fourth largest eigenvalue of

    h² Σ_{i,j=0}^{m−1} k_i k_j* C_ij

with symmetric rational C_ij approximating W sinc(πW(i−j)h) to h. This is the time-domain kernel of band projection on normalized time, sinc(z)=sin(z)/z. For rational W such constants can be enclosed by the cosine integral Taylor bound and Machin series of AC2965D with increasing degree. Replacing both arguments by left endpoints changes their difference by at most h and hence kernel value by ≤4W²h. Both exact and sampled columns have norm ≤P. Integrating the two kernel differences and applying min-max gives an error ≤2PWδ+P²(4W²+1)h in the squared singular objective.

For m≥3 let J_m be the maximum of this finite objective under C. For rational budgets it is a compact real semialgebraic optimization: use real and imaginary coordinates, positive semidefinite matrix inequalities for norms, and four orthonormal columns with compressed matrix ≥ the proposed level times identity. Rational decision by real quantifier elimination and bisection therefore suffices in principle. By C and the preceding estimate,

    |J_m−U*| ≤ 2PWδ+P²(4W²+1)h+2Ω³h².

This is a two-sided convergence guarantee including growing bank dimension. It neither implies efficient execution nor resolves equality at a prescribed threshold with finite m.

## JC2967E · PROVED · The internal resource
At P=5,S=20 ramp to 5 in 1/4, hold until 3/4 and ramp down. Keep lab direction fixed. On [1/4,1/2] rotate the interaction frame through a right angle by a constant two-level generator of norm 2π<7. Effective endpoints are orthogonal with displacement 5√2>20/4. Thus a slew bound imposed directly on the interaction-frame vector would reject a legal control at Ω=7. This establishes a difference of admissible paths, not strict improvement of the optimized value.

## JC2967F · NUMERICAL · Limits of the replay
[Rational replay](checks/control.py), [output](experiments/control.txt) verify the scalar exclusion, rotation inequalities and illustrative error allowances at P=5,S=20,Ω=7,W=6. The printed mesh sizes are inputs to the error formula only. No large finite optimization ran. At m=10⁹ the allowance is below .000117. The analytic exclusion in B needs no mesh.

## JC2967G · OPEN · Practical frontier
The certified hierarchy is too expensive for direct large meshes. Next seek a continuum dual obstruction using the temporal distribution of capture, stronger than integrated action even when the joint scalar ceiling passes. Keep physically distinct limits on the coupling and the internal Hamiltonian. Priority and hardware validation remain open.
