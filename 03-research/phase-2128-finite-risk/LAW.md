# A finite Fourier record preserves the strict minimax comparison
## Record check
[Design](DESIGN.md), [screen](bibliography/), [UB2127](../phase-2127-unknown-bath/LAW.md), [BB2121E](../phase-2121-blind-batches/LAW.md), [FR2111C–E](../phase-2111-fourier-registers/LAW.md), [LR2114D](../phase-2114-local-readout/LAW.md), [PD2115A–B](../phase-2115-paired-drift/LAW.md). Midpoint offsets, carry bound and residual budget selected during analysis. Priority open.

## FR2128A · CONDITIONAL · Contract
Use the two UB2127 families, stationary box, rotations, 99600 preparations, and unprojected squared Bloch error. Replace the three Gaussian line pointers by 1024 signed frequencies each, circumference L=1152 and amplitudes proportional to exp(−25 p²/4), p=2πk/L. Reset after each m=1200 arrivals, B=83 batches. Use independent uniform 30-bit midpoint offsets per axis, the LR2114 Fourier measurement and the actual fractional position labels. This requires thirty persistent logical pointer qubits plus classical controls and records. Keep independent centered Gaussian translation variance at most 1/4 per pointer and batch.

First compare these devices without other faults. Then allow the PD2115 paired phase model at seven microradians and a further total variation ball of radius 10⁻¹¹ on the complete valid record. Take the worst over allowed faults for each estimator. Zero additional faults are admissible. The latter radius is substantially tighter than the earlier .00002 projected-loss allowance. No device precision or clock rate is inferred.

## FR2128B · PROVED · Two-sided tail transfer
Homogenize loss with w=(α,k,λ,b), using target b times the rotated incident vector. For unit w the squared error in the central cube is at most

    2·3·.48² + 1 + .004 < 4

by the squared Frobenius norm of the four report columns (the tag fraction is bounded by one). The same argument bounds any single squared normalized pointer coordinate. BB2121E and FR2111C give conditional line means bounded by 68 and variance proxy m(1.005001005)²+6.5. A marginal is a sum bounded in magnitude by 1207 plus centered Gaussian noise of variance at most 6.5. Thus the normalized coordinate fourth moment is below 15 by (a+b)⁴≤8(a⁴+b⁴). Each three-vector has fourth moment below 9·15. The error norm is at most √2 times the batch average of vector norms plus 2. Jensen gives fourth moment below 5000. Since the probability outside any central cube is at most 6B exp(−97), the discarded loss is below 2·10⁻¹⁸ by Cauchy.

Periodize the line purification as in FR2111D. The noncentral tile of maximum index j has squared norm at most 6 exp(−97j²) by the distance 508j. Summing norms over at most 26j² tiles per shell costs below 10⁻¹⁹. The normalized frequency truncation costs at most √(84 exp(−88)) by the geometric Gaussian tail of BB2121E. Controlled translations and diffusion commute with periodization in the Fourier representation. Appending the commuting tag projections as an isometry does not change these bounds. Thus vector distance from central restriction is below 2·10⁻¹⁸ per batch. Telescoping and comparing quadratic expectations costs at most 8B times this bound. No sign of the tail contribution is assumed.

## FR2128C · PROVED · Finite offset transfer
Replace one continuous offset at a time. At fixed complementary outcomes (which may be measured first on disjoint registers), the offset u acts by a diagonal phase with generator norm ≤π before a fixed Fourier measurement. Labels are L((l+u)/1024−1/2), l=0,…,1023. On the entire closed offset cell use the affine continuation to the upper endpoint. There is no seam in the interior. The diagonal loss operator has norm ≤4 and first and second derivative norms below one: each estimate derivative has norm at most √2 L/(1024m) and second derivative zero. The same bounds hold for a single squared coordinate. Differentiating conjugation twice gives second derivative norm at most 16π²+4π+1<200. Composite midpoint integration over 2³⁰ cells costs at most 200/(24·2⁶⁰) by integrating the second-order remainder. The same bound holds after averaging other outcomes. It also applies to entangled inputs.

Together B and C cost below 10⁻¹⁴ for unit w. By homogeneity this gives a two-sided operator norm error on the augmented risk matrix, uniformly even for coefficients outside every fixed compact set. Increase UB2127's diagonal allowance from 2·10⁻¹² to 2.01·10⁻¹² before either optimization. For the lower certificate choose maximal diffusion, for the upper use its line monotonicity and uniform transfer.

