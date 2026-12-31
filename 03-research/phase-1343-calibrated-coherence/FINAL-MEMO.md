# CLOSED · Uniform rates with unknown reference coherence

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Use the full continuous [RO1342](../phase-1342-reference-order/FINAL-MEMO.md) experiment with known unitary pulse, ideal unrestricted access and independent full common rotations on fresh copies. Fix a finite set of oscillator levels. The reference density σ may vary with total budget n but is stationary across the experiment, including known c=1 pilots. No reference tomography is given. Loss is squared error on the signed pre-rotation covariance parameter c in [−1,1].

## CC1343A · PROVED · Resource and collective converse

For each available pair e=(j,j+2k) with positive odd k write p_e for its total population and z_e for the conjugate of σ_{j+2k,j}. Define w_e=|z_e|²/p_e, zero for empty pairs. Let M count these pairs. Put

R = min(1, min_e (n w_e)^(−1/k_e)),

ignoring zero weights. Uniformly in σ and n, even a receiver knowing σ incurs worst risk at least a fixed positive multiple of R. One receiver independent of σ achieves at most a fixed multiple of R including calibration. Constants throughout may depend on the level set. This concerns fixed numbers of independent signal and calibration copies, not an oracle preparing arbitrary probes entangled with the signal. For the converse grant n signal copies and free knowledge of σ, which also simulates any independent known pilots.

Use the matrix densities A=M_a(x), B=M_{−a}(x) in RO1342B at v=14, 0<a≤1/8. Write D=diag σ. Unlike a bound using the smallest occupied population, we retain A,B≥m(x)D with m(x)=C exp(−|x|²/(2·2.25)) independent of σ, by the same uniform lower envelope of the displacement normal. Remove empty rows. For X=√A−√B, the Hilbert–Schmidt space operator S=L_{√A}+R_{√B} (left and right multiplication) satisfies SX=A−B. Since the two positive summands commute,

S² ≥ L_A+R_B ≥ m(x)(L_D+R_D).

Inverting reverses order by conjugation and diagonalization. Consequently

‖X‖₂² ≤ Σ_{ij} |(A−B)_{ij}|² / (m(x)(D_ii+D_jj)).

Only the selected pairs and reversals contribute. By the angular Taylor argument in RO1342B, each corresponding entry is bounded by C_k |z_e| a^k (1+|x|^(2k)) exp(−|x|²/(2·2.75)). Integration is finite after squaring and dividing by m. The product-vector comparison there thus bounds squared outcome total variation by C n Σ_e w_e a^(2k_e), uniformly over collective measurements. Set a=δ√R with fixed δ≤1/8 small enough that CMδ²≤1/4. Then TV≤1/2, giving risk ≥δ²R/4 by sign testing. When all weights vanish the exact worst risk is one by endpoint blindness and the zero estimate.

## CC1343B · PROVED · One calibrated receiver for all weights

If M=0 return zero. Otherwise give each pair three disjoint batches of m=floor(n/(3M)) trials. If m=0 use zero, costing a bounded factor because w≤p/4≤1/4 and n<3M. Ignore leftovers. The first batch counts H_e hits on the reference pair by an energy projection, giving a binomial count with parameters m,p_e. Use q_e=(H_e+1)/m. All copies including these and pilots are charged.

In the second (signal) and third (pilot) batches use the RO1342A receiver, first projecting the reference onto the pair. Record zero outside it. Inside use the block phase POVM and complex statistic

W^(2k) exp(iφ) / ((2k−1)!! (4i)^k).

Equivalently use the unnormalized block effect in the joint probability. By RO1342A its unconditional mean is z_e c^k on signals and z_e on pilots. Its second moment is at most C_k p_e since the hit probability is angle independent and the rotated Gaussian moments are bounded. Denote batch means by U_e,V_e respectively.

Choose the smallest minimizer b on [−1,1] of Σ_e |U_e−V_e b^(k_e)|²/q_e. It exists by continuity and is measurable by comparing minima on compact subintervals with rational endpoints. For each fixed pair e, comparison with the true c and the triangle inequality give

|z_e|² |b^(k_e)−c^(k_e)|² ≤ C q_e Σ_f (|U_f−z_f c^(k_f)|²+|V_f−z_f|²)/q_f.

Indeed bound the fitted residual by the total objective at c, then add the two mean errors at e using |b|≤1. Conditional on all counts the expected right side is bounded by C q_e Σ_f p_f/(m q_f). For f≠e, independence gives E q_e=p_e+1/m and E(p_f/q_f)≤1 by summing the binomial identity E[mp/(H+1)]=m(1−(1−p)^(m+1))/(m+1). For f=e the ratio cancels. Thus the bound in expectation is C'(p_e+1/m)/m.

For mp_e≥1 use the odd-root inequality from RO1342A and Jensen to get risk at most C''(m w_e)^(−1/k_e). For mp_e<1 the same order follows from loss ≤4 and w_e≤p_e/4. Since m≥n/(6M) when positive, minimizing these simultaneous bounds proves the upper claim. The estimator never uses the true maximizing pair. It assumes the inverse pulse as a POVM allowance, without an implementation certificate.

## CC1343C · PROVED · Rare populations and crossover

Consistency along any sequence is equivalent to n max_e w_e tending to infinity, since the set of orders is finite. For a fully coherent two-level superposition with excited population ε at level two and remaining mass at zero, the criterion is nε(1−ε)→∞. If an independent relative angle multiplies the coherence by its second Fourier coefficient in expectation, the weight is additionally multiplied by the squared modulus of that coefficient, provided pilots have the same law.

For a distinct test take levels 0,1,2 and p=n^(−3/4). Put mass p in the equal coherent superposition of zero and two and the rest in level one, as a mixture. Compare to a density with populations 1/2 each on zero and two and off-diagonal p/2. Both are positive, have mean excitation one and the same off-diagonal. The first has n w=n^(1/4)/4 and is consistent. The second has n w=n^(−1/2)/4 and is inconsistent. Conditioning the readout on a rare occupied sector reduces its variance. The [check](checks/local.py) tests these identities and auxiliary binomial bounds on finite grids only.

With orders one and three present the better risk term switches at n w₁=(n w₃)^(1/3) before clipping, where each weight is the largest for that order. This is a comparison of rate expressions, not an exact finite-risk transition.

## CC1343D · NO-GO · Missing orientation calibration

If only unknown signals are supplied and σ ranges over a class closed under quarter-turn conjugation, changing c to −c and rotating σ by π/2 gives exactly the same twirled experiment by changing integration variable. All weights are unchanged. Endpoint averaging forces minimax risk one even at fixed positive coherence. Reference-only copies independently twirled cannot break the ambiguity because they disclose only D. Known oriented pilots or equivalent information are essential in this class.

## OPEN

Constants are not uniform in growing bandwidth. Fixed pilot fractions suffice but may waste trials. Determine the sharp pilot requirement when high-order correlations recover magnitude without orientation, and test reference drift across preparation types. No hardware or nonclassicality claim. All gates remain open.
