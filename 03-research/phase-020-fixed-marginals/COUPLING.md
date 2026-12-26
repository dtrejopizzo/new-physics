# A change of correlations with both calibrations fixed

## Record check

12 December 2026. Reviewed the [design](DESIGN.md), [routes](../../05-meta-and-planning/ROUTES-INDEX.md) especially 012-1, 019-5, 019-9 and 019-12, [brief](../../01-context/RESEARCH-BRIEF.md), [JT1–JT5](../phase-012-joint-register/JOINT-TARGET.md), [AT1–AT3](../phase-017-asymmetric-records/TEMPORAL.md), [RC1–RC5](../phase-019-optimal-reconstruction/ROTOR.md) and [literature comparison](bibliography/PRIORITY.md). Searches for joint measurements with the same marginals found direct finite analogues. The numerical comparison below uses the existing continuous electronic target with its reported weight, including failure. The alternative changes even the joint event law at the mixed state. It need not preserve the undiluted calibration on other orbitals.

## MG1 · PROVED · A two-row perturbation

Use JT1 notation. In logical coordinates x,z,y, write $\sigma$ for the corresponding Pauli matrices. Weight $\lambda$ has Lebesgue reference measure on $[0,1]$, angle has measure $d\theta/(2\pi)$. All effects below are densities relative to these measures and counting measure on energy index m. Denote the two indices $m=0,-1$ by $\epsilon=+1,-1$ respectively. Set $A=[r_0,r_1]$, with the real columns of JT2. In these two rows, before logical dilution, the compressed effects are
$$
 E_\epsilon=\frac{\eta}{2}A[I+x\sigma_x+\epsilon(w\sigma_z+u\sin\theta\,\sigma_y)]A^\top,\qquad
 w=1-2\lambda,\quad u=\sqrt{1-w^2},\quad c=\cos\theta,\quad x=uc .
$$
This follows by swapping the columns in the second block and using $r_{-1}=r_1$. The two rows have the same span only after this compression. Fix $\eta=4/5$ and apply the common logical depolarization with visibility $v=0.133$ to the effects **after** this congruence, equivalently to the logical input before compression.

Define the real functions
$$
 \begin{aligned}
 B&=u^2(1-c^2),&G&=4c^2-1,\\
 P&=-G/4-x(2c^2-1)/2,& V&=(2x-1)G/4,\\
 X&=wBP,& Z&=wBV,\qquad \delta=xX,\\
 R&=1-w^2[(1-x^2)BP^2+2V+BV^2].
 \end{aligned}
$$
The symbol B in this construction is a local trigonometric function. Write $B_{\rm off}$ for the probability cap. Replace the two matrices by
$$
 E'_\epsilon=\frac{\eta}{2} A\left[(1+\epsilon\delta)I+
 (x+\epsilon X)\sigma_x+\epsilon(w+Z)\sigma_z+
 \epsilon u\sin\theta\sqrt R\,\sigma_y\right]A^\top. \tag{1}
$$
All other indices and the null are unchanged. No extra output is present.

**Positivity.** The [rational interval cover](CERTIFICATE.md) gives $4/9<R<4$, $|\delta|<1/10$ over the entire closed rectangle $0\le u\le1,-1\le c\le1$ with either sign of w. The difference of the squared scalar part and the squared planar part in brackets is
$$
 (1+\epsilon\delta)^2-(x+\epsilon X)^2-(w+Z)^2=BR .
$$
The term linear in $\epsilon$ vanishes exactly since $\delta=xX$. The imaginary part completes the squared length, giving positive rank one even on the edges. Invertibility of A preserves rank. The diluted directions therefore all have length v.

**Calibration.** The two-row sum is unchanged pointwise. This preserves the entire angle and weight marginal. For each weight, angular averages of $X,Z,\delta$ vanish. Indeed $E[(1-c^2)(4c^2-1)]=0$ and $E[c^2(1-c^2)(2c^2-1)]=0$ by the cosine moments $1/2,3/8,5/16$. Other terms are odd in c. The imaginary part averages to zero by reflection. This preserves the entire energy and weight marginal. Linearity preserves both equalities through dilution, all priors, all mixtures, and all parameter-independent processing of either marginal. The pair laws differ, as shown below.

