# Two orbital marginals control a Gaussian contraction
## Record check
[Design](DESIGN.md), [screen](bibliography/). Reopen [GC2480F](../phase-2480-gaussian-contraction/LAW.md) using the center marginal in addition to the partner marginal. The one-sided lemma remains false.

## TM2481A · CONDITIONAL · Statistical claim
Keep the full GC2480A capped continuum experiment including the ordered shell, fixed informative flag, independent matched copies, known visibility bounded below, unit efficiency and three electronic batches. No rank, shape or spectrum assumption on the pair density. For 0<s<1/2 choose D comparable to
    min(N^(1/(2s+2)), (N/log²(2N))^(1/(4s+3/2))).
With m least for m(m−1)/2≥D, ε=D^(−2s) and L=log(2m), we have m⁴/N≤C ε and m³ L²/N≤C ε². We prove expected squared pairing loss modulo a common phase O(ε).

## TM2481B · PROVED · Two-sided series bound
Let Y=Σ g_i A_i be a rectangular series of independent standard circular complex Gaussians, with both dimensions and index count at most (2m)^4. Suppose
    Σ A_i* A_i=K≤I,    Σ A_i A_i*≤ρ I,    [tr(A_i* A_j)]_ij ≤ρ I,    0<ρ≤1.
Then E‖Y*Y−K‖≤C L √ρ.
First, any such Gaussian series with polynomial dimensions has expected operator norm at most C√L times the larger square root of its two variance norms. To prove it take the Hermitian off-diagonal dilation X=Σ ξ_i H_i with real independent standard Gaussians after splitting real and imaginary parts. Its variance is block diagonal with the two variance sums. Gaussian integration by parts (differentiate the density, polynomial boundary terms vanish) gives
    E tr X^(2p)=Σ_i Σ_{a=0}^{2p−2} E tr H_i X^a H_i X^(2p−2−a).
In the eigenbasis of X each term is at most tr H_i² |X|^(2p−2) by weighted arithmetic-geometric mean on absolute eigenvalues and symmetry of squared entries, with p=1 immediate. Iteration gives at most dimension times (2p)^p ‖Σ H_i²‖^p. Take p=ceil(log(2 dimension)) and use the moment bound on expected norm.
By Jensen subtract an independent copy of Y*Y inside the norm. Rotating to normalized sum and difference gives the bound 2 E‖Y*Y'‖ for independent Y'. Conditional on Y, the series in Y' has first variance square root ≤√ρ ‖Y‖. The second is the norm of the vertical stack of Y* A_i. This stack is a conjugate Gaussian series with coefficients L_j stacking A_j* A_i over i. We have Σ L_j*L_j≤ρ I by inserting Σ A_j A_j*. To bound the other variance, the map (v_i)↦(Σ_i A_i* A_j v_i)_j has norm ≤ρ by C below. Thus Σ L_j L_j*≤ρ² I. Applying the elementary series estimate to the stack and to Y, then to the conditional series, proves the claim.

## TM2481C · PROVED · The missing contraction
Write A_i(p,a) for the entries. Pairing the map in B with block vectors y_j gives
    Σ_{p,a,b} (Σ_i conjugate(A_i(p,a)) v_i(b)) (Σ_j A_j(p,b) conjugate(y_j(a))).
For each fixed b the first factor has squared norm over p,a at most ρ Σ_i |v_i(b)|² by the conjugated trace Gram bound. For each fixed a the second has squared norm over p,b at most ρ Σ_j |y_j(a)|². Cauchy over the three indices gives ρ‖v‖‖y‖. This step uses the center-index Gram hypothesis. In GC2480F the trace Gram is I even as the partner variance tends to zero, so that example fails the added hypothesis at the proposed small ρ.

