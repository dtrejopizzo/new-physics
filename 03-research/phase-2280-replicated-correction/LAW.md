# Replicated local residuals with an unknown denominator
## Record check
[Design](DESIGN.md), [screen](bibliography/), [MD2279](../phase-2279-multiscale-damping/LAW.md). The first control rejected the proposed 3/7 extension. See [failure and revised budget](ENDPOINT.md). No priority claim.

## RC2280A · CONDITIONAL · Experiment and target
Keep MD2279A with α=β=t, d in [0,1], measurable w in [1/2,1], signed Lipschitz doubled angle x with |x|≤1/4 and the three lengths 1/2,1,3/2. Only u on clicks and the assignment are observed, including all misses. Use the notation A=wq, B=Ap, C=A(3p²−q²), p=exp(−d/2)cos(x/2), q=exp(−d/2)sin(x/2). We estimate a continuous field in integrated squared loss. No oracle for d or for w is supplied.

## RC2280B · PROVED · Intermediate fit
First fix t≥1/2. Use a dyadic coarse grid J comparable to N^(1/9), h=1/J. Use nested dyadic square grids H comparable to h^(−5/3) and K comparable to h^(−k), k=max(5/3,1/t)≤2. Allocate a fixed equal share of attempts to every block below, discarding only integer rounding leftovers. All blocks are independent except for explicitly reused pilots.
Run the nine blocks in MD2279C with U=V=H. Call its estimate M₀, and its intermediate clipped pilot ratio P_i, extended to each fine K-cell i. For a given point s=|x|>4h in a coarse cell the sign is constant, |A|≥s/32, |A|≤2s and p≥1/2 throughout. Let A_i,B_i denote fine population means and R_i=B_i−P_i A_i. Use angle brackets for the uniform average over the L=(K/J)² fine cells. MD2279B gives H pilot variance O(h⁴). The clipped ratio argument there and oscillation of p on H cells give
    E R_i² ≤ const s² (h^(10t/3)+h⁴/s²) ≤ const s² h^(10/7).
The coarse pilot error from local p has second moment O(h^(6/7)) by the same argument. Conditional on pilots, M₀ has mean the coarse average of A(2P_i p−P_i²). Its expected conditional variance is O(h⁶): the coarse term costs O(J³/N), and the intermediate increment O(J² H h^(6/7)/N) by the transform norm. These bounds use no smoothness of w.
Add the target correction ⟨R_i²/A_i⟩ to this conditional mean. On each fine cell the corrected expression reduces to B_i²/A_i by expansion. Its difference from the true mean of A p² there is minus A_i times the variance of p weighted by |A|. Since K^(−t)=O(h), this leaves only O(s h²) absolute bias.

## RC2280C · PROVED · Reciprocal with a finite budget
Put δ=(7−3k)/2>0. A single fine block has covariance norm ≤const h^(2+2δ) by MD2279B. Obtain independent A blocks and take coordinatewise median D_i of 2r−1 such blocks. Choose integer r with rδ>2k+2. By Chebyshev the probability of an error above h^(1+δ/2) in one entry of one block is O(h^δ). A union over r-fold failures and K² entries gives probability O(h²) that any median violates this tolerance. Call simultaneous success G. This event uses only median blocks. Whenever a denominator has magnitude below h/100 use zero correction there. On G in the large-s cell this safeguard is inactive for sufficiently small h, |D_i| is comparable to s and |1−A_i/D_i|≤const h^(δ/2).
Choose integer m≥1 with mδ/2≥2. Use m−1 further independent fine A blocks Z_j and define
    T_i = D_i⁻¹ sum_{l=0}^{m−1} product_{j=1}^l (1−Z_ji/D_i).
Conditional on the medians its expectation equals (1−(1−A_i/D_i)^m)/A_i. Thus multiplying the conditional mean by R_i² costs O(s h²) bias relative to R_i²/A_i, since |R_i|≤const s. Two more independent pairs of fine A,B blocks give U_i and V_i, each a replicate of the residual B̂_i−P_i Â_i. Set
    M* = M₀ + ⟨U_i V_i T_i⟩.
