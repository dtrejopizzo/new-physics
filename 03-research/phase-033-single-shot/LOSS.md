# When the label used for a lost report matters

## Record check

13 December 2026, extension after inspecting the limiting row. [Design](DESIGN.md), [routes through 032-27](../../05-meta-and-planning/ROUTES-INDEX.md), [QM1](../phase-032-three-packets/MARGINALS.md), [QN3](../phase-032-three-packets/NINE.md), [JR1](../phase-012-joint-register/DECODER.md), [SD1](DUAL.md) and [SVC1–3](CERTIFICATE.md). Searches in the record, context and web included common replacement, loss flag, output erasure, no-click assignments, postprocessing robustness, equal total variation, Doeblin coefficient and degradation. Compare the [fixed-parent search](bibliography/PRIORITY.md) and [unrestricted search](bibliography/FREE.md). The latter changes which measurement can be chosen. Here the added channel acts after measurement. See [Makur, preprint p. 19](../../00-references/positive-sampling/2007.07507v1.pdf) for the established classical minorization result. Searches did not exhaust citations or prior joint applications. No novelty claim.

## SL1 · PROVED · Same contraction, different available samples

Let p be the original nine-report law. Independently retain it with probability r, $0<r\le1$. Otherwise replace it by a draw from a fixed law q, hiding the occurrence of replacement. The observer sees nine labels. This models loss in a classical transmission line **after** LF4 counting. Rejection in that detector is still a genuine report. This experiment is distinct from changing the incoming electron, the reference detector or the transmission of the modes in Paper 02.

All such laws $p'=rp+(1-r)q$ contract every TV distance between two inputs by exactly r and change the worst inverse cost K to $K/r$. Inverting this affine map gives
$$
 D'_j=(D_j-(1-r)\sum_i q_iD_i)/r,\qquad
 c'_j(w)=(c_j(w)-(1-r)\sum_iq_i c_i(w))/r.
$$
Use SD1 on these rows. At $r=0$ every output law is constant. With q the reader's own law on $I/3$, $\sum q_iD_i=I/3$. Thus for either physical pair, whose C exceeds one, $\lambda'_* = r\lambda_*$. For general q, minimization of the worst cost is a convex minimization over the probability simplex with the above affine constraints. The optimum exists by compactness and boundedness. Finite grids converge by uniform continuity, using [ST3](TAILS.md) to evaluate the constraints for known inputs.

There is a sharp test for retaining the **entire** visibility despite replacement. At a maximizing target direction for row k with cost C, the decoded conditional density for k vanishes. If all other rows have strictly smaller cost there, the only possible replacement with $r<1$ preserving the optimum is $q=e_k$. Indeed the displayed formula at that direction otherwise strictly increases the cost. The argument also works at a limiting direction by continuity. For this unique candidate the precise condition is
$$
 1-r\le \inf_{A,j}\operatorname*{ess\,inf}_{y:c_k(A,y)<C}
 \frac{C-c_j(A,y)}{C-c_k(A,y)}.
$$
Where the denominator vanishes the inequality is automatic. This follows by clearing the positive r in $c'_j\le C$. Equality is feasible. Equivalently, every conditional marginal row must already contain the proposed shared multiple of the kth row. It is enough to couple the remaining rows by products. No shared choice of the target's unknown quantum state is involved.

## SL2 · NUMERICAL · The two tasks separate at 4/5

Use the exact nominal LF4 synthesis and the original nine reports. SVC1 identifies $k=7$ uniquely among reports, whether or not the maximizing direction is unique. In each case the unchanged seventh row gives the old lower bound on cost for replacement by 7. The following tests bound the rest.

- At $r=.83$ and $q=e_7$ every other cost is below 23.59 before the .000015 rounding allowance by positivity on all rays in [the check](checks/visibility.py). Both pairs retain their full nominal visibility. This remains possible at every higher retention by deliberate extra substitution or the SL1 ratio.
- At $r=.8$ and $q=e_7$, the **position and momentum** pair still retains full visibility. The time pair cannot, even after optimizing over every common q on the existing reports.
- At $r=.8$ with the mixed-state replacement, both visibilities are exactly 80 percent of their original values. Hence even complete knowledge of **all pairwise output total variations** on the span cannot predict the stochastic sampling limit. This counterexample concerns that statistic, not equivalence of entire statistical experiments.

