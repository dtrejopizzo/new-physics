# Moving phase information into the preparation

## Record check

12 December 2026. [Design](DESIGN.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md), [KT4](../phase-022-positive-kernels/TANGENT.md), [sector bound](TAGGED.md) and [priority comparison](bibliography/). QT3 is a strict penalty for a fixed number probe. The rival changes the signal, with the original ceiling on its mean. The alternating support, two output axes and rare branches were chosen after inspecting equality in QT1. The free benchmark can survive a readout restriction in two quite different senses. See [robustness](ROBUST.md).

## QS1 · PROVED · Forced populations at free trace

Write $P_l$ for signal populations and $r_j^2$ for reference populations, zero at negative indices. Put $\Lambda=(1+\sqrt2)^2$. For product inputs of signal mean at most one, attaining $\operatorname{tr}F=2\Lambda$ in QT1 requires mean one and $B_s=2A_s$ in each sector. Thus
$$
 \sum_j r_j^2\left[(s-j)P_{s-j-1}-2(s-j+1)P_{s-j+1}\right]=0
$$
with the bracket set to zero for negative $s-j$. This holds also on inaccessible purifications because the squared norms use only populations. Starting at the lowest occupied reference index, induction cancels the convolution. Hence $P_1=0$ and $P_{l+2}=(l+1)P_l/[2(l+2)]$. Normalization gives
$$
 P^*_{2k}=\binom{2k}{k}8^{-k}/\sqrt2,\qquad P^*_{2k+1}=0,\qquad
 \sum_l P_l^* z^l=(2-z^2)^{-1/2}.
$$
This follows by the binomial expansion, convergent for $|z|<\sqrt2$. The first two raw moments are 1 and 5. The law alone imposes no phases. With a diagonal reference all occupied sectors have a signal of even parity in each reference component and the linear terms couple different signal parities at the *same* reference level. Invariance removes those terms. In particular D zero cannot attain the trace. No signal with a hard number ceiling attains it for any finite D.

## QS2 · PROVED · Exact boundary with a two-level reference and sector tags

At fixed trace $2\Lambda$ choose any unit vector e in the real displacement plane and its quarter turn f. For any $0\le t\le1$ we attain
$$
 F=2\Lambda[t\,ee^\top+(1-t)ff^\top].
$$
Prepare a pure signal with populations $P^*$ and a pure independent reference $r_0|0\rangle+r_1|1\rangle$, both coefficients strictly positive, mean reference charge $r_1^2$. Write
$$
 m_k=(2k+1)P^*_{2k}/2 .
$$
The sum is one. Each weight is at most the sum of all later ones since $m_{k+1}/m_k=(2k+3)/(4k+4)>1/2$. Thus a subset sums to t. Greedily subtract a weight when it fits. Otherwise the residual already fits in the tail. Induction bounds every residual by the remaining tail, which tends to zero. Assign angle $\gamma_k$ of e to this subset and of f to the rest. With $c_{2k}=\sqrt{P^*_{2k}}e^{i\phi_k}$ choose
$$
 \phi_0=0,\qquad \phi_{k+1}-\phi_k=\pi+2\gamma_k .
$$
For isotropy take $t=1/2$. In this case $\langle a^2\rangle=0$ because its terms are $-\sqrt2 m_k e^{2i\gamma_k}$, and $\langle a\rangle=0$ by parity. The covariance is isotropic with excitation one. The pure state is non-Gaussian since a centered pure Gaussian with isotropic covariance has excitation zero by the determinant condition in KT5.

In each sector $s=2k+1+j$ with $j=0,1$ the base is the even signal basis vector with reference $1-j$, carrying its own phase. The only tangent coordinate is $|2k+1,j\rangle$. The raising and lowering amplitudes on it are
$$
 u_0=\sqrt{2k+1}\,c_{2k}r_j,\qquad v_0=\sqrt{2k+2}\,c_{2k+2}r_j
       =-u_0 e^{2i\gamma_k}/\sqrt2 .
