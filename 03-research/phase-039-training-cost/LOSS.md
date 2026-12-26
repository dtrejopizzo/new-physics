# A common lower count for stochastic eight-word bright encoders

## Record check

13 December 2026. Continued at 039-75. Reviewed 039 DESIGN, the record and routes through 039-75, FCN1–3, FCH1–5, FCS3–6, FCR3–5 and context matches for quantization and conditional scores. See the [decision](DESIGN.md) and [search](bibliography/) for prior decision and literature comparisons. Reopen 039-68 to 039-70 by charging quantization directly in the information for the **transmitted calibration observation**. In 039-29 an observed score could not replace the conditional score in a physical perturbation. Here the physical devices and the proof of their separation are unchanged. No such substitution occurs.

## FCZ1 · PROVED · Conditional likelihood under compression

Use exactly the seven devices of FCN1–3. For a pure training input let $\zeta=W^{-1}\psi$. On an edge n from the central device, stack the summands of $V\zeta$ and $Y_n\zeta$ for a transmitted label j, multiplying each summand i by $\sqrt{S_{ij}}$. Use $a_j,b_j$ for their norms and $g_j$ for the real inner product as in FCH2. This stacking is only for analysis and has no physical side information. If $a_j=0$ assign zero to $g_j^2/a_j^2$. Assume a uniform probe bound
$$
 \sum_j g_j^2/a_j^2\le \kappa_n .
$$
The bound passes to mixtures by Cauchy–Schwarz or by revealing the mixture index for training. The midpoint q and increments x satisfy $q_jx_j=-2t g_j$. Set $d=4t^2$ and, on positive q, $z_j=d g_j^2/(a_j^2 q_j)$. Since $g_j^2/a_j^2\le b_j^2$, one has
$$
 x_j^2=z_j a_j^2/q_j\le z_j(1+|x_j|-s z_j/d),\qquad
 \sum_j q_j z_j\le \kappa_n d.
$$
Thus FCH1 applies with $d' =\kappa_n d$, $s'=\kappa_n s$. In the arithmetic call use $t'=\sqrt{\kappa_n}t$, leaving the same r. These are comparison parameters only. The physical devices retain the FCN1 parameters. This argument works conditionally at every probe, even with feedback.

The success regions of the six outer devices are disjoint and avoid the central success region, by FCN3. For each outer j with overlap lower bound $B_j$, $B_j\le e^y P_0(S_j)+e^{-y}P_j(S_j^c)$. Summing bounds their average by $.05(e^{-y}+e^y/6)$. Distinct directional costs are allowed. No single angle needs to be simultaneously the cheapest in testing and the least likely error under the center.

## FCZ2 · PROVED · Uniform probe bound by interval costs

Write $u=.3958$, $h=h_n$, $B=B_n$, $C=C_n$ in FCN1. Let $M_b$ be the sum of the bright effects. Scalar least squares on each stacked vector gives
$$
 u^2\sum_j g_j^2/a_j^2
 =\langle\zeta,(B-C^2)\zeta\rangle
 -\min_{\alpha\in\mathbb R^9}\sum_{ij} S_{ij}
       \|(h_i-\alpha_j)P_i V\zeta-P_i VC\zeta\|^2 .
$$
This identity includes every summand, including labels with $a_j=0$. Drop rejection only from the subtracted cost. By $\|x-y\|^2\ge(1-l)\|x\|^2-(1/l-1)\|y\|^2$ at $l=.55$, this cost is at least
$$
 (1-l)\inf_{\alpha\in\mathbb R^8}
 \sum_{i\ {\rm bright}}\min_j(h_i-\alpha_j)^2\langle\zeta,M_i\zeta\rangle
 -(1/l-1)\langle\zeta,C M_b C\zeta\rangle.
$$
Here stochastic processing cannot lower a weighted squared loss below the smallest of the eight bright alternatives at a cell. This step loses the requirement that all angles use the same assignment, so the resulting count needs no assumption on how a stochastic encoder chooses its probabilities.

Use the physical packet map U with Gram G. For $\zeta=Uv$, write $e_1=(1,0,0)^t$ for the first **coordinate**. We lower-bound the infimum by $D|v_1|^2-10^{-6}\|v\|^2$. Keep a fixed subset of scores in $[-2,2]$, replacing the angle by the printed angle in FCN2. The one-sided loss from replacing a true score by its printed value costs less than $10^{-10}\|v\|^2$ in the total quadratic form on this subset after clipping candidate centers to $[-2,2]$, or first clip to $[-2,2]$ on the printed scores and use the distance to the original codebook with the shift bound. More explicitly, for any original centers project each to $[-2,2]$. Its distance to the printed h is bounded above by its distance to the true h plus $7\cdot10^{-12}$. The projected distance is at most 4, so its square exceeds the original squared distance by at most $8(7\cdot10^{-12})$.

For fixed real centers the nearest rule partitions the sorted scalar values into at most eight consecutive runs. Ties can be assigned to the lower center. Round $50h$ to the nearest integer to form nonempty ordered bins. Assign each bin the index of the run containing its last element. This gives at most eight consecutive blocks of bins. In each block drop the first bin. All remaining cells there belong to the same run, because last indices are nondecreasing. This remains true if multiple cuts occurred inside one bin.

