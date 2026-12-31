# CLOSED · Many-body coherence with a drifting detector

## Record check

[Coverage](bibliography/). SC1289B required code support and a stationary analyzer. Here isolate one complex coordinate of an arbitrary register state. Pilot allocation and constants selected during analysis. All results DERIVED.

## DC1290A · PROVED · Exact full-register reduction

Use 2L orthogonal modes in L rail pairs, L≥3, with pair ordering. Let A occupy all lower rails only and B all upper rails only. Define z=2ρ_BA for any density on the full Fock register. Positivity gives |z|≤ρ_AA+ρ_BB≤1. The probe is the product Slater state of equal real rail superpositions with z=c=2^(1−L). Require trusted relative phases for this probe and a common phase actuator, and fresh identical register inputs of each type. Spectator modes must be absorbed into a common measurement channel independent of input type, for instance by a fixed independent bath.

Before any measurement apply exp(itQ), Q=upper count minus lower count, t uniform over the 4L+1 roots' angles. These are trusted number-conserving rail rotations. The binary output Y has conditional mean given by a Hermitian contraction O on the rotated state. O may depend on all past history but must be fixed before the current private choices, with no side channel revealing them. Set X=2Y exp(−2iLt). Then

E[X | past, science]=g z,   E[X | past, probe]=g c,   g=O_AB.

Indeed charge differences lie in [−2L,2L]. The discrete Fourier average selects only difference 2L, with unique extremal strings B,A even allowing empty and doubly occupied pairs. This removes leakage contributions exactly. It yields the unnormalized coherence, without access to the code mass. A known positive-energy embedding uses the fixed FC1287C profile in each line. For identical captures, pair X products with fair random scores on invalid pairs have g=s₀^L by conditional count differences as in SC1289B. A common analyzer phase can rotate g.

## DC1290B · PROVED · Private interleaving and finite inference

Take L=3. In each of four blocks spend 5000 probe trials to form the mean of X/c. Let w be its conjugate divided by its modulus (one at zero). On the next 19750 trials of the block privately draw science with probability p=1/5, otherwise probe. Use independent angles throughout. Over the n=79000 nonpilot trials form

S=average of w X 1_science/p,    C=average of w X 1_probe/((1−p)c).

For the true z the increments in S−zC have zero conditional mean by A, even with arbitrary predictable changes in g. Each real or imaginary component lies in [−10,10] since the two branches are exclusive. The conditional Hoeffding bound follows by upper bounding the exponential on that interval by its endpoint chord, taking conditional means and using cosh(10t)≤exp(50t²) by series comparison. Iteration and optimization give one-sided tail exp(−n a²/200) at a. Thus with failure ≤4 exp(−n·.13²/200)<.006 the true z lies in

|z|≤1,    |S−zC|≤.184,

since √2·.13<.184. Report an empty intersection as a model or sampling warning. If C vanishes no division is allowed. Otherwise S/C has error ≤.184/|C| on this event. Coverage is unconditional over the experiment, including the screen. Total 99000 runs, one six-mode input per run. No assumption of slow drift enters coverage. If a detector erases the harmonic entirely, for example a constant fair coin, identification is impossible.

## DC1290C · PROVED · Power and a strict Gaussian test

For power only, let g be constant within each block with |g|≥.95, with arbitrary blockwise phases chosen before the block. The pilot mean misses the cone of half angle π/4 around g only if one of two inward normal projections falls by ≥.95/√2. Each projection of X/c lies in [−8,8]. The same centered Hoeffding bound for an interval of length 16 follows by noting the second derivative of the log moment generating function is a tilted variance ≤64 (squared distance from the midpoint bounds variance), then integrating twice. Union over blocks costs ≤8 exp(−5000·.95²/256). On good pilots each Re(wg)≥.95/√2. The real increments of C have conditional mean Re(wg) and range length ≤20. Without conditioning on future pilot success, bound the martingale deviation below its predictable average by .13 at cost exp(−n·.13²/200). Hence jointly with B, except with probability <.007, |C|>.54 and |S/C−z|<.341. The example s₀>1−1/70000 meets the gain requirement for L=3. No physical drift measurement is assumed.

Every convex mixture of even Gaussian states on these modes obeys |z|≤1/2. To see this for a Bogoliubov Fock vector ψ, the operator Σ_j (a_j⊗a_j†+a_j†⊗a_j) annihilates its ordinary tensor square, being half the invariant Majorana sum and killing every occupation square. Project onto A,B each toggled at a fixed bit i. In addition to the product of the two code amplitudes one obtains signed products of amplitudes at A,B each toggled at i,j for every j≠i. All latter strings are distinct and outside the code since 2L≥6. Twice the absolute code product is therefore bounded by the outside mass by triangle inequality and twice-product ≤ sum of squares. Convexity extends the inequality to mixtures, including mixed quasifree states by Wick diagonalization as in LC1283B. Together with the code mass bound this gives the claim.

Reject that null if |S|>.5|C|+.184. Under arbitrary predictable drift its false rejection probability is below .006. For power at |z|=1, a two-sided radius .341 alone would not suffice. The initial .13 norm attempt also fails the required margin since .184+.13>.54/2.

For a power guarantee use eight fixed projections spaced π/4 apart with threshold .15 cos(π/8) and strengthen the pilot cone to half angle π/6. Its failure is ≤8 exp(−5000·.95²/512). Bound the denominator shortfall by .13 as above. Then Re C≥.95√3/2−.13>.69, and .5·.69>.184+.15. The reverse triangle inequality yields rejection at |z|=1 with probability above .99 by the [tail check](checks/local.py). This refinement changes only the power analysis.

## DC1290D · PROVED · Reference ambiguity and drift tolerance

If each pilot and interleaved probe has the same unknown aggregate phase β, its coherence is c exp(iβ). Inference then estimates z exp(−iβ), preserving magnitude and the Gaussian test. Absolute phase is unidentifiable. Rotating both input families by exp(it₀Q) and conjugating every analyzer by the same rotation leaves even full output laws unchanged and rotates z by exp(2iLt₀).

If the probe phase instead departs from β by at most ε radians predictably on each trial, the complex conditional residual bias for that relative target is at most ε by the chord bound. The centered projection ranges still have length ≤20. Thus enlarge .184 to .184+ε for coverage. With unrestricted differential drift one cannot assume a usable denominator. No assurance is given for actuator errors correlated with the private angles, or for full state tomography from this one harmonic.

## OPEN

Price imperfect phase actuation and identify additional harmonics without code support. The witness separates a convex Gaussian null under trusted preparations. It does not alone exclude classical simulation or establish a device advantage.
