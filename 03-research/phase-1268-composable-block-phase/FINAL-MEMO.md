# CLOSED · Multiplicity one at all boundaries of a polylogarithmic block partition

## Record check

[Design](DESIGN.md), [screen](bibliography/), [FC1267](../phase-1267-fractional-cut-recovery/FINAL-MEMO.md), [SR1241](../phase-1241-shared-reference-risk/FINAL-MEMO.md). Same n equatorial survivors, sine reference d/√n→D>0, invariant controls, sharp supplies, continuous neutral readouts, unrestricted classical records and squared chord loss. Each block may be processed collectively. A single ladder without degeneracy passes from each block to the next. No other coherent system crosses these boundaries.

## CB1268A · PROVED · Joint phase representation

Partition into B blocks of lengths m_i, i=1,...,B. Put p_i=m_i/n, c_i=1−Σ_{t≤i}p_t, c_0=1 and a_i=c_i/c_{i−1}. Let l be the reference weight, k_i the symmetric weight of block i and z_i=l+Σ_{t≤i}k_t, z_0=l. Initially q_0=l. In a virtual signed ladder do the following at block i.

* With old charge q=q_{i−1}, multiply by exp(−iβ_{i−1}q) with angle outcome β_{i−1} against normalized Haar measure.
* For i<B take a real outcome u_i with amplitude b(q+k_i−a_i q−u_i), where b is real even, supported on [−R,R], with integral of b² equal to one. Round u_i to either neighboring integer s_i with probabilities giving conditional mean u_i, multiplying by the square roots of these probabilities. Output q_i=q+k_i−s_i.
* At i=B omit the shift and read final total q+k_i. Each bullet at a given step is part of the same Kraus map.

At fixed outcomes the shift is homogeneous. For equal output charge, integration of β kills differing old charges and thus all distinct parents. Normalization follows by integration of b². This defines an invariant instrument on the promised subspace, extendible by disposal. The virtual charge ranges are finite for each n by compact support. A common translation implements signed labels by nonnegative weights.

Let E_0 have Haar density |Σ_l r_l exp(ilx)|² for sine amplitudes r_l. Independently let E_i have density |Σ_k √P_{m_i}(k) exp(ikx)|² on the circle for fair binomial P, using principal representatives. Let G_i for 1≤i<B be independent real variables of density |∫ b(x) exp(−igx) dx|²/(2π), independent of all E. Put G_0=G_B=0. After marginalizing shifts the joint recorded angles have the following law modulo 2π:

    β_0 = E_1−E_0−θ−a_1 G_1,
    β_j = E_{j+1}−E_j + G_j−a_{j+1}G_{j+1},   1≤j<B.

To verify it, expand the paired input paths. Equality of final charge means equal z_B. The differences of old charges are exactly the differences of z_{i−1} since outcomes are shared. Integrating the shifts backwards, summing the rounding law first, gives the autocorrelation of b at Δz_i−a_i Δz_{i−1} at each step. This depends only on input differences. By Fourier inversion it is the characteristic function of G_i there. The angle characters therefore use effective angles γ_j=β_j−G_j+a_{j+1}G_{j+1}. Impose equal z_B by integrating an additional Haar γ_B with character exp(−iγ_B Δz_B). The squared input sums then factor at E_0=−Σ_{j=0}^B γ_j and E_i=θ−Σ_{j=i}^B γ_j for i≥1. This triangular change preserves Haar measure. Taking differences yields the law above. It is a representation of the readout statistics, without access to the auxiliary variables.

Report −Σ_{j=0}^{B−1} c_j β_j using principal representatives. If the displayed expressions for j≥1 do not wrap, the error modulo 2π is exactly

    E_0 − Σ_i p_i E_i.

Indeed c_{i−1}a_i=c_i cancels every G_i. Wrapping β_0 is harmless because its coefficient is one.

## CB1268B · PROVED · Uniform tail and efficiency estimates

Let L=ceil(log n), B=floor(n/L⁶) and split as evenly as possible. Take b proportional to the L-fold convolution of uniform densities on [−L,L], normalized in L², so R=L². Below, negligible means smaller than every inverse power of n eventually. The G density is proportional to |sinc(Lg)|^{2L}, sinc(x)=sin(x)/x. Its normalizing integral is at least a constant times L^{−3/2} by integrating over |g|≤L^{−3/2}. For |g|≥π/8 integrate (L|g|)^{−2L} to get negligible probability.

