# Keeping the classical record while increasing the path budget

## Record check

13 December 2026. [Design and post-inspection decisions](../03-research/phase-039-training-cost/DESIGN.md#finite-visibility-with-the-clean-common-benchmark-protected), [search](../03-research/phase-039-training-cost/bibliography/), [register through 039-472](../05-meta-and-planning/ROUTES-INDEX.md). Reopen 039-472 with finite visibility, charge the gate and test the unrestricted alternative. Use [GNZ crossed shifts](SHIFT-GAMES.md), the [GOA channel](PATH-NOISE.md) and [GOF optimal rows](CRITICAL.md). The connection to [error filtration](https://arxiv.org/abs/quant-ph/0407021) motivates a control with path redundancy. All outputs here contribute to raw success.

Fix the isometry before pair disclosure and allow the reader to know the calibrated visibility v and pair. Disclose the axis only after reading. Let C be the clean common optimum and E the clean early optimum. Let $E_n(v)$ optimize over all n-path isometries. Define $F_n(v)$ by the extra requirement that the **same encoder** can attain C after full dephasing. A different decoder may then be used. This protects a classical fallback if visibility collapses. It is a substantive restriction. The law below compares the two models.

## GOG1 · PROVED · Equal splitting dominates unequal splitting at every visibility

By GOF1–2 a fallback-preserving isometry must refine the ten unique effects. Group its rows by optimal answer string s. A group of size $m_s$ maps its logical path to a unit vector $u_s$ on that group. Write P for diagonal projection in physical paths. The coherent part of the stored state lives on the span of the $u_s$. The dephased part replaces logical population s by $\operatorname{diag}(|u_s|^2)$ in its group.

First take equal amplitudes, up to removable phases. Resolve the coherent span versus each group's orthogonal complement. This loses no information because every stored density is block diagonal in that decomposition. A complement outcome identifies s exactly and is retained. In the coherent span the unnormalized output for logical input X is
$$
 vX+(1-v)\operatorname{diag}(X_{ss}/m_s).
$$
Each complement has mass $(1-v)X_{ss}(1-1/m_s)$. The original pole blank remains separate.

For an arbitrary target split with unit vector u in m slots,
$$
 \operatorname{diag}(|u|^2)-uu^\dagger/m\succeq0
$$
by Cauchy–Schwarz with m terms. Isometrically rotate the equal split's coherent span to the target vectors. On the complement label prepare the displayed residual divided by $1-1/m$ for $m>1$. This channel simulates the entire unequal output for every input and v, before choosing a reader. At $m=1$ there is no residual. Additional paths can always simulate an unused slot. Thus the optimum for every finite n in this class requires only a search over positive integer allocations summing to n and a finite POVM problem per request. This is stronger than the small-v comparison of coefficient values.

## GOG2 · NUMERICAL · The preferred split survives at two finite visibilities

For n equal to ten the fallback requirement fixes the logical rows. At eleven it suffices to test splitting each of them equally. Conjugation pairs the ten choices as in GOF4, so five representatives suffice. The [checker](split.py) optimizes the final POVMs by enclosing each optimum with a feasible measurement and a dominating price.

| Visibility | Ten paths | Eleven paths | Gain in percentage points |
|---|---:|---:|---:|
| .50 | .627694932–.627694974 | .628028301–.628028344 | .0333327–.0333411 |
| .75 | .632731999–.632732042 | .633068461–.633068503 | .0336420–.0336504 |

At both settings only a split of string 12 or 15 can be optimal among distinct choices of which row to split. An equal split attains the optimum over relative weights. The leading coefficient increase of about 19.08 percent in GOF4 applies as v tends to zero. At .75 the increase relative to the ten-path excess over C is only about 3.64 percent. No extrapolation from the Taylor coefficient was used.

**NO-GO GOG3.** The fallback constraint changes the finite optimum. At .75 the [GOB3 eight-path encoder](EIGHT-PATHS.md) achieves at least .633787629, above the eleven-path upper bound here. Padding it to eleven paths preserves its score under the same channel. At zero its best possible readout still falls short of C by the eight-path exclusion of GOE2. Thus this comparison neither orders the unrestricted optima in reverse nor establishes a strict difference between unrestricted ten and eleven paths.

### Certificate and reproduction

Run `python3 -I -S -B -W error 02-foundations/split.py` at the root. The [data](split.json) contain two tables in visibility order. Each row specifies the split row index in the GOF list, with −1 meaning none, followed by the energy–delay and momentum–position witnesses. Each witness contains a Hermitian price and four effects in local lexicographic order with plus first. Complex pairs have denominator $10^{14}$. The [receipt](split.txt) reports bounds at scale $10^9$ after replaying the GOF root certificate.

For each request write R for the sum of the two selected column outer products before division by four. Use the conjugated root columns as in GOF3. The string reward on the coherent span is
$$
 [vR+(1-v)\operatorname{diag}(R_{ss}/m_s)]/4 .
$$
Add the maximum correct reward on each complement separately and the better blank answer on each axis. Average both pair scores. The pilot used NumPy 2.0.2 and the GNZ log-barrier schedule. As in GNZ, symmetrize realifications toward zero after checking entry mismatches, here up to four integer units. Add $10^{-10}I$ to the price and each effect. Divide each adjusted effect by $1+8\cdot10^{-10}$. Verify the price dominates every string, each effect is positive and the identity residual is positive by integer leading minors. Send the residual to the first answer, omitting its nonnegative contribution from the lower bound. Feasible effects can be implemented by stacking their positive square roots.

The true root changes each complex amplitude component by at most $10^{-12}$ in each real coordinate. Each incident bright column changes in norm by at most $\sqrt{20}\,10^{-12}$. All correct bright effects pull back to contractions including the complement decisions. The same telescoping bound applies to blank probabilities. Their sum changes by less than $10^{-10}$ per input, which is included in each enclosure.

## GOG4 · CONDITIONAL · What the original gate could resolve

Assume the GNZ3 interface, ideal fallback-preserving encoding and a fixed reader per permitted setting. Require independent calibration within .0001 TV of each predicted finite-gate incident law including actual visibility, sorter, source and encoder errors. A noisy device is compared to a specified ideal encoder. Finite calibration cannot establish exact fallback optimality. Retain all complements and all blanks, and randomize independent uniform trials.

Improve the gate bound for the momentum shifts without changing the gate. In GNZ3 notation, $A=k/y<3$, $|r|k^2<1.33$ and $k^2(1/(2ky)+1/y^2)<10$ by the worst endpoint. From $k\ge .1$ and the polynomial norm tests,
$$
 \|f'/k^2\|\le350,\qquad \|f/k^4\|\le250 .
$$
The first derivative before the pole has norm below $3(3.5)+1.33(2.5)$. The second is bounded by
$$
 9(170)+12(1.33)(350)+(13.3+1.33^2)(250).
$$
Including the pole gives a bound of 11000. The other three axes retain 600 each. Pull any frozen correct effect back through the entire circuit, subtract the fixed blank answer, and telescope the window as in GNZ3. Averaged over uniform axes the loss in either direction is bounded by
$$
 2(11000+3\cdot600)/(4\cdot25000^2)=.00001024 .
$$
At .75 the cut .6329 separates the eleven-path witness and any ten-path policy in the fallback class by more than .000055 on each side including the gate and TV costs. Hoeffding gives either wrong crossing below $\exp[-2(1.3\cdot10^9)(.000055)^2]<.001$ with 1.3 billion independent launches per arm. Calibration is extra. This sufficient count and the required stability are substantial. No measured advantage, run rate or device feasibility is asserted.

## GOG5 · PROVED · A change of scaling when memory grows

This argument also applies beyond the specific electron pulse. Keep the two-request uniform dephasing game, a finite clean common rank cost k, positive gap $g=E-C$, and a blind floor L as in GOC1. Equiprobable binary signs allow $L=.5$. Define $f(v)$ as the best early score after storage with one fixed k-row refinement of a clean common optimum. Then $f(0)=C$ and $f(1)=E$, since the clean isometry preserves all measurements. For m equal copies of **each row**, meaning coherent path splitting of one input, let
$$
 p=v+(1-v)/m,\qquad u=v/p .
$$
The preceding block decomposition gives the exact optimized score for this encoder:
$$
 C+p[f(u)-C].
$$
Indeed the coherent span carries p times the original bright experiment at visibility u, and the remaining population labels give the clean common answers. The blank reward is unchanged and is included once. This is a decomposition of raw success. It does not condition the experiment on observing the coherent span.

Every encoder satisfies the endpoint bound $E_n(v)\le C+vg$. For $n\ge mk$ the split construction yields
$$
 0\le C+vg-E_n(v)\le C+vg-F_n(v)\le (1-v)(C-L_0)/m,
$$
where $L_0$ is any lower bound on the fully dephased score of a fixed clean-optimal early policy on the k rows. Zero always works for success probabilities. To see this, use the fixed clean-optimal policy on the coherent span. Its contribution including the blank share is at least $vE+(1-v)L_0/m$. The complement contributes $(1-v)(1-1/m)C$ with the remaining blank share. Both optima therefore approach the linear envelope uniformly in v as the number of paths grows.

For any fixed $0<\eta<1$, ask to retain at least $\eta vg$ **above C**. By GOC3, even without fallback one needs
$$
 n\ge \frac{4\eta g}{(C-L)v}.
$$
Conversely it suffices to choose
$$
 m\ge \max\{1,\ (1-v)(C-L_0)/[(1-\eta)vg]\}
$$
and round up. Thus the required path count is of order $1/v$ as $v\downarrow0$, with the game held fixed. In particular the iterated limits of excess divided by v are different. Taking visibility to zero first gives zero for every fixed $n\ge k$ by GOC3. Taking the path budget to infinity first gives g. This conclusion concerns the visibility-scaled advantage. The goal of keeping half the **absolute** clean advantage is impossible below .5 visibility regardless of memory.

**NUMERICAL GOG6.** For the crossed pulse and $\eta=1/2$ the certified GNZ bounds imply $n>.263/v$. A tighter explicit sufficient count than the generic zero-floor construction is $10\max(1,\lceil(1-v)/v\rceil)$ for $v>0$. This gives $u\ge.5$, and convexity of $f$ makes $(f(u)-C)/u$ nondecreasing. From GOG2 and GNZ, $2(.627694932-.623481582)=.008426700$ exceeds half the clean gap even using $(.639762982-.623473451)/2$. For example, 30 paths at .25 suffice in the ideal model. These are bounds on the resource order. Neither the optimal constant nor the best finite unrestricted encoder is identified.

## GOG7 · CONDITIONAL · A larger contrast using thirty paths

Keep GOG4 assumptions at physical visibility .5. Compare the eleven-path fallback class with an explicit thirty-path reader splitting each logical row equally across three paths. Then $p=2/3$ and $u=.75$. Use the certified ten-row .75 reader on the coherent block and every orthogonal report for the corresponding classical answer. The [checker](split.py) computes the common score again from the GOF columns with the same $10^{-10}$ error allowance. The prescribed split encoder's optimum lies in [.629647185,.629647213]. The lower witness exceeds the eleven-path upper .628028344 by more than .001618 before gate errors. The .62884 threshold leaves over .00069 on each side after gate and calibration costs. Eight million independent launches per arm suffice for either wrong crossing below .001 by Hoeffding. This trades a higher number of physical paths for a larger contrast. The same visibility and TV tolerance across thirty paths require independent validation. Neither branch is discarded.