The full count of blocks is 9+(2r−1)+(m−1)+4. The finite constants may diverge if one attempts to extend the argument toward 3/7. Every row gets floor(block budget/grid width) attempts. This is positive for large N.

## RC2280D · PROVED · Correlated cell errors
Condition on all pilots and successful medians in the large-s cell. Write τ²=const K³/N, increasing the constant to cover every residual covariance. In particular τ=O(h^(1+δ)). Inside each block different cells can be correlated. Independent centered vectors with covariance norms b_j have coordinatewise product covariance norm at most product b_j: the matrix is the compression of their tensor product covariance to the diagonal coordinate vectors. Therefore a weighted cell average of that product has variance ≤L⁻¹⟨weights²⟩ product b_j.
Expand U,V and the factors of each reciprocal term into conditional means and centered vectors. For the residuals these have means R_i and centered covariance norm ≤τ². Each reciprocal factor has bounded mean and centered covariance norm O(τ²/s²). The external D_i⁻¹ costs O(1/s). Terms with exactly one centered residual and no other noise cost variance O(τ²⟨R_i²/s²⟩/L). The same bound holds with one centered reciprocal factor alone because |R_i|/s is bounded. Every term with at least two centered factors costs O(τ⁴/(s²L)), using τ/s bounded. The fixed finite sum obeys the same orders by Cauchy-Schwarz. Taking pilot expectation, total correction variance about its conditional mean is at most a constant times
    (K J²/N) h^(10/7) + K⁴ J²/(N² h²).
The exponents in h are 7−k+10/7 and 14−4k, both ≥6 for k≤2. The median event is independent of intermediate pilots. Combining B–D gives E[1_G |M*−M|] = O(s h²+h³) with M the actual coarse average of A p².

## RC2280E · PROVED · Sharp range
Use the final MD2279C rule with this M*: sign of the measured coarse A times twice arctangent of the positive-part square root of 3 minus measured coarse C divided by M*, returning zero on zero denominator and clipping symmetrically at min(1/4,64(|measured coarse A|+h)). On s≤4h the cap alone gives O(h²) squared risk by the coarse variance. Otherwise |M|≥s/128. The probability of G failing or M* differing by more than half |M| is O(h²) by C–D and Markov. A wrong sign or clipping out the true angle costs probability O(h⁶/s²) by the coarse variance. On the remaining event the ratio error has expected absolute contribution O((s h²+h³)/s) since |C̄/M|≤3. The population transform returns a magnitude within √2h of s by averaging tan²(x/2) with weights |A|p². Positive-part square root is 1/2-Hölder and arctangent is Lipschitz, proving O(h²) integrated risk. The zero-damping adaptive converse [LC2277D](../phase-2277-length-calibration/LAW.md) with fixed width 1/2 gives Ω(N^(−2/9)). Thus the sharp regular order holds for every fixed t≥1/2. Together with MD2279G the threshold infimum lies in [1/3,1/2].

## RC2280F · NUMERICAL · Checks
[Exact controls](checks/control.py) verify rational variance exponents, replica choices and the finite product expectation identity. No simulated power or device budget.

## RC2280G · NO-GO · Squaring one block
At deterministic P_i and known A_i≠0, replacing independent U_i V_i by U_i² adds Var(U_i)/A_i to the expected correction. For a constant nonzero small angle, unit visibility and d=0, S is fair and both click and miss have positive probability for every Walsh row. Each B block inverse entry has positive variance. Independence of the A block keeps residual variance positive. This refutes exact debiasing by the single-square substitution. It does not rule out other reuse schemes.

## RC2280H · OPEN · Endpoint
For t=3/7, k=7/3 and the relative fine noise guarantee at s comparable to h no longer shrinks. A fixed number of Taylor replicas is not justified there. The exact threshold in [1/3,1/2] remains open. See [endpoint budget](ENDPOINT.md) for a weaker rate.

Update: [RC2280N](ADAPTIVE.md) strengthens the lower endpoint to 3/7.

Final update: [RC2280Z](INTERPOLATION.md) closes the threshold at 1/2.
