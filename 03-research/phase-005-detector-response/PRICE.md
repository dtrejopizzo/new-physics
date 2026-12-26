# Certified control costs of finite gate pairs

12 December 2026 · [Response design](DESIGN.md) · [Input arrays and score intervals](experiments/wide.txt) · [Pricing code](checks/price.py)

## Record check

Read the [goal](../../05-meta-and-planning/05-GOAL.md), [route register](../../05-meta-and-planning/ROUTES-INDEX.md), [status](../../05-meta-and-planning/02-STATUS.md), [context](../../01-context/RESEARCH-BRIEF.md), [phase 004 decision](../phase-004-global-modes/FINAL-MEMO.md), [passive realization](../phase-003-fermionic-readout/CAPTURE.md), [literature review](bibliography/MATH-REVIEW.md), [phase 005 design](DESIGN.md) and [witness calculations](checks/wide.py). The earlier bounded controls did not price time variation. This check uses the zero-Hamiltonian line hypothesis in the phase design. Only its stated response and complex drive convention are priced.

## Protocol before the first pricing run

Take all three accepted integer pairs from the 160-sine run and the first two sines as a comparator. Evaluate the direct and conjugate-reflected protocols on 1024 equal cells. Use integer intervals at scale $10^{55}$, dyadic half angles and an antiderivative table at $10^{35}$. Integrate cosine expansions of all three matrix densities built from the functions and their first two derivatives. Use both endpoint metrics to bound the weighted derivative, Jensen and an upper norm bound for the cubic term, and the cellwise Sobolev estimate for peaks. Require the same enclosing B interval to 19 fractional digits as the input record, positive denominators, nonnegative interval lower bounds for cell integrals, agreement with the independent log mass and positive lower C. No fitted values, random inputs or device data enter this calculation. Assess any failures before interpreting a threshold.

## PROVED · Exact reduction to integer input coordinates

Use the [capture identities DR1–DR3](CAPTURE.md). Let $h$ be the column of two raw functions, each built from its integer pairs divided by $10^9$ on $\sqrt 2\sin(n\pi s)$. The comparator uses just the first two normalized sines. Define
$$
 H_j(s)=\int_0^s h^{(j)}(t)h^{(j)}(t)^*\,dt,\qquad
 H=H_0,\qquad M=H(1),\qquad j=0,1,2 .
$$
After Gram–Schmidt the column of gate values is $Lh$ with $LML^*=I$. No particular choice of L enters the price. Indeed $L^*L=M^{-1}$ gives $B=\operatorname{tr}(M^{-1}H_1(1))$. The actual capture column is $R=\sqrt{\eta}\,\overline{Lh}$. For the direct orientation $D=\overline{L(M+4H)L^*}/5$. For reflected gates $\overline{(Lh)(1-s)}$, evaluate at reflected time $1-s$ to obtain $D=L(5M-4H(s))L^*/5$. Here $\eta=4/5$. These congruences give the following weights on the original coordinates,
$$
 K_{\mathrm d}(s)=4(M+4H(s))^{-1},\qquad
 K_{\mathrm r}(s)=4(5M-4H(s))^{-1}.
$$
For either orientation, the derivative signs and overall conjugation drop out of real quadratic forms. In the original integration coordinate write
$$
 a_j(s)=h^{(j)}(s)^*K(s)h^{(j)}(s).
$$
Then $a_0=w=|b|^2$, $a_1=|W^{-1}R'|^2$ and $C=\int a_1-\frac14\int a_0^3$ by DR2. Here $a_2$ controls a derivative in a **fixed** cell metric below. At reflected time the ideal word laws exchange preparation labels by [the phase 004 conjugation](../phase-004-global-modes/GLOBAL-THEOREM.md). Reverse the decision labels accordingly. The physical command must be synthesized again for the reflected gates. Merely playing a direct command in reverse need not realize the reflected gates.

## PROVED · Interval and peak estimates

On one cell $J$ of length $\ell=1/1024$, put $\Delta H_j=H_j(\sup J)-H_j(\inf J)$. Inversion reverses positive matrix order, as follows by congruence to the identity and diagonalization. The endpoint matrices $K_-$ and $K_+$ in increasing **matrix** order satisfy $K_-\preceq K(s)\preceq K_+$ throughout the cell. The larger endpoint is on the left for direct gates and on the right for the reflected calculation. Define
$$
 l_j=\operatorname{tr}(K_-\Delta H_j),\qquad
 u_j=\operatorname{tr}(K_+\Delta H_j).
$$
Positivity gives $l_j\le\int_J a_j\le u_j$. For a vector function $F$ on J,
$$
 \sup_J|F|\le \ell^{-1/2}\|F\|_{L^2(J)}
                    +\sqrt{\ell/3}\,\|F'\|_{L^2(J)} .