These equalities hold for every state on the promised two-dimensional span. For a target aperture implementation, conjugate the sum-normalized undiluted measures by the isometry $J(J^*J)^{-1/2}$ as in AT1 and complete the orthogonal complement. Calibration on that complement is unconstrained. The BR2 electronic implementation processes the occupied words on the original input. It simulates the final diluted effects directly.

## MG2 · PROVED · The actual receiver can pay the cost

The new distribution is reflected in y. Use the exact AT2 price, with $t=\eta\operatorname{tr}(J^*J)/2$. For either calibrated affine form $L=h,z$ of SA1 write
$$
 (f,l,r)_L=L_0\,Q+L_x H_x+L_z H_z ,
$$
where $Q,H_x,H_z$ are the three rows of the map from the scalar, x and z entries in brackets in (1) to the scalar and diluted planar coefficients **without** the factor $\eta/2$. Specifically for $A=\left(\begin{smallmatrix}a&b\\c_0&d\end{smallmatrix}\right)$,
$$
 \begin{aligned}
 Q&=((a^2+c_0^2+b^2+d^2)/2,ab+c_0d,(a^2+c_0^2-b^2-d^2)/2),\\
 H_x&=v(ac_0+bd,ad+bc_0,ac_0-bd),\\
 H_z&=v((a^2-c_0^2+b^2-d^2)/2,ab-c_0d,(a^2-c_0^2-b^2+d^2)/2).
 \end{aligned}
$$
The y coefficient is $v\det(A)$ times the corresponding bracket entry. For L the two changes of unnormalized scores before taking the positive part are opposite, $\pm \eta(f\delta+lX+rZ)/2$. The increase in their positive-part sum is at most the absolute value of **one** change, by monotonicity and Lipschitz continuity. Thus the increase in $tE[L]_+$ is bounded by
$$
 \frac{\eta}{2}\sqrt{E_{\lambda,\theta}(f\delta+lX+rZ)^2}.
$$
Here $E[L]_+$ denotes averaging the positive part. The right-hand integral uses the uniform reference, independently of the state. The certificate bounds the two increases by 0.010855 and 0.037211. Starting from the AT3a upper bounds 0.380 and 0.012 gives $tH<0.390855$ and $tZ_{\rm cost}<0.049211$.

Consequently $tS\ge t\bar M-(r_c+u_c)tH>1.109$ for the AT2 supply using $\bar M>4.55$ and $r_c+u_c<2.375$. Here $u_c$ is the price ratio in AT2. At full mass $tW_{\rm supply}\ge tS>1$. Use the S and R densities of [SA1–SA2](../phase-015-spatial-scores/ALLOCATION.md) with S fraction $1/(tS)$ and reflected individual words. Their integrated A load is $tZ_{\rm cost}$, both B loads are one, and AT2 supplies the other word caps. The conditional label density per raw word is its resulting nonnegative load density times the center success measure, with all residual mass assigned to the same null. The off probability is bounded by
$$
 t\bar\ell+\delta_B+\delta_A tZ_{\rm cost}
 <0.369458+0.00474\cdot0.049211<0.369692 .
$$
The original law costs less than 0.369512. Both are admissible already at 0.370. This comparison matches the allowed budget, yield on every input, null effect, visibility and raw detector, without imposing equal minimal off cost or identical off histograms.

## MG3 · PROVED · Independent observable differences

**Sign.** Use the JT2 equal-prior test of the two y poles, including failures. The changed y density on each central row keeps its original sign and acquires the multiplier $\sqrt R$. Define
$$
 \rho_*=\frac{\int u|\sin\theta|\sqrt R\,d\lambda\,d\theta/(2\pi)}
                  {\int u|\sin\theta|\,d\lambda\,d\theta/(2\pi)} .