For each possible block let $P,R,T$ be the sums of the packet effects $U^\dagger M_i U$ after dropping that bin, weighted respectively by $1,h_i,h_i^2$. If
$$
 \begin{pmatrix}P&R\\R&T\end{pmatrix}
 \succeq w\begin{pmatrix}0&0\\0&e_1e_1^*\end{pmatrix},
$$
then evaluating on $(-\alpha v,v)$ gives the block cost bound $w|v_1|^2$ for every scalar center. This inequality allows even more flexibility than choosing a scalar center. Use the lower w from the integer calculation below. For blocks with failed pivots use zero directly on the true positive cost. Minimize the sum over all partitions. If $c(i,j)$ is the lower price on bins i through j inclusive with zero-based indices, set $d_0(0)=0$, $d_0(r)=2$ for $r>0$. Iterate
$$
 d_k(0)=0,\qquad d_k(j+1)=\min_{0\le i\le j}(d_{k-1}(i)+c(i,j)).
$$
The sentinel 2 cannot improve the returned minima below .005. The result D at the full length after eight passes is valid for up to eight blocks, by induction on the final block.

## FCZ3 · NUMERICAL · Arithmetic and transfer

Use the same digested routines for the raw response and h as FCN2. Round the nine real packet-effect components to units of $10^{-18}$, then round their products with h and its square to that same unit. For each block permute the Hermitian six-by-six matrix to place the leading coordinate of T last. The checker uses integer real and imaginary parts. The update for the trailing entries at pivot k divides
$$
 X_{kk} X_{ij}-X_{ik}\overline{X_{jk}}
$$
by the preceding pivot (one initially), checking exact divisibility. Thus the trailing array is the usual Schur complement multiplied by the current pivot, by induction. If the first five pivots are positive, divide the final diagonal by the fifth pivot and round down to an integer for the last-coordinate bound in these units. Use zero whenever the test fails or that value is negative. Costs are in units of $10^{-18}$ through the recurrence.

Uniform transfer is needed only on the disjoint blocks that use positive prices. Each response column changes in absolute sum by less than $2.3\cdot10^{-9}$ by ALT2. The packet conversion uses a sum of two columns for either population, half a pair for a coherence plus a base-column overlap correction of magnitude below .004 and Gram uncertainty below $10^{-10}$. Thus each complex packet entry changes by less than $5\cdot10^{-9}$ in absolute sum. The selected centers cost at most $4^2$ and the three-dimensional operator norm costs at most three times the largest entry. Rounding at $10^{-18}$ contributes less than $10^{-11}$ in total since there are 8625 rows. These allowances, including the angular change, give less than $10^{-6}$ times $\|v\|^2$ over the whole partition. No error is accumulated for discarded bins or blocks whose true cost is bounded by zero.

The checker verifies $M_b\preceq.45I+.57|f\rangle\langle f|$ by testing the rejection effect in packet coordinates with $10^{-5}I$ slack. Its packet entries have the preceding error bound. Here the packet matrix of the projector is $G e_1 e_1^*G$. By FCN2, $\|C f\|^2\le .0007^2/.995<10^{-6}$. Consequently $CM_b C\preceq.45 C^2+10^{-6}I$. Denote by tildes the packet matrices. Put $v_0=1-.45(1/l-1)>0$. For the angles $0,60,120$ degrees take $r_n=.3936,.3940,.3937$ respectively. The program checks
$$
 r_n^2G-\widetilde B+(v_0/1.005)\widetilde C^2+(1-l)D e_1e_1^*
 \succ .00002 I .
$$
The same moment error bounds as FCN2 hold, since forming moments from rounded packet entries adds at most $10^{-11}$ in each entry. Packet B and C have norm errors at most $6\cdot10^{-6}$ each, the C square below $2\cdot10^{-6}$, and $\widetilde{C^2}\succeq \widetilde C^2/1.005$. These guards, the transfer cost and the extra $10^{-6}I$ above fit inside the displayed margin, using $G\preceq1.005I$. This proves $u^2\sum_j g_j^2/a_j^2\le r_n^2\|\zeta\|^2\le r_n^2$, as claimed with $\kappa_n=(r_n/u)^2$. Negating n preserves this estimate.

## FCZ4 · CONDITIONAL · Result and limitations

At $N=26,300,000$, the three overlap lower bounds exceed .04138311, .04118316 and .04133305. Their average exceeds .04129977 against an allowed .04124226. Hence **at least 26,300,001** incident calibration launches are necessary for the original class. The spectral request alone suffices. This increment uses the bound of eight bright words on every training probe. It does not apply to full raw access. Additional words could reduce the interval price.

The [checker](checks/loss.py) uses standard Python 3.9 arithmetic with the digests in its source. From this phase run `python3 -I -S -B -W error checks/loss.py`. See the [output](experiments/loss.txt). Constants were chosen after inspection. A control scalarization placing a common positive matrix below every bin separately gave prices around .002 at forty bins per score unit. The interval calculation avoids requiring that strong a common matrix at a single value. No claim of a best score, partition, calibration family or optimal count.
