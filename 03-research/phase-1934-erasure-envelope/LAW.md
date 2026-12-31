# Robust shared decisions with flagged erasure
## Record check
[Design](DESIGN.md), [screen](bibliography/), [069 NE1 and benchmark](../phase-069-normal-envelope/FINAL-MEMO.md), [1933 C](../phase-1933-selective-loss/LAW.md). Change the game explicitly. A designated erasure symbol is distinguishable from every original record, including an original miss.

## EE1934A · PROVED · Exact normal envelope
Take any unital von Neumann inclusion N in M. Let μ be the restricted normal prior mixture and f_j the restricted normal payoff functionals for finite answer tuples as in NE1, 0≤f_j≤μ (bounded payoffs rescaled to [0,1]). No trace, spectral gap or faithful mixture needed. Write B=max f_j(1), V for the clean NE1 optimum. A classical POVM record is produced before the question. An adversary knows the strategy and may erase with any measurable probability conditional only on the record, of total mass at most ε under μ. Private randomness for the response to erasure is independent. No quantum memory. Maximize worst Bayes reward R.

For a fixed POVM E let m=μE and g_j=d(f_j E)/dm, H=max g_j. On retained labels choose a maximizing tuple, since this improves every attack. On erasure use a distribution q on tuples, g_q=Σq_j g_j. With d=H−g_q≥0 the worst reward is

    ∫H dm − sup_{0≤z≤1, ∫z dm≤ε} ∫zd dm
    = max_{0≤s≤1} [∫min(H,g_q+s) dm − εs].

Indeed zd≤zs+(d−s)₊ with equality by deleting above an upper ε-quantile and splitting the tie to exhaust the budget (use s=1 or 0 at ε=0 or 1). This includes atoms. Optimizing q accounts for information conveyed by the flag without assuming knowledge of the deletion rule.

Merge all records with the same maximizing tuple j into G_j. Every attack on the merged record lifts to the original, preserving both mass and reward. Conversely every finite tuple POVM with the indicated reports is allowed. Thus

    R = max_{q,s,G} Σ_j min{f_j(G_j),(f_q+sμ)(G_j)} − εs
      = max_{q,s} [ min_{w,y} y(1) − εs ],
    0≤w_j≤1,   y in N_* self-adjoint,   y≥w_j f_j+(1−w_j)(f_q+sμ) for each j.

For arbitrary reports the same threshold proof uses d=g_j−g_q and leaves budget unused if d is negative (s=0). The first maximum exists by ultraweak compactness and joint continuity for finite sums. For fixed q,s write each minimum as minimization over w_j of the affine interpolation. Compact convex minimax applies to the separately continuous bilinear game in G,w. NE1 supplies an attained normal dual at the minimizing w. A saddle requires w_j to select the smaller branch on G_j and each dual slack to vanish on its G_j, sufficient as well by summation. This inner certificate alone does not certify global choice of q,s.

For compact metric action tuples with a common uniform payoff modulus in actions over all hidden inputs, finite nets give the exact limiting value. Round every response including the flag to a nearest net point with measurable tie breaking. The original record and attack set stay fixed and each payoff changes by at most the modulus at the mesh. The reverse inequality is inclusion. This covers bounded continuous estimation with that uniformity, without claiming a limiting normal optimizer.

## EE1934B · PROVED · Equality criterion
For 0<ε<1,

    B ≤ R ≤ (1−ε)V+εB.

Ignore data for the first inequality and erase independently for the second. Equality on the right holds iff some clean optimal tuple POVM G and some prior-optimal mixture q satisfy for every j

    (f_j−f_q)(G_j) = (V−B) μ(G_j).

Indeed a robust maximizer exists by A. Equality forces both clean and flag optimality under independent erasure. If conditional differences vary on positive masses, transfer a small amount of deletion mass from a smaller to a larger difference, possible since ε is interior. This strictly lowers reward. Conversely a constant nonnegative difference gives the asserted worst value. Zero mixture masses vanish by domination. Hence equality at one interior budget implies equality at all budgets. At endpoints equality always holds.

## EE1934C · PROVED · Sharp tests
For the NE1 equal X,Z questions with Bloch radius r and arbitrary spectator as there, take the two diagonal-axis outcomes ++ and --. Each has mass 1/2 and conditional reward 1/2+r/(2√2) by the NE1 spectral calculation. Uniform random answers give 1/2 on each. Thus R=1/2+(1−ε)r/(2√2), also with type III spectator. Relative to clean separate answers the total deficit is r(1−1/√2)/2+εr/(2√2). Restriction to the spectator alone leaves R=1/2.

Universal equality fails even after optimizing the measurement. In fact for perfectly distinguishable hypotheses of minority prior 0<m<1/2,

    R=1−min(ε/2,m).

Perfect readout with a fair flag guess guarantees 1−ε/2 and ignoring data gives 1−m. For the converse reduce to two labels by A. A preliminary idea of deleting equal raw masses is insufficient since the erased hypotheses may be biased. Instead take signed masses of majority minus minority on each label. If signs agree no strategy beats the prior (even before erasure). Otherwise let the magnitudes be a,b with a−b=1−2m and 0<b≤m. Clean optimal reward is 1−m+b by summing larger masses. Erase signed magnitude t=b min(1,ε/(2m)) from each side by fractions t/a and t/b. The flag has zero imbalance and remaining optimal total reward including the flag is 1−m+b−t≤1−min(ε/2,m). For label masses p₊,p₋, the budget used is

    t(p₊/a+p₋/b) ≤ t[1+(1−a)/b] = 2mt/b ≤ ε,

since p₊≥a and 1/a≤1/b. For m=ε=1/5 the value is 9/10 versus 24/25 for independent deletion.

## EE1934D · NUMERICAL · Controls and limits
[Code](checks/control.py), [output](experiments/control.txt) check signed deletion and reward on rational channels. These checks supplement the universal proof. A Bayes average under μ does not enforce budgets for each possible input. A merged physical miss and erasure symbol can also change the game. Neither the 1933 aperture minimax risk nor the hybrid quantum memory case is settled here.