$$
Use two orthogonal analyzer rows with base entry $1/\sqrt2$ in the phase convention of the normalized base vector, and tangent entry $\pm e^{-i(\phi_k+\gamma_k)}/\sqrt2$. These make $u$ in QT1 have argument $-\gamma_k$ up to sign and $v=-\bar u/\sqrt2$. Retain the sector and binary sign, distribute orthogonal complements arbitrarily and keep sector zero as a constant. The joint contribution per sector to F is $2\Lambda m_k r_j^2 e_{\gamma_k} e_{\gamma_k}^\top$, where $e_\gamma=(\cos\gamma,\sin\gamma)^\top$. Summing gives the formula. Reduced trace at fixed shape is available by randomizing the sign with a sector-independent probability, since sector derivatives vanish. Thus the entire trace region is attained with countable records. There is no claim for prescribed label masses.

For fixed nonzero reference coefficients the score grows at most as $C\sqrt{s+1}$, by the recurrence and the two possible base amplitudes. The local score estimator is regular. In detail its conditional first-moment operator on each sector has norm at most a constant times $\sqrt{s+1}$, so it maps the total number form domain continuously to the Hilbert space. The orbit is differentiable in this form norm since the state has exponential number tails and $aW(z)=W(z)(a+z)$ on the form domain. The identity follows from the explicit line translation and modulation products on Schwartz vectors and closure in the graph norm. Apply norm differentiability to both the state and its lowered vector. This justifies differentiation through the expectation and gives finite local second moments. The implementation requires arbitrarily high sector resolution, a signal with an infinite tail, and phase control relative to the displacement during preparation. No such phase resource can be inferred from the mean alone.

## QS3 · PROVED · At zero reference size the closure still contains the free region

Even without any coherent readout reference, number measurement alone suffices for the following limiting experiment. Fix the angles and phases of QS2. For $0<\epsilon<1/6$ use a pure signal with even populations $(1-6\epsilon)P^*+5\epsilon\,\delta_0$ and odd populations $\epsilon m_k$ at $2k+1$. Keep even phases and give odd level $2k+1$ phase $\phi_k+\gamma_k$. The odd conditional law has mean 4 and second moment 28 by differentiating the generating function of QS1 through order three. Thus the signal is normalized with mean $1-2\epsilon$ and second moment $5-2\epsilon$. The phase coherence is supplied at preparation.

Report all even levels as one background label. Report each odd level according to its assigned axis. At zero, for odd level $2k+1$ the normalized complex derivative of QT1 is
$$
 \sqrt{2\Lambda m_k}\,\sqrt{1-6\epsilon}\ e^{i\gamma_k}
$$
except at $k=0$ where the change of the vacuum amplitude adds a term of order $\epsilon$ in the same direction, by the mean value theorem on a neighborhood of the positive vacuum mass. Indeed the odd base phase performs exactly the alignment of the two tangent amplitudes in QS2. Multiplication by $\sqrt{\epsilon m_k}$ gives the raw derivative. The amplitudes entering QT1 before the factor $\sqrt2$ have limiting magnitudes $\sqrt{2m_k}$ and $\sqrt{m_k}$. In an axis group of weight w the raw derivative is $\sqrt{2\Lambda\epsilon}\,w e^{i\gamma}\sqrt{1-6\epsilon}+O(\epsilon^{3/2})$. The mass is $\epsilon w$. The even label has mass $1-\epsilon$ and cancels both derivatives. Its Fisher contribution is $O(\epsilon)$. Each positive group therefore contributes $2\Lambda w e_\gamma e_\gamma^\top+O(\epsilon)$ and we omit empty groups. The Fisher limit is the prescribed matrix. The limit state itself is blind.

Arbitrary smaller trace follows by replacing the label with an independent draw at its central probabilities with fixed probability, scaling all derivatives uniformly. Additional labels may split a positive row. Thus, optimizing preparation, the **closure** of the region with at most k labels and finite reference cap D including zero is exactly
$$
 F\succeq0,\quad \operatorname{rank} F\le k-1,\quad \operatorname{tr}F\le 2\Lambda .
