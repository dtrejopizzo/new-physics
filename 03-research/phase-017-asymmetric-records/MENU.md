# Four binary and four three-state decisions suffice

## Record check

12 December 2026. Checked the [design](DESIGN.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [original problem](../../01-context/RESEARCH-BRIEF.md), [BR2](../phase-014-background-floor/RECEIVER.md), [the capacity proof](FINITE.md), [binary obstruction](TERNARY.md), [Zak realization](ZAK.md) and [priority search](bibliography/). Searches covered finite decision lists, fibers, cone crossings, hinge sums, guessing tasks and the individual sign budgets. This is a post-inspection reduction of the sufficient list of AF1–AF3 using the calibration. We count the number of hypotheses in each experiment separately from the number of experiments.

## AM1 · NUMERICAL · A certified finite reduction

Use the row numbers $0,\ldots,6$ of (1) in [AF1](FINITE.md) in order $111,110,101,011,100,010,001$. A one-digit direction means that outward normal $N_i$. Four digits denote a positive crossing from those rows. A string in the second column denotes the **support of a nonnegative dual coefficient vector**, without its zero entries. The reproducible [enumeration](checks/rays.py) and [output](experiments/rays.txt) give the following sufficient list on $\|\vec x\|\le0.133$, $x_0=1$.

| Direction | Remaining supports for the lower envelope | How to supply the value |
|---|---|---|
| 0 | 0 | Mean |
| 1 | 1, 236 | Binary |
| 2 | 2 | Mean |
| 3 | 3 | Mean |
| 4 | 013, 036, 4 | Three states |
| 5 | 012, 026, 5 | Three states |
| 6 | 01, 6 | Binary |
| 0145 | 01, 06 | From 0 and 6 |
| 0234 | 03, 24 | Binary |
| 0235 | 02, 35 | Binary |
| 1256 | 012, 15, 26 | Three states |
| 1346 | 013, 14, 36 | Three states |
| 2345 | 023, 24, 35 | From 0234, 0235 and the mean |

**Procedure and exact incidences.** Use the [calibration intervals](CERTIFICATE.md). Every pair is independent by a strictly positive cross-product norm. All 35 triple determinants have strict sign except 016, whose rows have last entry zero. The alternating deleted determinants of each of the 35 quadruples give a dependence by determinant expansion. Exactly seven have two signs of each kind. Keep the positive sum as the ray, with the sign classes as its two generating pairs. Both 0145 and 0456 use pair 45 against a pair in the plane of zero last coordinate. Thus they use equal positive coefficients on 4 and 5 and give the same directed ray. Discard 0456. For 2345 reflection of the last coordinate exchanges the two cones 24 and 35. Their unique common ray is fixed by this involution, hence planar as well.

For each of the 13 retained directions and each independent triple, solve $N^\top\lambda=r$ on the triple by interval Cramer formulas. Exclude a solution when any coefficient has strictly negative upper bound. A residual coefficient whose interval meets zero is set to zero only with a proof that r lies in the span of the other two rows. The program checks one of three reasons. The pair contains the primary normal, generates this crossing or consists of two independent planar normals for a planar ray. Deduplicate by positive support since the rows there are independent. With $L_i=H^\top\lambda_i$, a row i is dominated by j if
$$
 L_{i0}-L_{j0}>0.133\|\vec L_i-\vec L_j\|.
$$
The script checks every deletion against a surviving form. Thus the table gives the true minimum of the original forms, even where several tie. No grid of directions was sampled. At this stage there are three linear, five binary and five ternary entries.

## AM2 · PROVED · Two of those decisions are redundant

Write $h_x$ as in AF1. Rescale a direction by any positive factor provided its support value is rescaled by the same factor.

* For 0145 use its representation $r=\alpha N_0+\beta N_6$ with positive coefficients. The other form on 01 is obtained by replacing $N_6$ by its 01 representation, by independence and positivity. Both forms then have the common part $\alpha f(X)$. Consequently $h_x(r)=\alpha f(X)+\beta h_x(N_6)$.
* For 2345 use $r=N_4+\rho N_2=N_5+\rho N_3$ with $\rho=b_y/c_y$. The three forms are $W=(a_c/a_f)f(X)$ and $C_\pm=c(X)\pm Y/c_y$. Indeed the coefficient of row 0 on support 023 is fixed by the first coordinate, and H vanishes on 2 and 3. For 0234 rescale the 24 representation to have coefficient one on 4. The 03 representation then has the same coefficient $a_c/a_f$ on 0, giving $\min(W,C_+)$. Likewise 0235 gives $\min(W,C_-)$. The 2345 margin line in the enumeration bounds the minimum of $c(X)-W$ over the ball strictly above 0.1533. Since $C_++C_-=2c(X)$, at most one can be below W. Thus
$$
 \min(W,C_+,C_-)=\min(W,C_+)+\min(W,C_-)-W .
$$

These are pointwise identities and hence persist under arbitrary averaging. In particular one must normalize the crossing directions before combining the scores. The raw determinant sums can have different scales.

## AM3 · PROVED · Sharp maximum number of hypotheses

On BR2 allow the arbitrary direction laws of AF1, the fixed visibility bound and the complete observed null. Supply the total effect at a known positive mass. For each of the eight indicated directions solve the small systems on the listed supports and use the ensemble and failure correction of [AF2](FINITE.md), for example with $D=1+\max_i (L_{i0}+\|\vec L_i\|)$ for that direction. The priors and logical input states are thus specified before the target law. Use the four binary and four ternary success probabilities to fill the table by AM2. Equation (5) of AF3 now returns the exact feasible interval and minimum background curve, even for a nonzero transverse mean. Implementing the decoder requires the label law as well. This calculation uses the seven separate word capacities and does not discard null trials.

Among finite lists of ordinary one-use minimum-error scores with fixed states and priors plus that total effect, the smallest possible **maximum number of hypotheses per test is three**. The table proves the upper bound. [AN3](TERNARY.md) and [AZ3](ZAK.md) rule out any such list with at most two, already for centered, finite-energy spatial encodings at a single interior mass. The lower bound even grants every equal-prior binary score in addition. This proves neither that eight scores are necessary nor that every individual target requires a three-state decision. It leaves open tests chosen adaptively, finite-precision stability, other receivers and loss functions. It concerns the data sufficient to predict an optimal price. It does not require three simultaneous electron copies or grant sharp joint canonical values.

## AM4 · PROVED · Eight scores are necessary for the full load set

This sharper count, added after AM2, concerns the **entire achievable vector of seven integrated loads**. It applies already at $t=1/20$. It does not establish a count of eight for just the lower boundary of one chosen price. Consider arbitrary probability laws on the closed ball of AF1, with the total effect provided. Each further datum is one exact ordinary discrimination success for a fixed prior and preparation ensemble. The ensemble may have any finite size. No settings are chosen from the unknown law.

Here is a direct independence check. Use $r=a_f/b_f$, $u=-a_g/b_g$, $M=f/b_f$, $N=g/b_g$ as scalar functions, distinct from the normal matrix, and put
$$
 k=b_c+\rho,\qquad \mu=(rk-a_c)/(r+u),\qquad V_*=(k-\mu)M+\mu N,\qquad 0<\mu<k .
$$
Using AM1 the eight mean functions, up to positive scale, are
$$
 \min(0,-g/a_g),\quad \min(M,N),\quad
 \min(C_\pm,W),\quad \min(C_\pm,kM,V_*),\quad \min(C_\pm,kM,kN).
$$
To see this, the first direction is 1, with coefficient $-1/a_g$ on 6 in the second representation. Direction 6 uses $b_g$ times the second minimum. AM2 handles 0234 and 0235. For 4, support 013 uses coefficient $\rho$ on 3 and $k/b_f$ on 0. Support 036 splits k into $k-\mu$ and $\mu$ by solving $r(k-\mu)-u\mu=a_c$. For 1346 take $N_4+(a_c+ku)N_1=(k/b_g)N_6+\rho N_3$. Support 013 gives $kM$ and support 14 gives $C_+$. Reflect for 5 and 1256.

**Distinct bends.** For each sign the triple tie $M=N=C_\pm/k$ passes through the interior. Set $n_z=0$, $n_x=(N_0-M_0)/(v(M_x-N_x))$, and $n_y=\pm c_y(kM-c)/v$ evaluated at this x. The [certified values](experiments/rays.txt) are about 0.44636 and $\mp0.48836$. The two equations are transverse because the first has a nonzero x coefficient and no y coefficient while the second has a nonzero y coefficient. For each ternary minimum the plane $C_\pm=V_*$ or $C_\pm=kN$ thus has an open patch with a genuine derivative jump where $N<M$, and an open patch with no jump where $N>M$. With y coefficients normalized, these four planes are unique among the eight functions. In fact the offsets from c of $kM,kN,V_*,W$ at the center have distinct nonzero absolute values near 0.151, 1.453, 0.809 and 1.289. The sign change in y reverses the normalized offset. The other planes $M=N$ and $g=0$ have no y coefficient. These two are distinct since M is strictly positive on the ball by SA1. The latter plane and both $C_\pm=W$ cut the interior by the positive center values and negative minima in the [check](checks/rays.py).

A linear combination that is affine has zero jumps across every plane away from intersections. The four unique planes force the four ternary coefficients to vanish. The four remaining binary functions have distinct active planes, so their coefficients vanish as well. Moreover the four ternary functions remain independent modulo affine functions and **any finite collection of binary scores**. A binary maximum can contribute only a constant jump across a whole plane away from finitely many other planes. It cannot cancel different jumps on the two open patches just exhibited.

**From independence to a necessary count.** The failure contribution is fixed once the mean is given. Each success supplies a single integral of a fixed function of the label direction. If these integrals and the mean determine all eight integrals for every law, the eight functions must lie in their linear span modulo affine functions. Otherwise the finite signed evaluation argument of [AN3](TERNARY.md) gives a mass-zero finite signed measure killing all supplied functions and the coordinates while changing one of the eight. Normalizing its positive and negative parts produces two probabilities contradicting determination. If desired, mix both with the same compensating atom to fix the mean at zero, retaining a positive weight on each original law. This also permits the tests to have been chosen as a function of that fixed mean.

The pointwise bound $k_i\le1/w_i$ in AF1 and $w_i>1/20$ for every charged word give unused capacity at $t=1/20$ for every selection. Knowing the feasible loads recovers the entire selection-mean polytope by (5), since the normal matrix has rank three. Its support functions in the eight directions are the eight integrals. Thus eight scalar scores are necessary and sufficient for this stronger task, and at least four scores must involve more than two hypotheses in any finite list. AM3 attains both bounds together. The use of an open ball here permits mixed successful effects. The distinct spatial construction in AZ3 establishes the lower bound on maximum test size for the original price question even with pure directions before dilution.

**Sphere version.** The same lower count holds for arbitrary laws on the unit sphere. The triple-tie line passes through the open ball, hence meets the sphere transversely. The two independent affine equations restrict to local coordinates there. Each of the four distinguished circles therefore has open arcs with and without a jump. The other binary cuts also have both signs on the sphere. Distinct planes meet a proper circle in at most two points unless they contain that circle and thus coincide. Measure jumps in the local defining affine coordinate as in AN3. The independence proof goes through, and the compensating atom for centering can be chosen on the sphere opposite the common mean. No bound on spatial preparation cost is imposed in this extension.

## AM5 · PROVED · The count transfers to the bounded spatial codes

Use the preceding finite signed witness $\Delta$ on the sphere, with zero mass and first moment. Let I be the antipodal map. Even when $\Delta$ is not odd, the probabilities
$$
 \lambda_\pm=\frac{|\Delta|+I_*|\Delta|\pm\alpha\Delta}{2\|\Delta\|_{\rm TV}},\qquad 0<\alpha<1
$$
are centered with identical finite support. Add them with the same strictly positive weight $\xi$ in the third band of [AZ3](ZAK.md), holding the first two bands fixed. All supplied scores still agree because the common parts cancel and the mean is unchanged. One of the support integrals differs by the original nonzero signed integral times $\alpha\xi/\|\Delta\|_{\rm TV}$. The kinetic and position ceilings, marginal matching and first moments of AZ3 hold unchanged. At $t=1/20$ every selection still meets the budgets, so the load sets differ. Thus even in this spatial class the full set requires eight fixed scores and at least four nonbinary scores. This is a worst-case exact statement with no uniform lower bound on the size of a discrepancy.
