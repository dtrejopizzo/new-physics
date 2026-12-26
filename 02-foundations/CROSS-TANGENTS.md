# One electron, two displacement pairs and one classical record

## Record check

13 December 2026. See the [design](../03-research/phase-039-training-cost/DESIGN.md#cross-task-check-and-separate-spin-interpretation) and [registered approaches](../05-meta-and-planning/ROUTES-INDEX.md) through 039-235. [Goal](../05-meta-and-planning/05-GOAL.md), [plan U, E, D and V](../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [brief](../01-context/RESEARCH-BRIEF.md), [forms](FORMS-AND-MEASUREMENTS.md). Keep the finite response that an unpriced invariant misses in [005](../03-research/phase-005-detector-response/ELECTRONIC-TEST.md). Combine the [022 tangent test](../03-research/phase-022-positive-kernels/TANGENT.md) with the [032 physical coordinates](../03-research/phase-032-three-packets/MARGINALS.md) and delayed disclosure. This separate comparison uses a known receiver. Every launch uses a new electron. The unknown displacement parameters describe preparation. There is no demand to draw samples from the undistorted marginal laws.

The proposed invariant is a small Gram matrix including **cross terms between tasks**, together with success probability, its derivatives and resource constraints. The test is whether it predicts both the cost of delaying a choice and the loss of usable sensitivity in a returned system. Knowing each pair's form separately will fail even with the pole and input fixed.

## GDT1 · PROVED · Exact weighted support at a report cap

Let a fixed parameter-independent single-Kraus success map K act on a differentiable pure preparation. Observe its success flag. On loss issue one distinguished rejection and discard the system. At the common operating point write $p=\|K f\|^2\in(0,1)$, $\psi=Kf/\sqrt p$. For each real preparation direction j set
$$
 z_j=(I-|\psi\rangle\langle\psi|)K\partial_j f/\sqrt p,\qquad H_{ij}=\langle z_i,z_j\rangle.
$$
All preparations have the same base f. Different axes need only separate differentiable curves there. For a single fixed measurement following success let F be its classical conditional Fisher matrix at that point. Assume regular finite outputs with positive base masses. For distinct tasks, take block diagonal weights, so no hypothetical simultaneous shift needs to be physically implemented. The incident Fisher matrix includes the additional flag term $\dot p\dot p^t/[p(1-p)]$ and scales F by p, by conditioning. The flag term is identical for early and late readout. Throughout, sums across two tasks use unit weight for each. Divide by two to report an equiprobable mean.

Fix a real positive semidefinite weight W. Let Z be any complex matrix of columns with Gram $W^{1/2} H W^{1/2}$. With at most k positive successful labels the maximum of $\mathrm{tr}(WF)/4$ is
$$
 \max_{P=P^t=P^2,\ {\rm real},\ {\rm rank}\,P\le k-1}
 \frac{\|ZP\|_F^2+\|ZPZ^t\|_*}{2} .                                    \tag{1}
$$
Here k is a positive integer. The star norm sums singular values. The final transpose has no conjugation. Every fixed positive choice of k conditional masses works. For $k$ exceeding the complex rank of Z one may directly use the unrestricted expression at $P=I$.

To prove it, compress to the tangent span and use [KT1](../03-research/phase-022-positive-kernels/TANGENT.md). For masses $m_l$, the rows $\langle\psi,E_l\,\cdot\,\rangle/\sqrt{m_l}$ of the effects define a complex contraction V on that span into the complement of $(\sqrt{m_l})$. Indeed Cauchy–Schwarz for each effect gives the contraction, and summing gives centering. Conversely any such V works. Map the base to the square-root mass vector and the tangent space by V. Add a Gram factor of $I-V^\dagger V$ on extra output coordinates assigned to the existing labels. The resulting isometry followed by label measurement gives the required first rows. Extend arbitrarily outside the span. Hence the objective is $\|\Re(VZ)\|_F^2$, using a real basis of the centered space.

For any Y and contraction V,
$$
 \|\Re(VY)\|_F^2
 =(\|VY\|_F^2+\Re\,\mathrm{tr}(VYY^t V^t))/2
 \le(\|Y\|_F^2+\|YY^t\|_*)/2 .
$$
For the last inequality expand in singular vectors and apply Cauchy–Schwarz. On the complex column span of Y write $YY^t=U\Sigma U^t$ in orthonormal coordinates, with U unitary and $\Sigma$ nonnegative diagonal. This symmetric factorization follows by viewing $x\mapsto YY^t\bar x$ as a self-adjoint real map. Multiplication by i pairs its opposite eigenvalues. Real orthonormal positive eigenvectors are complex orthonormal by orthogonality to the negative partners. Complete on the complex kernel. The map $U^\dagger$ thus attains equality. For the capped upper bound choose P onto the real row span of $\Re(VZ)$. Then $\Re(VZP)=\Re(VZ)$ and $\operatorname{rank}P\le k-1$. Conversely for any such P apply the equality construction to $Y=ZP$, extending by zero on the perpendicular complement. Projection cannot increase the attained objective. Compactness gives a maximum.

These formulas are invariant under simultaneous unitary changes of packet representation and detector, common complex conjugation, phase choices for the source curves aligned to the same base at the origin and consistent label permutations. Tangent coordinate changes $z\mapsto zL$ give $H\mapsto L^tHL$ and $W\mapsto L^{-1}WL^{-t}$ for real invertible L. Weighted columns then change by a real orthogonal factor, since the two right factors have equal products with their transposes. This is covariance of a specified decision problem. Physically changing the clock while holding the pole fixed need not preserve H.

## GDT2 · PROVED · A criterion for disclosure without loss

Suppose in a common real basis the weighted tangents are real columns A and imaginary columns $iB$ with B real. Write $R=AA^t,\ S=BB^t,\ T=R+S,\ D=R-S$, on their joint real span of dimension d. Put $X=\mathrm{tr}(WF)/4$. With at least $d+1$ successful labels the optimum is
$$
 X_*=\mathrm{tr}\,S+\mathrm{tr}\,D_+
      =(\mathrm{tr}\,T+\|D\|_*)/2 .                                      \tag{2}
$$
A direct realization resolves real quadratures on the positive eigenspace of D and imaginary quadratures on the negative one. Concretely, send those orthonormal eigenmodes, with factors 1 and $-i$ respectively, to real orthonormal centered output columns. Map $\psi$ to the square-root masses. Either choice works on the kernel. This is a finite unitary analyzer on the relevant modes.

For two tasks form $D_1,D_2$ separately. The gain from knowing the task before reading is
$$
 \big(\|D_1\|_*+\|D_2\|_*-\|D_1+D_2\|_*\big)/2.                             \tag{3}
$$
It vanishes exactly when each positive spectral subspace is orthogonal to the other's negative one. Indeed $\mathrm{tr}\,D_+=\max_{0\le Q\le I}\mathrm{tr}(QD)$. Equality requires Q to act as identity on positive directions and zero on negative ones. A common maximizer exists exactly under the stated orthogonality, by projecting onto the sum of the positive spaces. Proportional tasks from an affine rescaling with matched weights give zero. The sum convention in (3) divides by two for equiprobable requests.

## GDT3 · PROVED · A sharp limitation on what can be read later

Allow a quantum system to remain after the classical label. Let L be the weighted sum, in the same quarter-Fisher units as X, of the **additional** information achievable from that system conditioned on the first record. For this definition the particular weighted column to test is announced before the second measurement. Use the best separate regular single-direction measurement for each, averaging the conditional information with the first label probabilities. The underlying directions are fixed by the chosen columns. There is no second copy.

For every $\lambda\ge0$ the exact support of $X+\lambda L$ with at least $d+1$ first labels is
$$
 \max_{U,V\ge0,\ U+V\le I}
 \left\{\mathrm{tr}(RU+SV)+\lambda\,\mathrm{tr}\big(T(I-U-V)\big)\right\},   \tag{4}
$$
over real symmetric matrices. To see the upper bound, split the contraction in GDT1 as $M+iN$ in the common real basis and put $U=M^tM,\ V=N^tN$. Then $X=\mathrm{tr}(RU+SV)$ and $U+V\le I$. Purify the first instrument with all its environments retained for an upper bound. In each label its derivative component along the normalized base output has complex coefficient given by that contraction row on the input tangent. The summed squared lengths perpendicular to the corresponding base output are therefore $\mathrm{tr}(T(I-U-V))$, by the total isometry. They equal the mass-weighted sum of squared projected derivatives of the normalized branches. Each bounds the corresponding quarter-Fisher information by Cauchy–Schwarz. For a pure retained branch equality for one direction uses the two equal superpositions of normalized base and normalized perpendicular derivative, extending the measurement off those vectors. A zero derivative needs no measurement.

Conversely choose real Gram factors of U and V in disjoint centered row spaces and multiply the second by i. This gives a contraction since its complex Gram is $U+V$. Use the isometry from GDT1, keep the label subspaces coherent internally and return them after projection onto the classical label. The preceding pure bound is attained. This needs at most $2d+1$ labels directly and at most d extra residual coordinates besides the label modes. To reduce the label count for the optimum, for $\lambda<1/2$ split any unused matrix equally between U and V, improving the objective weakly. With $U+V=I$ take complementary sign projections as in (2). For $\lambda\ge1/2$, if the ranges intersect, subtract the same multiple of a real rank-one projector in the intersection from both until one rank drops. The change has sign given by $2\lambda-1$, because the sum of the two cost matrices after dropping the constant is $(1-2\lambda)T$. The largest admissible subtraction from either matrix exists by continuity, is positive on the intersection by inversion on its support, and reaches the boundary on at least one support. Iterate until the ranks sum to at most d.

In particular
$$
 X+L/2\le X_* .
$$
Indeed $Y=S+D_+$ dominates R and S and $Y-T/2=|D|/2$. More precisely,
$$
 X_*-X\ge\mathrm{tr}(Y(I-U-V))\ge L/2.
$$
At maximal X every retained system has zero additional first-order sensitivity in these directions. For $k\le d$ first labels, $\mathrm{tr}(U+V)\le k-1$ by contractivity and centering, so the deficit is at least $\lambda_{\min}(T)(d-k+1)/2$. This also proves the sharp **minimum** $d+1$ of successful labels for (2) when T is positive definite on this real span. This disturbance criterion measures usable local response. It does not determine fidelity, an unknown microscopic realization or finite changes away from the operating point.

## GDT4 · NUMERICAL · Four physical displacement directions through a finite pole

Use the [QM1](../03-research/phase-032-three-packets/MARGINALS.md) positive quadratic guide, with $u=E/E_0$, $\kappa=\sqrt u>0$, $s=E_0t/\hbar$ and position unit $\ell_0=\hbar/\sqrt{2mE_0}$. Use incident amplitudes normalized in $du$. A spectral shift by a small dimensionless amount translates the amplitude in u. A delay multiplies it by $e^{i u\theta}$ for the Fourier kernel $e^{-ius}$. The momentum amplitude in $d\kappa$ is $\sqrt{2\kappa}f(\kappa^2)$. Translate it for a momentum shift in units $\hbar/\ell_0$. Use $e^{i\kappa\theta}$ for a translation through $-\theta\ell_0$ with the positive Fourier exponent in position. The sign chosen for either parameter does not affect the following diagonal criteria. The separate displacement directions are
$$
 -\partial_u f,\qquad -\partial_\kappa f(\kappa^2)-f(\kappa^2)/(2\kappa),
 \qquad i u f,\qquad i\kappa f .
$$
In order these are E, P, delay, and negative position translation, with the second expression pulled back to $du$. The first pair task uses columns 1 and 3, the second 2 and 4. An individual arbitrary two-parameter task can use the corresponding shift followed by phase. These are tangent tests at zero. There is no self-adjoint energy-conjugate clock assumption. For compact supports strictly above zero, small shifts on the zero extensions stay in the positive half-lines. Translation differentiation uses the full-line weak $H^1$ derivatives of the amplitudes, and the phase derivatives are on the multiplication domains. The formulas do not postulate unitary translations on an entire half-line.

Take the coherent transmission
$$
 K(u)=(1-iu/2)^{-1},\qquad D_0=1+\kappa^4/4 .
$$
In temporal coordinates this is convolution against $2e^{-2s}1_{s\ge0}$, by direct integration. The omitted port can have causal amplitude $1-K$ since $|K|^2+|1-K|^2=1$, and its only report is rejection. This assumes coherent filtering and free coherent analysis of specified output modes. It is a separate response model from the drive shaping in 005. Choose
$$
 g=\kappa^2(\kappa-1/10)^2(1-\kappa)^2,\qquad f=C_0 D_0^2g
 \quad(1/10\le\kappa\le1)
$$
and zero elsewhere, with $C_0>0$ fixed by normalization. The double zeros ensure that the source and all four derivatives above have zero traces at the endpoints and finite first weak derivatives. The arrival interpretation is conditional on the phase-preserving incident interface of QM1. Both tasks involve the same free electron, pulse and fixed clock.

For the following numerical test normalize each tangent by its own norm at the output. Thus $W_{jj}=1/H_{jj}$, determined before optimizing. This compares fractional directional sensitivities at the same operating point. The four normalized tangents have the form $(a_1,a_2,i b_1,i b_2)$ with real columns in the common gauge of K. Their dephased Gram C is real and positive definite. Write A for the unnormalized real Gram in this paragraph only. The [program](cross.py) forms the real Gram G of the five transmitted vectors before normalization, omitting $C_0$ and the phase factors i of the last two derivatives. Each entry uses $2\kappa\,d\kappa$. After removing the common factor $1+iu/2$, each vector is polynomial, since its incident amplitude contains the divisor $D_0$ and derivatives of g cancel divisions by $\kappa$. Include the squared modulus $D_0$ in the integral. Then
$$
 p=G_{00}/\|D_0^2g\|^2,\quad A_{ij}=G_{ij}/G_{00}-G_{i0}G_{0j}/G_{00}^2,
 \qquad C_{ij}=A_{ij}/\sqrt{A_{ii}A_{jj}}\quad(i,j>0).
$$
Strict leading principal minors check $C>I/1500$. The trace norm in (2) requires only the four roots of
$$
 \det(A\,\mathrm{diag}(1/A_{11},1/A_{22},-1/A_{33},-1/A_{44})-xI).
$$
Indeed the two orders of a square matrix product have the same characteristic polynomial. The four sign changes are in disjoint open intervals $(-1,-.01),(-.01,0),(0,.1),(.1,1)$ with nonzero endpoint values. Exact bisection gives the two positive eigenvalues near .030532 and .616821. Their sum plus two is the late optimum. For the two separate pair tasks (2) gives in total $2+\sqrt{1-C_{13}^2}+\sqrt{1-C_{24}^2}$ by the two nonzero eigenvalues of each unit-projector difference.

| Quantity | Lower | Upper |
|---|---:|---:|
| Success p | .937279245 | .937279246 |
| Sum of the two early conditional optima | 2.728203996 | 2.728203999 |
| Single common conditional optimum | 2.647352887 | 2.647352888 |
| Incident gain from disclosure, sum convention | .075780065 | .075780068 |

The incident gain includes rejection. The flag term cancels exactly. The full optimum needs **five successful labels plus rejection** for one reader and three successful labels plus rejection for each early reader. Give both early readers and the common reader five success ports at identical base masses. The early readers can use two additional orthogonal columns for their unused directions, without improving their two-direction optimum. The single-reader result concerns the sum on a known set of alternatives. It gives no uniform bound on an unknown preparation far from that set.

## GDT5 · NO-GO · All separate tangent data can agree

Keep the same pulse, physical shifts and pole. Add a fixed passive mode attenuator after transmission. It acts as identity on $\psi$, maps the four-dimensional orthogonal tangent span to itself, and its loss is merged into rejection. Write Z for the four unit columns with the last two factors i removed. Consider the following two devices with $q=1/4000$.

* In one, attenuate the tangent span by amplitude $\sqrt q$.
* In the other, send the two columns of each pair into a separate orthogonal plane with the same within-pair Gram scaled by q. This is one linear map on the four columns, with no pair input to the device.

For the second map the target Gram is $q C_{\rm sep}$ where $C_{\rm sep}$ zeros the cross-task blocks of C. Its norm is at most $2q$ since each positive two-by-two block has trace two before scaling. Thus $C-q C_{\rm sep}>0$ by GDT4 and linear independence makes the map well-defined and contractive. A loss port with Gram equal to the difference realizes it, by isometric completion. Each map needs at most four auxiliary loss modes besides the common pole. If the singular values of the added component are priced, add four idle modes to each and use the other component on them, making the two added singular spectra identical. No equality of the full frequency-dependent transfer functions is presumed.

The two devices agree in success probability and derivatives, even in each task's entire base-and-first-derivative Gram before projection. Thus every separate local tradeoff based on these data, including the sharp early supports, agrees. With the original GDT4 weights the late optimum of the second exceeds the first by more than $.07578q$ in incident sum units, since the second has orthogonal task planes and zero delay penalty. Renormalizing the four tangents at the new output multiplies the difference by $1/q$. This rules out **any** predictor based only on the two separate forms, incident pulse, pole and those resource summaries. It leaves a predictor using the mixed entries intact. The control uses coherent mode operations and assumes no access to a postulated microscopic degree of freedom.

## GDT6 · PROVED · Finite signed preparations for the same optimum

A finite control can test the very same support without extrapolating a derivative or estimating inverse probabilities. Use the unmasked pole of GDT4. Let $e_j$ be the normalized projected transmitted tangents **including** the two factors i. Choose incident control amplitudes
$$
 \chi_j=\sqrt p\,K^{-1} e_j,\quad
 N_{j\pm}=\|f\pm\chi_j\|^2,\qquad
 f_{j\pm}=(f\pm\chi_j)/\sqrt{N_{j\pm}} .
$$
The inverse is only on the chosen compact band, with squared norm at most $5/4$. These are eight known shaped pulses alongside f. They are finite superpositions. A direct shift experiment would require a separate approximation argument. Since $K(f\pm\chi_j)=\sqrt p(\psi\pm e_j)$, one has $2p\le N_{j\pm}\le 5p/2$. The normalization factors follow from the source and filter alone.

Predeclare real scores $b_{jl}\in[-2,2]$ for every success word l and set every rejection score to zero. On one task use its own two directions j. Let $P_l^{j\pm}$ and $P_l^0$ be the **unconditional** probabilities for the signed preparations and base. Sum the following reward over both tasks, using their respective base probabilities if the early apparatus changes:
$$
 \mathcal V=
 \sum_{j,l}\left\{\frac{N_{j+}P_l^{j+}-N_{j-}P_l^{j-}}2 b_{jl}
       -P_l^0 b_{jl}^2\right\}.
$$
For transmitted effects $E_l$ put $m_l=\langle\psi,E_l\psi\rangle$ and $c_{jl}=\Re\langle\psi,E_l e_j\rangle$. By polarization the reward is $p\sum_{j,l}(2c_{jl} b_{jl}-m_l b_{jl}^2)$. It is bounded by $p\sum_{j,l} c_{jl}^2/m_l$, exactly the analyzed conditional information contribution per incident launch in sum units. Zero masses have zero cross term and contribute zero. In particular conditioning on a label of arbitrarily small mass cannot evade the test. Extra discarded outcomes with zero reward can be included in the converse.

The GDT2 analyzers with five equal base masses attain the bound by setting $b_{jl}=c_{jl}/m_l$. For a unit tangent $e_j$ the column $c_{jl}/\sqrt{m_l}$ has squared norm at most one and is orthogonal to the square-root mass vector. Its l-th coordinate has magnitude at most $\sqrt{1-m_l}$, giving $|b_{jl}|\le2$. Thus even this **bounded finite reward** has the two different sharp optima. The flag itself is not rewarded. Late readout is allowed to choose its score after the task is known. It has to produce the record first. It may not condition the measurement on which preparation is being tested.

## GDT7 · CONDITIONAL · Finite collection and a control with error bars

The ideal transmitted five-mode span has a controlled temporal tail. In the temporal Fourier convention of GDT4 let $\Pi$ project onto $|s|\le25000$. For any vector v in this span,
$$
 \|(I-\Pi)v\|^2\le 10^{-4}\|v\|^2 .
$$
In fact the spectral amplitude is $(1+iu/2)r(\kappa)$ for a complex linear combination r of the five real polynomials used in G. Zero endpoint traces permit the Fourier derivative identity. The squared derivative norm in $du$ is
$$
 \int_{1/10}^1\frac{|r'+i(\kappa^2 r/2)'|^2}{2\kappa}\,d\kappa
 \le 10\int_{1/10}^1(|r'|^2+|(\kappa^2 r/2)'|^2)\,d\kappa.
$$
The program verifies the latter form below $250^2 G$ by rational leading minors. Divide the resulting temporal second-moment bound by $25000^2$. The gate has physical duration $50000\hbar/E_0$, for a pole time constant $\hbar/(2E_0)$. The durations alone give no speed requirement for the mode sorter.

Let $P_5$ project onto this span and keep only the five bright analyzer modes. Window their analysis functions, using the effects $\Pi E_l\Pi$ with the rest assigned to rejection. They constitute a positive incomplete measurement since the windowed mode map is contractive. This construction compresses the effects back to incident positive bands. It never treats a sharply truncated electron as a physical outgoing free state. A finite isometry on the at most five windowed modes with a loss complement implements the contraction, assuming arbitrary coherent mode access in the gate. On the five-mode span $\|P_5\Pi P_5-P_5\|\le10^{-4}$. For each incident control, every linear combination of the bright effects with coefficient magnitudes at most B therefore changes in expectation by at most $2B\cdot10^{-4}$, by inserting the compressed contraction on both sides. For eight signed groups the reward coefficients have magnitude at most 2.5 each. For two base groups, one per pair, they have magnitude at most 8 each. Total loss is at most .0072. The common upper bound already grants access to the entire waveform.

Use two million independent incidents in each of these ten groups, including losses and resets, hence **twenty million** matched attempts per tested protocol. Conceal the randomized order, signs and identities from the analyzer, except that early selection may use the task. Require the same fixed response and analysis within each declared setting, no leak of the source code, separate operating calibration, no record-dependent tuning and a reference on every attempt. Use the sum of the ten sample means of their indicated rewards, with all scores and normalization factors fixed before sampling. Allow an additional discrepancy in each actual report law up to .0001 TV from the specified finite early protocol or a single admissible common protocol. This requires an independent check on a real detector.

The eight signed ranges have length at most 5 and each base range at most 8. The additional bias is below or equal to $.0001(8\cdot5+2\cdot8)=.0056$. The early prediction exceeds $2.557-.0072-.0056$, and any common prediction is below $2.48131+.0056$. Thus **2.515** separates them with margin exceeding .028 on either side. Independence and the bounded-variable exponential bound give one-sided error below
$$
 \exp[-2(2000000)(.028)^2/456]<.0011 .
$$
For completeness, under exponential tilting the second derivative of each log moment is a tilted variance bounded by one quarter of its squared range by centering at the midpoint. Integrate twice, sum for the sample means, use the exponential Markov inequality and minimize its exponent. Here $8(5)^2+2(8)^2=328\le456$, with the conservative 456 also covering a single base mean of range 16. A high common result would test the closed-record assumption, calibration or operating model. A low early result tests realization of the particular analyzer. Neither proves a physical origin of the discrepancy.

## GDT8 · PROVED · Preparation spreads and a response correction

There is a direct reduction on either physical pair and on a periodic rotor. In a single coordinate y take a normalized real profile F. The directions are translation of F and multiplication by $\exp(i\theta h(y))$. On the line use $h(y)=y$ and the real compact profiles of GDT4 in the appropriate representation, namely $f(u)$ or $\sqrt{2\kappa}f(\kappa^2)$. On the circle use $h(y)=\sin y$ and a periodic real $H^1$ profile. Allow a coherent multiplier of intensity $0<\eta\le1$ with continuously differentiable log on the support, periodic on the circle. Put $p=\int\eta F^2$, $d\mu=\eta F^2dy/p$ and $r=(\log\eta)'$. Constant unit efficiency is the case of no loss flag.

In the known phase convention of the multiplier the success state is $\psi=\sqrt{\eta/p}\,F$. Its projected tangents are $a$ and $ib$, where
$
 a=-\sqrt{\eta/p}\,F'-\tfrac12\mathbb E_\mu r\,\psi,\qquad
 b=(h-\mathbb E_\mu h)\psi .
$
Indeed integration by parts gives $-\int\eta F'F/p=\mathbb E_\mu r/2$. The same step, with the centered h inserted, gives
$
 \|a\|^2=\int\eta(F')^2/p-(\mathbb E_\mu r)^2/4,\quad
 \|b\|^2=\operatorname{Var}_\mu h,\quad
 2\langle a,b\rangle=\mathbb E_\mu h'+\operatorname{Cov}_\mu(h,r).
$
No boundary term occurs with the stated traces. In the electron example the two intensity functions are $1/(1+y^2/4)$ in energy units and $1/(1+y^4/4)$ in momentum units. They describe the very same pole. The correction is required even though the incident displacements themselves have unchanged generators.

Write $c=\langle a,b\rangle/(\|a\|\|b\|)$ when both norms are nonzero. Gram positivity gives $|c|\le1$. The best conditional sum of the two directional Fisher fractions is **exactly** $1+\sqrt{1-c^2}$ by (2) with the two unit columns. Three successful labels suffice, two suffice at $|c|=1$. Vanishing tangents carry no first-order conditional information and are omitted before normalizing.

For constant intensity on the line, Plancherel and reality of F give $\|a\|=\Delta s$ (the Fourier-profile spread in the conjugate units), $\|b\|=\Delta y$ and $c=1/(2\Delta y\Delta s)$. Thus the preparation bound and the best local record follow from the same two columns. Equality requires $-F'=t(y-\mathbb E y)F$ for a constant $t>0$ by linear dependence and the positive overlap. Its nonzero solutions are Gaussians, which cannot have the specified compact support. On the whole line the Gaussian converse follows by substitution. The temporal statement uses a Fourier density and does not introduce a self-adjoint clock.

On the periodic rotor at constant intensity the overlap is $\mathbb E\cos y/2$. The corresponding spreads are those of the self-adjoint periodic generator $-i\partial_y$ on periodic $H^1$ (the real integer multiplier in the Fourier basis) and the bounded multiplier $\sin y$. This yields the [TA11](../03-research/phase-011-temporal-aperture/CIRCULAR-LOSS.md) sine inequality on this real sector. With nonzero norms equality requires $-F'=t(\sin y-\mathbb E\sin y)F$ for a nonzero real t. Periodicity forces $\mathbb E\sin y=0$ and gives precisely normalized multiples of $\exp(t\cos y)$, also sufficient by substitution. The constant profile has zero translation tangent. This comparison addresses a specified rotor loss, without identifying a finite interval with a periodic clock. None of these separate reductions predicts the mixed angle penalty (3).

## Reproduction and priority boundary

Run `python3 -I -S -B -W error cross.py` from this folder. The [receipt](cross.txt) prints lower and upper endpoints scaled by $10^9$. The standard-library calculation used Python 3.9.6 with no randomness or external data. It integrates monomials exactly, checks determinant signs and positive pivots by leading minors, computes the early square roots by integer flooring and uses 45 bisections per root. A positive Taylor partial sum bounds the error exponential by reciprocation. All numbers supporting the result use that checker. Preliminary midpoint and floating spectral screens varied the endpoint, pole and algebraic powers. The first trial with only one factor $D_0$ in f left a denominator in some squared derivatives. Two factors permit exact polynomial integration. The apparatus, weights and test parameters were chosen after inspection. No device was operated.

Searches on 13 December 2026 covered Gram forms, finite clocks, comparison of delayed readouts, tangent Fisher support, multiple observables, Takagi reduction, information and disturbance, and simultaneous delay and frequency estimation. Compare the [022 priority review](../03-research/phase-022-positive-kernels/bibliography/PRIORITY.md), [Chen, Wang and Yuan](https://www.nature.com/articles/s41534-024-00894-x) on pure-state measurement approximation, [Wang, Chen and Yuan, Eq. (2)](https://arxiv.org/pdf/2605.23514#page=2) on the sharp unrestricted inverse-quantum-Fisher metric, and [Shitara, Kuramochi and Ueda](https://arxiv.org/abs/1505.01320) on information loss in a returned state. See the [version and scope notes](../03-research/phase-039-training-cost/bibliography/#several-directions-and-a-common-report). The unrestricted trace question and disturbance measure have close prior art. The added tests here concern the labeled response, independent pair forms, delayed choice and finite preparations. Full cited and citing comparisons, equivalent prior constructions, hardware and independent priority review remain open.

The reduction uses a common coherent span, a differentiable pure source and a controlled successful branch. It neither reconstructs arbitrary marginal laws from derivatives nor guarantees a realizable laboratory mode sorter. It leaves exact sharp simultaneous values, arbitrary noisy receivers, a general uncertainty law, the 039 minimum and the program verdict open.

**Arithmetic clarification, 13 December 2026.** The earlier GDT7 sentence rounded the common upper bound to 2.482. That rounding alone gives only .0274 of separation after the bias. The exact checker already uses the unrounded GDT4 upper bound. The displayed 2.48131 now justifies the stated .028. The [storage comparison](POLE.md) treats a different reporting rule in which the vacuum word can earn a score. The [channel test](RECOVERY.md) changes the time of the analyzer choice.
