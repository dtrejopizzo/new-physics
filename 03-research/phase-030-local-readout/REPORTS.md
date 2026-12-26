# Three bright reports and a rejection

## Record check

13 December 2026. This is the [post-inspection extension](DESIGN.md) of the depth test. Read [the circuit](FILTER.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md) through 029-24, [brief](../../01-context/RESEARCH-BRIEF.md), [NP2](../phase-029-finite-collection/PASSIVE.md), [ND1–4](../phase-029-finite-collection/DECISION.md) and [GX1–GX2](../phase-028-orbital-readout/RECOVERY.md). Searches included single-setting tomography, joint verification and recovery, position tomography, four events, overlapping subspaces, prior information and conditions on differences of states. See [JP5](../phase-029-finite-collection/bibliography/PRIORITY.md) and [QA30g](bibliography/PRIORITY.md). The angular assignment and the counterexample to decoding without the code label were chosen after seeing the bin laws. No global optimality of the grouping is claimed.

## LR1 · Definition · A single rule on two specified spans

Use the same energy amplitude f as [NP1](../phase-029-finite-collection/PASSIVE.md). The two alternatives are
$$
             g_T=e^{2\pi i u} f,\qquad g_X=e^{-32i\sqrt u} f .
$$
The positive-energy input is in a known two-dimensional span of f and one g. This label can be supplied **after counting**. The two choices represent a delay by T and a displacement by $32\ell_0$ at equal laboratory time in the quadratic continuum convention of GX1. Their interpretation requires the same calibrated spectral interface. Every measurement is an ordinary four-outcome POVM. Reconstruct the orbital density matrix from repeated preparations, then obtain its two marginal distributions for the chosen problem. This produces no joint eigenvalues of position and momentum.

For every choice of k and starting matching in LF1, record which terminal **bright pair** or singleton fired. A lookup table assigns it to one of three bins. Give every other event the fourth report, including a missed reference. Thus the fourth effect is exactly the orbital rejection effect, regardless of the grouping. The settings and positions are internal to the receiver. Only four values leave it.

To build the lookup table, propagate both known alternatives numerically. On rung i let $t_i$ be the stored target pair from LF1 and $h_i$ the corresponding pair of a given stored alternative. Write its ratio on the first row as $x_i=\langle t_i,h_i\rangle/p_i$. The aligned amplitude on that row is $\sqrt{p_i}$. In a reflected block B of the matching replace
$$
             x_i\longmapsto 2z_B-x_i,\qquad
 z_B=\sum_{i\in B}p_i x_i\big/\sum_{i\in B}p_i .
$$
The last layer counts, with bright amplitude $z_B\sqrt{\sum_{i\in B}p_i}$. Compute both terminal ratios $z_T,z_X$ before deployment. Assign the nearest of the angles $0,2\pi/3,4\pi/3$ to
$$
                        z_T+(-1+3i)\overline{z_X}/2 .
$$
Use the integer comparisons in [the program](checks/filter.py) for zeros and boundaries. These comparisons define the table even if a numerical template falls extremely near a boundary. No dependence on an unknown preparation is required. The 8625 distinct setting and block cells use 2432, 3805 and 2388 assignments. The table needs 17250 bits at two bits per cell, excluding control schedules. It uses no additional coherent layer or third rail.

**Development.** Two simple cuts on terminal position alone gave a poor inverse. An exploratory binary64 scan of consecutive cuts gave a worst upper estimate near 35, using the loose norm $|b|+1.005|c|$ below. A start-dependent displacement of the cuts still gave about 33. A scan of three angular sectors for sums of the two template ratios, with or without conjugation, suggested the fixed assignment above. These exploratory comparisons do not exclude another simple partition. The calculation below checks the chosen assignment independently of its selection. The first exact inverse check combined different last-bit rounding of the independently computed rejection cross term and of the three accepted sums. This broke the exact zero-sum identity. Define the fourth row by complement and separately compare with the spectral calculation to below $10^{-28}$. No measured values were fitted.

## LR2 · PROVED · Exact condition number of a calibrated code

Use $m=\langle f,g\rangle$, $|m|<1$. In the right-linear convention write
$$
 \rho=a|f\rangle\langle f|+b|g\rangle\langle g|+
       c|g\rangle\langle f|+\bar c|f\rangle\langle g|,\qquad
 a=1-b-2\Re(mc).
