# Closure of the two-marginal variance class
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [TM2481B–F](../phase-2481-two-marginals/LAW.md) by bounding the auxiliary series inside the same class. The negative result concerns simultaneous embedding of an entire spectral subspace.

## RV2482A · CONDITIONAL · Experiment
Keep TM2481A's full ordered continuum shell, at most two particles per copy, parity invariance, independent matched trials, unit efficiency, fixed informative flag, known visibility bounded below and three electronic batches. Let 0<s<1/2 be fixed and take D comparable to
    min(N^(1/(2s+2)), (N/log(2N))^(1/(4s+3/2))).
For m least with m(m−1)/2≥D, L=log(2m) and ε=D^(−2s), this gives m⁴/N≤Cε and m³ L/N≤Cε². We show squared pairing orbit risk O(ε) without rank or background shape conditions.

## RV2482B · PROVED · Closure
Fix input dimension n, coefficient count r and 0<ρ≤1. Allow arbitrary finite output dimension for Y=Σ g_i A_i with independent standard circular Gaussian scalars. Require
    K=Σ A_i* A_i≤I,    R=Σ A_i A_i*≤ρ I,    [tr A_i* A_j]≤ρ I.
Define L_j by stacking A_j* A_i vertically over i. Then the coefficients L_j/√ρ satisfy all three conditions with the same n,r,ρ.
Indeed Σ L_j*L_j=Σ A_i* R A_i≤ρ I. Also Σ L_j L_j*≤ρ² I by the index regrouping in TM2481C, which uses only the trace Gram condition. For the third condition put A=Σ conjugate(c_j) A_j. Then
    ‖Σ c_j L_j‖_F²=Σ_i ‖A* A_i‖_F²=tr A* R A≤ρ ‖A‖_F²≤ρ²‖c‖².
Division by ρ proves the claim. Complex conjugation of all Gaussian scalars preserves their joint law.

## RV2482C · PROVED · Self-consistent estimate
Let U be the supremum of E‖Y‖ over this class. It is finite since E‖Y‖_F²=tr K≤n. Let l=log(2n). The independent-copy rotation of TM2481B and its Gaussian moment estimate applied conditionally to the n by n product Y*Y' give
    E‖Y*Y−K‖ ≤ C√l (√ρ E‖Y‖+E‖stack_i Y* A_i‖).
Only the product dimension enters the logarithm. By B the second expectation is at most √ρ U, including for rectangular Y. Thus U²≤1+C'√(lρ)U by Jensen and the triangle inequality, hence U≤1+C'√(lρ). Substitution yields
    E‖Y*Y−K‖ ≤ C''(√(lρ)+lρ).
The supremum argument requires no iteration limit or independence between Y and its stack.

## RV2482D · PROVED · One logarithm suffices
Use the sorted occupation blocks of OB2477B and the weighted Gaussian contraction B of GC2480B. In a band of size d set τ=C₀ L/d. Apply C to TM2481D's two series formed respectively from the eigenvectors with eigenvalues above τ and the remaining eigenvectors weighted by √(λ/τ). Their input dimensions are at most m² and ρ=3/(dτ) by both physical occupancy bounds. The expected Gram errors are O(C₀^(−1/2)+C₀^(−1)). Choosing C₀ large and applying Markov gives both the high Gram error ≤1/4 and compressed tail norm ≤2τ except with probability ≤1/8. For the extra target direction the mean squared cross term is ≤3/(dτ) by GC2480B. The same norm cutoff and scalar small-ball argument of TM2481D therefore give success probability ≥1/2. This is a conditional statement given the successful occupation fit.

## RV2482E · PROVED · Statistical consequence
With t=d/m, w=t^(1/4), b=εw and R₀=(dm)²/(Nw), the required budgets follow directly:
    R₀≤Cε t²/w≤C b,    R₀ τ≤C ε² t/w≤C b²,    m²d/(Nw)≤C b².
Thus TM2481E applies with the smaller τ. In particular the inverse regularization τ+j b still dominates 1/d, both columns are measured in batch three and summing the first successful group's expected error costs O(b) per block. The independent star and validation estimates are unchanged. This proves A. At s=1/4 the upper rate becomes N^(−1/5) log^(1/5)(2N), compared with N^(−1/5) in the sequential lower bound. For fixed s<1/4 the bounds still match in order. For s>1/4 the upper rate is (N/log(2N))^(−2s/(4s+3/2)). No minimax lower logarithm follows.

## RV2482F · NO-GO · Sharp uniform cutoff scale
Consider any nonnegative proposed cutoff τ=o(log d/d) along dyadic bands with m=2d. In TM2481F choose k the least power of two ≥max(1,4dτ). Then k=o(log d), 2k divides d eventually and all d/(2k) disjoint directions have population k/(2d)>τ. As there, the total pair mass is 1/4, earlier single occupations 2/(3d) each, remaining vacuum, and zero pairing meets every tail. The sorted band is admissible with the exact marginal. On each direction the squared image norm is the average of 2k independent unit exponentials on disjoint coordinates. For any fixed a>0 the probability that all exponentials in a group fall below a is p^(2k) with p=1−exp(−a)>0. Hence the probability every direction has squared norm at least a is at most
    exp(−d p^(2k)/(2k)) → 0,
since log d−log(2k)+2k log p diverges. Thus a single Gaussian center needs order log d/d in the worst case for a uniform lower embedding when d is comparable to m. The zero target makes this example unsuitable as a statistical lower bound. It motivates estimating only the target direction.

## RV2482G · NUMERICAL · Controls
[Exact checks](checks/control.py) test the stack trace identity on integer complex tensors, disjoint block budgets and endpoint powers. The rate and limiting argument are analytic. Independent priority open.
