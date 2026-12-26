# Two scores for a demand, three cells for the whole curve

## Record check

12 December 2026. Reviewed the [design and change log](DESIGN.md), [project routes](../../05-meta-and-planning/ROUTES-INDEX.md), [prior comparison](../phase-014-background-floor/bibliography/PRIORITY.md), [BG1](../phase-014-background-floor/DUAL.md), [BV1](../phase-014-background-floor/ROTATION.md) and [spatial allocation](ALLOCATION.md). Searched the original [brief](../../01-context/RESEARCH-BRIEF.md) and project for complete-law comparison, success partitions, action counts, sufficient statistics, two decisions and source-off price. See [literature](bibliography/) for the classical and quantum counterexamples to general binary sufficiency. Here failure is always distinguished, and the loss and the physical parent are fixed.

## SS1 · PROVED · What the number of decisions measures

Keep the notation of [SA1](ALLOCATION.md), including t. For a finite list L of scores in four real coordinates let
$$
 D_L=t E\max_{l\in L} l\cdot(X,Y)
        -\sum_{i\ne000}[\max_{l\in L}l\cdot e_i-s_i]_+ .
$$
Each such value lower bounds the off cost of full simulation by [BG1](../phase-014-background-floor/DUAL.md). Target expectation includes the original direction law. The positive part occurs on the word side only.

More precisely, for any fixed stochastic grouping of the ideal **success labels** into k outputs, the least price to reproduce just the grouped effects $x_j$ is
$$
 \sup_{l_1,\dots,l_k}
 \left(\sum_{j=1}^k l_j\cdot x_j -
 \sum_{i\ne000}[\max_j l_j\cdot e_i-s_i]_+\right).
 \tag{1}
$$
Indeed the primal variables are the probabilities $p_{ij}$ of grouping a raw word into report j. They are nonnegative, sum to at most one over j and satisfy $\sum_i p_{ij} e_i=x_j$. Minimize $\sum_{ij}s_i p_{ij}$. Dualizing the equalities, optimization on each simplex gives the stated penalty. Ordinary finite linear programming gives equality and dual attainment on feasibility. The residual mass is always failure. For an infeasible grouping a separating linear functional on the compact image of the simplices gives unbounded dual value.

For each list, the pointwise maximizing index is a measurable grouping by breaking ties in index order. Thus the supremum of (1) over groupings into k successful outputs equals the supremum over k scores. This includes arbitrary independent randomization of the grouping. The coarse problem permits choosing a decoder specifically for that grouping. Equal *minimum price* for coarse and complete experiments does not show that an arbitrary coarse decoder can reconstruct the full label.

## SS2 · PROVED · Three explicit certificates, two scores apiece

Extend all projected forms by zero y coordinate. With $u,r,M,N,h,z,\ell,\delta_A,\delta_B$ as in SA1, set
$$
 L_0=\ell+\delta_B M,\quad
 L_1=L_0+(\delta_A-r\delta_B)h,\quad
 L_2=\ell-(\delta_A/u)M,\quad
 L_3=\ell+\delta_A z,\quad
 L_4=\ell .
$$
The active regions are the nested sets
$$
 U=\{h>0\}=\{M>N\},\qquad V=\{z>0\}=\{N<0\}\subset U.
$$
Here V is a set, v is the prescribed visibility. The inclusion uses $M>0$. Each row of the table uses the first score outside the indicated set and the second inside. At equality either score is valid even if the law gives the boundary positive mass.

| Pair | Cut | Total penalty | Target term divided by t |
|---|---|---:|---:|
| $L_0,L_1$ | U | $0$ | $\ell_0+\delta_A H+\delta_B W$ |
| $L_2,L_3$ | U | $-\delta_B-\delta_A/u$ | $\ell_0+\delta_A(Z-S_0/u)$ |
| $L_4,L_3$ | V | $-\delta_B$ | $\ell_0+\delta_A Z$ |

**Proof.** The differences between the second and first score are positive multiples of $h,h,z$, respectively. In the middle case $L_3-L_2=\delta_A(M-N)/u$. The integral of the maximum follows by linearity and the positive-part means of SA2. To calculate the penalty, use coordinates of F,C,G equal to the three unit vectors and those of A,B equal to their indicated triples. In particular
$$
 (M,N)(A)=(r,-u), \qquad (M,N)(B)=(1,1).
$$
All pairs are tight at C. At A the second score has value $s_A$ and the first does not exceed it. At F and G neither score exceeds the corresponding cost. For instance $h(F)=M(F)/(r+u)$, so $L_1(F)-s_F=(\delta_A+u\delta_B)M(F)/(r+u)<0$. On B, the two low scores have value $s_B$, both middle scores have value $s_B-\delta_B-\delta_A/u$, and $L_4(B)=s_B-\delta_B$ exceeds $L_3(B)$. The zero y entry gives exactly half the summed difference for each individual pair member. This proves the table.

Every entry is a lower bound. In the respective regions $tW\le1$, $tS_0\le1\le tW$, $tS_0\ge1$, subtracting the penalty gives precisely [SA3](ALLOCATION.md). At a transition either adjacent proof works. The three certificates apply to every centered y-reflected law at this calibration. If t exceeds a physical row ceiling in (3) of SA2, one of the families
$$
 \{0,\lambda(g-b_g M)\},\qquad \{0,\lambda g\},\qquad \lambda>0
