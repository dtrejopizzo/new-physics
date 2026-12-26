# What the same clock buys with the interaction off

## Record check

12 December 2026. Read the [entry](../../README.md), [rules](../../GUIDELINES.md), [brief](../../01-context/RESEARCH-BRIEF.md), [status](../../05-meta-and-planning/02-STATUS.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [routes through 028-35](../../05-meta-and-planning/ROUTES-INDEX.md), [design](DESIGN.md), [028 decision](../phase-028-orbital-readout/FINAL-MEMO.md), [GD1–GD4](../phase-028-orbital-readout/PASSIVE.md), [GL1–GL3](../phase-028-orbital-readout/COLLISION.md), [GX1–GX5](../phase-028-orbital-readout/RECOVERY.md) and [GT1–GT2](../phase-028-orbital-readout/TRIAL.md). Project and context searches covered site occupations, pulse delays, phase ramps, spatial inversion, mode sorting, finite observation and hidden labels. Route 028-33 reopens because timed masks and position counts change the allowed observables. The alphabet promise remains unchanged.

**CITED.** Same-date arXiv and journal searches included quench tomography, free lattice propagation, position probabilities, mode sorting and interferometer decomposition. [Gluza and Eisert, p. 1](../../00-references/clocked-passive/2005.09000v2.pdf) recover coherences from densities after a quench, checked at abstract and indexed excerpt level. See [source record](../../00-references/clocked-passive/README.md). [Stanisic and Turner, p. 8](../../00-references/orbital-readout/1806.01236v1.pdf) describe the Reck decomposition into neighboring beam splitters and phases. We use elementary elimination for a single vector. Compare the [phase review](bibliography/) and [other precedents](../phase-028-orbital-readout/bibliography/). No priority, hardware or patent claim. The masks, a common partition, the coherent extension and numerical budgets below were selected after inspecting the finite design. An exploratory floating-point scan grouped sites according to signs of combinations of the two population differences and the real and imaginary coherences. Rounded cut points and merging two outer groups simplified the partition. Its certification uses only the frozen rule.

## NP1 · PROVED · Three distinct controls

With $T=100$ ps, $E_0=h/T$ and time unit $\hbar/E_0$, use the empty open chain on sites $-384,\ldots,384$. Hopping J is 2 in energy units. Use independent guides, one electron in each. Keep the same fresh reference, balanced signal arms and mirrored counters with the coupling **off**. No mixing between the two guides occurs. The reference and signal are independent and every control is identity on internal labels of any multiplicity. All one-body operators below are bounded. Use inner products linear on the right.

1. On infinite leads momentum inversion commutes with every phase multiplier depending only on energy. Free propagation, stationary path mixing and unresolved direction parity alone preserve the [GD2](../phase-028-orbital-readout/PASSIVE.md) obstruction on an uncovered label. A fixed free evolution time alone cannot reveal the phase ramp by such an observable.
2. At a specified time, a local site projection has an off-diagonal kernel in energy. A finite set of mirrored sites, even when added incoherently, generally has the same property. The clock and the transfer into local counters supply additional operations. NP2–NP3 use only these site groups after free motion. They require the detector to retain the group of the fired counter before classical compression.
3. NP4 allows an extra coherent change of basis on the collected sites. It separately prices that change. Neither timed control belongs to the energy-decomposable passive class of GD1. Here passive means linear, particle-number preserving and free of two-electron interactions. Switching, storage and readout can cost work.

**Input and detector.** Use the [GX1 interface](../phase-028-orbital-readout/RECOVERY.md) with $f=\phi$ the cosine in energy $u\in[.05,2.05]$ and $g=e^{i\theta}f$, where $\theta=2\pi u$ for delay and $-32\sqrt u$ for translation. The spatial phase refers to the continuum input. Put $p=\arccos(1-u/4)$ and $v=4\sin p=\sqrt{u(8-u)}$. For a general positive-direction input h in energy measure, its launch amplitude on site $-j$ is
$$
 (Lh)_j=\int\frac{h(u)}{\sqrt{2\pi v(u)}}e^{32iu-ijp(u)}\,du,\qquad 1\le j\le384 .
$$
This is the isometric Fourier transform followed by the negative-site mask at time $-32$. Store the orthogonal complement as a loss flag. For the identical reference use reflected sites. Evolve both by the open-chain $H_0=4I-2\,\mathrm{adjacency}$ for 112 time units to time 80 and collect $41\le |x|\le384$. Denote the contraction on a single signal by $C=P_{\rm out}e^{-112iH_0}L$. The reference collection probability is $s=\|Cf\|^2$. Cutoff and launch losses are charged. The same formulas extend to arbitrary inputs in the incoming half band by the same Fourier map, and to internal correlations by tensoring with identity. Additional unobserved sectors need a separate test.

## NP2 · NUMERICAL · A single four-report rule for both spans

The mirrored path mixer compares amplitudes at $x,-x$. Summing over its signs restores their combined intensity. Sum over the bypass sign and all collected reference outcomes as well. For detected pairs give the following reports by **absolute signal site**.

| Report | Sites |
|---|---|
| 0 | 210 through 219 |
| 1 | 165 through 209 |
| 2 | 41 through 164 and 220 through 229 |
| 3 | 230 through 384 |

Use report 3 also for every missing particle. These rules require no estimate of energy or extra mode rotation. For the first three groups let $D_j$ be the corresponding site projections. The effects are $s C^\dagger D_j C$, with the fourth the positive remainder. Label independence is exact. Only four final outputs leave the detector.

Write $m=\langle f,g\rangle$ and
$$
 \rho=a|f\rangle\langle f|+b|g\rangle\langle g|
       +c|g\rangle\langle f|+\bar c|f\rangle\langle g| .
$$
For each row define $x_j=s\|D_j Cf\|^2$, $y_j=s\|D_j Cg\|^2$, $z_j=s\langle D_j Cf,D_j Cg\rangle$. Eliminating a by trace gives the first three probabilities as x plus a real matrix B acting on $(b,\Re c,\Im c)$, with rows
$$
 (y_j-x_j,\ 2\Re(z_j-mx_j),\ -2\Im(z_j-mx_j)).
$$
The [certificate](checks/passive.py) and [output](experiments/passive.txt) give the following values with absolute errors below .00001. The final column tests the normalized state proportional to $f+(1-i)g/2$.

| Pair | Signal loss on g | TV between f and g | Equal-prior success | Coherent control, reports 0 to 3 |
|---|---:|---:|---:|---|
| Delay T | .0000149 | .2218565 | .6109282 | .2295174, .3645885, .2459464, .1599477 |
| Translation | .0079567 | .4492304 | .7246152 | .0779913, .2239650, .2489343, .4491093 |

Here success is $(1+\mathrm{TV})/2$ before independent loss. Signal loss on f is below .000015. The fixed interaction-free apparatus already distinguishes both pairs, also on an uncovered label. This invalidates transferring the chance benchmark of GX3 to this enlarged detector class.

**Stability.** For coordinates $v=(b,r,t)$ put $N(v)=|b|+(19/16)\sqrt{r^2+t^2}$. By the rank-one triangle inequality and $|m|\le3/16$ from GX1, trace distance between two code states is bounded by N of their difference. For the computed B let $v_0,v_1,v_2$ be its inverse columns and $v_3=0$. The check verifies $N(v_i-v_j)<13$ for every pair. A zero-sum report difference of total variation one is a convex combination of pair differences by matching positive to negative masses. Thus the computed change in reports has TV at least $N(\Delta v)/13$. The error bound below loses less than $.0001 N(\Delta v)$. The actual ideal inverse from report TV to trace distance therefore costs **less than 14** on either span. For independently calibrated additional uniform forward error $\xi$ in TV on states, the positive and negative parts of the difference give the safe inverse $1/(1/14-2\xi)$ when positive. In particular $\xi\le.01$ suffices for a coefficient below 20 before independent loss and below 25 after uniform $4/5$ retention with common replacement. Inversion requires calibration of the actual orbital map and its independence of all internal labels.

## NP3 · PROVED · The same counters fail a stronger calibration

Keep the unmodified free propagation, masks and mirror mixers. Even retaining **every** mirrored site index and both signs, the full record cannot meet the proposed quarter-leakage and .005 false-alarm goals together. For the matched f and delayed g, the collected signal probabilities are
$$
 \tfrac12 |(Ch)_j\pm(Ch)_{-j}|^2\quad (41\le j\le384),\qquad h=f,g .
$$
The bypass sign is fixed and the independent reference law is common. Bound the contribution of missing signal records to TV by half the **sum** of their two missing masses, even if the loss types are retained. The computation gives total TV below .2261 including error. Thus no classical processing, even using the full unmerged record, gives a rejection difference of .245 on this pair. The guarantee $q_g\ge1/4-.0005$ and $q_f\le.005$ would require .2445, also excluded. Here missed-trial flags reveal only a loss category, with no hidden readout on collected trials. The obstruction concerns this fixed circuit. It leaves other free controls, launch times and phase masks open.

## NP4 · PROVED · Price of one additional coherent mode

After the same free propagation and masks allow an adjustable number-preserving mixer on the 688 collected signal modes. Freeze the modes while it operates. Set $\chi=Cf/\sqrt s$ and $w=C^\dagger\chi$. Accept only if the reference was collected and the signal occupies $\chi$, then only with probability $3/(3+\ell)$ using $\ell=.000015$. Reject every other incident. This gives
$$
 Q=I-s\frac3{3+\ell}|w\rangle\langle w|,
 \qquad Q\succeq (I-|f\rangle\langle f|)/4 .
$$
Indeed $\|w\|\le1$, $|\langle f,w\rangle|^2=s>1-\ell$. With $A=(3I+|f\rangle\langle f|)/4$, one has $\langle w,A^{-1}w\rangle\le s+4(1-s)/3\le1+\ell/3$. Cauchy–Schwarz with $A^{1/2}$ proves the operator inequality on all inputs, avoiding any restriction on the orientation of the orbital error. On the target
$$
 q_f=1-\frac{3s^2}{3+\ell}<.000036 .
$$
This suffices for the ideal [GT1–GT2](../phase-028-orbital-readout/TRIAL.md) budgets, with their other assumptions unchanged. A unitary sorting error $\delta$ in operator norm changes probabilities by at most $\delta$ by trace distance, and the sum of step errors suffices by telescoping. This cost must share the .0005 allowance with all other imperfections.

For an explicit implementation combine two components $(a,b)$ into $(r,0)$, $r=\sqrt{|a|^2+|b|^2}$, by rows $(\bar a,\bar b)/r$ and $(-b,a)/r$, skipping a zero pair. Apply successively to adjacent modes from the end of an ordered storage line. This takes 687 two-mode operations in addition to loading and counting. A binary tree takes at most ten layers with arbitrary simultaneous disjoint pair connectivity. Matched mirrored rotations can be absorbed in the vector to be sorted. A dimensionless generator of norm at most G implements any one layer in time $\pi/G$ by a Hermitian logarithm under full pair control. For example at $G=200$ this adds at most $687T/400$ in serial or $10T/400$ with that parallel connectivity. These are charged control assumptions, including coherent storage and phases. The detector clock has changed the resources required for a claim of interaction advantage. With this additional freedom even the leakage test needs no collision.

**Delay limit.** For $h_n=e^{2\pi inu}f$ and any fixed finite mask, $Lh_n\to0$ in norm by the Riemann–Lebesgue lemma on its finitely many components. These packets are orthonormal by WM4. Thus with missed carriers rejected the rejection tends to one instead of the nominal half leakage. This is compatible with a one-sided guarantee. With a single common missing report, two sufficiently late packets have indistinguishable laws in the limit despite trace distance one. Neither finite code inversion nor delay discrimination against the aligned reference implies recovery on the entire band. Any compact input transfer has the same vanishing-norm property by weak convergence.

## NP5 · NUMERICAL · Error control for the finite chain

Run the reviewed deterministic standard-library check from the phase directory.

    python3 -I -S -B -W error checks/passive.py

It integrates the **incident** packet, including both masks as losses in the output analysis. Each launch integral and the spatial overlap use 400 equal panels of width .005 with 21 equispaced interpolation nodes per panel. The integrated cardinal polynomials are computed exactly. On any complex disk of radius .008 centered in the band the analytic branches of p and $\sqrt u$ exist. There $|p'|\le1/\sqrt{.042(8-2.058)}$, $|16/\sqrt u|\le16/\sqrt{.042}$. Thus the imaginary part of the launch phase is bounded by
$$
 .008\left(32+\frac{384}{\sqrt{.042(8-2.058)}}+
 \frac{16}{\sqrt{.042}}\right)<8.
$$
The cosine and flux prefactor together have modulus below one there, so 4000 bounds the whole integrand. It also bounds the spatial overlap integrand by the same argument with only the spatial phase and squared cosine. Cauchy's estimate bounds the derivative of order 21 divided by its factorial by $4000/.008^{21}$. The nodal product on $[0,20]$ has magnitude at most $20!$, bounding the factors on $[j,j+1]$ by $(j+1)!(20-j)!$. Use the real interpolation remainder after rotating the error at each evaluation point to the real axis. Integrating over total length two gives the checked bound $8000(20!/20^{21})(.005/.008)^{21}<5\cdot10^{-10}$.

For clarity the following loose roundoff bounds suffice. Integer fixed-point units are $10^{-32}$, denoted by h here. Machin's formula and alternating remainders check $\pi$ within h. Energy nodes are exact on this grid. Square roots use integer floors. The complex exponential reduces modulo the computed $2\pi$ and uses 56 Taylor terms after the constant. On the reduced interval the truncation is below h by the real-parameter derivative bound. Each term recurrence contributes at most h before amplification by subsequent ratios, whose products sum to less than 24 by the exponential series. Thus both coordinates together cost below $10^4 h$ for fixed reduced input. Reduction adds less than $10^3 h$ on the arguments used. Since $v>.63$ and $\sqrt u>.22$, root and phase preparation, including multiplication by 32, cost less than $10^6 h$ per complex factor. The orbital phase recurrence has unit modulus, so each of its 384 steps adds at most $10^7 h$ for a normalized factor. Even allowing weight magnitude 2000, 8001 terms, and rounding each weight by h, the launch and overlap arithmetic errors are below $10^{-14}$ per entry.

The open-chain sine transform has entries $\sin(\pi nj/770)/\sqrt{385}$, $1\le n,j\le769$. Between two such orthogonal transforms apply $\exp[-448i(1-\cos(\pi n/770))]$. The above bounds give entry errors below $10^9h$ even after the factor 448. Operator error is at most 769 times entry error per matrix. Dot products sum integer products exactly before division. Together with launch integration, vector errors are below $3\cdot10^{-8}$ per output, and the overlap error is below $10^{-9}$. Quadratic probabilities and cross terms before multiplying by s therefore err by less than $10^{-7}$ by Cauchy–Schwarz, also in TV for an entire measurement by the pure-vector trace bound with normalization error. Each first-three map entry errs by less than $2\cdot10^{-6}$ after including s and m. Since the fourth row is determined by normalization, the induced TV error is below $.0001N(\Delta v)$ as used above. For the coherent control the normalization squared is $3/2+\Re m+\Im m>1.2$ by GX1. Direct substitution of the probability and overlap errors keeps every displayed control within .00001. The receipt truncates printed values toward zero. All inverse checks use unprinted rational values.
