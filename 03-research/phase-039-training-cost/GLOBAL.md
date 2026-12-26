# Uniform score bounds for the original Fourier tests

## Record check

13 December 2026. Read [design](DESIGN.md), [routes through 039-218](../../05-meta-and-planning/ROUTES-INDEX.md), [context](../../01-context/), [score quantization and conditional normal approximation](bibliography/), [FGW2–5](WINDOWS.md), [FGR1–5](REGION.md), [FEP2](FRONTIER.md) and [FGT1–5](TIGHT.md). The missing condition in 039-209 is a bound at low information. Here the positive cubic majorant, continuation at the inflection point and coverage by three complex charts remove the lower cutoff. The fourth bound uses per-cell tangents with a common omission decision across vertices. These are separate estimates on the same original packet family and include all 8625 bright cells and rejection. All tuning followed inspection. No claim of priority.

## FGH1 · NUMERICAL · A signed third moment bound at every information level

At the same midpoint, for every bare preparation and every stochastic assignment with eight bright words and dedicated rejection, let $X$ be the word score, $u=\mathbb E X^2$ and $m_3=\mathbb E X^3$. Then
$$
 u+.015|m_3+.0418|<.95818 .
$$
There is no lower bound on u and no nominal signal requirement in this statement.

**Convex continuation.** Set $l=.015$, $c=1/(3l)=200/9$ and
$$
 \psi(t)=l(t+c)_+^3-ct-c^2/3 .
$$
This convex function equals $t^2+lt^3$ on $t\ge-c$ and extends its tangent at $-c$ to the left. It satisfies
$$
 t^2+lt^3\le\psi(t)\le t^2+l t_+^3
$$
because $t^2+ct+c^2/3$ is positive. For each $s=\pm1$ we bound $\mathbb E\psi(sX)$. The estimate for pure inputs then covers mixtures by Jensen, since the unflagged score is the conditional mean of the score with the preparation flag.

At each bright word use the tangent of $\psi(st)$ at $z=s\max(sX,-c)$. It is exact at X even for an extended value. Its payoff is the FGW5 tangent with $\lambda=sl$, $|z|\le73$, $sz\ge-c$. In particular the coefficient subtracted from the mass is nonnegative since $1+2slz\ge1/3$. Its magnitude is below 17100, and the slope coefficient has magnitude below 390. The FGR1 vertex argument applies with one common majorant for all such tangents. Write $P_{si}$ for the positive cubic majorant in FGR5, i.e. the matrix bounding $p(sg/p)_+^3$. On each bright cell use
$$
 B_i^{\rm new}=B_i^{\rm mid}+lP_{si}.
$$
Indeed the tangent at z, evaluated on a raw score, is bounded by $\psi$ there, so the two upper bounds for the square and positive cube give the claim. On rejection keep the FGW5 rule because $|X_R|<.2$.

**Charts and restrictions.** Scale a largest packet coefficient to one and interchange it with the first coefficient. Apply the same permutation to every matrix, conjugating reversed off-diagonal entries. This needs three copies of the real box $[-1,1]^4$, including ties. In the first chart the subboxes with both real components of the second packet amplitude bounded by $5/8$ lie in the original FGW5 box. The earlier computation on that box bounds every list of fitted bright scores in $[-3.5,3.5]$ even when $u<.955$. The high-information hypothesis was used only to enter the chart and limit the score range. On these lists $\psi$ equals the original cubic. Consequently only the alternative that at least one bright center has magnitude at least 3.5 needs testing on those subboxes. Continuation of a more distant center to the inflection point preserves this alternative. Every other box uses the full center list without a restriction. A word of zero mass may initially be given score zero.

Keep the designated outer word constraint when passing to the vertices. After truncation every retained bright ratio is in $[-15,15]$, so each retained word centroid belongs to this interval as well. The best tangent there is the centroid, or its projection on the required half-line for the designated word. Indeed $\psi(st)$ is convex on the whole line and equals the strictly convex cubic on this interval. Outside the interval the tangent payoff cannot increase on moving farther from the centroid. A retained word of zero mass can use any allowed grid node. Thus the vertex grid need only include $[-15,15]$. Use the two ordered recurrences of FGW3 on restricted boxes and one unrestricted recurrence elsewhere. The grid steps are $1/G$ at $G=10,26,48$, the last only from depth five. All contain both required 3.5 boundaries. Taylor's bound on the nearest-grid loss per unit mass is $(2+6l\cdot15)/(8G^2)<.42/G^2$. The integer grid charge is therefore $84GP$ in FGW5 units. The ratio splitting, tangent intersections and monotone maximizations are those of FGW5. The grid has at most 1441 nodes. Its integer tangent difference coefficients a and b have magnitudes below 32200 and $2.32\cdot10^7$, and the same $10^{27}$ dynamic bound applies.

**Transfer.** Use $e=5.01\cdot10^{-10}$, $h=3\cdot10^{-8}$, $b=1.6\cdot10^{-6}$ for the midpoint mass, slope and bright square majorant families of FGR2 and FGR5. With the enlarged majorants computed directly from the FGR5 coefficients, their summed error is below
$$
 b'=b+l(50000e+5000h+110b)+10^{-12}.
