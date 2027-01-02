# Exact contrast versus local sensitivity, and finite estimation risk
## Record check
[Design](DESIGN.md), [screen](bibliography/), [pair](../phase-2884-filtered-counts/LAW.md), [POVM density](../phase-2883-povm-frontier/LAW.md), [gate](../phase-2882-uniform-design/LAW.md). Reopen 2884-9 by permitting imperfect discrimination. The risk test is a post-design extension.

## CC2885A · CONDITIONAL · Same hardware for both tasks
Keep UD2882R and FC2884H. B=diag(√U,√V), U=.005,V=.19, A=aX₀+E with a=.79, X₀ the first coordinate and 0≤E≤εI, ε=10⁻⁹. The empty comparison uses the identical B. Use one fixed one-copy POVM without task-dependent switching or quantum memory. Classical decoding may depend on the task. For binary discrimination with equal priors use inputs (I±P)/2, where P is a unit Pauli axis perpendicular both to physical z and to the Bloch axis of A (choose either orientation). This is the endpoint choice δ=√(UV)/2 of FC2884H. For population estimation use diag(1−p,p). The source, transfer, axis and independent preparations are assumed known except for the requested parameter or binary label.

Define D as outcome total variation divided by √(UV), so optimal single-shot success is (1+D√(UV))/2. D is contrast retention, not accuracy. Set s=U(1−p)+Vp, k=1−2Vp/s, H=(V−U)²/[s(1−s)], G=UV/[sp(1−p)], and R=(J−H)/G for population Fisher information J, 0<p<1.

## CC2885B · PROVED · Universal empty bound
Refine by the number flag as in PF2883A. Both total variation and Fisher information can only increase. Use the single-sector trace probability μ and effect Bloch vectors n of PF2883B. Write z=n_z and v for the component along P. Since the captured binary difference is √(UV)P, the refined D equals ∫|v|dμ. The conditional population state has polarization k, hence the refined R is ∫(1−k²)z²/(1+kz)dμ. Then

    D² ≤ ∫ v²/(1+kz) dμ · ∫ (1+kz) dμ
       ≤ ∫ (1−z²)/(1+kz) dμ = 1−R.

The last equality uses ∫z dμ=0. This proves R+D²≤1 even without refinement and for arbitrary outcome spaces. The derivation works for any diagonal transfer with positive entries and capture strictly below one.

## CC2885C · PROVED · Attainment
For 0<D<1 choose the two roots of 1−z²=D²(1+kz)². One lies in (−1,0) and one in (0,1) by signs at −1,0,1. Give them the unique positive probability weights with mean zero. At each root split the weight equally between unit vectors with transverse components ±D(1+kz) along P and longitudinal component z. This defines a POVM since the mean vector vanishes. Both inequalities in B are equalities. Stacking the four rank-one rows gives an isometry completed by two vacuum ports. D=0 uses the population basis and D=1 the P basis. Thus at any specified local p the exact upper frontier is R=1−D². Interior optimizers may depend on p. The bound itself holds for every p with the same D for any fixed receiver.

## CC2885D · PROVED · A filled analyzer outside the empty frontier
Count the single sector along P and retain both scalar flags. The double difference is zero because tr(adj A P)=0. Opposite single differences are ±√(UV), giving D=1. For population inputs the double probability b obeys

    aVp ≤ b ≤ aVp+ε,     b' ≥ aV−ε(U+V)

by expanding det A+tr(adj A BρB*) as in UD2882Q. Hence J≥b'²/b. [Exact evaluation](checks/control.py) implies an empty receiver matching this filled population score must have D<.459 at p=1/37963 and D<.537 at p=.01. These are upper bounds using one filled cell, not a full filled frontier.

## CC2885E · PROVED · Finite lower bound for empty estimation
Use N=90000 independent population inputs and 10000 independent equiprobable binary inputs with independent labels, interleaved independently of p. Both tasks use the unchanged device. Binary data have zero population information. Require the empty receiver to retain discrimination contrast at least d. Consider p=w u, w=.008, with prior density 30u²(1−u)² on (0,1). This gives E(1/p)=5/(2w) and prior Fisher information 40/w² by direct integration. Since s≤1/2, H≤H₀=(V−U)²/[U(1−U)]. Concavity of s(1−p) and its endpoint values give s(1−p)≥U, so G≤V/p.

The joint prior and data score has second moment ≤40/w²+N[H₀+(1−d²)5V/(2w)] by B, independence and the zero conditional mean score. Multiplying by estimation error and integrating by parts gives one since the prior vanishes at both ends and the error derivative is −1. Clipping estimates to the interval cannot increase risk, and the bounded clipped error and finite integrated score justify the integration (finite products of affine densities against the trace measures). Thus by Cauchy the reciprocal of this bound lower bounds Bayes and worst-case squared error, including biased estimators.

## CC2885F · NUMERICAL · Paid comparison
Use the filled double frequency divided by aV, clipped to [0,w]. Its squared risk is bounded by

    (aVp+ε)/(N(aV)²) + (ε/(aV))²

by D and Bernoulli variance. This needs no exact leakage correction. The [rational replay](experiments/control.txt) yields the following strict bounds in units of 10⁻⁹ squared population.

| Criterion | Empty lower bound | Filled upper bound at D=1 |
|---|---:|---:|
| Worst case, empty D≥.97 | 641 | 593 |
| Prior mean, empty D≥.90 | 442 | 297 |

At the upper population endpoint the expected double count exceeds 108. The risk result does not require normally distributed estimates or observed counts away from zero. The binary shots specify a use budget, not a confidence certificate for resolving the small success difference. Full binary success is only about 51.54 percent.

## CC2885G · OPEN · Scope
This is a finite joint-task separation for the modeled long gate and a fixed captured subspace. It does not compare separately reconfigured receptors, absorb calibration overhead, price sharp gate edges or validate an experimental detector. In particular the empty competitor may choose another captured subspace if those controls are available in an actual device. Next determine whether changing the capture destroys the separation at matched row resources.
