# CLOSED · Direct equal-memory information loss
## Record check
[Screen](bibliography/). Reopen [1628 C](../phase-1628-passive-storage/FINAL-MEMO.md). The prior scales and numerical cases were chosen after bounding. Priority OPEN.

## SI1629A · PROVED · A weighted information identity
Keep [1627 A](../phase-1627-stored-quartets/FINAL-MEMO.md) with n=25000 independent four-slot trains. Both receivers can store all four slots, then discard quantum memory before the next train. Allow arbitrary classical feedback between trains. Use real orthonormal Frobenius coordinates on the Hermitian moment M. Let W multiply the three diagonal coordinates by one and the six off-diagonal coordinates by two. At the null M=0 define I as E||W S||² for the nine-component score S. The likelihood derivative exists by the exact linear four-slot state model, extended to the ambient space. For any unbiased estimator the score pairing with W is tr W=15 by spanning physical rays, as in 1626 A. Thus its null squared risk is at least 225/I. This choice of weight tests the actual squared loss.

First condition on vacuum and survival of all eight particles. All other survival sectors are uninformative and may be revealed for an upper bound. Write A_y,B_y for the complementary words of 1628 A, c(y) their unordered cell and p,q the ordered indices. For effect E_o define
    a_y=⟨A_y|E_o|A_y⟩, b_y=⟨B_y|E_o|B_y⟩,
    w_y=(a_y+b_y)/2, r_y=|⟨B_y|E_o|A_y⟩|/w_y.
Use zero for zero denominators. Let w_c sum the w_y in cell c, and P be 128 times the null probability of o. Then P≥Σ w_c and r_y≤1. All quantities in this paragraph depend on o. Within a cell the norm of the weighted probability gradient times 128 is bounded by √d_c Σ_{y in c} w_y r_y where
    d_c = 1/(m_p m_q) on the diagonal, 2/(m_p m_q) otherwise, m=(1,2,1).
Indeed a diagonal derivative takes the real part of the coherence divided by m_p. Off diagonal the orthonormal coordinate introduces 1/√2, while W supplies two. Distinct cells use orthogonal coordinates. Therefore the conditional one-train information I₁ satisfies
    G = 15−128 I₁ ≥ Σ_o Σ_y d_c w_y [1−(w_c/P) r_y²].
This follows by weighted Cauchy in each cell and Σ_y d_c=15 with Σ_o w_y=1. The ideal 1627 quadrature measurement attains equality with G=0, by identifying cells and using balanced word superpositions. This is independent of any assumption that passive records should reproduce that measurement.

## SI1629B · PROVED · Circuit obstruction for arbitrary records
Decode each outcome to a largest w_c. Set D_y=Σ_o w_y(1−r_y²) and E_y=Σ_{wrong cell} w_y. Then Σ_y D_y≤4G since min d_c=1/4. Also Σ_y E_y≤4G since Σ_c w_c²/P≤max_c w_c. At G=0 neighboring A words have disjoint outcome support and every A,B pair has identical outcome probabilities (r_y=1 forces equality). These are exactly the two properties used in [1628 B](../phase-1628-passive-storage/FINAL-MEMO.md). Thus no finite adaptive passive circuit attains the optimum: the first occupation test touching the right-hand rails would require both equal magnitudes and zero product on each such pair. This does not bound the adaptive supremum away from the optimum.