## TM2481D · PROVED · Local physical embedding
Condition on [OB2477B](../phase-2477-occupation-blocks/LAW.md)'s successful occupation fit. Use GC2480B's block size d, weighted contraction B, local T and coefficient matrices F_a defined by B* f_a=F_a conjugate(g) for orthonormal eigenvectors f_a of T with eigenvalues λ_a. Here g is a d-dimensional circular Gaussian. The partner estimate there is Σ λ_a F_a F_a*≤3I/d. Also Σ λ_a F_a* F_a≤3I/d, since for any unit center its quadratic form is the total contracted pair population with partner weights at most one, bounded by the center occupation. The center may be conjugated according to coordinates, which preserves the bound.
Put τ=C₀ L²/d. For either weights r_a=1 on λ_a>τ and zero elsewhere, or r_a=√(λ_a/τ) on λ_a≤τ and zero elsewhere, form Y with columns r_a F_a conjugate(g). In B the coefficient A_i has columns r_a F_a(:,i). Thus K=diag(r_a²) by isotropy. Both other variance matrices are bounded by ρ I for ρ=3/(dτ), using r_a²≤λ_a/τ and the two orbital estimates. Consequently E‖Y*Y−K‖≤C√(3/C₀) for either choice.
Split T=S+E at τ with S the high part. By Markov, for sufficiently large absolute C₀, jointly except with probability ≤1/8, B* has Gram error ≤1/4 on ran S and ‖B*E B‖≤2τ. For the latter use equality of the two nonzero Gram spectra. For the normalized component y of x perpendicular to ran S, if present, GC2480B gives E‖P_S BB*y‖²≤3/(dτ), where P_S projects onto ran S. The lower tail of ‖B*y‖² at 1/100 is at most exp(1)/100 by GC2480C, its mean is one, and E‖g‖²=d. Increasing C₀ permits the same cross cutoff 1/40 and upper cutoffs 64 and 64d as there. Thus with probability ≥1/2, B* has absolute upper and lower singular bounds on span(ran S,x), the tail bound holds and the center is accepted. No division by an unknown population occurs.

## TM2481E · PROVED · Trial allocation and conclusion
Repeat the GC2480D–E design with this τ. Explicitly set t=d/m, w=t^(1/4), b=ε w, R=(dm)²/(Nw). Each group j≤ceil(log²(2D)) uses order Nw/j² trials per arm. The required inequalities are
    m²d/(Nw)≤C b²,    R≤C b,    Rτ≤C b².
The last follows from m³ L²/N≤C ε² and t/w≤w². The first follows with L² dropped, and the second uses m⁴/N≤C ε and t²/w≤w. The weights are summable over dyadic blocks including the last truncated block.
Thus the two fitted row matrices have operator error O(j b) on successful groups. With δ=τ+j b use the same regularized inverse v and quadratic V of GC2480D. Its small-V proof uses only D's embedding and tail norm, yielding ‖x−T Bv‖²≤C j b when V≤K j b/δ. For larger V the exchange amplitude is at least V/2 in modulus. Both lifts have variance O(j² R V) since δ≥1/d, so either the neutral or exchange column misses O(j² b) in conditional expectation. Geometric summation over the first good group and concurrent validation of the full span with the projected star estimator proceed as in GC2480E. This proves A.
For fixed 0<s<1/4 the first power sets D eventually. The FD2460F sequential lower bound then matches N^(−s/(s+1)). At s=1/4 the upper rate is N^(−1/5) log^(2/5)(2N), while the lower rate is N^(−1/5). Above 1/4 the upper rate is (N/log²(2N))^(−2s/(4s+3/2)). No matching sequential converse is inferred there.

## TM2481F · NO-GO · A fixed cutoff for uniform row embedding
Even physical blocks can lose uniform embedding at any fixed threshold C/d. Take a dyadic band of size d divisible by 2k for a fixed power of two k>4C. Partition it into d/(2k) groups. In each group take a normalized sum of k disjoint pair determinants with equal amplitudes. Give each such orthogonal direction population k/(2d), total 1/4, remaining mass vacuum, x=0. The orbital occupations in the band are 1/(2d). To realize a sorted block place 2/(3d) on each of the d−1 earlier orbitals, reducing vacuum accordingly. This preserves positivity, the cap and the ordering, taking m≥2d. The exact marginal is an admissible fit. All pair eigenvalues on this support exceed C/d. Under the internal weight 1/√2, the squared contraction norms are independent averages of 2k unit exponentials. For every fixed positive cutoff the probability all exceed it tends to zero by independence. This refutes a dimension-independent success probability for that uniform embedding with one Gaussian center. It gives no lower bound for directional reconstruction.

## TM2481G · NUMERICAL · Controls
[Exact checks](checks/control.py) test the rearrangement on complex integer tensors, physical budgets and the crossover powers. The proof is analytic. Priority open.
