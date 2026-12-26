# Lower bounds for adaptive training

## Record check

13 December 2026. Read [the design](DESIGN.md), [context](../../01-context/), [routes](../../05-meta-and-planning/ROUTES-INDEX.md) through 038-12, [comparison](bibliography/), [menu obstruction](MENU.md), [raw synthesis](../phase-035-alphabet/ASSIGNMENT.md) and [Fourier control](../phase-035-alphabet/SPECTRA.md). Local and external searches covered adaptive testing, isometric perturbations, intrinsic noise, Hellinger affinity, measurement tomography and support of the rejection operator. Reopening 038-9 requires a test against learning on the same stationary device. The adversarial alternatives, events and weights were chosen after inspection. All specialized inequalities are replayed in [attacks.py](checks/attacks.py) with [output](experiments/attacks.txt).

## FCB1 · PROVED · The testing principle

Suppose no single decision rule can meet the required event errors on two admissible devices. Assume every allowed single probe gives output affinity at least $1-z$ between those devices. Even an adaptive N-launch strategy gives transcript affinity at least $(1-z)^N$. Use the parent-history factorization of FCP4 at each step, including a common random seed for controls and learner. A stopped tree may be padded. Success with probability at least .95 on each device implies
$$
 (1-z)^{2N}\le .19. \tag{2}
$$
Indeed assigning the plus decision to its success set yields the binary test in FCP4. This compares two stationary devices, each used on all training shots and its unknown input. It allows access to every raw outcome during training. Any fixed stochastic grouping preserves the lower bound by Cauchy–Schwarz.

## FCB2 · PROVED · A pair using the intrinsic noise operator

Let $V\psi=(M_i^{1/2}\psi)_i$ be the raw measurement isometry into a direct sum of packet spaces. Measuring the summand projections gives M. For any real bounded cell scores h let L multiply the summands by those scores. Put
$$
 C=V^\dagger L V,\quad B=V^\dagger L^2 V,\quad
 Y=(I-VV^\dagger)LV,\quad J=Y^\dagger Y=B-C^2.
$$
**CITED FCR2.** J is the familiar intrinsic noise operator of a POVM and its Naimark representation, see [Massar and Polterovich](bibliography/). We use its residual Y to build a statistical calibration test.

Assume $0\le J\le bI$. With $t>0$ and $W=(I+t^2J)^{1/2}$ set
$$
 V_\pm=(V\pm tY)W^{-1},\qquad v=t^2 b.
$$
Since $V^\dagger Y=0$, both are isometries. Their distance to V in squared operator norm is $\|2(I-W^{-1})\|\le v$. For pure input, the TV distance of the summand probabilities is bounded by the norm difference of the output vectors, by factoring differences of squared norms and using Cauchy–Schwarz. Convexity gives the same bound on mixtures. Thus $\sqrt v\le\delta$ ensures two admissible devices. Moreover $V_+^\dagger V_-=(I-t^2J)(I+t^2J)^{-1}\succeq(1-2v)I$. Affinity of the two outcome laws exceeds or equals the real part of the vector overlap by summand Cauchy–Schwarz. This extends to mixed states by joint concavity of affinity. Hence (2) uses $z=2v$.

Let D multiply summands by learned event probabilities $d_i$ and $Q=V^\dagger D V$. If that rule succeeds on both, conjugate both operator error inequalities by W, then take the half-sum and half-difference. They imply
$$
 \|Q-A_0\|\le e+2v,\qquad 2t|\Re\mathrm{tr}(\rho V^\dagger D Y)|\le e(1+v)
$$
for every state $\rho$. In the first inequality the average physical effect is $W^{-1}(Q+t^2Y^\dagger D Y)W^{-1}$. It differs from Q by at most $2\|I-W^{-1}\|+v\le 2v$. In the second inequality use the norm of $W^2$. These bounds avoid a first-order approximation to a physical perturbation.

Choose a traceless H and a state $\rho$ such that $\sum_i|h_i M_i(\rho)-M_i(H)|\le r$. Then $|\mathrm{tr}(\rho C)|\le r$ and, writing $u=e+2v$ and $s^2\ge\mathrm{tr}(\rho C^2)$,
$$
 \Re\mathrm{tr}(\rho V^\dagger D Y)
 \ge a\,\mathrm{tr}(AH)-\|H\|_1u-2r-s(a/2+u). \tag{3}
$$
To see this, the term with L differs from $\mathrm{tr}(HQ)$ by at most r. The projection term is $\mathrm{tr}(\rho Q C)$. Subtract from Q the scalar $a/2+(1-a)\mathrm{tr}(A)/3$ times I. This scalar lies in $[0,1]$, so its contribution costs at most r. The remaining operator has norm at most $a/2+u$. Apply state Cauchy–Schwarz. This proves (3), including its signs, with finite cell sums and no division by true probabilities.

The criterion depends on a target contrast, the weighted measurement noise and the state used to test it. Simultaneous unitary conjugation of the inputs, effects and target, or a bijective relabeling of cells with their scores, leaves all terms fixed. Splitting a cell with input-independent proportions and inheriting its h also preserves the terms. General coarse graining can change them. These are invariances of a lower bound, without an assertion of sufficiency.

## FCB3 · NUMERICAL · A bound exceeding eight million

