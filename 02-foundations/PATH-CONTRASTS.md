# Identical marginals and different passive memory requirements

## Record check

13 December 2026. [Decision](../03-research/phase-039-training-cost/DESIGN.md#can-coherent-allocation-beat-separate-channels), [screen](../03-research/phase-039-training-cost/bibliography/), [routes through 039-319](../05-meta-and-planning/ROUTES-INDEX.md), [context](../01-context/). Reopen 039-316 by changing the two contrasts independently across orthogonal paths. Use [GMZ1–4](MODE-LAW.md), including its two-projection decomposition. The early comparator measures the whole input before receiving the question. The passive register gets a single contraction, no path announcement, no auxiliary record and one observable vacuum. Both arms count erasures. No device observation or priority claim.

## GNA1 · PROVED · A bound against coherent mixing

Let the two prior-weighted density differences A,B be direct sums of traceless Hermitian two-by-two blocks $A_i,B_i$ on n orthogonal paths. Weights are already included. Use GMZ's score $S=(2P_{\rm succ}-1)/\eta$ for independent transmission $\eta>0$. Define
$$
 a_i=\|A_i\|,\quad b_i=\|B_i\|,\quad T_i=a_i+b_i,\quad
 C_i=\max_{\pm}\|A_i\pm B_i\|,\qquad D_i=T_i-C_i .
$$
Here $D_i$ is a scalar gain. Each lies between zero and $\min(a_i,b_i)$. The early optimum is $E=\sum C_i$ by pinching any early POVM to the paths and using the best bisector separately. The full late optimum is $T=\sum T_i$.

Take arbitrary optimal late decision projections P,Q with joint span of dimension at most k as in GMZ1. Allow either sign per question on vacuum. If the two projections have h noncommuting two-dimensional blocks in their joint decomposition, then
$$
 S\le E+\sum_{j=1}^h D_j^\downarrow,\qquad h\le\lfloor k/2\rfloor .
$$
The arrow sorts in descending order. To prove this, let V project onto the union of those planes, $F_i$ onto path i and $v_i=\operatorname{tr}(F_i V)/2$. These numbers lie in $[0,1]$ and sum to h. Center P,Q by subtracting half the identity in both traces. This preserves each path contribution by tracelessness. On the commuting complement every joint eigenline contributes at most $C_i/2$ times its weight in path i. On V the centered decisions have norm at most $1/2$, and $\|V A_i V\|_1\le a_i\operatorname{tr}(F_iV)$ by evaluating the absolute diagonal entries in an eigenbasis of the compression. Use the same estimate for B. The path contribution is at most $C_i(1-v_i)+T_i v_i$. Filling the largest gains first proves the bound. Neither the projections nor the stored modes were assumed to respect the path decomposition.

**One missing mode.** For $k=2n-1$ the exact value is $T-\min_i D_i$. The preceding bound applies since $h\le n-1$. Keep both modes everywhere except on a path of minimum gain. Choose the vacuum replies to favor its best signed sum and retain its positive ray. Other paths are stored in full so the same vacuum replies work. No mixing of paths can improve this value.

## GNA2 · PROVED · The first advantage and the two-mode value

With two modes any strict advantage over E must come from two rank-one effects by GMZ1. Their best score is $\max_i a_i+\max_i b_i$. If the maxima occur on different paths this is at most E. Hence a strict advantage is possible exactly when $\max_i T_i>E$, and storing both modes of that single path then suffices.

For **two paths**, if both gains vanish, a strict advantage is impossible. Otherwise three modes already beat E by GNA1. Thus two or three modes are necessary and sufficient according to the preceding test. This minimum does not decrease under coherent path mixing, even when the preferred vacuum replies disagree.

For a sharper value assume all paths admit the same choice of relative sign attaining $C_i$. Orthogonal Bloch axes satisfy this automatically. For $n\ge2$,
$$
 S_2=\max\left(\max_i T_i,\ C_1^\downarrow+C_2^\downarrow\right).
$$
For two rank-one decisions the maxima argument gives this upper bound even when they are on different paths. Otherwise P,Q commute. Let U be the active span and $q_i=\operatorname{tr}(F_i\Pi_U)$. The contribution from path i cannot exceed $C_i$ by the unrestricted early bound there. It also cannot exceed $C_i q_i$ since each occupied joint eigenline scores a signed sum, one signed contrast or zero. Summing $C_i\min(1,q_i)$ with $\sum q_i\le2$ proves the bound. Both alternatives are attainable by separate storage under the common sign assumption. One mode gives $\max C_i$ by GMZ1. These formulas cover every memory size for two aligned paths.

**Two missing modes.** With common sign preference and $n\ge2$, the exact score at $k=2n-2$ is
$$
 T-\min\left(\min_i T_i,\ D_1^\uparrow+D_2^\uparrow\right).
$$
If $h\le n-2$, GNA1 loses at least the two smallest gains. If $h=n-1$, all active dimensions are paired, hence both ranks are $n-1$. Separate trace maximization then loses at least $\min_i a_i+\min_i b_i$. When both minima occur on one path their sum equals the smallest T. When on distinct paths it is at least the sum of the two smallest D. The bounds are attained by dropping an entire path or keeping one bisector ray on each of two paths. This argument does not settle all intermediate k for larger n.

## GNA3 · NO-GO · Ignoring the shared vacuum

Set $A_1=A_2=B_1=\sigma_z/4$, $B_2=-\sigma_z/4$. These fair questions are two independent bits of four equiprobable basis states. Each path alone has $C_i=T_i=1/2$. A naive sorted list gives score one at two modes. In fact for either chosen pair of signs the joint eigenvalues of the two signed matrices are all four pairs $(\pm1/4,\pm1/4)$. In that basis the diagonal entries of P,Q lie between zero and the corresponding active span weight. The doubly positive state can earn at most twice its weight in units of 1/4, each singly positive state at most its weight, and the fourth at most zero. Total weight at most two bounds S by 3/4. Store the doubly positive state and either singly positive state to attain it. Three modes suffice for one. The naive allocation implicitly allowed two distinguishable vacuum labels.

## GNA4 · PROVED · Same two marginals, same endpoints, different threshold

Use two equally probable paths indexed by $r=\pm1$, a fair question $i=X,Y$ and a fair sign $b=\pm1$. On each launch prepare the separable state
$$
 \rho_{i,b}=\tfrac12\sum_r |r\rangle\langle r|\otimes
       \frac{I+b\,v_{ir}\sigma_i}{2},
 \quad
 v_{Xr}=\tfrac12+r(x+y),\quad
 v_{Yr}=\tfrac12+r(x-y),\quad
 y=\tfrac1{10}\sqrt{1-x^2/(13/50)} .
$$
Take $0\le x\le1/4$. All contrasts lie in $[.15,.85]$. For **each** intended question and sign the path marginal is $I/2$ and the signal marginal is $(I+b\sigma_i/2)/2$ independently of x. Only their correlations change. These are classical mixtures of product states. The path alone cannot reveal the question or sign.

The weighted block norms are $v_{ir}/4$, so $T_r=(1/2+rx)/2$ and $C_r=\sqrt{2[(1/2+rx)^2+y^2]}/4$. Put $a=\sqrt{13/50}$. Squaring shows $\sqrt{(1/2+rx)^2+y^2}=a+rx/(2a)$. Thus $E=\sqrt{13}/10$ and $T=1/2$ throughout. GNA2 gives
$$
 S_2=\max\{\sqrt{13}/10,\ 1/4+x/2\}.
$$
The strict threshold switches from three modes to two precisely when $x>\sqrt{13}/5-1/2\approx .22111026$. Equality still requires three. Even the first and last information values together with both marginal states cannot predict this switch.

At transmission .8 the predicted successes in percent are rounded below.

| x | Early | One mode | Two modes | Three modes | Four modes |
|---|---:|---:|---:|---:|---:|
| 0 | 64.4222 | 57.2111 | 64.4222 | 67.2111 | 70 |
| 1/4 | 64.4222 | 60.6780 | 65 | 68.7442 | 70 |

At zero store the two preferred positive bisector rays. At one quarter store both modes on the positive path, discarding the other to the common vacuum. The optimal early arm uses the path-dependent bisector in both cases. All answers use the same intended-sign convention. This control is stronger than modifying the path population in GMZ4.

## GNA5 · CONDITIONAL · Matched electron test

Use [GMZ4](MODE-LAW.md) with the transverse Hermite orbitals at $L=100$ nm. On each path prepare the requested pure sign with probability $(1+v_{ir})/2$ and its opposite otherwise. Hide the flip, path and intended question until the permitted readout. Only the question is later disclosed. The incident mean position for X and momentum for Y are respectively $bL/(2\sqrt2)$ and $b\hbar/(2\sqrt2 L)$ in both arms. The same input calculation applies to the ideal excess temporal rails before sea capture. No transfer to the finite-aperture filled receiver is assumed.

Check path-resolved contrasts, both unconditional marginals, relative phase, passive mode transfer, absence of path flags and source-off response independently. Count every vacuum. Predeclare cut .647 for the two x values with two modes and for an early control at each x. Under independent launches with at most .0005 absolute success bias in each of four arms the margins exceed .00225, since .647 minus .644223 minus .0005 exceeds .00225, and .65 minus .647 minus .0005 does too. With 1,200,000 launches per arm plus calibration each specified wrong-side probability is below $\exp[-2400000(.00225)^2]<.000006$, giving joint bound .000024. A high balanced or early result challenges calibration or isolation. A low skewed late result challenges the implementation under the stated errors. The assumed bias and phase control are unverified.

## Reproduction

The GNA section of [verify.py](../05-meta-and-planning/verify.py) uses rational square-root enclosures for the table, threshold and tail bound. An exploratory NumPy search with seed 124 on real lines in two qubit blocks produced no strict counterexample to separate allocation. The search and its roundoff-level differences are not evidence for the upper bounds. The matched family and the opposing-sign control were selected after the initial inspection. No priority clearance.
