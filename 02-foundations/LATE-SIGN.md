# What can a binary choice made after storage certify?

## Record check

13 December 2026. [Design and revisions](../03-research/phase-039-training-cost/DESIGN.md#phase-errors-and-a-late-output-sign), [screen](../03-research/phase-039-training-cost/bibliography/), [routes through 039-415](../05-meta-and-planning/ROUTES-INDEX.md). Reopen 039-415 with a phase-dependent rival. Use the [GNT7 balanced pairs](PHASE-CYCLE.md) on the [GDT4 five-mode guide](CROSS-TANGENTS.md). Return to [GNS7–9](WEAK-DIRECTION.md) for the four original displacements. The quantity to certify is optimal corrected entanglement fidelity on the transmitted code relative to a maximally entangled reference, as in GNT2. No microscopic interpretation of the dimension is assumed.

## GNU1 · NO-GO · A phase supplied before storage can defeat the entire test

If the channel receives the classical phase label z of the GNT7 test before storage, it can measure in the intended final basis rotated back through the specified output unitary, keep only the classical port, then reprepare its ray. To mimic scalar capture q, replace the stored word by a uniform one with probability $1-q$. For every input the prescribed analyzer gives exactly the intended law, including after averaging. This channel is entanglement breaking for each setting. Recovery leaves a separable state whose overlap with the five-dimensional target is at most $1/5$ by Cauchy–Schwarz on product vectors and convexity. The simulation uses the phase and the fixed analyzer alone. It needs neither the pair nor its sign. This changes the GNT assumption of a common channel. It does not show that the transmitted quantum state itself reveals the phase.

## GNU2 · PROVED · The contrast retained by a late bit

Use the 20 real signed inputs $(\psi\pm x_S)/\sqrt2$ before inverse-pole normalization. After the storage output is committed, draw an independent fair bit. Either do nothing or apply the unitary $|\psi\rangle\langle\psi|-P$, P the tangent projector. In the latter case negate the usual signed score. The two output settings have to be physically implemented. No input phase control is needed. The storage map N must be common to the two choices, all signs and pairs. It returns the five-mode code with no bypass to the reader.

Choose real tangential coordinates in the port basis. Write each Kraus map in base and tangent blocks
$$
 K_k=\begin{pmatrix}a_k&b_k\\ c_k&D_k\end{pmatrix},\quad
 L=\sum_k\bar a_k D_k,\quad M=\sum_k c_k\bar b_k .
$$
Here b is a row and c a column. A signed input difference maps to an output with lower-left column $Lx+M\bar x$. The random signed readout removes both diagonal blocks by subtraction. Thus for the real GNT7 frame the incident statistic, after known transmission correction and uniform blanks, has mean
$$
 S=\Re\mathrm{tr}(L+M).
$$
Indeed the signed difference in port populations after this operation is $2\Re(Lx+M\bar x)/\sqrt5$. Use the tight frame identity of GNT7. The additional M term explains why two readouts suffice for a fidelity witness even though they do not isolate L.

### Bounding the best score at low fidelity

Put $p=\sum|a_k|^2$, $q=\sum|\mathrm{tr}D_k|^2/16$, $A=\Re\mathrm{tr}L$. Trace preservation, trace Cauchy–Schwarz on each D and then vector Cauchy–Schwarz give
$$
 0\le p,q\le1,\quad \sum\|c_k\|^2=1-p,\quad
 \sum\|b_k\|^2\le4(1-q),\quad
 A\le4\sqrt{pq},\quad S-A\le2\sqrt{(1-p)(1-q)}.
$$
Identity recovery already gives fidelity $(p+16q+2A)/25$. Under $F_{\rm opt}\le.95$ and for $0\le\lambda\le1/2$,
$$
 S\le23.75\lambda-\lambda(p+16q)+4(1-2\lambda)\sqrt{pq}
                  +2\sqrt{(1-p)(1-q)}.
$$
For $u,v>0$ bound the first doubled square root by $up+q/u$ and the second by $v(1-p)+(1-q)/v$. Maximizing the linear bound over the square gives
$$
 S\le23.75\lambda+
 \max\{2(1-2\lambda)u-\lambda,v\}
 +\max\{2(1-2\lambda)/u-16\lambda,1/v\}. \tag{1}
$$

## GNU3 · NUMERICAL · A narrow bracket and a matching physical-code channel

With $(\lambda,u,v)=(.070639,.981868,1.61566)$, (1) gives less than **3.91229**. Conversely take $r=.98902588,\ w=.9710928$ and
$$
 K_0=r|\psi\rangle\langle\psi|+wP,\qquad
 K_i=\sqrt{(1-r^2)/4}|i\rangle\langle\psi|+
          \sqrt{1-w^2}|\psi\rangle\langle i|,\quad 1\le i\le4.
$$
The tangent basis is real. Direct summation gives trace preservation and score $4rw+2\sqrt{(1-r^2)(1-w^2)}>3.91227$.

To verify the recovery null use the GNT2 dual with $Y=(r+4w)K_0$. Its diagonal block dominates the vectorized $K_0$ projector since the diagonal inverse test gives one. On the disjoint pairs of entries for $K_i$ the exact inverse test is
$$
 \frac{(1-r^2)/4}{(r+4w)w}+\frac{1-w^2}{(r+4w)r}\le1 .
$$
Thus the optimal fidelity equals $(r+4w)^2/25\le.95$, matching identity recovery. The [rational check](late.py) verifies the sum, upper bound and lower score. This brackets the optimum over all five-mode channels, with no claim of an attained decimal endpoint or physical construction of this particular noise channel in the laboratory.

## GNU4 · CONDITIONAL · An error budget for the bit

Model the two applied tangent phases as 0 and $\pi+\epsilon$. Require the error law to be independent of input and stored state, with $|\epsilon|\le.10$ radian. Diagonal blocks still cancel. The score becomes $\Re[\alpha\,\mathrm{tr}(L+M)]$ with $\alpha=(1+\mathbb E e^{i\epsilon})/2$. On a common channel its maximum under the fidelity null cannot increase since $|\alpha|\le1$ and a known output rotation does not change optimal recoverability. For .998 scalar capture and base reset the mean is at least $3.992(1-.10^2/4)=3.98202$ by the cosine inequality. In the absence of setting leakage the general lower bound for power at the same cut is $3.992(1-\epsilon_{\max}^2/4)$. It is a sufficient bound, not a maximum tolerable error.

**Partial disclosure model.** Independently on a fraction at most .10 of trials an apparatus can learn the bit in advance. In those trials allow any channel depending on the bit, but still identical for all hidden pairs and signs at a given bit. On other trials test the common channel against $F_{\rm opt}\le.95$. This is a contamination guarantee on that common channel. It does not infer the fidelity of an arbitrary time-dependent ensemble with a known mean fault rate.

For each leaked setting any resulting five-word POVM $F_l$ scores at most four in absolute value. Indeed the ten-pair sum reduces by the frame identity to
$$
 \sqrt5\sum_l\Re\langle\psi|F_l P|l\rangle
$$
with l the port ket. Bound each term by $\sqrt{\langle\psi|F_l|\psi\rangle}\sqrt{(4/5)\mathrm{tr}(PF_lP)}$ and sum by Cauchy–Schwarz. The bound is attained by the setting-aware simulation with unit capture. Thus the null mean is at most $.9(3.91229)+.1(4)$. The calibrated alternative assumes scalar response throughout, including any disclosures.

Keep every launch and use the GNT8 known pole factors, independent attempts and .0001 incident TV allowance per group for remaining errors. Before applying the bit sign, subtract the midpoint of the minimum and maximum incident score in that input group, including its known pole normalization. This constant contributes zero after the independent fair sign, even with a setting-dependent response. Both signs now have the same enclosing interval, so the range sum stays below 10.21. Without midpoint subtraction the randomized range could be larger. At 20,000 launches per signed pair, **400,000 signal attempts** total, accept above **3.9515**. Both margins exceed .029 including .001021 bias. Each one-sided probability is below $\exp[-2(400000)(.029)^2/10.21^2]<.0016$. Extra verification of phase control, causal separation, detector response and blank behavior is required. The stochastic leakage assumption does not follow from observing high scores.

**Implementation constraint.** The binary phase is a projection-generated rotation of at most $\pi$ ideally. Under the isolated matrix control of GMR7 it can be composed with the selected analyzer in a single 100 ps unitary interval for $E_0=h_{\rm Planck}/(100\,\mathrm{ps})$. Choice latency, storage decoherence and reset remain separate. The angular error is on a relative mode phase. It cannot be read as a 100 ps clock accuracy or a universal device bandwidth.

## GNU5 · NO-GO · Direct substitution of the displacement pulses fails

Use both GNS settings and the same late bit. In the physical dephased gauge the complex tangent matrix E consists of two real columns and two imaginary columns. Put $W=\bar E E^{-1}$, a real involution. The four measured lower-left columns form $(L+MW)E$. Real inversion is still valid for each column, but the former trace estimator now returns $\Re\mathrm{tr}(L+MW)$. W need not preserve length.

For this guide $\mathrm{tr}(WW^*)>64$ by the rational Gram check, so $\|W\|>4$. Pick real unit vectors a,b and use
$$
 K_0=.8|\psi\rangle\langle\psi|+P-.2|b\rangle\langle b|,
 \qquad K_1=.6(|a\rangle\langle\psi|+|\psi\rangle\langle b|).
$$
These maps satisfy trace preservation. They give the unweighted trace $3.04+.36 b^t W a$. Since the bilinear form spans the interval from $-\|W\|$ to $\|W\|$, this can equal **3.992**. For any recovery, each Kraus map K contributes at most $\|K\|_1^2/25$ to corrected fidelity by expanding its singular vectors and using trace preservation of the recovery. Thus fidelity is at most $(4.6^2+1.2^2)/25<.91$. This counterexample concerns a single aggregate, not equality of all physical word frequencies.

## GNU6 · PROVED · A geometry-dependent repair

Observe instead $S_Z=\Re\mathrm{tr}[(L+MW)Z]$, with $Z=I+.105 WW^*$, $T=\mathrm{tr}Z$ and $J=WZ$. This is implemented by replacing the GNS dual vectors $d_i$ by $Zd_i$ in the real inverse. Work in a real orthonormal eigenbasis of Z with eigenvalues $z_j$. Put $r=\|a\|$ for the vector of Kraus base entries in GNU2, and choose $u=a/r$ for nonzero r, any unit u otherwise. Write $h_j=\Re\sum_k\bar u_k(D_k)_{jj}$, $b_j^2=\sum_k|(b_k)_j|^2$ with $b_j\ge0$ here denoting a column norm. Then $h_j^2+b_j^2\le1$. If $JJ^*\preceq kZ$, the reverse term is at most $\sqrt{(1-r^2)k\sum_j z_j b_j^2}$ by Cauchy–Schwarz on the c columns. Combining with the forward term yields
$$
 S_Z\le\sqrt{r^2 T^2+(1-r^2)kT}.
$$
Indeed $\sum z_j h_j\le\sqrt{T(T-\sum z_j b_j^2)}$. For $k=8$, $r\le.95$ implies $T-S_Z\ge(1-.95^2)(T-8)/2$.

For $r\ge.95$ put $c=.87$, $D_j=1-h_j$ and $B=\sum_j(rz_j-c)D_j$. Given $JJ^*\preceq(T-c)(.95 Z-cI)$, use $b_j^2\le2D_j$ to obtain
$$
 T-S_Z-c(1-r+\sum D_j)
 \ge (1-r)(T-c)+B-\sqrt{2(1-r^2)(T-c)B}\ge0.
$$
The last inequality follows from $1+r\le2$. Identity fidelity is at least $(r+\sum h_j)^2/25$ by projection onto the Kraus vector u. Thus the .95 null requires $1-r+\sum D_j\ge 5-5\sqrt{.95}>.126$. In both cases $S_Z\le T-.87(.126)$ using the checks below. This proof assumes exact late parity independent of the hidden input and a common code channel for both settings. The .10 leakage allowance of GNU4 is specific to the other test.

## GNU7 · NUMERICAL · Physical Gram certificate

The [program](late.py) uses the GDT4 nonorthogonal raw coordinates. There W is diagonal $(1,1,-1,-1)$, adjoints are $A^{-1}M^t A$ for real matrices with raw Gram A, and $11.2606<T<11.2607$. Both matrix inequalities follow by strict leading principal minors after multiplying the residuals by A. Solve the GNS8 inverse with weighted dual vectors and the same .001 projection allowance. The upper bounds for the two settings are respectively (3.36,1.07,15.21,16.43) and (11.11,11.27,17.92,17.87), in energy, momentum, delay and negative position order. Total range is below 375.

## GNU8 · CONDITIONAL · Physical comparison and its price

Keep the original sixteen groups, known transmission, the independent late bit multiplying the score and the .0001 incident-law error budget including residual phase implementation. Absolute interval bounds are required when a score is randomly negated. For a centered score vector w at each port the range of the combined bit outcomes is $2\|w\|_\infty$, which can exceed the range of w. Instead subtract the fixed midpoint before multiplying by the fair bit as in GNU4. The range remains bounded by the original width and the mean is unchanged. The null mean before incident errors is at most $T-.87(.126)$, and the scalar capture alternative with base reset gives $.998 T$. Allocate 12 billion independent signal launches proportionally to the GNU7 group range bounds as in GNS9, rounding each up. At most 12,000,000,016 are required. Use cut **11.19455**. Even after .0375 bias each margin exceeds .006, giving each one-sided probability below $\exp[-2(12000000000)(.006)^2/375^2]<.0022$. The earlier trial value 11.1945 missed the lower margin in the exact check. Only the corrected cut is used.

This is a sufficient cost for a linear estimator with the original probe shapes. It is not evidence that twelve billion launches are necessary. The much cheaper balanced test changes the preparations. All counts exclude separate response, timing and reference calibration. None is a hardware observation.

**Verification.** Run `python3 -I -S -B 02-foundations/late.py` and compare the [receipt](late.txt). The rational tests cover the upper and lower channel scores, both incident margins and tail sums, the Gram inequalities and the weighted inverse. Proofs for arbitrary channels require separate review.

**OPEN.** Can the individual physical word probabilities give a comparable guarantee at a practical count, or is the high price intrinsic to the original pulse and guide?
