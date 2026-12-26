# A four-sine receiver checked in the time domain

## Record check

12 December 2026. Read the [entry](../../README.md), [rules](../../GUIDELINES.md), [status](../../05-meta-and-planning/02-STATUS.md), [plan](../../05-meta-and-planning/01-PLAN-quantum-uncertainty.md), [routes through 017-18](../../05-meta-and-planning/ROUTES-INDEX.md), [ledger](../../05-meta-and-planning/CLAIMS.md), [previous decision](../phase-017-asymmetric-records/FINAL-MEMO.md) and [design](DESIGN.md). Searched the project and [brief](../../01-context/RESEARCH-BRIEF.md) for changed gates, complex rotations, three-state decisions, lower envelopes and pressure on individual word budgets. [CD1–CD2](../phase-013-charged-record/DRIVE.md) price unequal transmissions. [BD1](../phase-014-background-floor/DIRECT.md) checks the time-domain signs. [AF1–AF3](../phase-017-asymmetric-records/FINITE.md) and [AM3](../phase-017-asymmetric-records/MENU.md) concern the previous calibrated word table. The new gates change that table and reopen 017-14 and 017-16. See the [phase bibliography](bibliography/) for comparisons. This note checks a particular model instance without a priority claim.

## HC1 · NUMERICAL · Pulse discovery and replay

Take a 100 ps window, 112 GHz command pole, initially empty three-level memory and transmissions $(4/5,4/5,3/10)$. Keep the original orbitals, zero-temperature sea and one electron on the logical input, with the excess input absent on independent off trials. Keep all measured words in order $111,110,101,011,100,010,001,000$. Index them from zero. Only the first seven may report. Use coordinates $(x,z,y)$ throughout.

**Choices after inspection.** To search beyond the equal-pair reflection ansatz of [BR1](../phase-014-background-floor/RECEIVER.md), allow each row to have complex coefficients before applying transmissions. Use short sine expansions and a third transmission of 0.3 to leave room for derivatives in CD2 (1). For each length $N=3,4,5,6$, restart Python 3.9.6 standard-library Random with seed 1801. On each trial draw a $3\times N$ array h in row order, two inclusive randint calls from $-4$ to 4 per entry, real part first. Let H be obtained by complex Gram–Schmidt on the rows, skipping that trial if any residual norm is below $10^{-9}$. For $s\in(0,1)$ take
$$
 e_k(s)=i^{\mathbf 1_{k\ {\rm even}}}\sqrt 2\sin(k\pi s),\qquad
 g_j=\sum_k\overline{H_{jk}}e_k,\qquad R_j=\sqrt{\eta_j}\,\overline{g_j}.
$$
Use the sine sea matrix and orbital projections of [the prior screen](../phase-014-background-floor/checks/search.py), evaluating the sine integrals and projections by composite Simpson quadrature with 800 panels. Retain the complex conjugations in the sea compression. Compute the four Pauli coefficients from the z poles, positive x and positive y, and compute the off probabilities separately. Require the CD2 (1) bound on $U^2$ at most four.

For word i write its raw row as $(w_i,d_i)$, its off probability as $s_i$, and put $p_i=d_i/w_i$ and $c_i=s_i/w_i$. For each charged i with $\|p_i\|<0.133$, fit planes through $(p_i,c_i)$ and three other lifted points. Skip absolute spatial determinants below $10^{-10}$ and require the remaining three points to be above the plane by more than $10^{-9}$ each. In the first screen require at least four such planes with absolute determinant of three gradient differences from a fourth above $10^{-9}$ for some four. Require distances of $p_i$ and the origin to the nearest supporting plane of the spatial hull from inside above $10^{-6}$ and zero respectively. The three-sine example from the first screen at index 7342 had eight incident planes at 110. For a simpler comparison, repeat from the seed requiring exactly four planes, four distinct neighboring indices and distance above $10^{-6}$ from $p_i$ to the boundary inside the tetrahedron of those neighbors.

| Sines | First screen, 8,000 trials | Four-plane screen, 20,000 trials |
|---|---:|---:|
| 3 | 100 | 0 |
| 4 | 345 | 1 |
| 5 | 250 | 8 |
| 6 | 303 | 6 |