$$
The denominator is $1/2$. Total variation changes by $\eta v|\det A|(\rho_*-1)/2$, and probability of correct identification by half this value. The [enclosure](experiments/coupling.txt) gives $\rho_*>1.007$. By JT1 these poles have opposite line energy–time covariance. The sign remains invisible to either marginal alone.

**A larger event.** The input is the equal incoherent mixture of the two orbital basis states. Accept exactly the two central rows satisfying
$$
 \epsilon\,\operatorname{sign}(w)\operatorname{sign}(\cos 2\theta)<0 .
$$
Reject all other reports and failures. Endpoint conventions on zero-measure sets have no effect. The original probability is $\eta Q_0/2$ by sign balance and parity. With $T_2=2c^2-1$, angular averaging gives
$$
 E[(1-c^2)G\,\operatorname{sign} T_2]=1/\pi,\qquad
 E[c^2(1-c^2)|T_2|]=1/(6\pi).
$$
For the first identity use $(1-c^2)G=(1+T_2-2T_2^2)/2$. For the second use $c^2(1-c^2)=(1-T_2^2)/4$ and the averages of $|T_2|$ and $|T_2|^3$, respectively $2/\pi$ and $4/(3\pi)$. With $E|w|u^2=1/4$ and $E|w|u^4=1/6$, the increase is
$$
 \Delta P=\frac{\eta}{2\pi}\left(\frac{Q_0}{72}+\frac{Q_x+Q_z}{16}\right)>0.00533308 . \tag{2}
$$
In particular the change is visible in a coarse, precomputable joint event. Matching every histogram from the two marginal calibrations does not identify this probability.

## MG4 · NUMERICAL · Reconstruction and sign

The [certificate](CERTIFICATE.md) controls the entire infinite record by integration and a supporting plane on the full state ball. At either allowed budget the following are predictions with a common physical null and two alternative calibrated reporting rules.

| Rule | Asymptotic minimax squared Bloch coefficient | Correct sign on one input | Event (2), mixed input |
|---|---:|---:|---:|
| Diluted adjacent rotor | 2133.29743 | 50.70791% | 20.16644% |
| Modified central pair | 2104.630, within 0.001 | 50.71283–50.71298% | 20.69975% |

The error coefficient reduction exceeds 1.3438 percent. It is an achieved improvement, not a claim of global optimality. Neither success percentage is a reconstruction error. The much larger improvement from phase 019 requires abandoning the marginal constraint.

## MG5 · CONDITIONAL · A feasible calibration comparison

Keep the three-mode BR2 receiver, reference phase, 100 ps window, 112 GHz command convention, reference transmission 4/5, BR2 transmissions (0.8, 0.8, 0.491479) and zero-temperature ideal sea. Prepare each rail with independent equal classical probability. On randomly assigned shots use one of the two kernels with independent reporting randomness. A binary test of (2) only needs the integrated acceptance probabilities per raw word. They are the integrals of the MG2 load densities over that event. Such a binary calibration does not give the state estimator a hidden flag. Program the full label kernels for the separate reconstruction test. Verify source-off, energy and time histograms independently. A placebo that randomly exchanges the two central indices with a fair coin after reporting makes the event half their common total, while it need not preserve the energy calibration.

For a preselected comparison take five million independent incident shots per arm, no conditioning on success. The probability either frequency differs from its true value by more than 0.0012 is at most $4\exp(-14.4)<2.3\cdot10^{-6}$ by Hoeffding. Require separate bounds of 0.0004 per arm for combined systematic effects including kernel integration, rounding, preparation drift and sea calibration. Reject if either frequency misses its exact model value by more than 0.0016. Even after both allowances the predicted gap exceeds 0.00213. Larger drift voids this test. This is a prospective rejection rule for the selected contrast only. It cannot establish the full marginal identities, the small sign advantage or minimaxity by itself. No data or validated circuit with those tolerances are assumed.
