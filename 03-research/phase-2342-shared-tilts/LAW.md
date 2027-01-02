# One tilted pair for both questions
## Record check
[Design](DESIGN.md), [screen](bibliography/), [SR](../phase-2341-switching-rank/LAW.md), [OA](../phase-2339-occupied-aperture/LAW.md), [LP](../phase-2245-loss-parity/LAW.md). Local routes, project and context searched for shared witness and tilted modes. [310](../phase-310-matched-reads/DESIGN.md) compares matched reads. Here every shot carries both a contrast and a witness score. Fourier inversion and constants are post-design.

## ST2342A · CONDITIONAL · Settings
Keep SR2341A with r=2, N≥40000, W≥max(10^6,N^(1/3)). Let B=floor(N^(1/4)). Extend the constant 1 to a real orthonormal basis of equal-bin step functions on uniform u by B−1 contrasts φ_j (e.g. orthonormalize successive centered bin indicators omitting the last). Use OA's guarded P, ideal modulated F and normalized physical orbitals p_z and p_1. Put e_j=Fφ_j, t=1/4. The first lower mode and both modes at each other station are PF normalized. The first upper mode is the normalization of
    P(F+conj(i^l)t e_j),  l=0,1,2,3.
Use each of the 4(B−1) probes as evenly as possible. After probe choice use fresh independent fair local X/Y choices, rotating between the two selected modes at each station. Count differences with zeros as in LP. For the target assume additional complete survival w_jl∈[3/8,1] independent of signs and X/Y given the probe, otherwise at least one zero. Use independent shots. No calibration of these probabilities. Gaussian null uses trusted matched detection with LP's setting-independent losses; local null permits local setting-dependent zeros. Probe identity may be public before X/Y. No external reference field is injected; coherent control of the specified mode phases is assumed.

## ST2342B · PROVED · Signal geometry
Use inner products linear in the second slot. Define a=〈F,Pp_z〉 and b_j=〈e_j,Pp_z〉. By OA, ||Pp_z−Fz||≤409/W, so the joint coefficient vector differs from the ideal step coefficients by at most 409/W in Euclidean norm, by Bessel. The ideal mean has modulus ≥23/24 by projecting on the midpoint phase and integrating 1−(u−1/2)²/2. The squared centered norm is ≤1/12 by comparing to that constant phasor. Hence |a|≥.957 and |b_j|≤.29. Put d=〈PF/||PF||,p_1〉. It satisfies |d−1|≤(9+√2·409)/W<.001 by OA. The upper normalization factor h_jl lies between .74 and √17/4 by contraction and ||PF||≥1−409/W.

Without thermal complement the complex sign report R of LP has mean
    w_jl v |d|^10 conj(d) (a+i^l t b_j)/h_jl.
Indeed the last five matched branch amplitudes agree, and the first cross term is lower amplitude conjugate times upper amplitude by the independent setting sum. OA's insertion estimate changes this mean by ≤16μ since |R|≤2 and variation ≤4μ. Here μ≤24(4+8!·4^8)/W^7≤W^(−4). The background-free mean has modulus >.24. With s=conj(d)/|d|, A=s a/|a| and X_j=s t b_j/|a|, its direction is that of A+i^l X_j, with |A|=1, |X_j|<.08.

## ST2342C · PROVED · Four-direction stability
Let x=conj(A)X_j. Compare a candidate unit C and complex Y of modulus ≤.08 with the true pair. Set c=conj(A)C, y=conj(A)Y. If the maximum chordal difference of their four predicted directions is δ, then
    |Im[(1+conj(i^l x))(c+i^l y)]| ≤ 1.08² δ = e
by bounding both lengths and the sine of the angle. The constant Fourier coefficient is Im(c+conj(x)y). Twice i times the first coefficient equals y−x conj(c), by orthogonality of the four roots. Thus |y−x conj(c)|≤2e and (1−|x|²)|Im c|≤(1+2|x|)e. For δ<1/2, |c−1|≤δ+4·.08<1 by comparing each direction with its center (normalization costs at most twice the perturbation). Hence Re c>0 and |c−1|≤2|Im c|. For δ≥1/2 use the diameter bound. In either case |C−A|+|Y−X_j|≤8δ. Positive directions, rather than unoriented lines, remove the antipodal ambiguity.

## ST2342D · PROVED · Risk
Normalize each empirical R mean, assigning one at zero. For each j minimize the maximum four-direction discrepancy over the compact candidate set of C,Y (choose a measurable minimizer, or take the first member of a fixed countable dense list within 1/N of the infimum). The true pair is admissible. Each probe has at least N/(8B) shots, variance of the complex mean ≤4 divided by its count, and systematic error ≤16μ. Normalizing against the .24 floor and using C gives expected squared pair error O(B/N+μ²), uniformly. Use the first fitted C for the constant and all fitted Y_j/t for the other coefficients. Project the resulting step function pointwise to unit modulus, with the same zero convention.

Before fitting, the true coefficients represent s/|a| times the step projection of Pp_z in the F-weighted basis. Compared with s z/|a| the squared error is O(W^(−2)+B^(−2)) by Bessel and the Lipschitz within-bin variation. The common scale disappears under normalization, which costs at most twice the error because 1/|a|≥1; |s−1|≤2|d−1|. By orthogonality the total expected integrated squared error is therefore
    O(B²/N+Bμ²+W^(−2)+B^(−2)) = O(N^(−1/2)).
SR2341D supplies the matching rank-two lower order, since constant survival is included and all probes are selected before each copy. No risk conditioning on witness acceptance occurs.

## ST2342E · PROVED · Same-shot exclusion
Choose the closest of 16 evenly spaced directions to A. Uniformly over every probe, the expected score Re(exp(−iβ)R)−5C_full/24 with C_full the product of absolute signs is at least
    (3/8)[.8·.999^11 (.957(1−(22/112)²/2)−.29/4)/(1.031)−5/24]−16μ.
Indeed complete probability is ≤w_jl, and √17/4<1.031. The bound exceeds .17. Each local null has mean ≤7/96 by LP conditional on the probe. Each convex paired Gaussian null has |E R|≤1/32 by LP on the selected orthogonal rail modes. At threshold .12 both gaps exceed .047 (for the target use .17). With score range four the LP exponential argument gives false rejection ≤16 exp(−N·.047²/8) and miss ≤exp(−N·.047²/8). Every trial enters both the raw test and the phase estimator. Neither bound needs independence between the two statistics.

## ST2342F · PROVED · Scope
At N=40000 there are 14 bins and 52 probe choices, with two first-station modes per trial plus ten fixed modes elsewhere. The first-station union spans at most 15 modes. Blocking the schedule by probe requires 51 probe changes, excluding X/Y settings and initial preparation. No finite estimation precision, slew time, or gain relative to all matched benchmarks is certified by the asymptotic rate.

## ST2342G · NUMERICAL · Controls
[Checks](checks/control.py) test score constants, integer allocation and the complex Fourier identities. Independent priority and proof audit remain open.