$$
has unbounded value as $\lambda\to\infty$. The first has leading penalty $\lambda$ from G alone. The second has leading penalty $\lambda(1+b_g)$ from G and B. Their leading target terms are $t\lambda\Gamma,t\lambda\Phi$. The stipulated $q\le1$ is an external domain restriction. Thus the two-score tests suffice even to detect the infeasible spatial yields. The proof allows arbitrary asymmetric competing scores and arbitrary norms, since the explicit primal bounds **every** list from above at a feasible yield.

## SS3 · NO-GO · One score fails at every feasible positive spatial yield

For the uniform target, group all successes into one event. Its only equation is the integrated target $(t,0,0,0)$. The best integrated assignment has $\bar a=0$ and $\bar b=\min(1,tM_0)$, giving
$$
 P_{\rm one}(t)=t\ell_0+\delta_B\min(1,tM_0).
$$
Indeed $\bar b\le tM_0-r\bar a$ and $\delta_A>0>\delta_B$. The other three loads follow from SA1. They lie in $[0,1]$ through $t_{\rm one}=(1+b_g)/g_0$ by checking the origin, break at $1/M_0$ and endpoint, and splitting each pair equally. At the break F is exactly zero. At the endpoint G is exactly one. The remaining signs are strict at both positive tests by [SC1](CERTIFICATE.md). This is the largest integrated yield since $\bar p_G\ge t g_0-b_g$. Thus the single score test admits yield factors up to about 0.762140, above the true 0.752526.

At every feasible positive t the full record requires $\bar a\ge tZ>0$ because V has positive measure. Its B load can never exceed the integrated maximizer's. Therefore
$$
 P_*(t)-P_{\rm one}(t)\ \ge\ t\delta_A Z>0 .
$$
By SS1 this is a strict gap against the **supremum** over all one-score choices. Combining with SS2 gives minimum score count two for every such demand. At t zero a single zero score suffices.

## SS4 · PROVED · Equality forces the cuts

For uniform $\nu$ all three open regimes have positive length. The sets V, $U\setminus V$ and the complement of U have positive probability. For example, $P(U)=(1+h_0/(v\|\vec h\|))/2$ and $P(V)$ has the analogous expression using z. The two values are about 0.349 and 0.101, respectively. The boundaries have measure zero.

Fix an optimal primal from SA2 and any finite list of scores such that equality holds in BG1. Put $m_i=\max_j l_j\cdot e_i$. For every charged i with strictly positive but unsaturated load, one needs $m_i=s_i$. If saturated then $m_i\ge s_i$. At almost every label, **each active score** must take the value $m_i$ on every word used with positive density there. Indeed the two inequalities
$$
 \max_j l_j\cdot\sum_i k_i e_i\le\sum_i k_i m_i,\qquad
 (m_i-s_i)\bar k_i\le[m_i-s_i]_+
$$
must both be equalities, since their gaps are nonnegative. For an exact grouping in (1), every assigned score with positive grouping probability must also achieve the pointwise maximum almost everywhere. This last condition follows by comparing (1) with the full BG1 test.

In every regime the two C densities are strictly positive with loads below one. Their equality fixes zero y for each active score and fixes the value at C. Work in the projected three-dimensional space.

* **First open regime.** Outside U both B words and G are used in T with positive loads below one. Inside U, B and A are used. Thus the tight columns outside are C,B,G and inside are C,B,A. They span by $b_f>0$ and $a_f b_g-a_g b_f>0$. They uniquely force $L_0$ and $L_1$.
* **Middle open regime.** Both S and T have strictly positive mixing weights. Inside U the C,F,A columns are used with slack and span since $a_g\ne0$. This forces $L_3$. Both B words have positive density there because T uses $j>0$, so their maxima are fixed by $L_3$. Outside U use C,B,G with these maxima, which forces $L_2$.
* **Last open regime.** R and S have positive mixing weights. F has positive density everywhere, and C and F have slack. On V, A is used with slack. Outside V, G is used with slack. Thus C,F,A force $L_3$ on V, and C,F,G force $L_4$ elsewhere.

All arguments are up to null sets and do not restrict the competitor to a symmetric choice. The active score pairs are unique as unordered pairs in the open intervals. Redundant inactive scores can be discarded. No assertion of uniqueness is needed at a breakpoint. A single fixed pair cannot trace the whole optimum even if the grouping follows the maximizing index anew at each yield. More strongly, a fixed library from which arbitrary subsets of scores may be chosen needs exactly **five** vectors, since these five are distinct by [SC1](CERTIFICATE.md) and all occur in the interiors. Keeping all five active simultaneously is a different optimization.

## SS5 · PROVED · A minimal common success partition

A single common partition with three successes
$$
 U^c,\quad U\setminus V,\quad V
$$
and one separate failure suffices to certify the **whole** curve. At any yield use the SS2 scores on these cells, repeating a score when appropriate. The two ray tests for infeasibility also use U and V. The full decoder gives the matching coarse decoder by forgetting detail. The partition can be chosen once before knowing the yield.

Conversely any fixed finite grouping preserving the optimum for even one demand in the first open regime and one in the last must distinguish all three cells. Apply (1) separately at those two demands. The two finite dual optima exist. SS4 requires each occupied coarse symbol to identify the U membership at the first demand and V membership at the last. Since the grouping is fixed it must encode both indicators almost surely. No shared symbol can occur with positive probability on two different cells, even for stochastic groupings. Thus at least three successful symbols are necessary. Failure is an additional outcome throughout.

This conclusion concerns minimum simulation cost. The cells can be evaluated either by mapping the labels or by measuring their coarse effects. Retaining only them can destroy other information, including the y signal, since the two tests ignore y. For the actual [reconstruction task](ELECTRON.md) the full reported law is retained. A universal two-action criterion for other detectors or arbitrary semiquantum experiments does not follow.