Counts refer to passing word and trial pairs. The absence of a three-sine example with exactly four planes only concerns this finite screen. The five-sine example at index 14986 had the desired incidence, but its hull missed the temporal mean times visibility. Retain the shortest four-plane success. No global optimization is claimed. The four-sine search was repeated with identical counts and selected array. The [independent check](checks/independent.py) replays the draws through the selected index, then recomputes the physical and geometric tests for that array only. The retained inputs at zero-based trial 17879 are
$$
 h=\begin{pmatrix}
 3i&-1-4i&2+i&-2i\\
 -3&4&i&-2i\\
 -2+3i&-4&-4-3i&-4+3i
 \end{pmatrix}.
$$
Equivalently, Gram–Schmidt the rows of the following matrix directly in **ordinary real normalized sines**. This is the independent program's convention.
$$
 \begin{pmatrix}
 -3i&-4-i&2-i&-2\\
 -3&4i&-i&-2\\
 -2-3i&-4i&-4+3i&3-4i
 \end{pmatrix}.
$$
Indeed conjugating the input rows conjugates the orthogonalization, and applying the same diagonal unitary on the right preserves every inner product. There is no additional output rotation. Every mode has zero endpoint traces.

## HC2 · NUMERICAL · Raw words, drive and hull

The [program](checks/independent.py) adapts the reviewed [time calculation](../phase-014-background-floor/checks/direct.py). Both the search and this program were inspected before execution. Reproduce the [receipt](experiments/independent.txt) with the Python standard library from this folder.

    python3 -I -S -B -W error checks/independent.py

Compute the actual gates and derivatives by orthogonalizing sampled functions at 96 and 160 Gauss–Legendre nodes. Integrate the incident profiles including the carrier, and the sea by antisymmetrized double quadrature including its derivative limit on the diagonal. The sign check is $\langle 1,P_-s\rangle=1/4-i/(4\pi)$. Compute probabilities by principal minors and inclusion-exclusion for the six logical poles, the off input and $(2,1+2i)^t/3$. Check positivity for the whole Bloch ball, normalization, opposite-pole centers and the last state's probabilities by affine reconstruction. The measured 000 probability is retained on each input. The receipt lists all eight probabilities for each preparation and each raw row separately.

Use the antiderivative of the Legendre interpolant of $RR^*$ and a Cholesky solve for $D=I-E+\int_0^s RR^*$. The integrated CD1 expression gives
$$
 m_b=3.5755507688,\qquad C=313.4598810909,\qquad
 U=\sqrt{m_b+(5/(112\pi))^2 C}=1.9075765290.
$$
Here $m_b$ is the integrated coupling intensity, distinct from the temporal target mass. The sufficient CD2 bound on $U^2$ is 3.7176579158. The command RMS is dimensionless, with amplitude unit $10^5\,{\rm s}^{-1/2}$. The time calculation uses the joint command and includes the endpoint convention of CD1.

Compute $\bar p_T=0.133(\mu_x,\mu_z,0)$ from the sampled rail Gram by [AT1](../phase-017-asymmetric-records/TEMPORAL.md). Put $o=p_2$, from word 101. The distances from zero, $\bar p_T$ and o to the closest supporting plane of the hull of the seven $p_i$ are approximately 0.006800, 0.013476 and 0.010346 from inside, respectively. The hull therefore misses part of the ball of radius 0.133. The tetrahedron on indices 0134 contains $\bar p_T$ and o with margins 0.010734 and 0.007574. The tetrahedron 1246 contains zero with margin 0.006800.

Enumerating all 35 quadruples gives seven lower facets. Exactly four pass through o, with index sets 0123, 0124, 0234, 1234 in that order. Each of their three nonincident words lies above its plane by more than 0.0438 in normalized cost. The absolute determinant of the first three gradients after subtracting the fourth is about 0.190520. The 101 direction has norm about 0.105016. The four pieces occur inside the allowed ball.

## HC3 · NUMERICAL · Primal cost of the parity laws

Call the four incident planes $L_0,\ldots,L_3$ in the order above. For $\epsilon=0.0048$ and each four-bit string b, solve
$$
 (L_i-L_3)(p(b))=\epsilon(b_i-b_3),\qquad i=0,1,2.
