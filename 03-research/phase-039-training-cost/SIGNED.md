# Subtracting a reference density before clipping

## Record check

13 December 2026. See the [pre-calculation decision and design](DESIGN.md), [prior comparisons](bibliography/README.md), [register](../../05-meta-and-planning/ROUTES-INDEX.md) through 039-105 and [original brief](../../01-context/RESEARCH-BRIEF.md). The sources and earlier unsuccessful comparisons are listed in the decision. Reopen 039-100 to 039-102 by a new directional average and a different positive decoder. The schedule and comparison parameters were chosen after inspection. All three full laws and the fixed nine-word channel remain. The experimental risk concerns every state after training. No additional trusted preparations, independent readouts on the signal or additional messages are used. No priority claim.

## FDH1 · PROVED · A positive decoder with an additive correction

Keep the [FCL1 interpolant](LEARNING.md), the [038 table](../phase-038-common-accuracy/CERTIFICATE.md) and the signed inversion producing unit-mass conditional densities $r_j$. For energy take the probability density $w=W$ from [FCE2](ENVELOPE.md) in $y=\sqrt u$. For each Fourier law take
$$
 w=v D v^\dagger/3,\qquad D=\mathrm{diag}(.2,1.4,1.4)
$$
on $ds/(2\pi)$, with v the row of three physical amplitudes in [FCE4](ENVELOPE.md). Each component has integrated squared modulus one. Both r and its corrections vanish where w vanishes. For each axis and word choose $\lambda_j\ge0$ such that
$$
 q_j=(r_j-\lambda_j w)_+,\qquad \int q_j=1 .
$$
The mass is Lipschitz in the shift, starts at least at one and tends to zero by domination by $(r_j)_+$. It decreases strictly while positive by integrating on the surviving positive set. Thus the root exists uniquely. Retain the FCL1 fallback on singular interpolation, positive momentum relabeling and independent conditional coupling. As in the previous construction the exact continuous decoder assumes ideal probability arithmetic.

Write $b_j=(r_j-\lambda_j w)_-$. Then $q_j-r_j=b_j-\lambda_j w$ and $\int b_j=\lambda_j$. If for some $L$ one has $\int(r_j-Lw)_-\le L$, the mass at L is at most one, so $\lambda_j\le L$ and $\lambda_j\le\int(r_j-Lw)_-$ by monotonicity.

For a state $\rho$ let $\xi=(M-\widehat M)(\rho)$ as in [FCU1](CONCENTRATION.md), $g=(r^0)^t\xi$ and $\Lambda=\sum_j M_j(\rho)\lambda_j$. The nominal term g has integral zero. On the frequency events with tolerances $d,\eta$, the same decomposition gives
$$
 \mathrm{TV}\le 2d\eta(.624)+\Lambda/2+\tfrac12\int|g-\Lambda w| .
$$
Indeed the middle transfer term still uses the signed diameter of r, while the nonnegative sum of the $b_j$ weighted by the true probabilities has integral $\Lambda$. This isolates a known shape for the negative correction.

## FDH2 · NUMERICAL · Bounds on the removed mass

Use [FCW1](PAIRED.md) and [FCE1](ENVELOPE.md) with $m=360000000$, $d=.000194$, $\eta=.00972$, and label limits in millionths
$$
 (9050,9720,9720,9400,9400,9400,9720,9720,9000).
$$
The states and factors $\gamma_i$ are unchanged. Use $L=.000030$ in FDH1. The [checker](checks/signed.py) verifies the printed operator diameter below 12.753 by principal minors, so the physical diameter is below 12.754 by the [JXA2](../phase-038-common-accuracy/CERTIFICATE.md) transfer. For Fourier laws the weight w is at most 1.407 times the mixed law since $G\preceq1.005I$. The checker verifies
$$
 \frac{3(12.754)\eta}{1-2\eta}+10^{-6}+\frac{1.407L}{.08}<.38 .
$$
Consequently the JXA2 lower envelope still applies to $r_j-Lw$. Take the [FCW2](PAIRED.md) Fourier interior vectors n in units of $10^{-12}$ and exterior allowances .01 and .43 in units of $10^{-6}$. Every resulting label charge is below L. By JXA5 the true weighted sum is below $5\cdot10^{-6}$ on each axis, using $3.663247+.43$ in millionths on X.

