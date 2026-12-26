# A coherent analysis state and a directional error bound

## Record check

13 December 2026. Continue 039 after routes through 039-61. See [the design](DESIGN.md) for the prior decision and [the search record](bibliography/) for the relevant tests. Read [FCH1–5](PACKING.md), [FCO1–2](OVERLAP.md), [the raw tilt](LOWER.md) and [prior attempts](../../05-meta-and-planning/ROUTES-INDEX.md). Reviewed the rules, status, plan, ledger, local and phase bibliography searches, QN1, FCO1–2 and FCH1–5. Local terms included packing, statistical distance, common center, affine tilts and adaptive testing. Reopen 039-50–52 with a nondiagonal state, direct normalization retaining the squared first moment, and a separate calculation for the tilt in the response contrast. All constants and the changed masks followed inspection. This uses the same stationary raw ball and learner quantifiers. The state used in the proof imposes no additional preparation or restriction on calibration. No new priority claim.

## FCN1 · PROVED · Separation at smaller radius

Use the FCH2 isometries with $s=.000053$, $t=.0001965$, $u=.3958$. An upper bound on the total variation drift is $2s+2t=.000499$. With the FCH3 notation choose
$$
 B_n=M^*(h_n^2),\quad C_n=M^*h_n,\quad Y_n=F(h_n)/u .
$$
Here $Y_n^\dagger Y_n=(B_n-C_n^2)/u^2$. The numerical checks below ensure contraction on the two axes and all tested directions. The seven devices share one positive normalizer W. Only the division of $F(h_n)$ by u is scalar. The shared operator $W=(I+s(Y_1^\dagger Y_1+Y_2^\dagger Y_2))^{1/2}$ need not be scalar.

For any two devices let n be the unit direction of their difference, oriented up to sign as a multiple of 30 degrees in $[0,180)$. Use the corresponding spectral mask A. Write $Q=M^*d$ for the nominal event of a supposedly common good rule with $D=\mathrm{diag}(d)$, $0\le d\le1$. Write $A_0=.08 A+.92\mathrm{tr}(A)I/3$, $e=.00005$, $\tau=.00055$. We have $\|Q-A_0\|\le\tau$. Subtracting the two physical errors after conjugation by W, then taking expectation in the state $\rho$ defined below, gives
$$
  2t |\Re\mathrm{tr}(\rho V^\dagger D F(h_n))|\le e(1+2s)u . \tag{1}
$$
This uses spacing at least $2t$, the sign orientation and $\|W\|^2\le1+2s$.

For a sharper lower estimate on $\mathrm{tr}(H_n Q)$, choose either endpoint with tilt $\theta=0$ or $2t$ along m. Write $Q_0,Q_\theta$ for the physical center and endpoint effects. Then
$$
 W(Q_\theta-Q_0)W=\theta (V^\dagger D Y_m+Y_m^\dagger D V).
$$
The scalar $1/2$ can be subtracted from D since $V^\dagger Y_m=0$. Let $p=M(\rho), q_n=M(H_n)$, with $\|q_n-ph_n\|_1\le\epsilon=10^{-7}$. The verified bounds $\|B_j\|\le.398^2$ and $|h_j|\le7$ give
$$
 \sum_i|q_{n,i} h_{m,i}|\le .398^2+7\epsilon
$$
by Cauchy–Schwarz. Also $\|H_n\|_1\le2.06$, $\|C_m\|\le.08$ and $\|Q-I/2\|\le.041$. Since
$$
 V^\dagger D F(h_m)= M^*((d-1/2)h_m)-(Q-I/2)C_m ,
$$
the absolute pairing of the conjugated tilt difference with $H_n$ is bounded by
$$
 T=\frac{2t}{u}\big(.398^2+7\epsilon+2(2.06)(.041)(.08)\big)<.000170703 .
$$
The same bound covers the zero endpoint. For the common quadratic terms,
$$
 W(Q_0-I/2)W= Q-I/2+s\sum_{j=1}^2 Y_j^\dagger(D-I/2)Y_j .
$$
The last sum including s has norm at most s. The verified bound $\|A_0-I/2\|\le.04$ gives
$\|W(A_0-I/2)W-(A_0-I/2)\|\le.04(2s)$
by factoring the difference and using $W\succeq I$. The endpoint error costs $e(1+2s)$. Thus
$$
 \mathrm{tr}(H_nQ)\ge .08\mathrm{tr}(H_n A)-2.06\,[e(1+2s)+1.08s]-T .
$$

## FCN2 · NUMERICAL · Moment and mask checks

Let U be the physical packet map with Gram G. Set $\rho=U D_* U^\dagger/\mathrm{tr}(D_*G)$. In the order f,T,X the diagonal of $D_*$ is $(.9134653,.0051619,.0812338)$ and its upper triangle fT,fX,TX is
$$
 (.0242742+.0634338i,\quad -.0016775+.0465193i,\quad .0026639-.0014329i).
$$
The pivots are positive. The true trace is above one and below 1.00001 by the printed overlap check with the $10^{-10}$ Gram allowance of FCH4. For the two QN1 perturbations take
$$
 10^{-4}\begin{pmatrix}
