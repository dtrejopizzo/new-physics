# Joint optimization of preparation and calibration on a coherent path

## Record check

13 December 2026. See [design](DESIGN.md), [routes through 039-182](../../05-meta-and-planning/ROUTES-INDEX.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [context](../../01-context/), [prior work and remaining searches](bibliography/), [FCX1](WORDS.md), [FEP1–6](FRONTIER.md), [FFB1–5](ALTERNATIVE.md), [FDO2–4](ORDER.md) and [FDB2](FEEDBACK.md). This supplies the block test requested in 039-182 and the complete cover requested in 039-181. The price, witness, chart, grids and stopping tests were tuned on the model. The comparison is independent of the [universal calibration bound](GEOMETRY.md). Priority remains open.

**Question.** On FCX1 edge zero, can a receiver that preserves one spectral event at nominal calibration attain the best information about the detector shift by changing both the probe and the code?

**CONDITIONAL FGR4.** No, for the stated event, code size and class of probes. In Fisher information per launch for the coordinate x, one fixed calibration-only strategy exceeds .958041. Every qualifying strategy is below .95665 throughout the segment. The resulting strict separation exceeds .001391. Both bounds are one-sided. The [finite decision](ENDPOINT.md) distinguishes the information result from accuracy in guessing a device.

Fix the same three packets, nominal measurement and stationary path as in FEP3. The original detector shift is $x=2\theta\in[0,.000786]$. The zero endpoint includes a quadratic residual and differs from the nominal apparatus used to impose the response. There are 8625 raw bright cells, an arbitrary stochastic assignment to eight bright labels and one dedicated rejection. A strategy can choose any density on the packet span, with no retained quantum system. The assignment must permit a positive decoder for the 90-degree mask of FCN2 on **all signal states** at nominal calibration, with visibility .08 and absolute event error at most .00005. Only the necessary contrast of FEP1 is used. This event belongs to both energy and relabeled positive momentum. The free strategy need not sample it. Each signal hypothesis concerns a law on fresh inputs, separately from the known calibration preparation.

## FGR1 · PROVED · From a full optimization to a finite cover

For fixed assignment S and probe the information is the supremum of a linear combination of the physical word probabilities and their slopes. Write the fitted real coefficient of each word as z. The physical maximum uses the word score and can be attained with $|z|\le73$ by FEP3. Empty words contribute zero. Information is convex in the state for fixed S. Its maximum over unassisted states is bounded by a uniform test on pure inputs. It is also convex in x since all probabilities are affine with constant slopes. A uniform upper bound at both endpoints covers the segment. A witness using fixed coefficients gives an affine lower bound with the same endpoints.

Use packet coordinates for the pure probe as in FCX1. Take any box of [FFB4](ALTERNATIVE.md), with first complex amplitude scaled to one. For an interior v write w for its random vertex with independently rounded real coordinates and $V=\mathbb E ww^\dagger-vv^\dagger$. Write D for the diagonal bound on V, B for the raw majorants and $T=\sum B_i-LQ$. All matrices in this paragraph are exact. A cell may be omitted by using its B directly. Keep the **same** retained subset throughout this box. For each vertex define
$$
 p_i=\operatorname{tr}[(ww^\dagger-D)E_i],\qquad
 g_i=\operatorname{tr}[(ww^\dagger-D)H_i].
$$
The base value is
$$
 w^\dagger T w-\sum_{\rm kept}\operatorname{tr}[(ww^\dagger-D)B_i].
$$
Add the retained terms $2z_jg_i-z_j^2p_i$ weighted by $S_{ij}$. The envelope can use a separate price $\lambda\ge0$ at every vertex, since for any eligible strategy
$$
 \lambda\left(\sum_{ij}y_i S_{ij}d_j-.1017\right)\ge0 .
$$
Here $y_i$ is the rounded synthetic spectral contrast, $d_j\in[-1,1]$ the decoder score from FEP1. Omitted cells and rejection can take the maximum price $\lambda|y_i|$. For retained rejection with positive mass add $g_R^2/p_R$ separately. For the retained bright cells use FEP2. Require positive masses only after the specified numerical truncation below.

If F is the resulting vertex upper bound, the original excess over L, multiplied by $v^\dagger Qv$, is bounded by $\mathbb EF-\operatorname{tr}(VT)$. Indeed the surplus from this replacement contains the nonnegative traces of $D-V$ against the retained residuals $B_i-\sum_j S_{ij}(2z_jH_i-z_j^2E_i)$. Omitted cells have already been bounded on v. Eliminate one coordinate at a time using
$$
 \max_{0\le t\le1}[(1-t)l+tr+4c\,t(1-t)]
 =
 \begin{cases}
 (l+r)/2+c+(l-r)^2/(16c),&|l-r|<4c,\\
 \max(l,r),&\text{otherwise}.
 \end{cases}
$$
Here $l,r$ are paired endpoints and $c=-T_{jj}$ times the squared half-width for the corresponding amplitude. This follows by differentiation. Each elimination allows a different optimizing coordinate for other vertices, an upper relaxation because the other interpolation weights are nonnegative. A raw-only bound uses the same formula on $w^\dagger T w$ alone.

## FGR2 · NUMERICAL · Locating all possible optimizers and fixing a free witness

### Packet data, rejection and localization

Apply [FCX1](WORDS.md) on edge 0 with $s=.000053$, $u=.3958$ and $0\le x\le .000786$. Use the raw cells including rejection. The program [region.py](checks/region.py) repeats the [FCN2](COHERENT.md) ten-place scores on the full synthetic rows before rounding the packet matrices at 19 places. It checks the overlaps and inverts the printed Gram matrix with an exact product check. With $Y_j=G^{-1}C_j$, $P_{ji}=h_{ji}I-Y_j$, form
$$
 D_{ji}=P_{ji}^\dagger A_iP_{ji}/u^2,\qquad
 H_i=\mathrm{herm}(A_i P_{1i})/u,\qquad
 E_i=A_i+s(D_{1i}+D_{2i})+xH_i.
$$
Here $A_i$ is the nominal packet matrix, $Q=G+s\sum_i(D_{1i}+D_{2i})$. Compute both endpoints in integer arithmetic with common denominators. Output Q then $E_i,H_i,B_i,y_i$ to 17 places, three diagonals then real and imaginary parts of upper entries 12, 13 and 23. Positive imaginary part means $M_{12}=a+ib$ for the first pair. The last column is the [FEP1](FRONTIER.md) signed spectral contrast at 90 degrees. Its summed rounding error is below $5\cdot10^{-14}$. Use FFB4 on bright cells for B.

Use tildes for computed quantities. By [FDB2](FEEDBACK.md), holding the rounded scores fixed, we have
$$
 \sum_i\|\delta E_i\|<5\cdot10^{-10},\quad
 \sum_i\|\delta H_i\|<3\cdot10^{-8},\quad
 \|\delta Q\|<10^{-10},\quad
 \sum_{i\ne R}\|\delta B_i\|<1.6\cdot10^{-6}.
$$
Indeed the 19-place nominal rounding costs below $10^{-14}$ in summed norm. FDB2 applies before pooling since it uses absolute raw errors. Its noise estimate bounds a single Cartesian summand as well, since all terms were estimated in absolute norm with $h_1^2+h_2^2\le49$. Before final rounding the bounds for H and joint or single noise are below $2.51\cdot10^{-8}$ and $1.465\cdot10^{-6}$. Divide the latter by $1-x^2/(4s)>.997$ for bright B. Each final matrix family rounding costs less than $4\cdot10^{-13}$ in summed norm.

On rejection set $X=\widetilde H_R+K$ with the only nonzero entries of K given by $K_{23}=.105=-K_{32}$, and put $d=4\cdot10^{-8}$. The program verifies positive pivots for $\widetilde E_R-dI$ and chooses $B_R$ by rounding
$$
 X^\dagger(\widetilde E_R-dI)^{-1}X+(d+10^{-14})I.
$$
It tests the full block with diagonal blocks $\widetilde E_R-dI,B_R-dI$ and upper right X by exact positive pivots in the real representation. Restoring both guards and replacing $\widetilde E_R,\widetilde H_R$ by the physical matrices preserves positivity because the perturbation norm is below $5\cdot10^{-10}+3\cdot10^{-8}<d$. Evaluate the resulting form on $(-zv,v)$ to see that the supplied $B_R$ is itself an exact majorant. No transfer of a nearly singular inverse is required.

At $L=.956$ both endpoint tests give
$$
 \sum_{i\ne R}\widetilde B_i+B_R-L\widetilde Q
 \prec\mathrm{diag}(.06,-.16,-.0097)-.0002I.
$$
The guard exceeds the total transfer. Since the assigned payoff never exceeds the sum of the majorants, any probe giving information at least L must have nonzero first coordinate and, after setting this coordinate to one, satisfy $.16|a|^2+.0097|b|^2<.06$. This covers all intermediate x by convexity for each fixed assignment and probe.

### Free witness on the same edge

Use $WU v/\sqrt{v^\dagger Qv}$ with packet coefficients
$$
 v=(1,.02664286-.06181602i,.08290700-.02400727i)^t.
$$
Assign each bright cell by its computed midpoint ratio $2v^\dagger\widetilde H_i v/[v^\dagger(\widetilde E_i(0)+\widetilde E_i(.000786))v]$ to the nearest of
$$
 -2.64213,-1.38268,-.72949,-.22652,.28054,.71778,1.42027,2.56296 .
$$
Take the earlier index on ties, keep rejection separate and freeze this assignment. Take z equal to the corresponding midpoint ratios after grouping, including rejection. Their magnitudes are below three. These fixed coefficients in [FEP2](FRONTIER.md) give an affine lower bound on physical information over the entire edge. The first row gives the endpoint values before transfer. As sensitivity checks the other two rows instead freeze assignments selected by ratios at an endpoint and refit z at the midpoint for each. The last two columns are upper bounds on the summed absolute nominal signed responses in the computed rows, including rejection. All four columns use billionths, rounded outward.

| Assignment selected at | Left lower | Right lower | E upper | TX upper |
|---|---:|---:|---:|---:|
| Midpoint | 958041687 | 958074547 | 7279149 | 170841129 |
| Left | 958041526 | 958074463 | 7271227 | 170872914 |
| Right | 958041687 | 958074547 | 7279014 | 170841079 |

For unit packet coefficient norm the numerator transfer costs at most $6(3\cdot10^{-8})+9(5\cdot10^{-10})$. The computed endpoint lines are below one in magnitude (also immediate from the common raw operator bound). The denominator contributes at most $10^{-10}$ more before dividing by the true Gram floor .995. Thus $2\cdot10^{-7}$ suffices and the first line exceeds .958041 throughout. The E responses violate the necessary .1017 condition. The TX responses exceed .156, which alone does not establish feasibility. This is a calibration-only witness.

Deterministic computation from the phase directory with Python 3.9.6 and the reviewed C11 helper, using `python3 -I -S -B -W error checks/region.py`. Both integer streams are passed directly to the compiled helper. During discovery the orthonormal pilot state was converted to packet coordinates and rescaled at the first component. The trial expectation that both E and TX would fall short failed for TX. The first exact trial stopped after printing the midpoint response because of that exploratory TX test. It was removed and TX is reported without a feasibility inference. The skew, probe, centers and threshold followed inspection.


## FGR3 · NUMERICAL · Directed cover on the two endpoints

The [integer helper](checks/cover.c) starts from $|\Re a|,|\Im a|\le5/8$ and $|\Re b|,|\Im b|\le5/2$. The FGR2 chart inequality covers its exterior. Every subdivision bisects all four intervals, with all 16 closed children tested. For the interior computation put $L=.95662$. The helper first tests the raw majorant. For surviving boxes at depth at least two, keep a cell only if, for every vertex, its corrected mass is positive and at least .45 times the subtracted diagonal mass, its floor in the working units is positive, and the absolute truncated slope is at most 15 times that floor. These are sufficient selection rules only. Failure leaves its full majorant and price in the bound. Removal is common to the box.

**Transfer with possibly indefinite rounded matrices.** On any subset, for the true fitted coefficients bounded by 73, write
$$
 \eta=146(3\cdot10^{-8})+73^2(5\cdot10^{-10})+
       1.6\cdot10^{-6}+10^{-10}.
$$
The difference on the original v between the physical objective with omitted majorants and its rounded counterpart, including the metric, is at most $\eta\|v\|^2$. On the retained set, the rounded residuals in FGR1 may lose positivity. Their total negative charge against $D-V$ is at most $\eta\operatorname{tr}D$, by the same summed operator errors and positivity of the true residuals. The rejection majorant itself needs no transfer. As
$\operatorname{tr}D\le 2[(5/8)^2+(5/2)^2]/16<1\le\|v\|^2$
at these depths, the total allowance is at most $2\eta\|v\|^2$. Raw pruning needs only the first allowance. The true Gram floor .995 gives $.95662+2\eta/.995<.95665$.

**Directed computation.** Coordinates are integers divided by 16384. All tested vertices are exactly representable. Matrix inputs use units of $10^{-17}$, with the score contrast rounded in the same units. Calculations on the tree use units of $10^{-12}$. Round the quadratic base terms and the coefficients of the variance correction upward. At a retained cell round p down, truncate g and the signed price toward zero. Before relaxing the true fitted scores, pay $147\cdot8626$ working units per vertex for the slope and price combined, including omitted prices. The factor is $2(73)+1$. Rejection is optimized separately and its ratio rounded up. Use the exact threshold times the selected price. After this error allowance one can refit the coefficients without the bound of 73 on the retained integer data.

For fixed assignment S with positive retained word mass, the best coefficient is its retained slope divided by its mass. Clip each coefficient to $[-A,A]$ and round to the nearest grid point of spacing $1/G$ including the endpoints. The resulting loss is at most
$$
 \sum_{\rm kept\ bright}
 \left(\frac{(|g_i|-A p_i)_+^2}{p_i}+\frac{p_i}{4G^2}\right).
$$
This follows from the square identity and Jensen on squared distance as in FFB2. Centers outside the interval clip to exact nodes, so no cross term is needed. Empty words remain allowed. Use the [suffix bound](FRONTIER.md) after sorting. The first attempt at every vertex uses $(G,A)=(9,4)$ without price. If necessary, use $(18,6)$ without price or $(30,6)$ at price .030 when depth is at least five and omitted prices plus rejection do not exhaust the threshold. The comparison is valid for each such choice individually.

**Transition audit.** Number grid indices from zero through $m-1=2GA$. For a transition from index i to j write $t=i+j$, $d=j-i$ and $\sigma$ for half the new sign minus half the old sign. With $r_l$ the signed price on retained cell l, its upper increment in grid-square units is the positive part of
$$
 d[2Gg_l+(m-1-t)p_l]+2\sigma G^2 r_l .
$$
The positive terms occupy a prefix in t. The helper accumulates their intercepts and slopes by final index and sums backwards, including zero gap. Without a sign change, compute at gap one and multiply by d. Otherwise the summed increment at fixed t is convex in d. Start at gap zero, advancing from k by $1+\lfloor k/2\rfloor$ up to $m-1$. Between consecutive computed gaps use the chord, rounding its slope upward. This holds even when the auxiliary endpoints are not grid pairs at that t. The recurrence takes maxima over every predecessor index and sign at seven successive extensions. Ties, coincident centers and repeated signs are included. A built-in test checks all 273 increments of a separate 13-node instance against direct positive-part sums, including at least one strict interpolation relaxation. The final rounding of the variance peak also has three controls.

**Range.** Matrix and score inputs have absolute column sums checked at most two in the original units. Each outer coefficient vector, including the diagonal subtraction, has one-norm below 40 in its unscaled units. Dot products and the quadratic peak evaluation use signed 128-bit integers with intermediates below $10^{34}$. After truncation the code enforces $\sum p_i,\sum|g_i|\le20$ and $\sum|r_i|\le1$ before the dynamic program. The largest index difference is at most 360. The largest prefix length product is bounded by $360(20)(720)10^{12}$. Each transition is bounded by $(8400d+1800)10^{12}+360$ even with interpolation. Along a path gaps sum to at most 360, and the initial magnitude is at most $864900\cdot10^{12}$. Thus the recurrence stays below $3.91\cdot10^{18}$ in magnitude. The clipping sum costs at most $300\cdot10^{12}+8626$ using the selection ratio. All these fit in signed 64-bit storage. The expression for the denominator of the base uses $10^{10}\cdot16384^2$.

| Endpoint x | Boxes visited | Terminal boxes | Largest depth | Raw only | Coarse | Finer unpriced | Priced |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 4529 | 4246 | 7 | 322 | 2146 | 64 | 1714 |
| .000786 | 4801 | 4501 | 7 | 312 | 2272 | 69 | 1848 |

See the [receipt](experiments/region.txt). Every leaf has a strictly negative computed upper bound before physical transfer. Each visit either prunes or makes all 16 recursive calls. The identity $15\,\#\text{visits}+1=16\,\#\text{leaves}$ is an independent count check. No sampling of interior states is used.

## FGR4 · CONDITIONAL · A price for a common response after optimizing both choices

At each endpoint FGR1–3 give a physical information ceiling of .95665 even for arbitrary bright assignments under the necessary nominal E response. The same free input and midpoint assignment achieve a lower bound above .958041. Convexity and the common affine witness extend these bounds to every x, giving a gap greater than .001391 in the achievable optima. This also covers a sampler for either complete pair, since both include that event. The fixed four-group construction in FFB1 ensures the single-event class is nonempty.

The gap is invariant under common unitary changes of representation of all states and effects. It is reported in coordinate x. Under smooth reparametrization both informations acquire the same squared Jacobian. The strict ordering survives wherever the Jacobian is nonzero. The ratio of the optimal constrained to free information is below $.95665/.958041$. No value for the optimum of either arm is inferred beyond these inequalities.

**Finite inference.** Apply [FDO2–3](ORDER.md) to any prior on the segment with positive variance. At its current mean the expected decrease of posterior variance is the current variance squared times the information there, by affine dependence. The one-step difference in mutual information follows by integrating the difference of second derivatives of negative output entropy. For multiple calls replace adaptive calls in reverse order, conditioning on the common prefix and the independent free suffix. All nonnull events have common support by the score bound, so a finite history preserves nonzero prior variance. The free protocol strictly improves both quantities at every positive finite horizon compared with any strategy meeting this response at every admitted history, even if its probe and qualifying assignment can vary. This ordering does not determine every decision loss. See [FGD1](ENDPOINT.md) for a one-call countercontrol.

## FGR5 · NUMERICAL · Moments needed for an ordinary decision

Work at the original midpoint $x=.000393$. For every unassisted probe, let X be a raw score with probability weights from that midpoint. The moment bounds are
$$
 \max(\mathbb E X_+^3,\mathbb E (-X)_+^3)<2.4,\qquad \mathbb E X^4<105 .
$$
They also hold after stochastic grouping because each grouped score is a conditional mean. For a pure input tested by v write $p=v^\dagger E_i v$, $g=v^\dagger H_i v$ on a bright cell. For either sign use $z=\pm g/p$ with the same sign in $\gamma=\pm h_{1i}/u$, so $|\gamma|<18$. Zero-mass cells have zero slope. Set $r=\gamma_+$. On $|z|\le73$,
$$
 z_+^3\le r^3+3r^2(z-\gamma)+(73+2r)(z-\gamma)^2,
$$
$$
 z^4\le \gamma^4+4\gamma^3(z-\gamma)
 +(73^2+146|\gamma|+3\gamma^2)(z-\gamma)^2.
$$
The first follows by factoring the Taylor residual for nonnegative arguments. At negative center and positive input, $73(z-\gamma)^2$ suffices. At positive center and negative input the polynomial is nonnegative at zero and increases going left. The second follows by expansion. Multiply by p. In the quadratic remainder replace $p z^2$ by the midpoint B form of FFB4, retaining the linear and constant terms. The checker uses the left bright B divided by $1-x^2/(4s)$ for this purpose. On rejection the two strict matrix inequalities $.2E_R\pm H_R\succ0$ have guard $2\cdot10^{-7}$, so use $.2^k p_R$ for order k.

Summing the three matrix majorants in the sense of one sum per tested moment, the exact pivot checks on the rounded data give upper bounds $2.39,2.39,104$ times the rounded metric respectively. For the cubic the absolute coefficients of E,H,B are below 50000, 5000, 110. For the quartic they are below 4000000, 360000, 9100. The FGR2 errors and the .995 metric floor cost less than .01 and 1 respectively. Convexity of the perspectives extends this to arbitrary mixtures. In the initial range audit the quartic first-order allowance of 350000 failed the conservative triangle estimate 350928. Replacing the allowance by 360000 leaves the decision unchanged.

For the free witness, every computed midpoint word mass exceeds .006, each absolute score is below 2.7, and zero-based words 2 and 5 have probabilities above .175 with scores in $(-.739,-.721)$ and $(.711,.729)$ respectively. FGR2 bounds the change in each normalized probability by $10^{-9}$ and each slope by $4\cdot10^{-8}$, hence the ratio changes by less than .00001. This gives the physical estimates used in [FGD4](ENDPOINT.md).

## FGR6 · NUMERICAL · Limits of the free code for the other observables

### Additional time and position tests for the free code

Use [QN1](../phase-032-three-packets/NINE.md) column numbers 0 to 8 including the base column. For a tighter test of either Fourier window let
$$
 K=P_{g_T}-1.098P_{g_X}+.098P_f-
 (|g_T\rangle\langle f|+|f\rangle\langle g_T|).
$$
The first two packets are orthogonal, so K is traceless and its trace norm is at most $1+1.098+.098+2=4.196$. The raw signed contrast is $R_1-1.098R_4-R_2$ by QN1. For the time window and the complement of the position window in [FEP1](FRONTIER.md), the [printed T](../phase-037-marginal-error/experiments/eight.txt) and [X](experiments/share.txt) rows give necessary responses above
$$
 .16(.955475135+1.098\cdot.014588719+.003734685)-.0004196-10^{-6}>.1555,
$$
$$
 .16(.040207056+1.098\cdot.959287761+.005437163)-.0004196-10^{-6}>.1753 .
$$
The $10^{-6}$ guard covers $10^{-8}$ per target entry, $2.3\cdot10^{-9}$ in summed absolute error per nominal column and final rounding. Although the old TX contrast exceeded .156, the traceless contrast on the free midpoint assignment has absolute capacity below .134285. The same capacity on either endpoint-selected assignment is below .134386.

A second time test uses $K'=P_{g_T}-1.098P_{g_X}-.037P_f$, giving trace $-.135$, trace norm at most 2.135 and contrast $R_1-1.098R_4-.135R_0$. For the time event A write $a=\langle f|A|f\rangle$, $b=.955475135$, $c=-.014588719$ and $e'=10^{-8}$. By positivity of the complement, $a\le1-b+e'$. The ideal signed response is bounded below, before rounding the target slopes, by
$$
 .16(b-1.098c)-.135\left(.16a+\frac{1.84(3a+b+c+2e')}{3\cdot.995}-1\right)
$$
up to the slope error $.16(2.098)e'$. This uses the FEP1 upper trace bound. Subtracting $.0002135+10^{-6}$ for the TV allowance, slope and synthetic errors leaves more than .199. The corresponding free capacities for all three assignments are below .15. These tests exclude those individual codes. A bound on all codes requires a separate global optimization with the same response constraints.

Selection followed inspection of the old TX capacity. Holding the time coefficient at one, first intersected pairs of zero-word-response lines in the two remaining population coefficients. The position test did not exclude the free code in that scan. Adding one coherence and checking triple intersections motivated the traceless trial. Only the displayed rational tests enter the result. The [region checker](checks/region.py) regenerates the contrasts directly from the synthetic rows.