For energy use FCW2's 32768-panel rule with the updated guards, adding exactly $L/.08=.000375$ to the interpolation loss inside the positive part. The subtraction is constant after removing the common envelope. The largest rounded row factor $\eta_j/(1-2\eta)$ remains below .01, so the same .000025 and .001 allowances suffice. All label charges are below L. The state-weighted bound, checked by the JXA3 packet test including the response transfer, is below $11.6\cdot10^{-6}$. Thus the stated label and weighted bounds apply to $\lambda_j$ and $\Lambda$.

**Correction, 13 December 2026.** The first summaries of FDH2 in route 039-126 and the ledger extended the .000005 bound to every axis. That statement is withdrawn. The energy bound is .0000116 as used in the proof, the certificate and the original risk calculation. The two summaries were corrected.

## FDH3 · PROVED · Common quadratic errors and clipping allowances

For each law let H denote the nominal label Gram, as specified below. Write $J=\sqrt{\xi^t H\xi}$. Up to the same $10^{-11}$ ordinary TV coefficient allowance,
$$
 \tfrac12\int|g-\Lambda w|\le\sqrt{J^2+\alpha\Lambda^2/4},
 \qquad \alpha=2 \text{ on E},\quad \alpha=1 \text{ on T and X}.
$$
For either Fourier law use Cauchy–Schwarz with w. The cross term vanishes since $\int g=0$. The squared integral term $\tfrac14\int g^2/w$ is controlled by [FCE4](ENVELOPE.md) with the same Fourier Gram. To be precise, the true g has zero mass before transfer. Bound its weighted norm by the printed-coefficient norm plus the coefficient error. For a matrix error $\Delta$ of Frobenius norm at most $3\cdot10^{-10}\|\xi\|_1$, the weighted half-norm error is at most
$$
 .04\sqrt{3\int |v\Delta v^\dagger|^2/(vDv^\dagger)}
 \le .04\sqrt{45}(3\cdot10^{-10})(2d)<10^{-11}.
$$
This uses $D\succeq.2I$ and $\int vv^\dagger=3$. The common $P/3$ cancels, and adding the fixed squared correction preserves the Lipschitz estimate.

On E let $L_E$ be the six centered trigonometric features in [QM2](../phase-032-three-packets/MARGINALS.md). Let B denote the FCE3 shell matrix and C the enlarged covariance from [FCV2](DIRECTIONS.md). For a measurable $|s|\le1$, put $b=\int w L_E s$, $t=\int w s$. By FCE3, $|b^tz|\le\sqrt{z^tBz}$ for every real z. By centering and Cauchy–Schwarz,
$$
 |b^tz|=\left|\int w(L_E^tz)(s-t)\right|\le\sqrt{(1-t^2)z^tCz}.
$$
For all z and scalars h apply the second inequality with $2h t$ added, then Cauchy–Schwarz in two dimensions. Averaging with the first inequality gives
$$
 |b^tz+h t|\le\tfrac12\left(\sqrt{z^tBz}+\sqrt{z^tCz+4h^2}\right)
 \le\sqrt{z^t(B+C)z/2+2h^2}.
$$
Take $z=.04\sum_j\xi_j z_j$ in FCL4 notation and $h=-\Lambda/2$, maximizing over s. Thus replace B by $(B+C)/2$ before taking the E Gram. The centered coefficient error costs below $10^{-11}$ since both matrix norms are below 2.15 and the error in z is below $.04(3\cdot10^{-10})(2d)$. All label Grams receive the FCU4 rounding allowance.

Now express errors in millionths. Let $x=10^6\Lambda$, $D_0=50-10^6(2d\eta(.624))-.01>47$. For $\beta=.58$ on E and $.52$ on T and X, one has
$$
 x/2+\sqrt{(D_0-\beta x)^2+\alpha x^2/4}\le D_0
$$
throughout the corresponding ranges $0\le x\le11.6$ or $0\le x\le5$. Indeed $(2\beta-1)47>(\beta^2+(\alpha-1)/4)\max x$ by the checker, and $D_0-x/2>0$. Therefore charge only $\beta n,\beta h$ in FCW2, with h now the exterior charge. Its .01 allowance covers both coefficient transfer and the interpolation of the clipping operator. The scalar inequality uses the exact weighted charge before interpolation. The code checks the new $R_E$ and the common Fourier lower matrix $R_*$ by the [FCE5](ENVELOPE.md) orders. Thus it suffices that the two directional feature errors stay strictly below the corresponding state-dependent residuals.

