# How many reference electrons does a known internal space cost?

## Record check

12 December 2026. Read the [entry](../../README.md), [rules](../../GUIDELINES.md), [brief](../../01-context/RESEARCH-BRIEF.md), [status](../../05-meta-and-planning/02-STATUS.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [goal](../../05-meta-and-planning/05-GOAL.md), [routes through 027-27](../../05-meta-and-planning/ROUTES-INDEX.md), [claims](../../05-meta-and-planning/CLAIMS.md), [design](DESIGN.md), [WM1–WM4](../phase-027-memory-witness/MOTION.md), [YH2](../phase-027-memory-witness/CLOCK.md) and [YT1–YT2](../phase-027-memory-witness/TEST.md). Searches included orbital comparison, exchange, singlets, cyclic interference, number detection, delay and partial distinguishability. The passive restriction reopens 027-15, 027-17, 027-18 and 027-21. The fixed packet in the attaining constructions, singlet across distinct ports, small particle numbers and error budgets are additional choices after inspection.

**CITED.** The closest construction found is [Piccolini et al., v2, pp. 2–4 and 6–7, especially Supplemental Note II](../../00-references/orbital-readout/2312.17184v2.pdf). They combine an antisymmetric input with cyclic symmetry in bosonic singlet preparation, including a three-port probability of $1/3$. Compare [Chefles, Andersson and Jex, v4, pp. 10–11, (5.14)](../../00-references/orbital-readout/quant-ph-0402125v4.pdf) on antisymmetric comparison, [Dittel et al., v2, pp. 2–4](../../00-references/orbital-readout/1801.07014v2.pdf) on permutation suppression, [Stanisic and Turner, v1, pp. 1–3](../../00-references/orbital-readout/1806.01236v1.pdf) on tracing out inaccessible labels and [Robbio et al., v1, pp. 4–6](../../00-references/orbital-readout/2609.37620v1.pdf) on Fourier readout of cyclic symmetry. These are selected passage checks. See the [catalogue and journal links](../../00-references/orbital-readout/) and [phase review](bibliography/). The singlet and permutation methods have precedents. The bounds below concern a specified fermionic minimax test. No priority or implementable hardware claim.

## Resource convention

Use the filled inert sea, equal dispersions and positive-energy space of [WM1](../phase-027-memory-witness/MOTION.md). One signal enters port 0. Every excess electron has the same **known** internal space $K=\mathbb C^d$. Use exactly r independent-of-signal reference electrons in other ports. The target orbital $\phi$ is the normalized WM1 packet in $du$. In GK2–GK4 allow any density on $\bigwedge^r(L\otimes K)$ where L includes both the auxiliary paths and the whole orbital space. This includes entanglement within the references. GK1 and GK5 use the narrower supply of identical orbitals $\phi$. No correlated external memory or information about the signal is available. Shared random settings are allowed if fixed independently of the input. The receiver is any stationary passive path unitary at each energy, identical on K, with any finite number of extra empty excess inputs. Count positive-energy particles in the output ports, optionally resolving energies, ignoring K. Classical processing includes randomized decisions. No rejection trials are discarded. The filled seas below the common edge are unchanged under the path rotation. Single-particle energy is multiplication by $u h_{\rm P}/T$ on the maximal domain, and the many-body excess energy is its spectral sum. The scattering operators and effects are bounded. No local time gate or internal analyzer is used.

Put $P=|\phi\rangle\langle\phi|$. Let $\alpha$ be the largest rejection probability on $P\otimes K$ and $\beta$ the smallest (infimum) on $P^\perp\otimes K$, using the ranges of the projections. All upper bounds already hold if the alternatives are restricted to the WM1 band with arbitrarily large delays allowed. The constructions work on the full positive line for a constant scattering matrix and ideal excess counters. A finite-band implementation can instead measure whether there is an outside-band particle, since all references in the constructions lie in the band. Assign the same rejection coin as for an orthogonal input there. This gives the same effective operator, also on coherent superpositions across the boundary.

## GK1 · PROVED · A passive Fourier test

Let $1\le r\le d$, $N=r+1$. Place one reference electron in each of ports $1,\ldots,r$ with a totally antisymmetric internal state on r chosen orthogonal labels. In the order of the input ports its internal tensor is
$$
 (r!)^{-1/2}\sum_{\pi\in S_r}\operatorname{sgn}(\pi)
 |a_{\pi(1)}\rangle\cdots |a_{\pi(r)}\rangle .
$$
This is a coherent superposition of Slater configurations in the same port order. Simply populating the ports with different labels does not prepare it. The singlet is charged here as an input resource, with no conditional success assumption for producing it. The total excess reference energy has mean $r(21/20)h_{\rm P}/T$ and upper edge $r(41/20)h_{\rm P}/T$. Only the receiver is required to be passive.

Mix the N ports by the constant unitary $F_{jk}=e^{2\pi i jk/N}/\sqrt N$ with indices starting at zero. For measured occupations $n_j$ reject exactly when
$$
                  \sum_{j=0}^{N-1} j n_j=0\pmod N .
$$
This uses number resolution but no energy subdivision. If $\Pi$ projects onto the chosen r labels, the rejection effect on the incident electron is
$$
                    E=\frac{I-P\otimes\Pi}{r+1}.                \tag{1}
$$
In particular at $r=d$ it is the required orbital complement times identity on the whole internal space, with coefficient $1/(d+1)$. The two examples are a doublet with two references and three ports giving $1/3$, and a triplet with three references and four ports giving $1/4$. An additional orthogonal label gives the full orthogonal-input rejection even on $\phi$.

**Proof.** Fourier conjugation turns the measured root of unity into the cyclic shift of input paths. Thus the zero residue measures the projection onto the invariant part of that shift. On one electron per input, ordering the creation operators again gives the internal-and-orbital tensor cycle with the fermionic sign $(-1)^{N-1}$. The signed average over the N powers of the cycle, acting on the already antisymmetric last r factors, is the full antisymmetrizer. Indeed the powers represent the cosets of the subgroup fixing the first slot, whose signed average already fixes the tensor. Projecting a unit vector $\psi$ tensored with the normalized wedge of the r orthogonal vectors $\phi a_j$ onto the full wedge therefore gives squared norm $(1-\sum_j|\langle\phi a_j,\psi\rangle|^2)/N$. The parallel components are killed and the remaining component has N orthogonal placements. This proves (1), including mixed states and correlations with an untouched spectator by linearity.

For $r<d$ choose a uniform subset of r labels in a fixed basis before each trial. The mean of $\Pi$ is $(r/d)I_K$. Hence the full effective test is internally blind with
$$
          \alpha_0=\frac{d-r}{d(r+1)},\qquad \beta_0=\frac1{r+1}.
                                                                  \tag{2}
$$
False rejections here are genuine costs even with a perfect source.

## GK2 · PROVED · A path bound including dispersive scattering

For every fixed $r\ge1$ the following two inequalities hold throughout the declared class,
$$
       \beta-\alpha\le\frac{\sqrt r}{2d},\qquad
       (1-r/d)\,\beta\le\alpha \quad (r\le d).                   \tag{3}
$$
In particular a test with uniform separation $1/2$ needs at least $d^2$ reference electrons in this model. This is a necessary cost. The argument allows arbitrary path states and any energy-dependent mixing or coarse graining as specified above.

**Path reduction.** Use N ordered tensor slots for the antisymmetric first-quantized state. For this reduction a path slot **includes its orbital**, leaving only K to be traced out. Keep the orthogonal sum of spaces $V_i$ with precisely slot i in path 0 with orbital $\phi$ and the rest in auxiliary paths with unrestricted orbitals. Denote the transposition of these full path slots i and j by $S_{ij}$, mapping $V_j$ to $V_i$. Let $A_i$ be the unit-trace path density when the signal is inserted at i and the auxiliary internal factors are traced out. Permuting the other slots leaves $A_i$ invariant as a density because the reference state is fermionic. In particular $A_i S_{ij}=S_{ij} A_j$. Define two operators on this sum by blocks,
$$
       W=\bigoplus_i A_i/N,\qquad J_{ii}=0,\quad J_{ij}=S_{ij}|_{V_j}\ (i\ne j).
$$
Then $WJ=JW$, $\operatorname{tr}W=1$, $\operatorname{tr}WJ=0$, $(J^2)_{ii}=r I$ and $\|J\|\le r$ by the row sums of block norms.

Use the maximally mixed signal label independent of its orbital. On the target, tracing the internal indices leaves the path and orbital density
$$
                              W(I-J/d).                          \tag{4}
$$
To check the off-diagonals, the N signal placements of a normalized fermion input have amplitudes of modulus $1/\sqrt N$. Placement j is minus placement i with the whole slots exchanged. The ij block of the density before the trace is therefore minus the ii block times the path and internal transpositions on the right. Tracing the internal swap against $I_K/d$ in slot i inserts $I_K/d$ on slot j. This gives $-A_i S_{ij}/(Nd)$ even with path and internal labels entangled in the references. Mixed auxiliary states follow by linearity.

**Why energy bins do not evade the bound.** At a tuple of input energies $\mathbf u=(u_1,\ldots,u_N)$ a passive network acts by a tensor product of port matrices, with internal identity. A classical rule on port counts and energies acts diagonally in those same energy variables at the output. Pulling it back therefore gives a measurable contraction $0\le M(\mathbf u)\le I$ on port tuples tensored with internal identity. These are ordinary ordered-slot extensions of the passive maps and number projections, preserving the fermionic subspace. Products, branch sums and weak limits preserve the form because the operators are decomposable in the energies and trivial on the internal tensor. Thus the argument includes [GD1](PASSIVE.md) sequences with spectral number projections and a fixed initial supply. Destructively measured paths can be parked after projection with all later operations acting trivially on them, keeping those slots until the final trace. This uses stationarity of each one-electron map and the stipulated readout. Commuting with total energy alone would not imply it.

Let $\bar M$ be the compression of this multiplication operator to $\bigoplus_i V_i$. The target rejection for this mixed label is $\operatorname{tr}\bar M W(I-J/d)$. Replace the signal by $\phi_n(u)=e^{2\pi inu}\phi(u)$ with positive integer n. These are orthogonal to $\phi$ by [WM4](../phase-027-memory-witness/MOTION.md). Before compression, the slot i placement acquires the phase $e^{2\pi inu_i}$. Diagonal placement probabilities stay unchanged. Each ij cross term has phase $e^{2\pi in(u_i-u_j)}$ in its integral against $M(\mathbf u)$. For pure inputs the integrand without this phase is bounded by the product of the two placement wavefunction norms at $\mathbf u$, integrable by Cauchy–Schwarz. The Riemann–Lebesgue lemma sends each cross term to zero. Mixtures follow by dominated convergence. Thus
$$
      \beta\le\operatorname{tr}\bar M W,\qquad
      \alpha\ge\operatorname{tr}\bar M W(I-J/d).                 \tag{5}
$$
Random seeds can be averaged by dominated convergence. From (5), maximizing the trace pairing with $WJ$ gives
$$
        \beta-\alpha\le\frac1{2d}\operatorname{tr}W|J|
             \le\frac1{2d}\sqrt{\operatorname{tr}WJ^2}.
$$
This and $J\preceq rI$ prove (3). No positivity condition on a phase-space representation is used.

For arbitrary reference orbitals and finite mean number $\bar r$, the separation bound becomes $\sqrt{\bar r}/(2d)$. A number-conserving test sees only the diagonal number sectors with the fixed one-particle signal. Use the **same** mixed label and delay sequence in all sectors, then dominated convergence and concavity of the square root. In particular matching the WM1 effect to operator norm error $\delta<1/4$ requires $\bar r\ge d^2(1-4\delta)^2$.

## GK3 · PROVED · Exact minimum cost at zero false rejection

At $\alpha=0$ and $r<d$ there is no positive power. At $r=d$ the sharp maximum is
$$
                              \beta_{\max}=\frac1{d+1}.
$$
Indeed in (5) the positive commuting product $W(I-J/d)$ has zero pairing with $\bar M$. Therefore the delayed bound can use only W mass on the $J=d$ eigenspace. For a unit vector with slot components $v_i$,
$$
 r-\langle v,Jv\rangle=\sum_{i<j}\|v_i-S_{ij}v_j\|^2 .
$$
At equality all components are determined by any one, and are invariant under permutations of the auxiliary slots. For the latter, transporting around a triangle of distinct slots exchanges the two slots other than the starting one. Conversely any symmetric auxiliary path vector gives an eigenvector by placing the signal path uniformly in the N possible slots. Thus the diagonal blocks of this spectral projection are $1/N$ times the auxiliary symmetric projections, so its W mass is at most $1/N$. GK1 attains the bound. At $r=0$ an energy-only stationary analyzer gives no gap by WM4.

This proves the minimum **hard cap on electron count** for any positive power with no false rejection, and the best power at that cap. Indeed (5) applies sector by sector with a common delay sequence, and a vanishing target probability forces every positive-weight sector to be dark. A mean budget alone permits random dilution of GK1 with vacuum and an always-pass decision, giving positive power at arbitrarily small positive mean cost. The achieving singlet uses d auxiliary ports. No minimum-port claim is made.

## GK4 · PROVED · Sharp separation even with false rejections for small r

For $r=1,2,3$ and $d\ge r$ the optimal separation $\beta-\alpha$ is exactly
$$
                               \frac{r}{d(r+1)}.                  \tag{6}
$$
The mixed-subset strategy (2) attains it. For $r<d$ the whole low-error frontier $0\le\alpha\le\alpha_0$ is $\beta=d\alpha/(d-r)$ by (3) and randomizing between (2) and always passing. In particular one reference for a doublet or two for a triplet cannot give a large guaranteed rejection at very low false alarm rates.

To sharpen (5) it suffices to evaluate $\operatorname{tr}W|J|$. At $r=1$, $J^2=I$. For $r=2,3$ split each $V_i$ by its auxiliary symmetric and antisymmetric projections and their orthogonal remainder. W and J preserve this splitting by permutation invariance and transport. The remainder is absent for $r=2$. On the symmetric and antisymmetric sectors
$$
                            J^2=rI\pm(r-1)J .
$$
For $i\ne j$ this follows by summing $S_{ik}S_{kj}=S_{ij}S_{ik}$ over $k\ne i,j$, since $S_{ik}$ on the right exchanges auxiliary slots in $V_j$. Consequently $|J|=(J^2+rI)/(r+1)$ there, by checking the two possible eigenvalues. The W trace contribution is $2r/(r+1)$ times the W weight of these sectors.

For the remainder at $r=3$ the sum of the three auxiliary transpositions vanishes. It is three times the difference of the symmetric and antisymmetric projections. Thus on this remainder $J^2=3I-H$, where $H_{ii}=0$ and $H_{ij}=S_{ij}S_{kl}$ for the complementary pair $k,l$. Products of two distinct double transpositions of four slots give the third. Hence $H^2=3I+2H$, so $J^2$ has spectrum in $\{0,4\}$ and $|J|=J^2/2$. Its W trace is $3/2$ times the W weight here too. This proves (6). It also shows why a zero-false-alarm calculation alone would leave the positive-error optimum unsettled.

## GK5 · PROVED · A common reference port costs power

Suppose the d reference electrons all occupy one auxiliary port in $\phi$. The internal wedge is then forced. At zero false rejection the exact best power with one passive network followed by terminal counts, allowing arbitrary extra empty ports, is
$$
                \max_{0\le p\le1}\big((1-p)p^d+p(1-p)^d\big).    \tag{7}
$$
This gives $1/4$ for $d=2$ as in WM4 and $1/8$ for $d=3$, both achieved by a balanced splitter. Indeed with $x=p(1-p)$ the expressions are $x$ and $x(1-2x)$. The single-port reference has a different path state from the singlet placed across separate inputs in GK1.

For a record coordinate $y=(u,\text{output port})$ let $a(y),b(y)$ be the signal and reference columns of the network there. They are orthonormal in the measure $|\phi(u)|^2du$ times port counting measure. On an ordered output tuple the N placement amplitudes are $\xi_i=a(y_i)\prod_{j\ne i} b(y_j)$. Formula (4) with the identical auxiliary path vector gives target density proportional to
$$
                    (1+1/d)\sum_i|\xi_i|^2-|\sum_i\xi_i|^2/d .
$$
It vanishes precisely when all $\xi_i$ are equal. A tuple with any $b(y_j)=0$ can then contribute nothing to the delayed limit. Else all $a(y_i)/b(y_i)$ must coincide. This necessary condition also holds almost everywhere on every accepted rejection set for bins or randomized processing, by nonnegativity.

Under the large-delay limit of (5) one placement has density $|a|^2$ and the d others independently have density $|b|^2$, averaged over the placements. Let $p_z,q_z$ be the masses of a ratio value z under $|b|^2,|a|^2$ respectively, ignoring the set $b=0$. Only countably many atoms matter. The power is bounded by $\sum_z q_z p_z^d$. For $p_z>0$ the normalized restriction of b to this atom has squared overlaps $p_z,q_z$ with b and a by proportionality. Thus $p_z+q_z\le1$. If all $p_z\le1/2$, the sum is at most $2^{-d}$. Otherwise let p be the mass above $1/2$. Its q is at most $1-p$ and all other p masses are at most $1-p$. This proves the upper bound (7). A two-port splitter with complementary probabilities p and $1-p$ reaches it by rejecting when all N electrons exit together. For each port this probability is the product of its N one-particle probabilities times the internal-orbital Gram determinant $1-\langle P\otimes I_K\rangle$ on pure inputs, giving the exact operator by linearity.

## GK6 · CONDITIONAL · Error budget and revised decision

Assume the known alphabet is complete, the singlet is supplied independently, and the comparison has one signal and exactly d reference electrons. Let $\delta_R$ bound reference trace distance from the ideal (half trace norm), $\delta_U$ the essential supremum of the operator norm discrepancy of the one-electron scattering matrices, and $\delta_C$ the largest absolute probability error in implementing the rule on an output word. Then on the whole stipulated space
$$
 \left\|E_{\rm actual}-\frac{I-P}{d+1}\otimes I_K\right\|
             \le\delta_R+(d+1)\delta_U+\delta_C .               \tag{8}
$$
Trace distance contracts under a test. Telescoping the tensor powers gives the middle bound on the norm change of each normalized pure output, which bounds its trace distance, including a purification. The last term follows by averaging over words. Extremizing the absolute probability change proves the operator bound even for correlated inputs. Reference jitter common to all d packets alone costs at most $2\pi\sigma\sqrt d\,|\Delta t|/T$ by the centered product energy variance $d\sigma^2$ of WM1, removing the mean phase. For $d\le3$, $T=100$ ps and $|\Delta t|\le5$ fs this costs less than .000198. With no other preparation errors, $\delta_U\le.00004$ and $\delta_C\le.00013$ suffice for total error $a=.0005$. These illustrative requirements await measurement. Loss of a calibration response counts as rejection and must enter the budget. Unrecognized additional excitations, thermal sea changes or extra carriers require a separate bound or a trusted input check.

In [YT1](../phase-027-memory-witness/TEST.md) retain the branch probabilities $1/2,1/3,1/6$. Use scores 2 for correct guesses, $-9(d+1)$ for orbital rejection and $-18$ for the other external reset rejection, zero otherwise. Charge missing responses as in that protocol. With conditional error a on both calibrations, the null conditional mean is at most $\sqrt3-1+[3(d+1)+3]a$ by YD2. At three million trials and $d\le3$ the range length is at most 38. The conditional one-sided Hoeffding radius .036 costs probability below .005. Threshold .780 therefore controls the null. A conditional alternative with correct probability at least $62/75$ and both calibrated rejection rates at most a clears the same threshold with miss probability below .005.

**Trust boundary.** The same alphabet and reference must be possible under both hypotheses. The null in this decision explicitly restricts the sender to a fixed two-dimensional internal subspace even when $d=3$. The third calibrated label must then be inaccessible to the sender under the null. If all three labels are allowed to that sender, the YD2 null bound fails even at perfect orbital reset. This does not certify a previously unknown third internal level. Supplying a triplet singlet already assumes access to those labels in the reference source. With only a doublet reference an unanticipated third label on $\phi$ produces rejection $1/3$ by (1), invalidating the power premise. Delaying the packet by T also gives $1/3$ with the doublet. These are distinct controls with identical rejection. A calibrated reference source, the correlated label state across its separate ports, number resolution, sea and path isolation all need independent checks. No implementation time or local preparation Hamiltonian is inferred.

## GK7 · NUMERICAL · Direct fermion check

The reviewed [calculation](checks/known.py) requires no inputs or sampling. From this directory run

    python3 -I -S -B -W error checks/known.py

It enumerates all singlet terms and output assignments for two, three and four ports. After deleting Pauli collisions it sorts creation operators and adds amplitudes for each common Fock state before squaring. It uses integer coordinates for the Fourier roots and exact rational probabilities. A second orbital basis vector represents any orthogonal packet for a constant unitary. The [receipt](experiments/known.txt) gives probability zero for residue zero on all covered target labels and $1/N$ for both an orthogonal orbital and an uncovered label. It also checks the error allowances and both decision margins, using 24 positive exponential terms for the tail bound. This finite control checks the Fourier construction. The continuum upper bounds require the operator arguments above.