$$
For report j let $x_j,y_j$ be its two pure probabilities and $z_j=\langle f,E_jg\rangle$. The row maps $(b,\Re c,\Im c)$ to the increment from $x_j$ by
$$
 B_j=(y_j-x_j,\ 2\Re(z_j-m x_j),\ -2\Im(z_j-m x_j)).
$$
For a traceless change in coordinates $v=(b,\Re c,\Im c)$ the trace distance equals
$$
        d_m(v)=\sqrt{(1-|m|^2)(b^2+2b\Re(mc)+|c|^2)} .
$$
Indeed the determinant of the operator on the span is the determinant of its coefficient matrix times the determinant of the Gram matrix. The eigenvalues of a traceless two-by-two Hermitian matrix are opposite. For the first three rows invertible, let $v_j$ be columns of their inverse and $v_4=0$. The **exact** maximum ratio of trace distance to report total variation is
$$
                           K=\max_{j,l}d_m(v_j-v_l).
$$
Match positive and negative masses of a zero-sum report difference to express a unit variation as a convex combination of pair differences. Conversely every such pair direction can be scaled sufficiently small about the full-rank maximally mixed state. This also proves necessity of rank three. Tomography requires all three real directions, and good binary performance by itself controls only one.

## LR3 · NUMERICAL · Reproducible predictions before additional erasure

The [receipt](experiments/filter.txt) gives the complete real response matrices. The nominal false rejection is about .00002813. All launches enter the denominator. Each classification task has two equiprobable preparations f and its listed alternative.

| Quantity | Delay T | Translation by 32 natural lengths |
|---|---:|---:|
| Rejection of g | .618800 | .563626 |
| Equal-prior accuracy | .809386 | .781799 |
| K for computed matrix | 5.65269 | 5.48104 |
| Second minus third report, negative phase control | .098968 | .156400 |
| Second minus third report, positive phase control | −.140201 | .065462 |

The held states are proportional to $f+(1\pm i)g/2$ with their respective true normalizations. The phase controls were excluded from constructing the lookup table. The three accepted outcomes are each more probable under f in the two comparisons. The likelihood decision guesses g on rejection alone and f otherwise, with success $(1+q_g-q_f)/2$. All four outcomes are used to reconstruct coherences. These tests change the alphabet, band occupation, reference and resources from [Paper 02](../../04-papers/02-optimal-capture-modes/). Its two-sign optimum is not a comparator. Relative to [ND2](../phase-029-finite-collection/DECISION.md) this receiver uses timed coherent mixing on stored sites. It requires neither a large density coupling nor the 3079-layer trine synthesis. It has no demonstrated advantage over all receivers with the same controls.

## LR4 · CONDITIONAL · Arithmetic and control margins

Each normalized input and reference vector has Euclidean error less than $3\cdot10^{-8}$ before the stored circuit, and $|m|<.004$ with error less than $10^{-9}$ by NP5. For any fixed setting the accepted matrix elements are inner products of projected vectors. Errors are below $10^{-7}$ per element before the common reference factor and below $2\cdot10^{-7}$ after including it. The lookup rule is fixed at its computed value, without a smoothness assumption about changing bin assignments. For the integer ratio update the coordinate error of rounding the weighted average is at most $\sqrt2\cdot10^{-40}$. In the weighted norm $\sum p_i|x_i|^2$ (squared), each reflection is isometric and each bright projection contractive. Thus the added norm error after 25 steps is below $10^{-37}$. For the independent spectral check the recurrence applies $P^{-1/2}S P^{1/2}$, a contraction in this norm. Local integer rounding below $10^{-38}$ in norm propagates by second-kind polynomials of norm bounded by the index plus one, for a total below $10^{-33}$ through degree 49. The arithmetic checks on the table use exact fractions. The error in any of the first three B rows is below $2\cdot10^{-6}$ per coordinate. Since $d_m(v)\ge .997\|v\|_2$ for these overlaps, the effect on total variation is below $.000011\, d_m(v)$, using the complementary fourth row. Changing m by $10^{-9}$ in the formula for $d_m$ changes that norm relatively by less than $10^{-8}$ by the same lower bound. The printed accuracy and held probabilities are sufficient to within .00001 before systematic errors. For the held states use the denominator $1.5+\Re m\mp\Im m>1.49$.

