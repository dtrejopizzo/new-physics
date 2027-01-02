# Growing anchors on a diffuse partner band
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [FD2460](../phase-2460-feedback-depth/LAW.md) with a scale-dependent occupation assumption for the constructive side. Measurements use [CP2419E–F](../phase-2419-capped-pairing/LAW.md).

## GA2461A · CONDITIONAL · Band model
Fix B≥2 batches, 0<s<1/2, known visibility bounded below, unit efficiency, four slots and the FD2460 informative channel, with clean passive trials available. Use the continuum star class with no other anomalous entries, arbitrary neutral nuisance subject to the following constraint. For the first D partners write x for the conjugated pairing column, r=‖x‖², and R for their occupation matrix in the same contraction convention. Require
    R ≤ C₀(I/D+xx*)
for fixed C₀≥2. Keep squared tail ≤D^(−2s) and the original ordered shell bounds. Put
    p=max(4s+1+1/B,2s+2), D=ceil(A N^(1/p)), ε=D^(−2s)
with sufficiently large fixed A. This is a sequence of band classes. No uniform envelope across all resolutions of the same source is required. FD2460's hard star family at d=D has R=(1/2−2t²)I/D+2xx* and is included.

## GA2461B · PROVED · Random flag of subspaces
Draw nested complex Haar subspaces of dimensions m_i=ceil(D^(i/B)), i=1,…,B. Write x_i for the coordinates projected into stage i. With failure O_B(1/m₁), all squared lengths lie between r m_i/(2D) and 2r m_i/D. Indeed squared coordinate fractions of a Haar direction are uniform on the simplex by normalizing independent complex Gaussians (squared radii are independent exponentials and the radial change has Jacobian proportional to total radius to power D−1). Integrating the first m coordinates gives mean m/D and variance m(D−m)/(D²(D+1)) by the beta integral, with deterministic endpoint m=D. Apply Chebyshev. For B large the polynomial failure may exceed ε, so use the stronger estimate: for a sum of n exponentials, deviations outside [0.8n,1.2n] have probability ≤2 exp(−c n) by applying Markov to exp(±0.1 sum) and using (1∓0.1)^(−n). These bounds on partial and full sums imply the stated interval and exponential failure. Zero signal is trivial. The compressed occupation on a good stage has trace ≤C m_i/D since r≤1.

## GA2461C · PROVED · First estimate
Use comparable trial counts n of order N per batch, reserving separate final normalization trials. Constants may depend on B,A,s and the visibility floor. In dimension m=m₁ apply CP2419E's Hermitian exchange score divided by visibility. Its quadratic second moment is ≤C m²/D by replacing the trace bound two by C m/D in the proof there. Thus CP2419F's 32m median blocks and quarter-net give a positive rank-at-most-one estimate of x₁x₁* with operator error
    C √(m³/(DN)) ≤ C ε m/D
except with probability exp(−c m), since N is comparable to D^p and p≥4s+1+1/B. In detail the block variance is O(m³/(DN)), the individual failure at a sufficiently large multiple of its square root is ≤1/16 and the union bound costs at most (81/2³²)^m. Fit by minimizing the maximum net residual as there. Its unit leading direction captures at least half the projected squared mass for r≥C' ε by comparing Rayleigh quotients. At a zero fit choose any unit direction.

## GA2461D · PROVED · Direction growth
At stage i≥2 write m=m_i, l=m_(i−1), and h for the previous unit direction embedded in this band. Let a=h*x_i. For a good previous direction |a|²≥r l/(4D); the nested projection bound gives |a|²≤2r l/D. Use the CP2419E coincidence filter with one random sign line u in m dimensions and the other fixed at h. After division by visibility v the score 4m z C u/v has mean x_i conjugate(a) by the same phase filter and sign isotropy. Here C is the click indicator and z the cube root with the exchange orientation of CP2419E. The second-output occupation bounds the expected coincidence by half the sum of mean u occupation and h occupation. The first is O(1/D), the second O(1/D+|a|²) by A. Hence the sample mean y has conditional squared vector error at most
    C m²(1/D+|a|²)/N.
Normalize y for the next direction (arbitrary at zero). Failure to capture half the projected mass requires error norm at least one quarter the true vector length, by projecting that vector perpendicular to the estimate. Its probability is at most
    C [mD/(N l r²)+mD/(N r)] ≤ C [(ε/r)²+ε/r]
since m/l≤2D^(1/B), m≤D and p≥2s+2. The algebra concerns conditional probabilities on fresh data. Summation over the fixed number of stages costs O(ε/r) for r≥C'ε.

## GA2461E · PROVED · Stable amplitude
Use the final vector y at m=D. In parallel in that last batch estimate |a|² by the real part of the same scalar exchange with h on both rails (no dimension multiplier). Its sample mean q has conditional mean squared error ≤C(1/D+|a|²)/N. Set
    b²=max(q, ε l/D),    estimate=y/b,
and project onto the unit ball. The denominator floor alone can magnify failures of earlier directions. To bound those cases, for every h, including a bad one, compare y to its mean and use
    | |a|/b − min(1,|a|/√(ε l/D)) | ≤ |q−|a|²|/(ε l/D)
when |a|≤√(ε l/D), and the same bound when larger by rationalizing and clipping. Thus the deterministic shrinkage costs at most r, and vanishes for good directions and r≥4ε. A sharper uniform noise estimate follows below.

For every h condition on the nested subspaces satisfying B. Put f=ε l/D and A₀=|a|²≤2r l/D. The squared vector noise after division costs at most
    C D²(1/D+A₀)/(N f) ≤ C(ε+r)
by the two power conditions. On the event |q−A₀|≤max(f,A₀)/2 replace f in this bound by max(f,A₀)/2. The cost then is ≤C[D/(N f)+D²/N]≤C ε. On its complement independence of y and q allows multiplying the coarse bound by probability ≤C[1/(D f²)+1/f]/N by Chebyshev. This probability is ≤C ε since N≥c max(D^(1+1/B) ε^(−2),D² ε^(−1)), l≥D^(1−1/B) and B≥2 (for the first term 1/(ND f²)≤C D^(−2+1/B)≤Cε). For the mean term the squared ratio deviation from the deterministic shrinkage is at most |q−A₀|²/(f max(f,A₀)) by rationalizing both square roots. Its expectation is ≤C[1/(D f²)+1/f]/N as well. The remaining shrinkage costs O(ε) by D and C, or directly if r≤C'ε. Exponential subspace failures cost at most four by clipping. Adding the tail proves O(ε) expected squared orbit loss.

## GA2461F · PROVED · Matched depth powers
FD2460D–F at the same D give the reverse bound for sufficiently large A: use the batch power if p=4s+1+1/B and the sequential bound otherwise. Thus the minimax order on A is N^(−2s/p). For B=1 the preassigned estimate and converse give the analogous statement directly. At s=1/8 two stages attain N^(−1/9), including the unlimited-depth converse at this resolution. In general any fixed B≥1/(1−2s) attains the sequential power. The scale-dependent envelope is essential to the present proof, especially the bound on h occupation. This does not close the unrestricted continuum problem or compare different band classes as if they were identical.

## GA2461G · NUMERICAL · Controls
[Checks](checks/control.py) test exponent conditions and the clipped ratio inequality. No sampling of a Haar direction is used as evidence.
