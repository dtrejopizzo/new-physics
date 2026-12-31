# A dimension-free transfer for binary quantum decisions
## Record check
[Design](DESIGN.md), [search](bibliography/), [2004 A–C](../phase-2004-quantum-actions/LAW.md), [2003 C–D](../phase-2003-multiscale-decisions/LAW.md). Here the outgoing message is a classical bit. No dimension bound is placed on the incoming quantum system.

## BS2005A · PROVED · Model and theorem
Use n labels, a uniform public random seed independent of the label, and a partition per seed. The record consists of the seed and the block of the true label. In the game of 2004A allow arbitrary label-dependent side input entangled with a private referee, independent of the seed conditional on the label. A binary strategy assigns a self-adjoint contraction U to each record, with effects (I±U)/2. Even an instrument with discarded workspace gives these same conditional reference statistics by the defining adjoint identity. For label i the expected score is a constant plus a real linear functional of the conditional mean contraction. Its norm is at most 1/2 because the scores for U and −U both lie in [0,1]. This also covers hidden randomized label refinements by averaging. The seed must not be given to the verifier as extra payoff information. Only the bit is returned.

For L≥2 and q a power of two ≥32, we construct finite restrictions of common recovery error 1−1/q whose loss in every such game is at most 1/L+3/√q. All side dimensions can use the same table. The game may be chosen after the table is public.

## BS2005B · PROVED · Conditional contraction energy
Call a random partition balanced at size k if every block has k members and every distinct pair shares a block with probability (k−1)/(n−1). Write U_i for the conditional average decision given label i, U₀ for the uniform average of U_i and D_i=U_i−U₀. Then

    (1/n) Σ_i D_i² ≤ (1/k) I.

Indeed take a random record by selecting the seed and a uniform block B. Let U be its decision. For fixed vector ξ set x_i=D_i ξ. These sum to zero. The mean of the inner product between Uξ and the block average of x_i equals A=(1/n)Σ||x_i||² by conditioning on a uniform member. The expected squared norm of the block average is (n−k)A/[k(n−1)] by expanding the diagonal and off-diagonal terms using balance. Cauchy–Schwarz gives A≤||ξ||√(A/k), proving the operator inequality. The uniform distribution is an auxiliary calculation, not a restriction on the game prior.

## BS2005C · PROVED · Clipping without commutativity
Let A be any self-adjoint contraction, B=A+E random bounded self-adjoint with finite support and E_mean(E²)≤δ²I. For η>0 put c=1+η. Clip B spectrally to [−c,c], then divide by c to obtain a contraction W. We claim

    ||E_mean W−A|| ≤ η+δ+2δ(1+δ)/η.

For P=1_{(c,∞)}(B), integration of the derivative of exp(−tB)P exp(tA) gives
    P=∫₀^∞ exp(−tB)P E exp(tA) dt.
The product at infinity vanishes in norm by the spectral gap η. Applied to any unit ξ, the root mean square norm of Pξ is at most ∫₀^∞ exp(−ct)δ exp(t)dt=δ/η by the triangle inequality in the vector L² space. Apply the same argument to −B,−A. Thus for the union projection Q outside [−c,c], the root mean square norm of Qξ is ≤2δ/η. To bound the correction note that the absolute quadratic form of the clipping correction is at most ||Qξ|| ||Bξ||, by spectral calculus. The root mean square of ||Bξ|| is ≤1+δ. Consequently the correction in mean norm is ≤2δ(1+δ)/η. Using orthogonality instead gives √2 δ(1+δ)/η. We use the simpler bound 2δ(1+δ)/η below.
Finally ||E_mean E||≤δ by testing vectors, and rescaling contributes at most η since ||A||≤1. This proves the claim. In particular δ≤1/q and η=1/√q give error ≤6/√q. Directly clipping an operator sum as though it commuted with its conditional target would not justify this estimate.

## BS2005D · PROVED · Reverse comparison across scales
Take any other balanced partition experiment of size r. On observing its block C form B=U₀+Σ_{l∈C} D_l. Conditional on i this equals U_i plus E=Σ_{l∈C,l≠i} D_l. For every unit ξ,
    E_mean ||Eξ||² ≤ (r−1)²/(n−1) Σ_{l≠i} ||D_l ξ||² ≤ 2r²/k.
This uses only pair balance in the second experiment and B's energy estimate in the first. If 2r²/k≤q^(−2), the same spectral rule of C, independent of i, gives a strategy whose conditional means are within 6/√q of U_i simultaneously. Thus the k-block optimal value is at most the r-block optimal value plus 3/√q by A. This is a simulation of each binary decision, not of the complete record. All bounds are independent of Hilbert dimension.

## BS2005E · PROVED · Balanced partitions with controlled intersections
Set c_j=q^(4^j), f_j=c_j/q for j=1,...,L, and n=c_L^8. Identify labels with the finite field of size n, which exists since n is a power of two. At each scale independently choose one uniform permutation and form consecutive parent blocks of size c_j with children of size f_j. The public seed is a uniform scale and a uniform invertible affine map x↦ax+b of this field. Apply the map to all blocks at that scale. For each fixed scale both partitions are balanced over the affine seed since any ordered pair of distinct points maps uniformly onto ordered distinct pairs (solve uniquely for a,b). The readout forgets the child and reports the parent.

For distinct scales and any two fixed affine maps, a specified parent and child are independent uniform subsets over the initial table draw. Their sizes are ≤n^(1/8). As in 2003C the probability of intersection at least 20 is ≤n^(−15). There are at most (L n³)²≤n^7 pairs. Hence a table exists with all such intersections below 20. At the same scale even unrelated affine maps give overlap fraction at most f_j/c_j=1/q by size. Across scales 19/c_j≤1/q. Therefore no returned child contains more than fraction 1/q of any reported parent. Under uniform prior the true label is uniform within the reported parent. The membership game of 2003D gives the lower error 1−1/q, and choosing a random child at the reported seed gives exactly that worst distance and preserves the uniform barycenter. This construction uses only public permutations of classical labels.

## BS2005F · NO-GO · Uniform binary certification fails
For a fixed game let F_j,C_j denote the optimal fine and coarse values at scale j. They are optimized independently because the seed is public to the player. For j≥2 use D with k=f_j and r=c_{j−1}. Indeed 2r²/k=2q/r²≤q^(−2). So F_j≤C_{j−1}+3/√q. Summing the paired differences gives
    (1/L) Σ_j(F_j−C_j) ≤ (F₁−C_L)/L+3/√q ≤ 1/L+3/√q.
This proves A. Let both parameters grow. Even the supremum over all label-dependent quantum side inputs and binary decisions has no dimension-independent vanishing modulus for common recovery. Mixing each label with the faithful barycenter by a fraction ε>0 changes each optimal value by at most ε and the recovery error by at most 2ε by contraction. Thus faithfulness does not cure the failure. A coherent qubit output is not covered. The detecting game with larger quantum output from 2004C still applies to this finite table. No new electronic mechanism or single-copy uncertainty violation is claimed.

## BS2005G · NUMERICAL · Controls
[Exact checks](checks/control.py) test the balanced energy bound on a small noncommuting strategy and the scale arithmetic. [Output](experiments/control.txt) is not a numerical construction of the large table.