Use FCP1 and the state $.77|f\rangle\langle f|+.115|g_T\rangle\langle g_T|+.115|g_X\rangle\langle g_X|$. On the synthetic rational rows of ALT2, divide the seventh slope by the response to this mixture, then round to the nearest $10^{-10}$. All denominators are positive and $\max |h_i|<4.4$. The same printed h is used on the true device. Each nominal column differs in absolute one-norm by at most $2.2\cdot10^{-9}$, including rejection. The mixture coordinate one-norm is 1.23. Thus $r<10^{-7}$ by multiplication and the rounding allowance. The weights of the state were screened on the model, separately from any learner.

For either B or C, multiply the nominal rows by $h_i^2$ or $h_i$ and sum. For a resulting row $(w,b_1,x,y,b_2,h,k,z,l)$ the packet matrix has diagonal $(w,w+b_1,w+b_2)$ and upper triangle
$$
 ((x-iy)/2,\ (h-ik)/2+w m_X,\ (z-il)/2+w m_{TX}).
$$
Use the unrounded synthesized overlaps. Each synthesized coordinate differs from its physical value by less than $4.4^2(2.2\cdot10^{-9})$. Each overlap differs by below $10^{-11}$ and $|w|<20$. Thus each real component error is below $.000005$. More tightly, absolute complex entry error is below $.000005$ by the same bounds.

Principal minors give $\widehat B<.1885\widehat G$ in packet form. The Gram norm error is below $10^{-10}$, and the matrix error is below $3(.000005)$ in operator norm. The Gram floor .995 therefore gives $B\preceq .189 I$ in physical coordinates and $b=.189$ suffices. For the moment of C the physical squared norm on packet j equals the quadratic form of $G^{-1}$ on column j of its packet matrix. Enlarge each absolute real component by .000005, sum the squares weighted by the mixture and divide by .995. This gives $\mathrm{tr}(\rho C^2)<.002685131<.053^2$.

Choose $t=.000518$. Then $\sqrt v<.0005$ and (3) exceeds .048415939 with the preceding bounds, $\|H\|_1<2.02$ and $\mathrm{tr}(AH)>.633$. Twice t times this floor exceeds $e(1+v)$. The two success sets are disjoint. At N equal to 8180000 the affinity squared exceeds .190265052445, contradicting (2). For the integer check, put $x=2N(z+z^2/[2(1-z)])$. The series for the logarithm bounds $(1-z)^{2N}$ below by $\exp(-x)$, whose degree 17 Taylor polynomial at zero is a lower bound.

**CONDITIONAL FCB4.** Every training procedure in the design requires **at least 8,180,001 launches**, even if the requested test is just this energy event or its positive momentum relabeling. The raw alternatives need only be linear POVMs in the specified ball. No claim is made that a particular hardware fault realizes them.

## FCB5 · CONDITIONAL · An independent test using either conjugate axis

This second pair does not use the spectral mask. Let P project orthogonally off f. Let $T=g_T$ and $X'=(g_X-m_X f-m_{TX}T)/\sqrt{1-|m_X|^2-|m_{TX}|^2}$. Precede M by opposite real rotations of angle $\theta=.0006258$ in the orthonormal $(T,X')$ plane, keeping f fixed.

The rejection effect Q dominates $.563P$. With the [printed last row](experiments/attacks.txt) and ALT2 errors, $S^\dagger(Q-.563P)S$ has diagonal entries greater than .000028, .0557 and .000625. Its off-diagonal magnitudes are below .000015, .00009 and .003464 in increasing index order. Here P has vanishing first row, remaining diagonal $1,1-|m_X|^2$ and remaining upper entry $m_{TX}$. The Schur complement of entry one has positive diagonal and determinant since
$$
 (.0557-.000015^2/.000028)(.000625-.00009^2/.000028)
 >(.003464+.000015\cdot .00009/.000028)^2 .
$$
Split off $.563P$ temporarily. Its event probability is invariant. For all other events the measurement amplitude map has squared norm operator $I-.563P$. Factoring differences of squared norms as above gives TV to nominal at most $2\sqrt{.437}\sin(\theta/2)<.0005$. The real overlap of the two remaining amplitude vectors, plus the invariant mass, is at least $1-2(.437)\sin^2\theta$. Use the weaker $1-2(.437)\theta^2$ in (2).

On time use ACS1 blocks $k=0,2,4$, equivalently $[-50,250)$ ps. On position use $k=2,4,\ldots,14$ in the spatial convention. Integrate the first three diagonal polynomials by the even coefficients divided by degree plus one. For position multiply by $2/D_X$ with $D_X=\sqrt{2.05}-\sqrt{.05}$, enclosing the fixed point width as in JXA3. The ACS1 error allowance is below $10^{-12}$ in either sum. On T and the original $g_X$ the time event probabilities exceed .999331 and fall below .000257 respectively. The position event probabilities are below .00032 and above .99978 respectively. To bound the small probability on $X'$ use the triangle inequality after applying the effect square root, adding at most .005 to the amplitude before normalization. For position apply it to the complement. This gives upper bounds .000445 on the time event and .0004 on the position complement. Each absolute diagonal gap in the orthonormal pair exceeds .99888.

Feed the two devices their respective inverse rotations of $(T+X')/\sqrt2$. They produce identical raw probabilities. The corresponding ideal event probabilities differ by the diagonal gap times $\sin(2\theta)$, because the off-diagonal terms cancel. At .08 contrast the difference exceeds $2e$. A common decoder therefore fails. At 2425977 probes the lower affinity squared still exceeds .190000034294. This yields **at least 2,425,978** launches for time alone and for position alone. This is a separate test of the same calibration obstruction on two inequivalent Fourier laws.
