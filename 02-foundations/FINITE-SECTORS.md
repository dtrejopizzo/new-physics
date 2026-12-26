# A finite orientation test with seven phase settings

## Record check

13 December 2026. [Design](../03-research/phase-039-training-cost/DESIGN.md#finite-triangular-storage), [screen](../03-research/phase-039-training-cost/bibliography/), [routes](../05-meta-and-planning/ROUTES-INDEX.md) through 039-497. Reopen the [two-sector question](SECTORS.md) at a specified finite amplitude. Keep the same crossed pulse, eight inputs, one blank, ten paths, shared encoding and two early requests. Compare ++ and +− at $v=1/4$. The two results below have different encoder constraints. Both optimize over all final POVMs. Neither bounds the sign of the unrestricted optimum difference at this v.

## GOM1 · PROVED · A phase-only realization

The three-by-three sector has eigenvalues $1,1\pm\sqrt{14}/4$ by expansion, so this v is admissible beyond the earlier strict diagonal dominance range. To realize the positive sector sample one row of this table. The entries for x and y are complex numerators divided by five.

| Weight out of 176 | 5x | 5y |
|---:|---:|---:|
| 5 | 3−4i | 3+4i |
| 50 | 4−3i | 4−3i |
| 25 | 4+3i | 3+4i |
| 25 | 5 | 3−4i |
| 25 | 4−3i | 3−4i |
| 30 | 4+3i | 5i |
| 16 | 5i | 5i |

Apply phases $(xy,y,1)$ to the three paths. These are unit modulus. The expected 01,12,02 multipliers are $\mathbb E x=3/4$, $\mathbb E y=1/2$, $\mathbb E xy=-i/4$ by weighted addition. Conjugate all three phases for negative orientation. Use an independent fair overall sign for each triangle and for each of the four isolated paths to kill all other cross terms. Use independent fresh settings, independent of the signal, with no retained mask information accessible to the reader. This simulates the channel. If coherent pure tags are required, a register of orthogonal setting labels with amplitudes equal to square roots of probabilities controls the same operation and is discarded. Classical random settings alone do not certify the microscopic environment.

## GOM2 · NUMERICAL · Preserving the clean population optimum

Require that the encoder also attain the unrestricted common score C when completely dephased, possibly with a different reader. By [GOF](CRITICAL.md) its ten rows must be the ten specified rows up to permutation and phases. Since the noise commutes with rephasing, absorb phases into the reader. In each sector one may optimize a separate POVM because every signal is block diagonal. Compress any reader into its blocks, or join any block readers by direct sum.

Let $f(p)$ be the optimal contribution on three ordered GOF rows p in a positive sector, less their population-only contribution. This includes both requests with incident weights 1/8. Negative orientation gives $f(\bar p)$, where the bar exchanges delay and position signs by bitwise exclusive-or with 3 on each string. Indeed the conjugation in GOL2 transports the rows up to phases and relabels answers. Thus enumerate 720 triples and maximize
$$
 C+f(p)+f(r)
$$
over p disjoint from r for ++ or p disjoint from $\bar r$ for +−. Each case has 151,200 ordered possibilities. The four isolated paths always give their population contributions. The lower witnesses use $p=(12,3,4)$ and physical second triple $(15,0,7)$ in both cases.

| Storage | Enclosure of maximum success |
|---|---|
| ++ | .632557692778–.632557692902 |
| +− | .632557693263–.632557693387 |

**NO-GO GOM3.** The difference is positive but below $6.09\cdot10^{-10}$. The intervals for a worst-case .0001 TV error already overlap even without gate costs. In a success-only comparison a binary correct/incorrect law can move by the whole TV allowance in either direction at these probabilities. Therefore the two worst-case means cannot be separated by averaging more launches under this budget. This does not exclude additional calibration or a richer measurement record.

## GOM4 · NUMERICAL · A paired mixer with a larger contrast

Use the same two physical triples. Apply the certified unitary U on the first triple and its conjugate on the second **in paired phases**. To define those phases, let the rows of the first triple act on the eight bright columns as Z. Choose the phase of each second row so that its amplitudes are $\overline Z$ with the sign columns exchanged on axes 2 and 3. Such phases exist by GOF uniqueness and the input conjugation. Then the same relation holds after the mixers. Leave isolated paths unchanged. The [certificate](finite-sectors.json) stores the unrounded prescription as the polar factor of its third top-level entry divided by $10^{14}$. More precisely, form the complex array W from integer pairs at that scale and implement $U=W(W^\dagger W)^{-1/2}$. The other allowed control interchanges the two triples after mixing. This menu is fixed before disclosure.

Let f and g now be the first mixed triple gains relative to its **original** population contribution for positive and negative orientation. The second has gains g and f. The total for ++ is $C+f+g$ in either order. For +− choose the larger of $C+2f,C+2g$. Both remain above C here. Preserving C at total dephasing is no longer required.

| Mask and routing | Optimized success |
|---|---|
| ++ either | .624913911589–.624913916465 |
| +− original | .625620843198–.625620848074 |
| +− exchanged | .624206979980–.624206984856 |

The contrast between the first two rows exceeds .00070692. Switching the routing reverses its sign, providing a control. The price of this sensitivity is lower absolute success than GOM2 for either mask. No optimality over possible mixers is claimed.

## GOM5 · CONDITIONAL · Electronic protocol

Use the [GNZ3 aperture](SHIFT-GAMES.md) and [GOG4 tail estimate](SPLIT.md). For $\hbar/E_0=1$ ps the pole time constant is .5 ps, the open gate spans 50 ns and the delay magnitude is 2 ps. Keep every blank including gate misses. Require the realized finite-gate report laws, including sorter, mask and reader imperfections, to be independently calibrated within .0001 TV per incident law. These are assumptions. They are not derived specifications of a fabrication process. The gate contribution to the uniform score is at most .00001024 for any frozen strategy. Use the certified lower readers including their completeness residuals. Randomize the arms and sample independently with reset between incidents.

The cut .625266 is above the ++ upper and below the original +− lower by more than .00024 per side after both allowances. With 61 million incident trials per arm Hoeffding bounds each wrong crossing by $\exp(-2\cdot61000000\cdot.00024^2)<.001$. The union bound is .002. A reversal run and calibration are extra. Under the same allowance the exchanged +− upper lies below the ++ lower even after charging both arms. Failure tests the implementation and model jointly. This predicts differences between two prescribed devices, with no claim to experimentally validate a global optimum.

## Certificate audit

Run `python3 -I -S -B 02-foundations/finite-sectors.py` from the root. [Checker](finite-sectors.py), [receipt](finite-sectors.txt). First replay the GOF root with radius $10^{-12}$ per real coordinate. A bright input column moves by at most $\sqrt{20}\,10^{-12}$. The realified rounded mixer Gram differs from identity by less than $10^{-12}$ in row norm. Its polar correction is below $10^{-12}$ in operator norm by singular values. Thus even with both mixers the change in a unit-bounded input vector is below $6\cdot10^{-12}$, using the direct sum norm. A correct effect is a contraction and the blank mass is one minus bright squared norm. Telescoping both costs less than $3\cdot10^{-11}$ in total per arm. Sign transport and row phases apply to exact signals before rounding. The center is used independently for each transported triple.

The five JSON entries are all 720 price pairs in lexicographic row-index order, lower effects for indices 459 and 652, W, the two mixed price pairs and the mixed lower effects. Each pair follows energy–delay then momentum–position. Mixed order is positive then negative. Every entry uses real and imaginary integers scaled by $10^{14}$. For each pair game take each of four lexicographic sign answers starting with ++. Sum the two selected column outer products, apply the triangle mask, divide by eight. The checker symmetrizes realifications toward zero, adds $10^{-12}I$ to prices and effects and divides effects by $1+8\cdot10^{-12}$. Exact leading minors verify price domination, effect positivity and positive remainder. Assign the remainder to the first answer, omitting its nonnegative contribution from the lower bound. The upper bound is the trace of the price by POVM completeness. A block isometry formed from the stacked effect square roots implements each POVM. The isolated path and blank terms are included once.

Selection after inspection. A batched NumPy log-determinant pilot used the GNZ barrier schedule with up to 45 Newton iterations per weight. The initial script had an incomplete function header, corrected before calculation. Weights ended at $10^{-9}$ on the full list and $10^{-12}$ on the two retained triples, since $10^{-11}$ was too coarse for a comfortable comparison. A broad unitary pilot increased contrast at substantial loss of absolute score. The retained search used NumPy default generator seed 251, 300 complex standard normal perturbations of identity at scales .07 through .45, polar projection, then ten offspring per top 30 at scales .08, .04, .02 and .01. Selection maximized the smaller of f−g and (f+g)/2 in the pilot. Final mixed witnesses ended at barrier weight $10^{-10}$. A random search over seven rational phase pairs replaced an unavailable optimization library. Only the exact stored witnesses and checked sums enter the conclusions.

**OPEN.** No bound on the finite-v cost of departing slightly from the clean fallback was used. Can a small allowed loss already expose a detectable contrast when the encoder is optimized subject to that loss? The unconstrained finite-v sign remains open.

## GOM6 · NUMERICAL · Cost of the diagnostic

Define the population penalty as C minus the best score on the same encoder under complete dephasing. Maximize each sign independently on each path at zero coherence. The GOM4 penalty lies in [.017680183610,.017680183691]. A second mixer on triples (4,3,15) and (7,0,12) in string notation has penalty [.000979826740,.000979826821]. Its ++ optimum lies in [.624307232546,.624307237421] and its +− optimum in [.624412917725,.624412922601]. The original TV budget alone masks this contrast. The search failed to meet both the .001 penalty and the original resolution target. It does not exclude another mixer.

The sixth JSON entry contains the second mixer, its price pairs and its lower readers in the same format. The penalty uses the difference of two bright-only contributions since blanks cancel. The original and mixed column norm errors together cost less than $4\cdot10^{-11}$ after telescoping, also for optimized population decisions. After inspection we used the same pilot seed with scales .008 through .11 and offspring scales .03, .015, .008, .004 and .002. A first search on the original triples gave about .000078 contrast. The next search cycled over ordered triples disjoint from their conjugates in lexicographic order, carrying each survivor's triple to its offspring. A broadcasting mismatch in the pilot was corrected by repeating the population baseline for both orientations. The pilot penalized excess over .00099 by a factor five and shortfall of f+g below .0007 by a factor one.

**CONDITIONAL GOM7.** With independently justified .00002 TV instead of .0001, the midpoint of the ++ upper and +− lower leaves more than .000022 on each side after gate and TV. At 7.3 billion independent trials per arm the same Hoeffding bound gives less than .001 per wrong crossing. No evidence of this improved calibration is available.