$$
Each parity class has eight labels, keeping 0000 and 1111 distinct even though their directions agree. Their mean in either class is o. Allocate probability $\alpha/8$ to each and $1-\alpha$ to the common residual label with $p=(\bar p-\alpha o)/(1-\alpha)$. Use the two pairs of settings in the table. These are mixed directions before the visibility dilution. The temporal comparison fixes the mean of the original aperture law while changing its labels.

For each p, including both means and both residual labels, solve the primal problem
$$
 \min_{k\ge0}\sum_i s_i k_i,\qquad
 \sum_i k_i (w_i,d_i)=(1,p).
$$
Enumerate all 35 four-word bases directly on the raw rows with partial pivoting. The unit center equation and positivity of $w_i$ bound the feasible set. A minimizing basic solution exists when feasible. Compare each primal optimum with the maximum of all seven lower planes, and on the 16 bit strings also with the maximum of just the incident four. Multiply the chosen densities by t and the label probabilities, sum over labels, and check all seven loads individually. When these loads are below one the pointwise optima attain the joint minimum. Unused probability and every 000 go to failure.

The largest parity direction norm is 0.13162335. The unit prices at the center and its residual label are 0.97201743 and 0.99162346. They are 0.84682901 and 0.88323862 at the temporal mean and its residual label.

| Mean | t | $\alpha$ | Even off | Odd off | Largest even load | Largest odd load |
|---|---:|---:|---:|---:|---:|---:|
| Zero | 0.11 | 0.10 | 0.1074055149 | 0.1074121149 | 0.91884046 on 001 | 0.91884046 on 001 |
| Temporal | 0.065 | 0.80 | 0.0551374856 | 0.0551686856 | 0.88289049 on 101 | 0.85785525 on 101 |

Odd minus even agrees with $t\alpha\epsilon/8$ in both cases, giving 0.0000066 and 0.0000312. Indeed the local maximum equals $L_3(p(b))+\epsilon(\max_i b_i-b_3)$. Both classes agree on the affine term and on the mean of $b_3$. Only the even class has a string with all bits zero.

**Precision.** The two time orders agree to absolute tolerance $10^{-8}$ on drive quantities, temporal mean and input laws. The support test excludes gaps within $10^{-9}$ of zero. Primal coefficients below $-10^{-10}$ invalidate a basis. Smaller negative roundoff is clipped to zero and the chosen primal equations are checked at $10^{-11}$. Price agreement with the hull uses $10^{-10}$, the total effects and gap use $10^{-11}$. These are binary64 cross-checks under the fixed model. They furnish neither interval enclosures nor laboratory error bars.

**Comparison with the [outward results](experiments/receiver.txt).** Matching by word, bit string, face or law as appropriate gives agreement within $5.01\cdot10^{-11}$ between printed independent values and the corresponding lower endpoints for 40 raw entries, 48 parity coordinates, 16 incident plane coefficients, four prices and 28 loads. The receipt identifies the actual derivative integral as C. The larger value about 703.74 on the outward drive line is a CD2 upper estimate of C.

## HC4 · PROVED · A binary control specific to this finite pair

These particular parity examples do not defeat every binary decision. Write $q_i(p)=(L_i-L_3)(p)/\epsilon$ and $F=q_0+q_1+q_2-5/2$. On the parity labels, $[F]_+$ is zero except on 1110 in the odd class, where it is $1/2$. Thus the difference in the integrals against the successful center measures is $t\alpha/16$. The common residual label cancels.

Explicitly let $F(p)=a+u\cdot p$ and take $D>1+|a|+\|u\|$. Give the maximally mixed state weight D and the Bloch vector $u/(D+a)$ weight $D+a$, normalizing by $2D+a$. Their maximum weighted likelihood on reports integrates the common constant plus $[F]_+$, with that same normalization as in [AF2](../phase-017-asymmetric-records/FINITE.md). Failure contributes equally at fixed mean and mass. This binary success therefore differs by $t\alpha/[16(2D+a)]$. A lower bound against every preassigned finite list needs witnesses adapted to the list. The two displayed numerical gaps alone test the price calculation.
