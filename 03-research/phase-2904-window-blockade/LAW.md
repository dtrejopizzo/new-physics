# Uniform inference itself can require a growing aperture
## Record check
[Design](DESIGN.md), [screen](bibliography/), [cost](../phase-2903-aperture-price/LAW.md), [rates](../phase-2902-loss-crossover/LAW.md), [sector](../phase-2764-sector-frame/LAW.md). Reopen 2903-7. This tests aperture necessity without assuming the earlier mismatch condition.

## WB2904A · CONDITIONAL · Scope
Fix four smooth orthonormal orbitals U in a common positive frequency band of width B on one chiral line. Use the attempted two-addition instrument of VR2901A with fixed reference r, variable signal f in the first arm and a two-dimensional disk of mixtures. Assumed fresh arbitrary CAR backgrounds must have probability at least a of U being empty. For necessity use locked phases, one fixed interval I of length T and one fixed source frame. Give the observer the success flag and the entire local algebra on success. Failure carries no other information. There is no pre-window control, external bath purification or choice of additional injected references. The bath is not restricted to the positive signal band.

## WB2904B · PROVED · Rare-sector improvement
For the upper procedures of LC2902B–C take e≤√a/128. For one injected pure input use a subnormalized success vector ψ including any purification, norm ≤1. Write D_U,D_P for exact and captured useful-sector projections (single A, or one in each arm). Then ||D_U ψ||=√s_t, with s_t as in LC2902, and ||D_P−D_U||≤16e. Let O be X+iY on A or the product harmonic in SS2734. In either case O=DOD on its own modes and ||O_P−O_U||≤16e by SF2764C and the single-arm number bounds. Hence

    |〈ψ,(O_P−O_U)ψ〉| ≤ 32e√s_t+1024e².

Put u=D_U ψ and v=ψ−u. For Δ=O_P−O_U the sum 〈u,Δψ〉+〈v,Δu〉 is bounded by 32e√s_t. The remaining 〈v,Δv〉 equals 〈D_P v,O_P D_P v〉, bounded by 4(16e)². This also holds after averaging. For the spatial slope take half differences at opposite unit coordinates. The two real columns thus have Euclidean errors at most this bound, giving operator error ≤√2(32/128+1024/128²)s_t<s_t/2. Also ||D_P ψ||²≤(√s_t+16e)²<2s_t. In LC2902B–C replacing the pre-loss probability upper bound by 2s_t still fits 64η^k(s_t+l). Thus both calibrated upper rates hold at this weaker tolerance. AP2903D now suffices with m=ceil(log₂(512/√a)).

## WB2904C · PROVED · Local blockade
Let Q project onto I. Put W=span of the two signal orbitals and the fixed reference. Fill an orthonormal basis of G=QW as a three-electron Slater determinant with exterior vacuum. Bandlimited nonzero functions are entire on extension from real time (differentiate the compact Fourier integral), so restriction to an open interval is injective. The same holds for restriction outside I. Hence G has dimension three. On this determinant the two creations by f,r act exactly as creations by (1−Q)f,(1−Q)r, since components in G wedge to zero. Both new particles therefore lie outside the interval. The success probability is the squared norm of their wedge, strictly positive since the exterior restrictions remain independent. Conditional on success the entire local state is the fixed filled G determinant, for any input. This follows by factoring the local and exterior exterior-algebra spaces in that order, with fixed local particle number. Mixtures preserve the statement.

## WB2904D · PROVED · Allowed vacancy
Write Π for the projection on the four incident modes. Let δ be the least exterior norm of a unit vector in their span. The probability of vacuum on Π for the G determinant is the Gram determinant of the three orbitals after projection by 1−Π, by the exterior power formula for the event that all particles avoid Π. For g in G of norm one,

    ||Πg|| ≤ ||ΠQ|| = ||QΠ|| ≤ √(1−δ²).

All three residual Gram eigenvalues are at least δ². Thus vacancy is at least δ⁶. The uniform interpolation bound in AP2903E gives δ≥d=1/(2√(2n)48^n), n=ceil(64(1+BT)). If an exterior norm is larger than 1/96 this lower bound is automatic, otherwise use that proof with a=1. No assumption on receiver matching was made.

## WB2904E · NO-GO · Repeated inference
Whenever a≤d⁶ the bath is admissible. The sole varying output is a Bernoulli success probability affine in x. Choose a unit disk direction perpendicular to its gradient (any if constant). Opposite endpoints have identical flags and identical delivered states. Standards are the same under both hypotheses. Repetition, adaptive choice between target and standards, collective local decoding and downstream loss preserve equality. For any estimate the average squared error at these endpoints is one plus its expected squared norm. The zero estimator attains one. Therefore worst-case minimax risk is exactly one for every N. In particular risk strictly below one requires log(1/a)<6 log(2√(2n)48^n), implying BT=Ω(log(1/a)) as a tends to zero. Combined with B and sufficient attempts at fixed positive efficiency, the locked-phase time-bandwidth order is sharp for designed frames. This is a worst-bath statement. The numerical constants of necessity are very weak.

## WB2904F · NUMERICAL · Controls
[Replay](checks/control.py) verifies the relaxed coefficient and [budgets](experiments/control.txt), including BT=104 at a=1/64. An exact orthogonal splitting example checks both diagonal and off-diagonal local outputs. The continuum support and vacancy proof does not depend on the example.

## WB2904G · OPEN · Physical limits
Sharp interval restrictions of the bath may cost unbounded energy. With strict vacancy slack, smooth compactly supported local approximations followed by Gram normalization converge to the three orbitals in norm. Their Slater vectors converge by telescoping wedges, so vacancy stays admissible and every fixed N test approaches the same risk by trace contraction on N bath copies. This yields the same supremal obstruction with finite but unbounded kinetic moments on the full frequency line. It does not give a positive-frequency bath or a uniform energy cap. Next test whether such restrictions destroy the obstruction. The common random rotation of LC2902 can mix local and exterior modes and is excluded from C–E.
