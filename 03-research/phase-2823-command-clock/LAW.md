# Disjoint tests for held commands
## Record check
[GS evidence](bibliography/), [2822 G](../phase-2822-soft-opening/LAW.md), [2816 B–E](../phase-2816-actuator-frontier/LAW.md), [thermal convention](../phase-2772-thermal-retention/LAW.md). Reopen 2822-7. AF2816D tests a differentiable actuator against a slew budget. Here command jumps are free and placement arbitrary. A cubic test at 128, 256 and 512 cells initially gave 121, 204 and 191 necessary jumps. At 1024 it gave no positive bound and the exploratory assertion failed. The tent and adaptive grid below were chosen after that inspection.

## CK2823A · CONDITIONAL · Target
Retain SO2822's 100000 trials and thermal certificate θ=k_B Θ T/h≤.01. Isolate its internal four-real drive d on normalized [0,1]. Test the nominal pole τ=1/96, y+τy'=u, and require ∫||y−d||≤.000236. This slightly relaxes the previous integrated allowance D (below .000235040 from the 2822 replay). Passing this relaxation alone does not preserve the finer tangent estimates. Allow arbitrary initial y, arbitrary joint vector command levels, zero-order holds with asynchronous jumps counted by union of times, no peak or slope constraint. The ideal inverse command is v=d+τd'. AF2816E bounds its rounded table error by 2⁻³¹ uniformly.

## CK2823B · PROVED · Weak test
On a subcell of length 1/N let x increase from zero to one in backward time. Take φ continuous piecewise linear starting at zero with slopes −1,+1,−1 and knots 1/4,3/4. It ends at zero, has zero mean by antisymmetry and amplitude 1/4. If u is constant inside, integration by parts against φ in physical normalized time gives

    ||∫cell φ v dt|| ≤ (1/4+τN) ∫cell ||y−d|| dt.

Indeed the command term integrates to zero, boundary terms vanish and the norm of the scalar multiplier on y−d is bounded by the displayed factor. A jump at an endpoint cannot help. For rounded table polynomial V(x), a valid local lower bound is

    ℓ=max(0, ||∫₀¹ φ V dx||−2⁻³¹) / [N(1/4+τN)].

## CK2823C · PROVED · Adaptive partition
For each original backward cell independently choose s equal subdivisions, 1≤s≤12, N=128s. For a fixed positive cap a choose the subdivision maximizing the sum of min(a,ℓ) on that cell. Let B be the sum across original cells. For any K jumps, at most K selected subcells contain interior jumps. Dropping them loses at most Ka. Disjointness in the chosen partition gives ∫||y−d||≥B−Ka. This holds also with downward rounding before clipping. The partition depends only on the target.

## CK2823D · NUMERICAL · Certificate
[Replay](checks/control.py) regenerates AF2816E, converts Bernstein coefficients to powers by binomial expansion and substitutes (j+x)/s for subcell j. Two integrations by parts give the moment of x^k against φ as

    [1+2(1/4)^(k+2)−2(3/4)^(k+2)] / [(k+1)(k+2)].

The common denominator uses lcm(1,…,24)² times 4²², s²⁰ and the rounding grid. Integer square root rounds the vector norm down. With bounds floored in 10⁻¹⁵ units and a=1080000000 such units, [output](experiments/control.txt) gives B=669285336553 units. Then B−401a=236205336553 units exceeds the tolerance 236000000000. Thus at least 402 interior changes and 403 pieces are necessary. No sufficiency claim.

## CK2823E · PROVED · Thermal clock
On one common uniform clock f_s with arbitrary offset, 402 interior ticks span at least 401/f_s strictly inside T. Therefore

    401/f_s < T ≤ .01 h/(k_B Θ).

At 20 GS/s this requires T>20.05 ns and Θ<24 μK. At 10 mK one needs T<48 ps, f_s>8355 GS/s and nominal internal pole frequency 96/(2πT)>318 GHz. The replay uses exact SI h/k_B in K ps and π<22/7. The illustrative temperature is stipulated. With independently offset clocks the bound on union size remains but the common spacing argument need not hold.

## CK2823F · NO-GO · Comparison
The 20 GS/s clock from the [source](bibliography/) cannot meet this direct common-clock tracking contract at 10 mK for any aperture dilation. The measured generator stage temperature is distinct from electron temperature. No claim about that chip's actual interpolated waveform follows. Static gain can be absorbed into the levels. Filtering beyond the single pole, parallel time interleaving and analog basis synthesis change the premise.

## CK2823G · CONDITIONAL · Scope
The obstruction prices one way to inherit the previous control accuracy. A different transfer kernel may give the same two observed probabilities or the same risk. Even a large drive error may integrate out. OPEN — test count contrast directly for a coarse clock, with arbitrary levels subject to physical peak and retained port exposure, before inferring a measurement obstruction.