**Certificate for position.** For $j\ne7$ take $H=3(5B_j-B_7)/4+22.50P$. For each of these rows the driver adds a trace-zero diagonal $(a,b,-a-b)$ and tests positive leading minors. This addition contributes zero on spectral rows of equal moduli. On the position interval $[-224,224]$ the unmodified H passes the same whole-block test as in SVC1 with 1081 leaves across the eight rows. For the tails the test is positivity after addition of $n\,\mathrm{diag}(-1.65^2,0,1)$ using $n=3,0,1,3,1,0,1,0$ in order. This gives a lower bound on the original form. Indeed $c(s)=a(s-32)$ for the amplitudes in ST1. The ST1 bounds at 224 give $L_h-U_l>7.065$, and at 192 give $U_h+U_l<8.54$. Thus
$$
 |c/a|\le (8.54/7.065)(224/192)^2<1.65
$$
throughout the tails. The enlargement from 64 was chosen to obtain this inequality. These tests certify costs below 23.500015, leaving row 7 decisive.

**Certificate for time.** With $q=e_7$ the fourth row at $s=23.5$ exceeds 23.95 before rounding. The [quadratic test](experiments/visibility.txt) gives a negative value below $-2.1\cdot10^{-7}$ against absolute error below $10^{-8}$. Tiny probability cannot remove this constraint. For every q put $t=1-q_7$. At the original maximizing direction the transformed seventh cost is at least
$$
 23.64383 + .25(23.64383-19.00001)t.
$$
At the fourth-row witness the cost is at least $23.949985-8.625t$ since $|c_i-c_7|\le3K<34.5$ by QF1 and QN3. For $t\ge.03$ use the former, for $t\le.03$ the latter. Together they force cost above 23.678. Conversely at $q=e_7$ the other eight rows have cost below 24.721 by the all-ray test with 24.72 in the code. Thus for the best common replacement restricted to the nine labels
$$
 1/24.721 < \lambda_{*,T}(.8) < 1/23.678.
$$
This does not solve for the best q at each retention. Margins concern the nominal model. A fresh calibration perturbation could change the limiting direction or remove a small separation.

## SL3 · PROVED · An extra erasure symbol

Allow a tenth output telling the recipient that an erasure occurred, and still demand a pair of samples on that trial. The observer knows the erasure but does not know which original symbol was lost. For positive retention the exact optimum is
$$
 \lambda_{\rm flag}=\min\left(\lambda_*,\frac{r}{\max_A \int\max_j c_j(A,y)\,d\mu_A(y)}\right),
$$
with the second term omitted at zero denominator. In fact the original unique conditional laws at the candidate visibility must have a common submeasure of mass $1-r$ separately for each target. This is necessary by pulling the new decoder through the erasure. It suffices by assigning that normalized submeasure to the erasure flag, then subtracting and renormalizing each retained row. Use independent coupling on every report including the flag. At $r=1$ omit the unused erasure law. The maximal common mass is the integral of the minimum density, $1-\lambda\int\max_j c_j\,d\mu_A$. This is the continuous form of [Doeblin minorization, Definition 5 and Lemma 6](../../00-references/positive-sampling/2007.07507v1.pdf). Each cost has mean zero, so the denominator is nonnegative.

**NUMERICAL SL4.** At $r=.8$ the extra symbol restores the full nominal time threshold as well. For the spectral coordinate use SL2's feasible rule for the slightly larger spatial visibility, adding replacement noise to lower it. For the temporal coordinate write $k_j=1-\lambda_*c_j$ as densities. By the .83 construction $\min_j k_j\ge .17k_7$ everywhere up to null sets. We exhibit more than .03 additional common mass.

On $|s|\le1$, $|a|>1.14$ by the endpoint value in ST2 and monotonicity of the cosine transform of the centered nonnegative envelope on this interval. Also $|b|\le \pi/((2\pi-1)^2-\pi^2/4)<.124$. The phase derivative for c has one sign, monotone magnitude above 10. Integration by parts costs at most $2/10+1/10$ from the envelope variation and the reciprocal derivative variation. Hence $|b/a|<.112$, $|c/a|<.27$. In the printed lower-entry convention bound the nondiagonal and last two diagonal contributions after division by $|a|^2$ by
$$
 .112^2 |B_{11}|+.27^2|B_{22}|+
 2(.112|B_{10}|+.27|B_{20}|+.112\cdot.27|B_{21}|).
$$
Substitution of the nine [dual rows](experiments/visibility.txt) gives each $c_j<8$ and $c_7>-6$, allowing .000010 for SVC2a and using $wPw^\dagger/|a|^2>1/1.005$. Consequently $\min k_j>.66$ and $k_7<1.26$. The interval has mixed-state probability above $.13$ by $2(1.14)^2/(6\pi\cdot1.005)$. Hence the common mass exceeds $.17+.13(.66-.17\cdot1.26)>.20$. This result concerns **known independent downstream erasure** and the availability of an extra symbol. Replacing a missed electron by an observed flag without a physical herald is not justified.