## FDH4 · PROVED · A signed test of the original state maximum

Apply [FCW3](PAIRED.md) separately to $(H_E,R_E)$ and $(H_*,R_*)$. With the notation there, take
$$
 T=R^{-1},\quad Z(X)=Y(T^{1/2}XT^{1/2}),\quad B_0=\sup_{\sigma\text{ state}}\|Z(\sigma)\|.
$$
As before, it suffices to have $B_0<10^{-6}\sqrt m$. The following change concerns only the proof. For Haar-uniform pure $\sigma$ test $Z(\sigma-a I)$ with $a=.035$. The input to Z in this average can have negative eigenvalues. The physical preparations and criterion are unchanged.

Condition on the empirical data and assume $B_0>0$. Project $Z/B_0$ onto the maximizing output as in [FCV3](DIRECTIONS.md). The resulting Hermitian functional has eigenvalues $1,\lambda_2,\lambda_3$ in $[-1,1]$. Put $b=(\lambda_2+\lambda_3)/2$. The same conditional Jensen step gives for $k=10$
$$
 \mathbb E_\sigma\|Z(\sigma-aI)\|^{2k}\ge B_0^{2k} J(b),
 \quad J(b)=2\int_0^1 t[1-a(1+2b)+(b-1)t]^{2k}dt .
$$
The identity shift contributes the trace of the functional. The convex polynomial J lies above its tangent at $b=-.27$. The smaller of the tangent values at the endpoints exceeds .0018648 by exact binomial integration. Use that smaller value instead of .0015 in FCW3. This also covers $B_0=0$.

## FDH5 · PROVED · Paired moments of the signed tests

Let $D=T^{1/2}\sigma T^{1/2}$, $\tau=\mathrm{tr}D$ and $F_i=(4P_i-I)/3$. The signed coefficients become
$$
 c_i(D-aT)=\mathrm{tr}(D U_i),\qquad U_i=F_i-a\,\mathrm{tr}(TF_i)R ,
$$
since $\mathrm{tr}(DR)=1$. Put $K\ge\sum_i\mathrm{tr}(TF_i)^2$. From the FCL1 identity, rank one of D and $\mathrm{tr}(DT)=\mathrm{tr}(\sigma T^2)\ge\tau^2$,
$$
 \sum_i c_i(D-aT)^2
 \le (1-8a/3)\tau^2+(2a/3)\tau\,\mathrm{tr}T+a^2K
 \le (u\tau+z)^2,
$$
where $u=1-4a/3$, $z=a\,\mathrm{tr}T/(3u)+48a^2K/(2u)$. The final inequality follows by expanding and using $35I<R<48I$, hence $48\tau\ge1$. Bound $u\tau+z$ from above by $l=\mathrm{tr}(D X)$ where X is $uI+zR$ rounded to ten decimals with $10^{-9}I$ added. This dominates the entry errors by absolute row sums. The verifier checks $u+48z+2\cdot10^{-9}<1$, so $l\le\tau$.

Use $w_i=c_i(D-aT)^2/l^2$. Their sum is at most one. For the FCW3 variance bound use $l^2\sum_i w_i v_i$ and for each summand use $l\|g\|/(.8\sqrt m)$ with g now the auxiliary Gaussian. No omitted weight is required in the paired Jensen sum. Indeed for $p=\sum_i w_i>0$ and integer $j\ge2$,
$$
 (\sum_i w_i v_i)^j\le p^{j-2}\sum_{i,h} w_i w_h ((v_i+v_h)/2)^j
 \le\sum_{i,h} w_i w_h ((v_i+v_h)/2)^j .
$$

For $j=1$ the factor is $1/p$. By FCL1 and the triangle inequality
$$
 \sqrt p\ l\ge\tau-a\|c(T)\|_2\ge\tau-a\,\mathrm{tr}T
 \ge (1-3a\cdot48/35)\tau .
$$
Hence $p>1/2$ and the checker doubles the paired term for $j=1$. This correction also ensures that one can use the same pair moments at every order.