## FR2128D · PROVED · Binary carries control phase damage
Condition on the exogenous drift and frame. By PD2115B the independent private signs reduce each pair to random Z masks at the end. For each bit the probability of an odd flip is at most q/10 with q=15mδ²/4, δ=7·10⁻⁶. No independence of bits is required. Let I indicate any nonzero mask on this axis, so Pr(I)≤q. The mask law is independent of the ideal records given the field.

For a single pointer let ρ be its reduced state before the mask. Its populations p_k are the initial normalized Gaussian weights since updates are diagonal in frequency. The first harmonic of the measured position is a sum of adjacent coherences, up to the fixed origin phase. Indeed summing over labels and offsets is uniform Fourier quadrature with 1024·2³⁰ nodes, exceeding every nonzero frequency difference plus one. Thus there is no wraparound coherence between the last and first words. A mask reverses the sign of a given coherence only if a differing bit flips. With d_k the Hamming distance between signed binary labels k and k+1, the reversal probability is ≤d_k q/10.

Positivity gives |ρ_{k,k+1}|≤(p_k+p_{k+1})/2. Bit j changes when k+1 is divisible by 2^j, also for negative k. For any residue class modulo r its mass is at most 1/r+max p_k: decompose the unimodal weights into superlevel intervals, each containing at most its length divided by r plus one selected index. This applies to either endpoint. Bit zero costs at most one. The check lower-bounds the normalizer by summing the degree-nine Taylor lower bound of exp(−x) over |k|≤64 with π replaced by 22/7. It gives max p_k<.015. Hence

    Σ d_k |ρ_{k,k+1}| ≤ 1 + Σ_{j=1}^9 (2^(−j)+.015) < 2.14.

This estimate charges only the carries that can affect a first harmonic.

## FR2128E · PROVED · Displacement bound
Write Y and Y' for one normalized coordinate before and after a mask. B–C and the conditional line second moment give E Y²≤.065². Put a=.48. On the reported interval, |Y'|≤a |sin(πY'/(2a))|. For sin² the change of one reversed coherence in expectation is at most its modulus because sin²=(1−cos)/2. Weighting by I, the unflipped term cancels from the difference. By D,

    E[I Y'²] ≤ q [(π/2)² .065² + a²·2.14/10].

Couple the reports by retaining tags and all unaffected axes and conditionally redrawing the affected axes. This preserves marginals since their complement is invariant under local masks. By the triangle inequality in weighted L²,

    E[I (Y'−Y)²] ≤ q (.065 + √((π/2)² .065² + a²·.214))² < q·.31².

The calculation uses unconditional pointer marginals at fixed frame and drift, without conditioning the Gaussian populations on tags.

## FR2128F · PROVED · Joint risk with correlated storage errors
For the two joint witnesses the leave-out gain has absolute value below 30 and RMS bounded by G=6.1 or 5.4 respectively. Indeed its second moment is at most (α+k h₀)²+k²/[4m(B−1)]. Its tags are independent of this batch's displacement conditional on the frame and field. Let e be the ideal finite error, with RMS below .014 by C and the replay. For the cross term of e with a given displacement, insert I on both sides of Cauchy. Independence of flags from ideal reports gives E[I e_j²]≤q E[e_j²]. Summing over coordinates costs √3 times the vector RMS. The diagonal squares of batch displacements contribute 3G²·.31²q/B. For distinct batches use |Y'−Y|≤.96<1, gain bound 30 and conditional independence of flags across batches. The total increase is at most

    2·.014·√3 G·.31 q + 3(G²·.31²q/B + 30²q²).

These bounds require no independence of the leave-out gains from each other. For valid records the witness loss is below (30·2·.48+1+.057)²<900. Charge 900·10⁻¹¹ once. The competitor lower bound still holds because the adversary can choose the fault-free case.

## FR2128G · NUMERICAL · Certified brackets
[Replay](checks/control.py) rebuilds UB2127 from source with the larger allowance and verifies all transfer budgets. [Output](experiments/control.txt) uses trillionths of squared error. The first three numeric columns below concern no additional faults beyond diffusion. The last two include the stated adverse phase and residual allowances. Savings are floored before rounding the separate bounds.

| Capture | Baseline interval | Joint interval | Saving lower | Robust joint upper | Robust saving lower |
|---|---:|---:|---:|---:|---:|
| .9 | 194152251–194154911 | 194089602–194092027 | 60225 | 194149972 | 2280 |
| 1 | 169636439–169638071 | 169579461–169580956 | 55484 | 169630405 | 6035 |

## FR2128H · OPEN · Remaining gate
The comparison is within affine tag-gain families before projection. Neither minimax dominance after projection nor survival under the previous .00002 arbitrary variation budget follows. Determine how the loss changes under adversarial record replacement for both optimized families rather than charging the witness alone. No macroscopic or experimental claim follows.
