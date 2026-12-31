# CLOSED · Collective encoding through six copies
## Record check
[Screen](bibliography/). Reopen [1750 D](../phase-1750-disk-frontier/FINAL-MEMO.md). After the initial triple analysis extend through five by the same dual certificate and through six by modifying the endpoint effects. An initial sufficient test requiring nonnegative derivative of the radial multiplier failed for the unmodified six-copy measurement. The relevant derivative is that of the output radius. Priority OPEN.

## BF1751A · PROVED · Model and constants
Use the closed disk ρ=(I+xX+yY)/2 and worst expected squared Euclidean error. At zero quantum transmission allow arbitrary measurements on disjoint batches of at most k independent copies. Choose each size and measurement before that batch using earlier classical records. No quantum carry or entanglement between batches. This includes a transmitter storing two copies before reading a triple, but not a continuously reused quantum register of arbitrary lifetime. Write R_N(k) for minimax risk. For k=1,...,6,
    lim N R_N(k) = 4k/C_k,
where C_k is defined below. The respective constants rounded to five decimals are 4, 3, 2.83550, 2.68475, 2.61931, 2.55457. The classical message may contain the entire measurement record.

## BF1751B · PROVED · Matching center certificates
For a batch of n≤6 use the spin decomposition of [1725 A](../phase-1725-spin-envelope/FINAL-MEMO.md). Chain length l+1 has l=n−2j, multiplicity m_j=binom(n,j)−binom(n,j−1) and edges d_i=√(i(l+1−i)), i=1,...,l. The sum S_x of input X operators has these off-diagonal entries; S_y has the corresponding imaginary entries. Use zero report on l=0. For l>0 set
    a=2 Σ d_i/(l+1),    t_i=1 for 0≤i≤l,
except for l=6, where a=2 Σ_{i=2}^5 d_i/5 and t₀=t₆=2√6/a<1, with interior t_i=1.

Use phase effects |v_φ⟩⟨v_φ|/16 at φ=2πh/16, h=0,...,15, with entries t_i exp(i i_index φ) where the imaginary unit multiplies the index. Add separate diagonal effects (1−t_i²)|i⟩⟨i|. Completeness follows by Fourier orthogonality. Report a(cos φ,sin φ) on phase effects, zero otherwise. At the center this is exactly the score: its amplitude is 2Σ d_i t_{i−1}t_i/Σ t_i²=a by substitution, including l=6. Therefore
    C_n=2^(−n) Σ_j m_j a² Σ_i t_i²
with zero contribution from singlets.

For any normalized rank-one vector with chain probabilities p_i, squared XY spin expectation is at most 4(Σ d_i√(p_{i−1}p_i))². Take D_i=2d_i/a except D₁=D₆=1 in the l=6 chain. All D_i≥1 and Σ D_i=l+1. Define f₀=1, f_i=f_{i−1}+1−D_i. They descend to zero. Weighted Cauchy with edge weights f_{i−1}p_{i−1}+(1−f_i)p_i summing to one gives the diagonal majorant Σ B_i p_i. Initialize B to zero and add to (B_{i−1},B_i) on each edge
    (4d_i²/D_i²)(1−f_i, f_{i−1}).
Indeed xy/(αx+βy)≤(βx+αy)/(α+β)² by squaring αx−βy, with zero numerator terms omitted. On the phase effects, every interior edge with D_i=2d_i/a has equal adjacent probabilities and the Cauchy ratio d_i√(p_{i−1}p_i) divided by the edge weight is a/2. At the two modified edges one weight coefficient is zero, and the chosen endpoint factor restores that same ratio. B₀=B₆=0 there, so the residual diagonal effects also saturate. Thus the normalized trace of the majorant over all chains is C_n. This explains the modification: the unmodified allocation would have D₁<1 at l=6.

## BF1751C · PROVED · Interior and adaptive lower bound
Rotate the disk direction to X, write r=‖θ‖<1 and u=r². Refine effects after sandwiching by the square root of the product state, normalizing each by its probability. These posterior matrices average to the product state. The two scores are expectations of (S_x−nr I)/(1−u) and S_y/√(1−u) by conjugating each derivative with the inverse square root (in the X eigenbasis). The spin inequality in B extends by convexity to mixed posteriors and direct sums. Thus the Fisher trace is at most
    H_n(u)/(1−u)²,    H_n(u)=Tr[ρ^⊗n B]−n²u,