$$
Necessity follows by centering and QT1. For two labels use one axis, for one label only zero. When retaining full number tags is required, at D zero the unpooled scores in each odd group give the same limit by summing their squared normalized derivatives. Even contributions vanish by projection onto the even sectors of derivatives of the odd part, of mean energy $4\epsilon$. Scaling down using the tagged record at D zero can instead be done by mixing the input with its own number dephasing, reducing derivatives and preserving central masses. This does not require a retained preparation flag.

## QS4 · PROVED · Finite signs distinguish the limits

For any number-diagonal readout with the QS3 probe, compare the distributions under $W(z)$ and $W(-z)$. Parity conjugates the shifts and leaves the measurement invariant. Their total variation distance is at most $2\sqrt{\epsilon(1-\epsilon)}$, the trace distance between the probe and its parity transform. This follows by diagonalizing the difference of the two pure projectors on their span, using overlap $1-2\epsilon$, and bounding any event by the positive part. Independent loss multiplies this bound by $\eta$. With equally likely signs no decision succeeds above $1/2+\eta\sqrt{\epsilon(1-\epsilon)}$ for one incident. The bound is uniform even in the displacement size. For an invariant joint analyzer and a number signal, the same argument transfers the parity change to the reference. With a pure reference of odd mass t replace $\epsilon$ by t. This includes the QT3 odd-D limiting sequence.

A stronger finite-count obstruction follows by giving the estimator the erasure pattern for m independent repeated trials of the same sign. For b successes the same overlap bound on product probes gives $\sqrt{1-(1-2\epsilon)^{2b}}\le2\sqrt{b\epsilon}$, also for joint analysis invariant under the relevant parity. Averaging and using concavity gives advantage at most $\sqrt{m\eta\epsilon}$ over chance. This is a necessary sample cost, even if the local product approaches the ideal value. The ordinary score optimum does not imply uniform finite-shift discrimination.

## QS5 · PROVED · Equal optimal matrices and equal mean charges, different finite decisions

Take exactly the same even pure signal as in QS2 with $t=1/2$, e the position axis and f the kick axis. The greedy rule assigns $k=0$ to e, so $c_0=2^{-1/4}, c_2=-c_0/2$. For $0<b<1$ use pure positive reference amplitudes with populations
$$
 ((1-b)/2,\ b,\ (1-b)/2).
$$
Every experiment uses the same hard reference cap two, mean one for each oscillator, and the same independent efficiency. For **every** b there is a tagged invariant readout giving exactly $F=\Lambda I$.

Indeed the proof of QS2 extends to three reference levels. In every sector with an odd signal tangent coordinate $h_j=|2k+1,j\rangle$ the even base is nonzero, since an adjacent reference level exists. Use its normalized vector $\xi$. Choose positive weights $w_j$ summing to one over the present odd coordinates of this sector. For each such j use the pair of rows
$$
 (\sqrt{w_j}\langle\xi|\ \pm e^{-i(\phi_k+\gamma_k)}\langle h_j|)/\sqrt2.
$$
The effects sum to the projection onto the base and odd coordinates. Complete by a separate complementary outcome. Sectors without a tangent may be reported in full. The square root of the base weight cancels in the normalized derivative. Every coordinate therefore contributes exactly as in QS2 with its own $r_j^2$, and summation proves the assertion. Equal splitting works since there are at most two odd coordinates. For fixed b their squared amplitudes relative to the sector base are bounded by a constant times $s+1$ by the recurrence, so the same regularity proof applies.

Now fix equally likely translations $Q=\pm h$, $h=1/25$, $P=0$. Compare the best sign decision from an invariant record, counting erasures. For $b=10^{-6}$, changing the displacement sign is equivalent by joint parity to changing the reference parity alone, since the signal is even. Thus **every** allowed record has total variation below 0.0016 after loss, by QS4.

