# From one signed contrast to a continuum of incident states
## Record check
[Design](DESIGN.md), [screen](bibliography/), [2878-7](../phase-2878-pilot-axis/LAW.md), [drive](../phase-2813-driven-slew/LAW.md), [soft port](../phase-2822-soft-opening/LAW.md), [rotation](../phase-2877-drive-symmetry/LAW.md), [weak aperture](../phase-2875-short-sea/LAW.md).

## BC2879A · CONDITIONAL · Experiment
Use the sharp positive-band orthonormal pair U,W of SG2777B in [source](../phase-2777-source-geometry/LAW.md). Inject exactly one electron with arbitrary density ρ=(I+r·σ)/2 on their span, |r|≤1, above either vacuum or the sharp filled half-line. Equivalently mix Slater additions by the spectral decomposition. Repeated independent identical preparations, including known I/2 references by randomizing orthogonal sources, are assumed. No external phase probe is added to a target. Use the nominal DS2813B rows with uniform .8 transmission and the SO2822 stationary perturbation budget for each rotated command. Require DS2877B–C covariance of nominal controls and common response, with any implementation residual within the stated row error separately for each setting. Target and reference share each setting's transfer. No thermal blocking, visibility drift or arbitrary unknown input basis. This changes the source contract of PV2778.

## BC2879B · NUMERICAL · Transfer inputs
Let B be the nominal attenuated two-row map restricted to U,W. The real frame before circular analysis has real overlap matrix by conjugate reflection (a common row basis change does not affect determinant modulus). The signed contrast on σ_y/2 is twice the positive eigenvalue of Bσ_y B*/2, equal to |det B| by the real two-by-two alternating form identity. DS2813B therefore gives |det B|≥.8·.06698=.053584. SS2875E gives tr B*B≤.2. The nominal filled single-sector probability at I/2 is below .075357 including the 10⁻⁹ padding by [DS2813 replay](../phase-2813-driven-slew/experiments/control.txt) and its reflection equality for the two circular inputs. SO2822D–F gives row error ε≤.000272 including guards (its [script](../phase-2822-soft-opening/checks/control.py) bounds (.64+err)err below .000173804, hence err<.000272). Attenuation cannot enlarge this bound. These are inherited certificates, not new device data.

## BC2879C · PROVED · Three independent coordinates
For each axis j measure the signed occupation difference after nominally rotating σ_j into the counting basis. Double and empty outcomes give zero. These are three alternative commands on separate copies. The one-body output is A+BρB* with A independent of r, by linearity of the one-body expectation. Subtracting the mixed reference leaves mean vector Dr with

    D_jk = tr(σ_j B σ_k B*)/2.

For singular values p,q of B, input and output unitaries act orthogonally on traceless Hermitian coordinates by preservation of the trace inner product. Direct substitution of diag(p,q) gives diagonal entries pq,pq,(p²+q²)/2. Hence the least singular value is EXACTLY |det B| even at strong imbalance. The discarded scalar part does not affect this calculation. A calibrated matrix for this protocol means the nominal D computed from the specified profiles and rows, not a fitted unknown plant.

## BC2879D · PROVED · Contrast under perturbations
In each setting undo its nominal output rotation in notation. The actual restricted map differs by E of norm at most ε. For any unit Bloch direction u the trace norm of u·σ/2 is one. Expanding the two-sided product bounds each row error in D by c=(2√.2+ε)ε using trace duality. Thus actual mean matrix D' differs in operator norm by at most √3 c<.000423, even for different static errors across settings. Its minimum singular value exceeds .05316. This proves injectivity at fixed plant. Unknown plant changes can still mimic nearby input changes. The nominal inverse incurs bias at most .000423/.053584 before projection.

## BC2879E · PROVED · Noise
At I/2 the ideal single mass is ≤.1 for vacuum by B and ≤.1 for the sea by B's inherited bound in section B. Rotation preserves number. For either background the single probability is affine in the incident density, so its maximum is at most twice the central value (average opposite Bloch points). To transfer the bound, the full incident one-body operator is a contraction. Actual and ideal output covariances differ in norm by ≤2ε since both full row operators contract. For pure additions the single mass equals λ₁+λ₂−2λ₁λ₂ for the two covariance eigenvalues by Wick. Each ordered eigenvalue moves by at most 2ε by the Rayleigh extrema, and each partial derivative is bounded by one. Extend the 4ε error by mixing pure inputs, without assuming Wick for mixed additions. Thus target and reference variances sum to at most .3+8ε for each axis.

## BC2879F · NUMERICAL · Reconstruction
Spend 16666 targets and 16666 references per axis, 99996 shots total. Form the three differences of sample means, apply the nominal inverse and project onto the closed unit ball. Projection cannot increase error to a true point in the ball by the radial projection identity. Before projection variance and squared bias add, giving

    sup E |rhat−r|² ≤ [3(.3+8ε)/16666 + .000423²]/.053584² < .139².

[Exact arithmetic](checks/control.py) checks the rounded constants. Trace distance is half Euclidean Bloch distance by diagonalizing the traceless difference, hence root mean squared trace distance below .0695. The guarantee is in mean square, not a confidence radius. The equivalent physical packet density on the original band follows by the known isometric embedding.

## BC2879G · OPEN · Comparison
Both backgrounds satisfy the same guarantee. It neither orders their optimal tomography risks nor detects a nonclassical advantage. The two-orbital continuum leaves higher orbital leakage, thermal injection and unknown source calibration unresolved. Next test whether the midpoint binary ordering extends to the full local information matrix at I/2 under a common measurement schedule.
