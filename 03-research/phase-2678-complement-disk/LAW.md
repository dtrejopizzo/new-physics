# Two-electron coherence invisible to one-body tomography
## Record check
[Sources](bibliography/), [charge paths](../phase-2677-charge-paths/LAW.md), [calibration comparator](../phase-2658-passive-contrast/LAW.md). Change the source and loss function. The binary threshold motivates interference but is not used as a multiparameter bound. No implication for the original single added electron. Priority open.

## CD2678A · CONDITIONAL · Access
A chiral channel L²(R,dt) with frequency relative to the Fermi edge. Four orthonormal positive-frequency modes f₁,…,f₄ carry exactly two electrons. On the orthogonal complement take any fixed independent gauge-invariant state, including a filled negative sea. Use the even product state on CAR, equivalently evaluate finite lists by ordering signal operators first with CAR signs and factoring expectations. Fresh copies. Each passive setting counts occupations of any two orthogonal complex modes. Paired settings may count any two canonical Bogoliubov rows with a phase standard. Both arms have the same aperture and otherwise perfect storage and detection. No extra reported outcomes, within-shot feedforward or collective access. Random labels and classical inter-shot adaptation allowed. The control set differs and its hardware cost is open.

## CD2678B · PROVED · Continuous disk
Write γ(f)=a(f)+a(f)*, a antilinear. Define Gθ as the ordered product of γ(e^{iθ} f₁), γ(f₂), γ(f₃), γ(f₄). On the six-dimensional two-particle sector it flips every occupied subset to its complement with a unit phase. The factors anticommute and square to I, so the product is a Hermitian involution there. X=G₀ and Y=G_{π/2} restricted to this sector anticommute by the same CAR and Gθ restricts to cos θ X+sin θ Y. Both have zero trace. Thus

    ρ(v)=(I+v₁X+v₂Y)/6,   |v|≤1

is a density operator with means v₁,v₂. Its one-body matrix is I/2 because one move never connects complementary pairs. The full one-body data including the sea are constant. This is not a gauge-invariant Wick source: two distinct signal occupations have joint mean 1/6 instead of 1/4. This observation does not exclude convex Gaussian mixtures.

Two canonical rows (γ₁+iγ₂)/2 and (γ₃+iγ₄)/2 from the indicated four real directions have sign product −Gθ, since 2n−1=iγ₁γ₂ for the first row. Negate the product digitally. In the full line the two settings directly read the two means on separate copies.

## CD2678C · PROVED · Passive ceiling
Even grant full-line passive access. Each word probability is affine q_j+b_j·v. Only the all-signal fourth-degree term of the coincidence can depend on v: odd terms vanish, lower moments are fixed. For counted modes g,h project onto the four-mode space by P. Normal ordering gives that term as the expectation of the projector dyad |Pg∧Ph〉〈Pg∧Ph| on the two-particle sector, with wedge norm ≤1. Every unit combination of X,Y has norm one. Hence the slope norm is ≤1/6. The four slopes agree up to sign by constant marginals. Positivity on the unit disk also gives |b_j|≤q_j. Thus the center Fisher trace is at most

    Σ |b_j|²/q_j ≤ Σ |b_j| ≤ 2/3.

Zero q means an identically absent word. At radius ≤b<1 divide this ceiling by 1−b. For adaptive experiments condition on each history: setting kernels are parameter independent given the past and conditional scores have zero mean, so the traces add in expectation. A single setting has rank at most one. The bound survives arbitrary independent ancillary sea modes and classical postprocessing by conditional expectation of scores.

## CD2678D · PROVED · Finite aperture
Choose disjoint intervals [2jW,(2j+1)W], j=1,…,4, in angular frequency, W>0. In each use sqrt(2/W) sin(π(ω−2jW)/W), zero outside, with unitary Fourier convention. The zero endpoint values give an L² weak derivative of norm π/W. Plancherel bounds the mass outside |t|<T/2 by 4π²/(WT)² per mode. For the column isometry F and window Q set D=I−F*QF. Then 0≤D≤δI with δ=16π²/(WT)² by trace. At WT=2000, δ<1/25000. Take the aperture isometry L=QF(I−D)^{-1/2}. Its signal projection has coordinates sqrt(I−D), within δ of I. Each spectator part has norm ≤sqrt δ since L*(I−P)L=D.

Replace F by L in both settings. The all-signal product changes in norm by ≤4δ by telescoping unit contractions. Terms with odd spectator count vanish by evenness. Six double-spectator terms cost ≤6δ and the remaining term ≤δ² since ||γ(f)||=||f||. Hence each measured mean differs from its target by at most e=10δ+δ²<0.000401 uniformly over the disk and spectator states. For a fixed spectator the means are affine c+Av. Evaluating errors at antipodes bounds each row of A−I by e, hence the smallest singular value exceeds 1−sqrt(2)e. The map is injective at fixed background. Unknown offsets may still confound exact cross-background inversion. Each parity bit at center has Fisher trace at least (1−e)² by the Bernoulli formula, so equal allocation also gives a full-rank average with trace above 0.999. This is a trace comparison, not matrix domination for every direction.

## CD2678E · PROVED · Finite minimax separation
Price all N=100000 copies, loss squared Euclidean distance, radius b=1/10. Use N/2 copies per axis and report the two empirical signed means, optionally projected to the disk. No background estimates or calibration shots are needed for this bound. Uniform risk ≤4/N+2e². This bound has a bias floor. Preparation, timing, spectral profiles and prescribed controls are assumed known exactly.

For passive access fix even a known common sea. Use prior density 3(1−|v|²/b²)²/(πb²) on the disk. Polar integration gives unit mass and prior Fisher trace 24/b² by cancellation of the quadratic factor against the squared log derivative. For joint data and parameter score S (gradient in v of log prior times likelihood, meaning log of their product), integration by parts gives E[(estimate−v)·S]=2 since the prior vanishes on the boundary. Estimates may be projected to the disk. The conditional score bound of C ensures integrability, with settings integrated against their parameter-independent kernels and finitely many word branches. The prior and likelihood scores are orthogonal by conditioning. Cauchy–Schwarz therefore gives passive worst risk at least

    4 / [24/b² + 2N/(3(1−b))].

This holds even with the background supplied to the passive arm. The two bounds are disjoint. The comparison cannot certify a device advantage under unpriced detector errors or a universal uncertainty principle.

## CD2678F · NUMERICAL · Exact controls
[Code](checks/control.py), [output](experiments/control.txt). Check signed complement action, CAR products on the sector, prior constants and the rational gap using π²<10. The inequalities in D and E are analytic. The checks do not optimize hardware.