For $b=1/3$, use just the signed difference in sector one of the locally optimal analyzer, assigning zero elsewhere. Its pre-erasure expectation M is bounded by one in absolute value and has derivative
$$
 M'(0)=2r_0r_1 c_0(c_0/\sqrt2-c_2)=(1+1/\sqrt2)/3
$$
by the two occupied coordinates $|0,1\rangle$ and $|1,0\rangle$ at first order. The dimensionless translation generator H has $\|H\psi\|^2=3/2$. Expanding its square as a sum of the terms $2a^\dagger a+1,-a^2,-(a^\dagger)^2$ divided by two gives $\|H^2\psi\|\le(5+2+\sqrt{10})/2$ by QS1. Differentiating the expectation of a contraction twice along this unitary orbit now gives $|M''|\le10+\sqrt{10}$. Consequently the incident total variation distance is at least
$$
 \eta\,|M(h)-M(-h)|/2
 \ \ge\ \eta\left[h(1+1/\sqrt2)/3-(10+\sqrt{10})h^2/2\right]>0.0096 .
$$
The strict inequality follows already from $1/\sqrt2>0.707$ and $\sqrt{10}<3.163$. Equal-prior success is one half plus half the total variation, by choosing the more likely sign at each report. At $L=100$ nm the two shifts are $\pm4$ nm. The upper experiment thus stays below 50.08 percent and the lower experiment exceeds 50.48 percent. These are one-sided guarantees, not estimates of exact optima.

**QS6 · NO-GO.** The separation survives restricting both comparisons to analyzers attaining the same optimal local matrix. It refutes prediction of finite signed discrimination from that matrix, the signal, the excitation ceilings, mean charges and efficiency alone. The missing resource here includes the distribution of charge coherence within the finite reference. Both experiments presuppose the same preparation axes and access to infinitely many sector tags.

## QS7 · PROVED · An independent single-axis check of the matched comparison

Keep QS5 and, for this check only, optimize the readout freely for one known axis and one equally likely displacement pair. Let $f_l$ be the number amplitudes of the displaced even probe for the positive sign, with negative indices set to zero. The negative sign multiplies $f_l$ by $(-1)^l$. In total sector s the two unnormalized vectors thus have the form $x_s+y_s$ and $x_s-y_s$ up to a phase, where the orthogonal terms have reference levels even and odd respectively. Their squared norms are
$$
 \|x_s\|^2=(1-b)(|f_s|^2+|f_{s-2}|^2)/2,\qquad
 \|y_s\|^2=b|f_{s-1}|^2 .
$$
The difference of sector projectors on these unnormalized vectors has eigenvalues $\pm2\|x_s\|\|y_s\|$ on their span when both terms are nonzero. Otherwise it vanishes. For any decision effect between zero and identity its trace pairing with this difference is bounded above by the positive eigenvalue. Take the direct sum of the positive projections to achieve the sum. This is a bounded invariant binary test, even if the sectors are never reported. Absolute convergence follows by Cauchy–Schwarz. Thus
$$
 \boxed{P_{\rm sign}^{\rm best}(b)-\tfrac12=
 \eta \sqrt{b(1-b)}
 \sum_{s\ge0}|f_{s-1}|\sqrt{\frac{|f_s|^2+|f_{s-2}|^2}{2}} .}
$$
The sum is the affinity of two normalized distributions, independent of b. At the four-nanometre test it is strictly positive by the explicit QS5 witness. This gives an independent separation without using an upper Taylor estimate for the weaker reference. The best reference in this mean-one three-level class has $b=1/2$ whenever the sum is positive. Mixed references cannot improve this by the diagonal channel argument of QT2. The gain above chance vanishes at either endpoint. This prediction has a different dependence on b from the **constant** optimal local matrix for every interior b. The binary optimum need not itself estimate two local displacements, which is why QS5 separately tested locally optimal readouts. Joint decisions with an axis revealed after measurement remain open.