Assume a single linear calibrated orbital law including every loss and a uniform additional TV cost at most .0005 as in LF4. The change on a difference of two inputs is at most $.001d_{\rm tr}$ by its trace-zero decomposition. The certified numerical coefficients are below 5.66. Even allowing a ceiling of 6, their lower variation margin after these perturbations exceeds $1/6-.00102>1/7$. Thus the actual inverse is **below 7**. With the optional known independent $4/5$ whole-report retention and common replacement, the inverse is **below 9**. The rejection threshold for verification applies before that optional channel. Under the independent, exactly calibrated sampling assumptions of [GX5](../phase-028-orbital-readout/RECOVERY.md), four million incidents in a single known code give trace-distance error below .018 for the closest-law estimate, with failure probability below .005. Calibration uncertainty requires its own budget.

**Electronic check.** At T = 100 ps, keep the same clock, held phase and reference supply for the negative and positive controls. In the delay code use scores +1 for report two, −1 for three and zero for the others. With the declared TV budget the means should be above .097 and below −.138 respectively. At 10000 independent shots per sign, a reversal of either sign costs at most $2\exp(-10000(.097)^2/2)$ under the model by the bounded-increment argument of [YT1](../phase-027-memory-witness/TEST.md), before optional erasure. For translation the means differ by more than .088 under the same budget. Randomize the relative phase, swap the two internal spin labels, reverse the chosen phase and record the spectrum and arrival clock separately. A spectator dependence at equal orbital preparation would invalidate the model. Successful probes cannot certify the whole continuum promise or prove an extra constituent.

## LR5 · PROVED · Withholding the code can defeat even exact statistics

The same four reports need not determine which of the two codes was used. The general difference-of-states test is in [Heinosaari, Mazzarella and Wolf, v3, Proposition 2](../../00-references/local-readout/1109.5478v3.pdf). Here is a quantitative obstruction.

Let two distinct two-dimensional subspaces intersect in the line of f. On each suppose a common four-report measurement has inverse coefficient at most K. Let its fourth effect Q have $q_f\le a$, and on either orthogonal unit direction h within the two codes let $q_h>q_f$. Suppose $2K\sqrt a<1$. For any
$$
                         0<t<(1-2K\sqrt a)/K^2
$$
there are two distinct input density operators, one in each span, yielding exactly
$$
                  p(f)+(-t/3,-t/3,-t/3,t).
$$
**Proof.** Invert the indicated increment in the real space of traceless Hermitian matrices on each span. The map is onto since it is injective between three-dimensional spaces. In the orthonormal basis $(f,h)$ the inverse has diagonal $(-b,b)$ and off-diagonal pair of modulus $|c|$ with $b^2+|c|^2\le K^2t^2$. This bound applies to every traceless matrix by taking small perturbations around a full-rank state. Positivity of Q gives $|\langle f,Qh\rangle|\le\sqrt a$. Consequently $b(q_h-q_f)\ge t-2Kt\sqrt a>0$, so $b\ge t(1-2K\sqrt a)$. Adding the increment to F produces trace one and determinant $b-b^2-|c|^2>0$. The two states have different supports and the same law. This proves the claim even with indefinitely many independent repetitions.

For our codes the functions $1,e^{2\pi i u},e^{-32i\sqrt u}$ are linearly independent on the band. Extend a putative relation analytically in $\sqrt u$ and differentiate at zero to eliminate the last term, then vary u. Under LF4 and LR4 use $K=7$, $a=.000529$, $q_h\ge.2495$ and $t=.01$. In the nonorthogonal coordinates of LR2 the calculated examples are

| Code | a in the state expansion | b | Re c | Im c |
|---|---:|---:|---:|---:|
| Delay | .98383896 | .01616104 | .00029308 | −.00004399 |
| Translation | .98224945 | .01774295 | −.00081584 | −.00061419 |

The entries are illustrative rounded values for the computed map. Exact equality for the physically perturbed map follows by taking its own inverses. The common replacement channel preserves the equality. This is a limitation of four reports with both a small false-alarm bit and the specified conditioning, independent of the depth of a particular implementation. The minimum report count for uniform recovery on the union remains open.