64&79&-87&26&831&-613&10000&-1\\
-34&-123&-72&62&611&805&-1&10000
\end{pmatrix}.
$$
The program forms both h columns by dividing the computed contrasts by the computed $p_i$ and rounding to ten decimals. The coefficient vector for unnormalized p is the printed trace followed by the lower-triangle QN1 entries, including both non-f diagonal entries in their QN1 positions. Its one-norm is below 1.26, and all computed probabilities are positive. Normalizing with the true trace in place of the printed one changes the response by less than $10^{-10}$ in one-norm since only the nonconstant coefficients change and their one-norm is below .26. By ALT2 each column changes by less than $2.3\cdot10^{-9}$ in one-norm. The two-score row norms are below seven and the tested H coordinate norms below two. Thus the error is below $(7(1.26)+2)(2.3\cdot10^{-9})+7\cdot10^{-10}+2\cdot10^{-10}<10^{-7}$. For each $H_n$ the QN1 Hermitian coefficient matrix in packet coordinates is strictly between $\pm(1.03/1.005-10^{-6})I$ using the printed overlaps and angles. The margin covers both replacements by FCH4. The true operator norm is below 1.03 by the Gram bound, and tracelessness gives trace norm below 2.06.

Use the five moment columns of FCH4, with their packet coordinates rounded to 12 decimals before the angular combination. The extra error is below $3\cdot10^{-12}$, covered by the same $2\cdot10^{-6}$ absolute complex entry allowance. Denote packet matrices by tildes. In these coordinates $\widetilde{C_n^2}=\widetilde C_nG^{-1}\widetilde C_n\succeq\widetilde C_n^2/1.005$. The verifier checks positive pivots with $2\cdot10^{-5}I$ to spare in each of
$$
 .398^2 G-\widetilde B_n,\quad .08G\pm\widetilde C_n,\quad
 u^2G-\widetilde B_n+\widetilde C_n^2/1.005 .
$$
Entry errors give at most $6\cdot10^{-6}$ in norm per moment matrix. The square contributes less than $2\cdot10^{-6}$ additionally by the checked .08 bound and Gram estimate. This verifies the stated inequalities and contraction.

The FCH4 mask selection and midpoint bounds give $\mathrm{tr}(H_n A)>.6376$, $|c-1/2|<.002$ and limits .021,.021,.32 on the absolute off-diagonal entries of $\widetilde{A-cI}$. Its diagonal vanishes. The same integration allowance suffices for c since the envelope alone has a smaller second derivative. Row sums and the inverse Gram floor give $\|A-cI\|<.35$. Also $|\mathrm{tr}(A)/3-c|\le.005/.995<.0051$ by taking the trace against $G^{-1}-I$ on the positive packet matrix of A. Therefore $\|A_0-I/2\|<.04$ and $\|Q-I/2\|<.041$. For either $L=C_n$ or $L=A-cI$, if the Euclidean norms of packet columns of $\widetilde L$ are bounded by $r_i$ then
$$
 \mathrm{tr}(\rho L^2)\le\sum_{ij}|(D_*)_{ij}|r_ir_j/.995
$$
by the inverse Gram bound and normalization above one. Use $(.0007,.079,.079)$ and $(.03,.321,.321)$ respectively, with direct verification of the first and the stated off-diagonal bounds for the second. This gives the two state estimates above.

From the phase directory use `python3 -I -S -B -W error checks/coherent.py`. The [checker](checks/coherent.py) verifies the digests of packing.py, table.py and spectra.py before loading their arithmetic. See [the output](experiments/coherent.txt). No stochastic simulation enters the certificate.

## FCN3 · CONDITIONAL · Necessary calibration budget

Use the last state Cauchy–Schwarz step of FCH3, with $c=\langle f,Af\rangle$, $\sqrt{\mathrm{tr}(\rho C_n^2)}\le.025$ and $\sqrt{\mathrm{tr}(\rho (A-cI)^2)}\le.116$. Explicitly the first term $\mathrm{tr}(\rho M^*(d h_n))$ differs from $\mathrm{tr}(H_nQ)$ by at most $\epsilon$, and $|\mathrm{tr}(\rho C_n)|\le\epsilon$ since $H_n$ is traceless. Subtracting $.08c+.92\mathrm{tr}(A)/3$ inside the product with Q costs at most another $\epsilon$. Hence
$$
 \Re\mathrm{tr}(\rho V^\dagger D F(h_n))
 \ge .08(.6376)-2.06[e(1+2s)+1.08s]-T-2\epsilon-.025(.08(.116)+\tau)
 >.0503704 .
$$
This contradicts (1) on every pair. For $N=26,000,000$, FCH1 with $c_{\mathrm{smooth}}=.0185$, $y=.753$ gives weighted overlap above .04141512 against a required upper bound below .04124226 from FCH2 for six neighbors. Thus **at least 26,000,001 launches** are necessary even with adaptive probes and raw training access. The masks use only the spectral law. This is conditional on the same full fault ball as FCH5.

## Trials and limitations

Radial clipping of the two linear score columns charged at half the absolute residual mass barely changed an exploratory ratio, around .12605 both without clipping and at cap four. At cap 1.2 it fell to about .12315. These comparisons ignored the final positivity transfer and were used only to select the route. An analysis mixture dominated by the T packet produced a contrast scale around .868 for the TX pair, too large for an independent full-length center-to-outer comparison at the same radius. The unused-direction and adaptive allocation suggestions remain unproved. No multiplication or addition of independent counts was used.

To select the state in binary64, start at diagonal $(.88,.06,.06)$, compute the eight-coordinate raw information J, choose the last two columns of its inverse each divided by its corresponding diagonal and recompute the average $C$ of the two squared-score moment matrices in packet coordinates. Replace D by $L D L^\dagger$ normalized to unit Gram trace, with $L=I+.08(C/\mathrm{tr}(CD)-G)$. After 450 iterations round the state and increase the T diagonal by .00001 to retain strict positivity. Round the two perturbations as displayed. This search has no optimality implication. Testing a .001 tolerance on the nominal mask mass first failed with the conservative second derivative allowance. The .002 tolerance used here suffices for the .04 target bound. The count supersedes the FCH5 universal count only. A smaller physical fault model and the fixed-table comparison are separate questions.