Here are details for the block phase tails. Write m=m_i, A_k=√P_m(k), zero extended. For forward difference Δ and r=L,

    ||Δ^r A||₂² = E |exp(iE_i)−1|^{2r}

by Parseval. In |k−m/2|≤√m L use A_{k+1}/A_k=ρ(k)=√((m−k)/(k+1)). The analytic functions F_0=1 and

    F_{j+1}(z)=(ρ(z)−1)F_j(z+1)+F_j(z+1)−F_j(z)

give Δ^j A_k/A_k there for j≤L. Use disks centered at m/2 of radii (2L−j)√m. On the largest disk the positive-real square-root branch is analytic for large n and |ρ−1|≤C L/√m by expansion of the ratio. The segment from z to z+1 on the next smaller disk has distance ≥√m−1 from the previous boundary, so Cauchy's derivative estimate gives sup |F_{j+1}|≤(C' L/√m) sup |F_j| on successive disks. Thus the central contribution is at most (C'L/√m)^{2L}. Outside, the triangle inequality bounds the norm by 2^L times the square root of the binomial tail beyond √m L−L, negligible by the bounded increment estimate of [NB1262A](../phase-1262-neutral-block-routing/FINAL-MEMO.md). Hence even after division by |exp(iπ/8)−1|^{2L} the bound is negligible. This proves negligible wrap probability by a union bound over all blocks. The same disk argument with j≤2 gives fourth chord moment O(L⁴/m²), since the indicated central region remains covered. On the principal interval ordinary squared angle differs from squared chord by at most a constant times fourth chord power. SR1241's binomial estimate therefore gives E E_i²=1/m_i+O(L⁴/m_i²).

The E_i are centered by reflection. The real weighted sum of the block errors has variance 1/n+O(B L⁴/n²)=1/n+o(1/n). Its chord risk is bounded by that variance. Combining with the independent reference using the cosine addition formula and charging at most four times the wrap probability gives uniform risk at most

    2−2cos(π/(d+1)) + 1/n + o(1/n).

The collective lower bound gives equality to leading order.

## CB1268C · PROVED · Simultaneous span control

At each virtual cut the diagonal charge distribution is obtained by drawing the old charge and block weight classically, since integrating β kills all different old charges at equal output. Hence q_i=a_i q_{i−1}+η_i where η_i has conditional mean zero by evenness and unbiased rounding and |η_i|≤R+1. For fixed i the deviation q_i−c_i l is a sum of martingale differences multiplied by deterministic later products of a's of modulus at most one. The bounded increment exponential estimate gives

    P(|q_i−c_i l|>H) ≤ 2 exp(−H²/(2B(R+1)²)),
    H=ceil((R+1)√B · L^{3/4}).

Thus H=O(√n/L^{1/4})=o(√n) and all exits together are negligible. Use the register [−H,ceil(c_i(d−1))+H] at cut i, flagging exterior outcomes by projection and reporting uniformly on failure. In a dilation with all records, telescoping contractions bounds the successful vector error by the sum of the virtual discarded norms, each at most the square root of the exit probability. This costs negligible bounded risk uniformly in θ. Output truncation and offset translation use the admitted sharp supplies. The signed intervals can be embedded in one fixed ladder.

Therefore **one protocol** attains ideal leading precision with multiplicity one across B−1 simultaneous boundaries, each of width c_i(d−1)+o(√n) uniformly. For any sequence of interior cuts among those boundaries this matches FC1267C. At fixed flagged survival p>0 one may choose n=floor(pN−N^0.7) and ignore excess survivors, with negligible shortage as in NB1262C. Then N times risk tends to π²/λ²+1/p for d/√N→λ.

## OPEN

A block can retain its symmetric weight coherently while the ladder waits. This still uses internal multiplicity growing with block length. The proof does not give scalar memory at every individual arrival, finite control resolution or a physical bandwidth certificate. Next test a slotwise realization of the joint block operation. The [checks](checks/blocks.py) verify the exact cancellation and rounding identities, not the analytic tails. Priority pending.