In the resulting FCW3 bound replace the integrated weights by
$$
 h_{ih}=\mathbb E_\sigma l^{2k-4} c_i(D-aT)^2 c_h(D-aT)^2
 =\frac{8(2k-4)!}{(2k+2)!}
 [x^{2k-4}y^2 z^2]\frac{\det R}{\det(R-x X-y U_i-z U_h)} .
$$
This follows from the same complex Gaussian identity, including Hermitian arguments of either sign. The covariance traces, finite-summand powers, common Gram factors and radial moments are otherwise unchanged.

For the rational implementation let $\bar F_i$ be the FCW3 substitutes of operator error below $2\cdot10^{-11}$. For Hermitian A the identity
$$
 \mathrm{tr}(TA)=\frac{\det(R+A)-\det(R-A)-2\det A}{2\det R}
$$
is the coefficient of the linear term of the cubic determinant. Each $\mathrm{tr}(TF_i)$ has magnitude below $3/35$ and its substitution error is below $2\cdot10^{-12}$. Thus $10^{-10}$ added to the sum of the nine substituted squares suffices for K. Form $U_i$ using $\bar F_i$ and round its real coordinates to ten decimals. The operator error is below $2\cdot10^{-11}+48a(2\cdot10^{-12})+3\sqrt2(5\cdot10^{-11})<3\cdot10^{-10}$. Since each exact coefficient has magnitude at most $l\le\tau$, telescoping the fourth product costs less than $5\cdot10^{-9}\tau^4$. Add $5\cdot10^{-9}/35^{2k}$ to each determinant coefficient after the factorial conversion and round up as in FCW3.

## FDH6 · NUMERICAL · Check, controls and budget

Run `python3 -I -S -B -W error checks/signed.py` from the phase directory. The [program](checks/signed.py) uses the pinned inputs and unchanged [C helper](checks/gridcheck.c) from FCE3. See the [receipt](experiments/signed.txt). The comparison uses the same training schedule, frequency guards, trace-shifted Haar analysis and Fourier Gram on both rules. For the old normalized positive part use the unshifted energy clipping calculation with the updated row guards, the original shell matrix alone and full clipping charges. In both runs use separate common Fourier residual witnesses, verified by positive principal minors.

| Rule | State | Dual | Energy | Both Fourier | Sum |
|---|---:|---:|---:|---:|---:|
| Normalize the positive part | 665601 | 3025272 | 21247741 | 54914646 | 79853260 |
| Subtract before clipping | 665601 | 3025272 | 13526695 | 27453279 | 44670847 |

Entries are upper bounds on failure probability in units of $10^{-9}$. The first comparison fails to certify the confidence target. It gives no lower bound on the actual failure rate. None of the four events needs to be independent of any other.

**CONDITIONAL FDH7.** Thus **3,240,000,000** calibration launches suffice for strict TV below .00005 uniformly under the original phase assumptions with probability above .955329. The nine blocks use 396, 288 and 396 million launches per phase factor in the FCL1 group order. The same number of reference attempts and the same 81 unsigned 32-bit counters suffice. At an assumed ten million independent pairs per second the count corresponds to 324 seconds before overhead. There is no rate, hardware or optimality claim.

### Search controls

After the prior decision, testing a trace adjustment alone on the previous schedule reduced the E and Fourier pilot charges to about .0078 and .0206. The suppression was limited by the full clipping allowance. This motivated the reference-density decoder. With a shifted covariance bound alone on energy and a coarse Fourier residual common lower matrix, a 350 million mean-count pilot still gave about .095 total. Varying the Fourier comparison scale from .97 to 1.03 in pilot runs gave the smallest tested charge at unity. This led to retaining the prior Fourier Gram witness. Tightening the printed operator-diameter test to 12.753 allowed a larger dual tolerance while retaining room for the subtraction, and interpolating the two energy norms narrowed its cost. At 360 million the tested half-orders 9 through 13 with trial tangent points favored 10 in the combined directional budget. These pilot comparisons were screens only. The initial signed pilots omitted the needed $1/p$ correction at $j=1$. The final certificate doubles that term and reruns both comparisons. The resulting displayed integer ceilings agree at the quoted precision. No failed comparison implies a lower bound on an admissible learner.
