# CLOSED · Conditional odds and fixed score readout
## Record check
[Coverage](bibliography/). Reopen 1467-4. DERIVED. Use the continuum collection, good load, disclosed pair, disk center, real scalar tangent and independent identical bath ports of 1467. The interval, dual branch and arbitrary rank extension are post-design. Measurements below are ideal charge-preserving projective measurements on four collected modes.

## FR1468A · PROVED · Conditional odds reduction
For m modes take any parameter-dependent mixture of N-particle determinants. In the occupied basis of each determinant let independent output probabilities be q=b+a on its plane and b otherwise, 0<b<q<1, as for isotropic mixing and loss. Set x=b(1−q)/a. In charge k a word hitting the plane h times has probability

    (1−q)^N (1−b)^(m−N) [b/(1−b)]^k (1+1/x)^h.

This follows by multiplying the four Bernoulli factors. The sum over words is independent of the plane. Thus after conditioning on charge the entire quantum family depends on bath and transmission only through x, even after undoing the basis change and mixing. At fixed a, replacing b by 1−a−b preserves every conditional family. For m=2N it reverses the distribution of total charge by complementing the Bernoulli probabilities and exchanging groups. It need not preserve unconditional information. For N=1,m=2 the conditional law is already nontrivial, whereas a completely isotropic input can erase all x dependence. The reduction makes no converse claim.

Here a=.4, b=.4p, x=.6p−.4p². Use p in [.496,.504] or [.996,1]. Pairing p with 1.5−p gives |x−.2|≤δ=.00081 on both intervals. The second interval is a channel statement, not a prediction for a symmetric equilibrium sea.

## FR1468B · PROVED · Nuisance separation
Measure charge then the spectral projections of the exact symmetric score L₀ at p=.5 in each block, fixed per public pair. At t=0 changing the sign of orbital zero fixes the density and its p derivative and reverses the t derivative. Uniqueness of the score by faithfulness therefore pairs eigenvalues ± with equal probabilities, equal p derivatives and opposite t derivatives for every p. The zero projection has zero t slope. Hence the classical Fisher cross term vanishes. Charge has mean 2q+2b=.8+1.6p so the nuisance information is positive. The efficient scalar information equals raw t information by projection off the nuisance score. This also holds one-sided at the endpoint by smooth extension of output probabilities. On n independent trials (mean charge−.8)/1.6 estimates p without bias with variance ≤1/(2.56n) by the four Bernoulli variance bounds. No preliminary setting selection is needed.

## FR1468C · PROVED · Uniform distance from passive effects
Use the two-particle block S at actual p and tangent D. By 1466 B the pre-phase block is

    a²(x² I+x H+R),

where H is the averaged lift of the occupied projector and R the averaged determinant projector. Take diagonal blocks under the orbital sign for S, off-diagonal for D. Hence S≥a²x² I≥.0063 I. For any Hermitian Y write ||Y||_S²=tr S Y². With J_S(Y)=(SY+YS)/2 the score error obeys

    ||L−L₀||_S² ≤ ||D−J_S(L₀)||_HS² / λmin(S)

by diagonalizing S. The right residual vanishes at x=.2. Its linear coefficient divided by a² is the off-diagonal part of H minus J applied to L₀ with weight the diagonal part of H+.4I. The quadratic coefficient divided by a² is −L₀.

[Exact check](checks/local.py) uses 1467 B's root approximants and residual method only at the center. The same entry errors below 10⁻¹¹ and score residual below 10⁻⁸ imply score proposal error below 10⁻⁶ in Hilbert-Schmidt norm by division by .0128. Each normalized eigenvector proposal has true residual below .000002. Separation above .06 isolates six lines. Each true separation g_i and absolute unit Pfaffian f_i is bounded below by the corresponding proposal minus .0001 by the projection estimate of 1467 B. The derivative proposal uses the averaged one-body matrix before lifting, with the same entry tolerance. Its norm below 1.35 implies true norm below 1.36 since ||H||≤2 and the score error is below 10⁻⁶. Also ||L₀||_HS<3 (the check bounds its proposal below 2). Thus

    ||L−L₀||_S ≤ a²δ(1.36+3δ)/√.0063 < .00225.

For any passive refinement with vectors v and weights w, the weighted residual norm at L₀ with arbitrary real scores y is the square root of Σw ||√S(L₀−y)v||². Its square is at least .0063 times the summed spectral variance. For each v this variance is ≥Σ_i g_i² h_i(1−h_i)/2 by counting each pair twice, h_i the spectral weights. Since 1−h_i≥f_i² by 1467 B and Σw h_i=1, the squared norm exceeds .0063·.0053 by the checked sum Σ g_i² f_i²/2. Its root exceeds .0057. Completeness makes the cost of replacing L₀ by L in this norm at most .00225. By 1466 A passive Fisher loss is therefore at least (.0057−.00225)². The fixed spectral measurement loses at most .00225² in this block by using the reference eigenvalues as candidate scores. Actual classical scores minimize residual by scalar least squares.

## FR1468D · PROVED · All charges and comparison
For one particle the unnormalized block is α(xI+Z), α=a(1−q)(1−b), with Z the averaged plane projector including modulation. For three particles use oriented hole coordinates, giving β(xI+I−Zᵀ), β=aqb. These follow by comparing a single occupied and unoccupied word, respectively a single missing occupied and unoccupied orbital. Removing each scalar prefactor leaves score residual −(x−.2)L₀. Each reference score has norm ≤1 in operator norm since the affine family is positive at t=±1, tested on each score eigenvector. Thus combined loss is at most

    (α+β)4δ²/.199 ≤ .18·4δ²/.199

by A's range and α+β=a(1−a−2ax). Zero and four are blind. Subtracting all fixed losses from the passive loss leaves more than 1/250000 Fisher information per shot, even granting passive counting the true p. This compares single-copy instruments, not collective processing. Local orthogonality alone does not give finite-shot separation. Next test whether the conditional reduction survives correlated or unequal bath ports, and quantify the resulting nuisance penalty before claiming hardware robustness.