$$
Here the last allowance covers final rounding. The FGR3 residual and direct charges together cost less than
$$
 2(390h+17100e+b'+10^{-10})/.995<.000060 .
$$
At retained cells floor the mass and truncate the slope toward zero as before. Charge 390 working units per cell for slope truncation before refitting. The rounded rejection majorant retains its previous positive guard. All three charts have $\operatorname{tr}D\le4/16$ from depth two, and raw pruning requires only the first transfer allowance.

| Sign | Integer ceiling in millionths | Visits by chart | Leaves by chart | Largest depths |
|---|---:|---:|---:|---:|
| + | 957493 | 2321, 1, 1297 | 2176, 1, 1216 | 7, 0, 3 |
| − | 958747 | 2049, 1, 1233 | 1921, 1, 1156 | 7, 0, 3 |

The offset $.015\cdot.0418=.000627$ makes the two adjusted ceilings equal to .958120 before transfer. Both signs therefore give the claim. The old FGW5 calculation is still required on its stated score range. Run the updated [windows.py](checks/windows.py) and [C kernel](checks/windows.c) with the original region.py, coherent.py, packing.py and table.py dependencies. The program recomputes both the old and the extended tests. No simulation or changed measurement is used.

See the last six trees in the [extended receipt](experiments/windows.txt). The first six tree rows are unchanged. The continuation is needed on raw scores even when the fitted word centers are small. An extension by the original polynomial throughout would lose convexity. At the midpoint the two cases therefore cover both high-information and deliberately inefficient actions.

## FGH2 · NUMERICAL · Fourth moment without a high-information restriction

For any bare probe and arbitrary grouping, at this midpoint,
$$
 \mathbb E X^4 < 30.
$$
Because a grouped score is a conditional mean, and the same holds under mixing of the probes, it suffices to test pure preparations with **no** grouping. Use all three charts above. Testing a ratio at a cell with tiny mass is unstable. We use exact support functions at retained cells and a matrix upper bound elsewhere.

**Tangent and interpolation.** In the notation of FGR1 and FGR5, let $B_i^{(4)}$ be the fourth majorant from FGR5 using the signed center $\gamma_i=h_{1i}/.3958$. On rejection take $E_R/625$. The raw payoff at a slope-to-mass ratio z has the supporting matrix
$$
 L_i(z)=4z^3 H_i-3z^4 E_i.
$$
The upper envelope at mass p and slope g equals $g^4/p^3$ for positive mass by convexity of the fourth power. When the physical mass vanishes take z zero. The exact residual $B_i^{(4)}-L_i(z)$ is positive semidefinite for every real z because the majorant holds at the actual ratio of every input. Use $|z|\le73$ only for transfer at the original physical optimum. Set $T=\sum B_i^{(4)}-29.7Q$.

In a box of coordinate half-width w use the FGR1 weights with $D=\operatorname{diag}(0,2w^2,2w^2)$ in packet order after permutation. At each vertex take its T form, then for a retained cell subtract the majorant and add the tangent evaluated on the vertex matrix minus D. Averaging bounds the desired excess after subtracting $\operatorname{tr}(VT)$ as in FGR1. Keep a bright cell only if **all** vertices pass the same mass and slope tests. Always omit rejection, retaining its majorant. On each retained vertex reoptimize z freely. The values selected there need not be physical scores.

**Integer implementation.** Coordinates have denominator 1024. For each retained candidate require corrected mass at least one fifth of the removed diagonal mass. Use mass p rounded down to units of $10^{-12}$ and absolute slope g rounded up to the same units. Require $p\ge1$ and $g\le24p+1$ in these units. The cell upper value is
$$
 \left\lceil \left\lceil g^2/p\right\rceil^2 /p\right\rceil .
$$
The guards select cells and have no inferential premise. Costs are rounded upward, and the four coordinate eliminations use FGR1 with the signed diagonal correction. A failed vertex test for a cell leaves its majorant in place for that whole box. An inconclusive box splits in all four coordinates until every leaf is below zero. No point sampling within a leaf is used.

The [driver](checks/quartic.py) constructs the [kernel](checks/quartic.c) input at 17 places, with the common FGR2 matrix order and a permutation per chart. It compiles the signed integer code with overflow traps. The corrected outer entries have absolute value at most 4 in unscaled units, so the input checks bound the sums of absolute masses and slopes by 72 each, and of absolute majorant forms by 5400. A kept cell has $g\le25p$. Thus its integer charge is at most $25^4p+1$. For the full sum use also $g^2/p\le25g$, giving a bound below $1.3\cdot10^{18}$ working units using the absolute slope sum, its ceiling error and the two final ceilings. The program checks the quotients before narrowing. The larger products use signed 128-bit arithmetic. At the peak calculation an interior maximum needs $|a-b|<4u$, where the positive curvature allowance u is at most the metric charge plus the absolute diagonal bounds. The largest potential quadratic product fits the signed wide range under the preceding bounds. All three runs used the checked compiler mode.

**Transfer.** With e, h and b as in FGH1, the total majorant error is below
$$
 b_4=4000000 e+360000 h+9100 b+10^{-12}.
$$
The driver checks these coefficient limits including the left-to-midpoint factor. The rejection majorant uses only e. For the original fitted tangents bound the mass and slope coefficients by $3\cdot73^4$ and $4\cdot73^3$. The same allowance covers loss of residual positivity against $D-V$ because $\operatorname{tr}D\le1/4$ whenever retention is used and the squared input norm is at least one. Pruning with T alone needs no residual charge. Thus the transfer is below
$$
 2(3\cdot73^4 e+4\cdot73^3 h+b_4+30\cdot10^{-10})/.995 < .234631.
$$
The [three trees](experiments/quartic.txt) visited 1601, 22673 and 8977 boxes, with maximum depths 4, 7 and 5. They have 1501, 21256 and 8416 leaves. Hence $29.7+.234631<30$. The older direct sum needed 105. A pilot at 37.5 in the second chart with a smaller slope cutoff and a pilot with a fixed truncation guard were superseded by the common all-chart test. Neither pilot supplies an input to the proof.

The [finite comparison](FULL.md) uses these two envelopes together. They are bounds on conditional score moments in a specified detector model. They assign no microscopic origin to any degree of freedom.
