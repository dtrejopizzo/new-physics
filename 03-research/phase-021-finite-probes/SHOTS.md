# A lower bound on incident cost in the temporal experiment

## Record check

12 December 2026. Reviewed the [design](DESIGN.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [brief](../../01-context/RESEARCH-BRIEF.md), [literature](bibliography/PRIORITY.md), [finite-list obstruction](OBSTRUCTION.md), [incident upper bound](PREPARATION.md) and [spatial affinity argument](SPATIAL.md). Searches on adaptive measurement discrimination and calibration are recorded in the spatial comparison. This transfers FS5 to a different alternative, a scalar reweighting of infinitely many possible rotor outcomes with finite support in the row index. The lower bound was added after inspecting the sufficient cost. It makes no optimality claim for the synthesized inputs.

## FB1 · PROVED · A small gain requires at least inverse-square sampling

Use FO1–FO4 with just the original code constraints $b=4$, $L=17$. Fix one null vector and the associated bounded multiplier. Write $C=C(R)$ and take any $0<g\le\gamma_L/C$. The perturbation with $\epsilon=2 Cg/\sigma_L\le\epsilon_L$ has relative reduction at least g by FO3. This one alternative is fixed before choosing *any* probes. Compare it to R with both errors at most 0.01, using fresh normalized incident states, one detector use per incident and classical adaptation, allowing even the full undiluted reported triple. There is no access to an internal instrument or unreported quantum output.

For each input the perturbed law has likelihood ratio $1+\epsilon f$ relative to R, with $f=c_k h$ on a success and zero on a null. This holds for a mixed input by linearity, even at zeros of the reference density by absolute continuity. The success probability $p\le\eta$ is unchanged. If $p>0$, the conditional mean of f on success is zero, and $|f|\le1$. The chord lower bound for the concave square root gives the affinity
$$
 \int\sqrt{dP\,dQ}\ \ge\
 1-\eta\left[1-\tfrac12(\sqrt{1-\epsilon}+\sqrt{1+\epsilon})\right]
 =: A(\epsilon).
$$
The same inequality holds for $p=0$. Grouping cannot decrease affinity by Cauchy–Schwarz. Thus it holds for marginal tests too. For any common history the next-input rule agrees under both hypotheses. Integrating the last trial first gives affinity at least $A(\epsilon)^N$ for any strategy using at most N trials, padding early stops with identical dummy data. Random seeds may be included in the history.

For laws with affinity a, total variation is at most $\sqrt{1-a^2}$ by factoring the density difference into a difference and sum of square roots. The acceptance event must separate the laws by at least 0.98. Hence
$$
 N\ge \frac{\log(1-0.98^2)}{2\log A(2Cg/\sigma_L)} .
$$
For $0<\epsilon\le1/2$, rationalizing twice gives
$1-A=\eta\epsilon^2/[2(1+\sqrt{1-\epsilon^2})(1+\sqrt{(1+\sqrt{1-\epsilon^2})/2})]$.
Thus $(1-A)/\epsilon^2\to\eta/8$ and $-\log A/(1-A)\to1$ by integration of $1/x$ over $[A,1]$. This proves the inverse-square lower order as $g\downarrow0$.

The interval where this argument works can be extremely small. No numerical lower bound at one percent follows. The gap to [FN3](PREPARATION.md) is open. The result uses the reported experiment only. It does not constrain joint quantum inputs, quantum memory, destructive inspection of hardware or a change of detector.