where B is the direct sum diagonal majorant. The subtraction uses the exact mean nr. The result applies also to continuous POVMs via densities relative to trace measure.

Here are explicit formulas for verifying H and the estimator. On each chain the product state is 2^(−n)(1−u)^j times the symmetric l-fold power of I+rX. Indeed I+rX=√(1−u) exp(atanh(r) X); exponentiate the spin matrices on each chain, identical to the symmetric l-spin action by counting single flips. Extend to r=1 by continuity. Its diagonal and adjacent entries before the scalar multiplier are respectively
    L_i=Σ_h binom(i,h)binom(l−i,h)u^h,
    r M_i=r√((i+1)/(l−i)) Σ_h binom(i,h)binom(l−i,h+1)u^h   (i<l).
Count h removals and h or h+1 additions in a normalized equal-weight sum of words with i ones. Sum all valid indices including zero.

For H use Σ B_i L_i per chain times the scalar multiplier and multiplicity, then subtract n²u. The rational enclosure in F checks H_n(u)≤H_n(0)=C_n on [0,1] by negativity of the linear coefficient plus all positive higher coefficients. C_n/n strictly increases through six. Thus classical conditioning and centered score addition for a history-dependent sequence give trace ≤N(C_k/k)/(1−u)². Use the product cosine-squared prior of [1750 B](../phase-1750-disk-frontier/FINAL-MEMO.md) on a square of half-width l₀<1/√2. Integration by parts and Cauchy give
    R_N(k) ≥ 4/[N(C_k/k) E_prior (1−u)^(−2) + 2π²/l₀²].
Choosing l₀=N^(−1/4) proves the lower limit.

## BF1751D · PROVED · One record over the full disk
For the phase report Z of B, E Z=P(u)θ and E‖Z‖²=Q(u). By the first Fourier harmonic and rotation covariance of the adjacent terms use the same multiplicities and scalar factors as C with chain contributions
    P: a Σ_{i<l} t_i t_{i+1} M_i,    Q: a² Σ_i t_i² L_i.
The 16 phases integrate every needed harmonic exactly. At zero P₀=C_n/2 by differentiating the mean of the center score and using isotropy, and Q₀=C_n. Write P=P₀+P₁u+P₂u² since n≤6. For n≤2 it is constant. Otherwise F verifies 3P₁+5 min(P₂,0)>0. Hence the derivative of the output radius rP(r²) is at least P₀. Its tangential scale P is also ≥P₀ by integration. The inverse on the image disk is therefore Lipschitz with constant 1/P₀ by bounding its derivative on line segments. F also verifies Σ_{j≥1} max(Q_j,0)<P₀², so the total variance Q−uP² never exceeds C_n.

Use floor(N/k) independent k-batches. Project the mean report onto the image disk and apply the radial inverse. Projection contracts distance to the true mean. Thus risk ≤4/[C_k floor(N/k)] uniformly, including pure states. This proves A without asymptotic unbiasedness assumptions or a prior on the device.

## BF1751E · CONDITIONAL · Finite comparison and obstruction
For k=4 and N=100000 take l₀=.12. On u≤.0288, (1−u)^(−2)≤1+2.2u by clearing denominators, and E u=2l₀²(1/3−2/π²)≤.27l₀² using π²<10. Thus even the best strategy through four has risk above .0000263759. The conditional corrected exchange upper bound .000026072 in 1750 E remains strictly below that. However six-copy phase readout already gives risk below .000025547 with an entirely classical outgoing record. This beats the previous guarantee, not necessarily the actual exchange risk. The two bounds do not decide the five-copy comparison. These ideal input POVMs are granted to the competitor; physical compilation at matched bandwidth is not proved. A continuously carried qubit is not a sequence of disjoint pairs.

## BF1751F · NUMERICAL · Certificate details
[Exact replay](experiments/local.txt) encloses radicals by integer square roots after scaling by 10¹². It propagates rational endpoints with signed binomial coefficients, using exact endpoint sums f_l=0 and f₅=0 for l=6. All products involving f use nonnegative factors by the exact D constraints. The printed polynomial and constant intervals are enlarged in units of 10^(−7). H and Q constant identities use B and D analytically. The finite bounds are rounded outward in trillionths. OPEN — determine whether a persistent small quantum carry can reach the unrestricted constant two or has a strict cost, and audit the excitation constraint during estimation. All pillars and priority remain open.