For a fixed passive interferometer with full terminal counting, including at most K−8 extra Slater electrons, the deficit is uniform. There are eight disjoint pairs of neighboring disk strings obtained by toggling one fixed bit. Pick one pair y,y' with D_y+D_y'+E_y+E_y'≤G. Let x_j,z_j be the two columns of this right-hand rail pair at output mode j. The sum over outcomes of |a_y−b_y| is at most 2√D_y since |a_y−b_y|≤2w_y√(1−r_y²). The summed absolute differences of output occupation means are therefore at most 2K√D_y. Subtract the corresponding equations for the neighbor. The left and ancillary contributions cancel and the right-hand difference doubles. Hence
    Σ_j ||x_j|²−|z_j|²| ≤ K(√D_y+√D_y') ≤ 2K√G.
The occupation matrix element between neighboring A words has modulus |x_j z_j| by a single orbital replacement. Splitting on correct decoding for y, the total overlap Σ_o √(a_y a_y') is at most √(2E_y)+√(2E_y')≤2√G. Thus Σ_j |x_j z_j|≤2K√G. The two normalized columns now give 2≤6K√G, or G≥1/(9K²). This holds after randomization, by revealing the seed. Classical postprocessing cannot increase I by conditional Jensen.

## SI1629C · PROVED · Thermal information and unbiased minimax risk
Use known equal power t and the [1625 C](../phase-1625-invariant-frame/FINAL-MEMO.md) occupied register with carrier 1024/T and ε=10^−13. Reveal its vacuum flag for the passive upper bound. Even conditioned on nonvacuum the whole input to any common channel is a product of train states. For a single train any measurement has information ≤15/128 by A at unit transmission. For the entire product, an arbitrary collective measurement need not obey that single-train bound additively. Instead the tracial source directional bound is n/128 by orthogonality, so the safe weighted trace uses tr(W²)=27. Hence
    I_pass ≤ P₀ = n[(15−1/(9K²))t⁸ + 27ε]/128.
The vacuum part uses conditional centering and B train by train. The nonvacuum bound allows any cross-train noise correlations.

For joint readout independently randomize each incident rail phase, undoing it at the corresponding output as in 1625 C. Conditioned on a resulting noise occupation word, the only variable matrix elements in the accepted sector are the same four-slot complements with coefficient t⁸/256 as in vacuum. Indeed each changed word requires all four source operators per slot, and independent diagonal noise cannot create a complementary coherence from a diagonal word. The signed 1627 report cancels the diagonal part including false counts. Its mean remains M conditional on every noise word. The raw per-train squared norm is bounded by 32768/t^16 by the cell weights of 1627 A. Therefore averaging these reports is unbiased with worst risk
    U = (1920/t⁸+32768 ε/t^16)/n
as an upper bound, since conditional means agree and conditional trains are independent. Thus I_joint≥225/U. Whenever 225/P₀>U this gives a strict unbiased minimax separation under equal storage.

## SI1629D · PROVED · A common prior allowing arbitrary bias
Here is a separate local consequence. Use the twelve points z=0,(0,1) and (1,r exp(2πij/5)) for r=1/2,1 and j=0,…,4. Their moments span by the interpolation of 1628 A. More explicitly any unit Frobenius functional bounded by b in absolute value on these points has both pure diagonal coefficients bounded by b, the middle by 3b/2 using the circle average, and every off-diagonal coordinate by 8b by Fourier extraction and the two-radius inverse (the Frobenius factors only help). Thus the maximum absolute response is ≥1/64 for every unit functional. The uniform barycenter of the twelve moments is at least 1/(12·64) below each directional maximum because zero is included. By separation the ball of that radius lies inside the convex hull about the barycenter.

Let a=10^−28 and h=10^−34. Put M₀ equal to a times that barycenter, and use M=M₀+hX where X has independent uniforms on [−√W_jj,√W_jj]. Then ||X||≤√15<4, E XXᵀ=W/3 and all draws are feasible by the scaled ball. Realize each by a mixture of these points, redrawn independently per train conditional on M (for instance triangulate the finite hull). This is one common continuous prior for both receivers.

Let L be the entire likelihood relative to null. The normalized tracial single-train input is identity plus a linear operator in M of norm ≤||M||_F by the disjoint two-word blocks. Hence ||S||≤n, and in the product expansion
    |L−1−⟨S,M⟩| ≤ 2[n·4(a+h)]².

This holds after any common channel by positive effects. Thus |E_X L−1|≤e=10^−20 and ||(3/h) E_X X L−W S||≤d=10^−10, since the remainder is multiplied by at most 12/h. The Bayes reduction from prior squared risk is the squared displacement of the posterior mean averaged over data. Dividing by h⁴/9 gives exactly the null expectation of ||(3/h) E_X X L||²/(E_X L). Consequently the normalized joint improvement minus the best possible passive improvement is at least
    (225/U−4nd)/(1+e) − (P₀+4nd+d²)/(1−e)
by ||W S||≤2n. This compares unrestricted estimators for the same prior, including biased and nonlinear rules. It is a small-neighborhood existence result. The scale h⁴/9 makes the absolute Bayes separation negligible. It is not an unrestricted worst-risk comparison.

## SI1629E · NUMERICAL
See [exact output](experiments/local.txt). The clock, calibration and ideal storage assumptions of 1627 remain. Next test whether the adaptive gap can be made quantitative with no depth bound. All gates OPEN.

At t=.95 and K=8 the weighted information difference exceeds .22495 and the unbiased worst-risk difference exceeds .0000134. At K=108 the latter still exceeds .000000073. Both normalized Bayes gaps are positive. The .11 Bayes bounds are inconclusive.
