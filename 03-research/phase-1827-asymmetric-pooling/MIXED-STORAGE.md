# Simultaneous coherent drift and irreversible storage noise

## Record check

[Design](DESIGN.md), routes 231–233, [HX](STORAGE-ECHO.md), [HN](PHASE-MEMORY.md), [HK and HL](LATENCY.md), [HF–HI](SWITCHED-COUNTS.md), [search](bibliography/). Local joint pinching/detuning search found HX. Mixed exposure reopens HX. The bare converse and numerical envelopes were selected after analysis. Priority OPEN.

Keep HF's two flags and three stored rails, private uniform signed disk permutation O recorded for inference, n=50000 independent pairs and squared loss on the closed unit disk. Base efficiency η in [.7999,.8001], extra common rail survival s in [.989,.991]. Uniform vacuum attenuation commutes with passive evolution and occupation pinching (a phase twirl), hence can be moved upfront. Assume independent of settings and inputs a traceless real diagonal drift of norm ≤A, Lipschitz constant B during wait Δ, separately bounded by A during switch d. Trajectories may vary independently between trials. Independent Poisson events of rate γ completely pinch the physical rail occupations throughout both slots. Neither events nor trajectories are reported.

## AP1827HY · CONDITIONAL · Histories with hold events

In each HX cycle of length Δ/R split the forward half into three equal cells. Apply the HX cyclic pulse of width w=ξΔ/(6R) then hold stationary for the remaining cell time. Retrace the full half backwards. Conjugate waiting controls by independent fair rail signs Z discarded after use. The three corresponding paths still differ by cyclic powers throughout each cell, including holds. Thus HX frozen cancellation and time symmetry still apply. Without events the one-norm error of the outcome law against ideal coherent switching is ≤2ε² where

    ε=(AΔ)³/(6R²)+BΔ²/(4R)+Ad.

Condition instead on any nonempty set of hold events and none in pulses or switch. In the ideal waiting frame the path on holds is a signed permutation. Pinching is unchanged and the transformed diagonal drift is independent of Z. Keep hold drift and pinches exactly, omitting pulse and switch drift in the comparison evolution. One pinch suffices to erase all hold phases, giving exactly the HN fully pinched input to the real switch.

Expand around this comparison in pulse and switch commutators only. On each occupied sector their trace norm operator bound is 2A (pair energies are negatives of single energies by tracelessness). Iterating Duhamel twice leaves an ordered double integral with one exact propagation and otherwise comparison channels. All contract Hermitian trace norm, including across jumps. The remainder is bounded by 2[A(ξΔ+d)]². For a first waiting insertion, sign averaging ZU*DUZ for ideal unsigned path U leaves only a diagonal generator, also in the signed hole basis. Its commutator vanishes after a pinch or is erased by the next pinch. A first switch insertion on the real pinched input is imaginary antisymmetric under real rotations and invisible to counting. This proves the same remainder bound for the sign-averaged classical one-norm error, uniformly in hold histories.

## AP1827HZ · CONDITIONAL · Full disk guarantee

Hold survival L=exp(−γ(1−ξ)Δ) is independent of pulse or switch events whose probability is ≤p=γ(ξΔ+d). Conditional on no such fault the HN mixture has one-norm approximation error ≤2C where

    C=ε²+(1−L)[A(ξΔ+d)]².

Use HN nominal scores at (.8,.99,.99). For L in [.989,.991] the [rational replay](checks/mixed_storage.py) gives report norm ≤4, bias ≤a||θ|| with a=.00183 and ideal scaled risk ≤A₀+B₀||θ||² with A₀<3.841 and B₀<−.348. Thus second moment increases by ≤32C+16p and mean shifts by ≤b=8C+(5+a)p, using the ideal mean bound on faults. After averaging O the shift is linear in θ. Indeed the instrument on two copies is polynomial of degree at most two in Oθ, and O and −O have opposite report transformations. Hence the shift bound improves to b||θ|| by scaling from the unit circle. Subtract squared means in each variance, average biases before squaring and project the final mean onto the disk. This gives

    n risk ≤ A₀+32C+16p+max(0,B₀+2(1+a)b+n(2ab+b²)).

Take AΔ≤2.1, BΔ²≤.05, γΔ=.01, R=16, ξ=.014, d=.001Δ. The [certificate](experiments/mixed_storage.txt) gives n risk <3.93 below HI's independent bound 10125/2546. That class fixes independent planes before each pair readout with the same five ports, allowing joint readout and classical adaptation across pairs, excluding port redistribution and interpair quantum memory. HX speed and slew bounds 4π/(3w), 4π²/(3w²) fit ΩΔ=29000 and SΔ²=630000000. HL's switch trapezoid fits too. Occupation loss rate .01/Δ is feasible. These are sufficient dimensionless budgets, with no hardware validation.

## AP1827IA · PROVED · Bare wait minimax obstruction in this model

Remove waiting control on these same rails. At η=.8 and s=.99 choose constant wait drift ΔD uniformly among zero and ±diag(0,2π/3,−2π/3), independently each trial, then zero switch drift. This lies in the envelope. Averaging the three characters kills every off-diagonal in singles and pairs. Charge blocks already decouple. Hold events leave this average unchanged. Thus even the complete pre-switch occupation string suffices to simulate every subsequent readout, including collective processing. Random drift also lower bounds the worst deterministic sequence by averaging.

Given flags v,t independently equal to 1 with probability .4 and −2/3 otherwise, put q=.396, x=(Oθ)₁. From HJ the three means are q times (1+(v+t)x/2,1−vx,1−tx). Pair probabilities in order 12,13,23 are q² times

    ((1−vx)(1+tx)/2, (1+vx)(1−tx)/2, (1−vx)(1−tx)).

No triple occurs. Subtraction gives all exclusive outcomes. For each weighted probability h(1+bx+zx²), HK's trace and curvature sums are Σhb² and Σh(2z−b²)² by orthogonality. The replay applies HK's opposite-point prior bound at radius .17 and yields n minimax risk >4.19, above HK's achievable independent 4.10. This separates controlled and idle storage under the same uncertainty set. It does not exclude redesigned encodings or establish a continuum advantage.

OPEN. Can a continuum capture and storage implementation meet these simultaneous timing, loss and control budgets with a certified error small enough to preserve the comparison?
