# An oracle-free saddle at reflection
## Record check
[Design](DESIGN.md), [screen](bibliography/), [global obstruction](../phase-2029-global-separation/LAW.md), [design law](../phase-2028-phase-design/LAW.md). The radius was selected after deriving conservative constants. No priority claim.

## RS2030A · PROVED · Uniform brightness
Use exactly the two-clock model of GS2029, writing the captured vector as √g v(θ), with unit-gain excess T(θ)=‖v(θ)‖². Each arm at zero has real response in [0.392,0.538]. Indeed the endpoint coordinates in GS2029C sum to at most 1.017 and at least 23/24 since
    cos(ax)+β(1−cos x) ≥ 1−a²x²/2+a²(x²/2−x⁴/24).
The positive endpoints lie between 0.411 and 0.511. Subtract 0.465 from every arm response in each of the two rows. The constant part has vector norm at most 0.465 by contraction of the recombiner on the common splitter. The residual has norm at most √2 times 0.073 by the row absolute sums. Thus ‖v(0)‖<0.575 uniformly, including continuous splits by closure. Also ‖v‖,‖v'‖≤1 by contraction since the two orthogonal packet components have squared norms summing to one. In particular |T'|≤2.

## RS2030B · PROVED · Least favorable box corner
Let b₀=0.054, g₀=0.9. For any Hermitian two-mode H, let R=dΓ(H) be measured by rotating then counting. At zero, with a=v*Hv and c=v*H²v,
    E R=b Tr H+g a,
    Var R=b(1−b)Tr H²+(1−2b)g c−g²a².
Diagonalize H and use the negative occupation covariance of GS2029B. Dividing variance by g² gives a decreasing function of g. Its b derivative has numerator (1−2b)Tr H²−2g c≥0 by A. The phase slope divided by g is independent of the nuisances. This is a simultaneous worst corner for every such linear score at zero.

## RS2030C · PROVED · Fixed paired design
At that corner choose one coherent maximizing design of FD2028B and its score H from GS2029A. Write F₀ for its information. Allocate half the trials to this setting and half to its complex conjugate including the readout basis. Compare R in the two settings by subtraction. The conjugate has the original law at −θ since the delay responses of both even components are real. The half-difference of expectations equals g h sin θ with h=F₀/g₀, by the first harmonic form and the score identity at zero. For the sample half-difference D, N Var D at zero is at most g²h²/F₀ by B. Both nuisance derivatives vanish. Cauchy–Schwarz against the phase score projected off nuisance scores therefore gives at least F₀ efficient information per trial. No unknown parameter selects the apparatus. At the corner no design can beat F₀ under the specified classical-feedback capture rules, by FD2028B. This proves an exact maximin value at reflection for even N.

## RS2030D · PROVED · Internal calibration
By CC2027A the balanced endpoint design gives F₀≥4(0.9·0.019)²>0.001. FD2028A gives F₀≤160 T(0) since the squared total derivative is at most 4T, squared determinant at most T, and both denominators at least b₀(1−b₀) (λ<1/2 by A). Hence T(0)>1/200000 and F₀<160. For |θ|≤10^(−23), each t=gT(±θ)>0.000004.
In the first setting let M be mean total occupation and B double probability. Then M=2b+t, B=b(b+t). Thus t=√(M²−4B) and b=(M−t)/2. Given t, the ratio E D/t=h sin θ/T(θ) is strictly increasing here by A and the lower bound on T. This identifies θ and then g. These are population inversions, with no claim of unbiased plug-in estimation.

## RS2030E · PROVED · A finite-record tangent bound
At each parameter point form the centered linear statistic U from first-setting sample averages of total and double occupancy with coefficients M/t and −2/t. Freeze these coefficients and centering constants when differentiating. Its expectation differential is dt. Since the two ranges are 2 and 1 and M≤1, √N sd(U)≤2√2/t≤3/t. The statistic
    D − (h sin θ/T(θ)) U
with frozen coefficient has zero nuisance slopes and phase slope gh(cos θ−sin θ T'/T). Its absolute slope is at least gh(1−10⁶δ) for δ=10^(−23). Frozen statistics are witnesses for a Fisher bound, not estimators supplied with the true parameters.

## RS2030F · PROVED · Stability
From B the variance change in either arm relative to reflection is at most 6δ Tr H² by differentiating a,c. At the corner F₀≥0.05 Tr H² since a²≤T c and 1−2b₀−g₀T>0. Thus √N sd(D)≤(gh/√F₀)(1+100δ) using C and √(1+x)≤1+x/2. The correction in E adds at most a fraction 3√F₀ δ/t²≤3·10¹²δ of gh/√F₀ by the triangle inequality. Consequently efficient information per incident trial is at least
    F₀ (1−10⁶δ)²/(1+100δ+3·10¹²δ)² > (1−10^(−10)) F₀.
The score projection argument uses the entire finite product distribution, including its nuisance directions.

## RS2030G · PROVED · Worst-case separation
For any direct strategy the infimum over this box and interval is at most its known-nuisance value at the corner and zero, bounded by (1−6·10^(−10))F₀ by GS2029G and conditional score additivity. Hence the fixed coherent protocol separates worst-case efficient information with 50000 trials per setting, no extra calibration and no pilot. This compares infima, not every pointwise pair. The interval is far below practical resolution. Even with known nuisance the local unbiased standard deviation at the corner is at least 1/√(160·100000), whereas a constant zero estimate has squared error at most 10^(−46) on this interval. A risk advantage or a macroscopic effect does not follow. The optimizing hardware is specified variationally and coherent storage is unpriced.

## RS2030H · NUMERICAL · Constants
[Exact checks](checks/control.py) and [output](experiments/control.txt) use rational inequalities. The controls bound the brightness, corner coefficient, minimum excess and final relative loss. They do not synthesize a device or simulate data.