$$
In fact, at distance $x$ from the left endpoint, subtract the mean and integrate the derivative against the kernel $t/\ell$ for $t<x$ and $(t-\ell)/\ell$ for $t>x$ in local coordinates. The squared kernel norm $[x^3+(\ell-x)^3]/(3\ell^2)$ is at most $\ell/3$. Cauchy–Schwarz bounds both the mean and the difference. Apply the inequality to $K_+^{1/2} h^{(j)}$ with **constant** $K_+$ and set
$$
 A_j=\sqrt{u_j/\ell}+\sqrt{\ell u_{j+1}/3}\qquad (j=0,1).
$$
Then $\sqrt{a_j}\le A_j$. By Jensen for the convex cubic on the positive half-line and by $a_0\le A_0^2$,
$$
 l_0^3/\ell^2\le\int_J a_0^3\le A_0^4 u_0 .
$$
Thus subtracting the upper cubic bound divided by four from $l_1$, and the lower cubic bound divided by four from $u_1$, gives the two endpoints of a valid cell contribution to C. The cross term in DR2 vanishes **after summing** over the aperture. Individual contributions here need not enclose the local integral of $|b'|^2$.

DR2 also gives $|b|\le A_0$, $|b'|\le A_1+A_0^3/2$ and $|u|\le A_0+\theta(A_1+A_0^3/2)$ on this cell. Maximize each expression over cells. For the command peak, the code substitutes the upper endpoint for the maximum admissible $\theta$. This covers every smaller time constant. The bound allows finite jumps at the aperture edges under the stated drive model.

## Reproduction and arithmetic

Run from this phase directory in a clean Python environment.

~~~sh
python3 -I -S -B checks/price.py
~~~

Compare with [price.txt](experiments/price.txt). The script uses only integer arithmetic and the standard-library integer square root. It embeds the raw entries from [wide.txt](experiments/wide.txt) so it does not repeat pulse selection. Each outer product yields a constant plus cosines through order 320. For indices $m,n$ the difference and sum frequencies have coefficients with relative sign minus for $H_0,H_2$ and plus for $H_1$ by the product identities. Derivatives supply $(mn)^j\pi^{2j}$. The complex off-diagonal is stored as two real coordinates.

At $s=k/1024$ the primitive of frequency $r>0$ is $\sin(\pi r s)/(\pi r)$. Start with the cosines at zero and $\pi/2$, bisect by the positive half-angle square root in the first quadrant, and extend by symmetry. Each tabulated primitive is checked to within $10^{-35}$ of its stored value. The sum of absolute nonconstant coefficients propagates this error. The constant integrates to s, and all nonconstant terms vanish at the two outer endpoints. No quadrature rule or interpolation is used. Integers enclose $\pi$ by the 44-term alternating expansions of the two arctangents in Machin's identity. Logs use 310 terms of $2\operatorname{atanh}((n-1)/(n+1))$ with the remaining positive series bounded by the first omitted term times $1/(1-z^2)$ for argument z. Every division and root encloses both endpoints outward.

## NUMERICAL · Receiver prices

All four B checks matched the recorded enclosing intervals to 19 places. Cell masses enclosed $2\log5$ in both orientations. The table reports the C intervals rounded outward, plus sufficient pole frequencies rounded up for the reflected orientation. The strict-target intervals overlap between orientations. The other two target pairs show a strictly lower C after conjugate reflection.

| Gate pair by search penalty | B, rounded | Direct C | Reflected C | Sufficient reflected pole at 100 ps |
|---|---:|---:|---:|---:|
| First two sines | 49.348 | [89.770, 90.232] | [89.770, 90.232] | 17.106 GHz |
| Strict, $2\cdot10^{-5}$ | 541.322 | [1132.093, 1135.537] | [1131.779, 1135.366] | 60.678 GHz |
| Half, $4\cdot10^{-6}$ | 988.940 | [2210.786, 2217.543] | [2181.399, 2187.992] | 84.234 GHz |
| Extra margin, $10^{-6}$ | 1642.082 | [3783.564, 3797.331] | [3706.378, 3719.244] | 109.822 GHz |

**CONDITIONAL · Engineering interpretation.** At the phase command ceiling and $T=100$ ps, the exact admissible time constant of a fixed pair has upper limit $100\sqrt{(4-2\log 5)/C}$ ps. The indicated frequencies come from the **lower** endpoints of the time-constant intervals, with $f_{\rm 3dB}=500/(\pi\tau_{\rm ps})$ GHz. The step rise time is $\tau\log9$. The following separate bounds round the allowed time constants down and the dimensionless joint peak ceilings up.

| Reflected choice | Sufficient $\tau$ at most | Coupling peak at most | Command peak at most |
|---|---:|---:|---:|
| First two sines | 9.304 ps | 2.362 | 3.818 |
| Strict | 2.622 ps | 3.243 | 9.028 |
| Half | 1.889 ps | 3.542 | 12.404 |
| Extra margin | 1.449 ps | 3.857 | 14.384 |

The RMS command cap of 2 does not cap instantaneous magnitude at 2. Coupling magnitudes in physical units use $b/\sqrt T$. A voltage ceiling needs a measured conversion to complex coupling. The quoted frequencies suffice for these explicit gates under the one-pole model and the stated peak allowances. They give no universal necessity threshold, prove no price optimality over other gate pairs and establish no measured detector performance.
