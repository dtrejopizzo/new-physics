# A rank-free three-batch bound for capped pairing
## Record check
[Design](DESIGN.md), [screen](bibliography/). Replace the fixed-rank frame of [OB2477](../phase-2477-occupation-blocks/LAW.md) by an anisotropic Gaussian contraction and use [RL2464](../phase-2464-regularized-lift/LAW.md)'s two lifts. No decomposition from [BE2479](../phase-2479-blind-exchange/LAW.md) is assumed.

## GC2480A · CONDITIONAL · Experiment and rate
Use the combined PA2420A ordered continuum shell, fixed 0<s<1/2, parity-invariant states supported on zero through two particles per copy, independent matched replica trials, known visibility bounded below, unit efficiency and FD2460A fixed informative flag with passive settings. Loss is squared pairing distance modulo one phase. No additional condition on neutral populations. The initial logarithmic target used N≥c max(m⁴/ε,m³ log²(2m)/ε²). The proposed general Gaussian estimate fails in F. The corrected three-batch theorem uses D comparable to
    min(N^(1/(2s+2)), N^(1/(4s+7/4))).
Write ε=D^(−2s), m least with m(m−1)/2≥D. Thus m⁴/N≤Cε and m^(7/2)/N≤Cε². We prove expected loss O(ε). The sharper target remains open.

## GC2480B · PROVED · A trace estimate for arbitrary rank
Use OB2477B's occupation fit, blocks and internal weight Z. Locally T is the compressed pair density, xx*≤T, d the band size, t=d/m, w=t^(1/4), b=εw. For a standard circular complex Gaussian vector g in the d center coordinates let B=J_g Z, with J_g v=g∧v, extending Z by the internal scalar on the whole band. This equals the OB2477C map times ‖g‖/√d on the orthogonal complement of g and kills the parallel direction. Abort this repetition if ‖g‖²>64d. Before this test E BB*=I.
In an eigenbasis F_i of T write B*F_i=A_i conjugate(g), as in OB2477C. Then tr A_i* A_j is the identity matrix in i,j. Crucially
    Σ λ_i A_i A_i* ≤ (3/d) I.
Indeed testing on a partner v sums the populations of center basis vectors wedged with Zv inside the block. The sum is bounded by the occupation of Zv by the cap, at most 3‖v‖²/d. Thus for any deterministic local y, by Gaussian fourth moments,
    E ‖√T (BB*−I)y‖² = Σ λ_i ‖A_i* A_y‖_F² ≤ 3‖y‖²/d,
where A_y is the linear combination for y. The moment follows by pairing each conjugated Gaussian with each unconjugated one, using E|g_i|⁴=2. Summing on √λ_i F_i gives
    E ‖√T (BB*−I)√T‖_F² ≤ 3/d.
No rank factor occurs.

## GC2480C · PROVED · Constant probability embedding
Set τ=C₀/√d for a large absolute constant. Split T=S+E into eigenvalues above τ and the rest. Let P project onto ran S. With probability at least 1/2 simultaneously
    ‖√T (BB*−I)√T‖ ≤ τ/4,    ‖B*E B‖ ≤ 2τ,
and B* has upper and lower constant singular bounds on span(ran S,x), with no abort. Indeed Markov on B gives the first event, implying the second by compression and equality of nonzero spectra. It gives ‖P(BB*−I)P‖≤1/4. If y is the normalized perpendicular part of x, B gives E‖P BB*y‖²≤3/(dτ). Also ‖B*y‖² is a convex combination of unit exponentials by singular decomposition. For 0<a<1 its lower tail at a is at most exp(1)a by Jensen applied to exp(−‖B*y‖²/a). Its expectation is one. Take a=1/100, upper cutoff 64 and cross norm cutoff √a/4. By Markov, choosing C₀ sufficiently large gives the claimed probability after including the norm abort. The Gram lower bound follows by bounding the mixed term 2|c|‖v‖√a/4 by ‖v‖²/4+a|c|²/4 for v in ran S. Omit y when absent.

## GC2480D · PROVED · One learned reference
Use independent groups j≤ceil(log²(2D)) with one center per block and group. Allocate fixed small multiples of Nw/j² trials for each row fit in batch two and each lift in batch three. BE2479B's row moments remain valid up to constant factors by the norm cutoff. Fit H=B*T B and zz* for z=B*x by positive and positive rank-one fits respectively. With exponentially small failure in m, errors in operator norm are O(j b) since m² d/(Nw)≤C b². For fitted vector y choose its phase in the proof so ‖y−z‖²≤C j b by RD2417C. Put
    δ=τ+j b,    M=Hhat+δ I,    v=M^(−1)y,    V=v*M v.
Then H≤C M, δ‖v‖²≤V, and V≤C since yy*≤C M by zz*≤H. If V≥K j b/δ for sufficiently large fixed K, |v*z|≥V/2 by Cauchy. Otherwise ‖z−Hv‖²≤C j b by subtracting y and using ‖M−H‖≤Cδ.
In that latter case ‖B*E Bv‖²≤4τ²‖v‖²≤C j b and ‖E Bv‖²≤τ v*H v≤C j b. Apply C to x−S Bv, whose contraction has squared norm O(j b). This gives ‖x−T Bv‖²≤C j b without a spectral gap or a rank bound.

## GC2480E · PROVED · Joint rate
Collect both OB2477E neutral and BE2479C exchange columns using Bv, normalizing the wedge and restoring its norm, skipping zero. Their means are T Bv and x conjugate(v*z). The local second moment calculation gives variance after averaging at most
    C j² (dm)²/(Nw) [v*H v+‖v‖²/d] ≤ C j² R V,    R=(dm)²/(Nw).
Here V controls the bracket since δ≥1/d. We have R≤C b and Rτ≤C b² by A and t²/w≤w, t^(3/2)/w≤w². In the large V case projection onto the exchange line costs at most C j² R/V≤C j Rδ/b≤C' j² b. In the small case the neutral line costs O(j b+j² R V)=O(j² b). The estimator keeps both. Uniform conditional success from C and D permits geometric summation over the first good group. All allocations fit by summability. Summing block losses costs O(ε). Use OB2477E's independent concurrent clique validation and RR2465E joint fit with the RL2464 star span. For clarity run the star at its own larger resolution and project its two lines onto the first D star coordinates before validation. Orthogonal projection cannot increase the approximation error to the truncated target. The discarded ordered tail and clipping cost O(ε).
FD2460F gives the matching lower bound even with sequential feedback for 0<s≤1/8. In particular s=1/8 gives N^(−1/9) for the full capped class. For larger s this is only an upper bound. Physical energy, bandwidth and unknown losses remain outside this theorem.

## GC2480F · NO-GO · Failed logarithmic shortcut
Withdraw the proposed inference that for Y=Σ g_i A_i, Σ A_i* A_i=I and Σ A_i A_i*≤ρ I imply E‖Y*Y−I‖≤C log(2m)√ρ in polynomial dimensions. Take A_i v=e_i∧v/√(m−1) on m coordinates. The two sums are I and 2I/(m−1) by counting edges. Yet Yg=0 identically. In the attempted decoupling the squared norm of the horizontal concatenation of the A_i* is one and need not be ≤ρ. This counterexample defeats that general lemma. It does not rule out a stronger argument using both orbital marginals or a directional bound. The original logarithmic objective for smoother signals remains unresolved.

## GC2480G · NUMERICAL · Controls
[Exact grids](checks/control.py) check the kernel, dimension counts, allocation and rate crossover. Priority open.
